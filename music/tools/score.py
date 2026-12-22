#!/usr/bin/env python3
"""Lay background music under a Short's voice, following a cue sheet.

  python score.py cues.json --out OUTDIR [--check-only]

Needs ffmpeg, numpy, scipy, soundfile, pyloudnorm.
Writes music_bed.wav (music only, already lowered under the voice), mix.wav, mix.mp3 and report.txt.

Cue sheet:
{
  "voice": "voice.wav",            paths are relative to the cue sheet
  "sfx": "sfx_mix.wav",            optional, mixed in as it is
  "length": 135.77,                optional, film length in seconds (default: the voice's length)
  "captions": "captions.json",     optional, word times: the report is then written per spoken line
  "under_voice_db": 10,            how far the music sits under the voice
  "cues": [
    {"name": "HERO", "file": "hero.mp3", "start": 10.9, "end": 36.78,
     "from": 0, "fade_in": 0.02, "fade_out": 0.25, "level": 0, "lowpass": 0}
  ],
  "silences": [[22.74, 24.36]]     music stops dead here
}
"from" is where in the music file to start, counted from its first real sound.
"level" makes one cue louder (+) or softer (-) in dB. "lowpass" in Hz muffles it (0 = off).
"""
import argparse, json, os, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfiltfilt

SR = 48000
db = lambda x: 20 * np.log10(np.maximum(x, 1e-9))


def load(path):
    if not os.path.exists(path):
        sys.exit(f"missing file: {path}")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, "<f4").reshape(-1, 2).astype(np.float64)


def fit(x, n):
    return x[:n] if len(x) >= n else np.vstack([x, np.zeros((n - len(x), 2))])


def rms_env(x, win=0.05):
    n = int(win * SR)
    p = (x ** 2).mean(1)
    return np.sqrt(np.maximum(np.convolve(p, np.ones(n) / n, "same"), 0))


def first_sound(x):
    e = rms_env(x, 0.01)
    return int(np.argmax(e > e.max() * 10 ** (-35 / 20)))


def loudness(x):
    v = pyln.Meter(SR).integrated_loudness(x)
    return v if np.isfinite(v) else -70.0


def ramp(n):
    return np.sin(np.linspace(0, np.pi / 2, n)) if n else np.ones(0)


def check(sheet, length):
    bad, cues = [], sorted(sheet["cues"], key=lambda c: c["start"])
    if cues and cues[0]["start"] > 0.05:
        bad.append(f"music starts at {cues[0]['start']} s, it must start with the first word")
    for a, b in zip(cues, cues[1:]):
        if a["end"] > b["start"] + 0.5:
            bad.append(f"{a['name']} and {b['name']} play over each other for more than 0.5 s")
        gap = b["start"] - a["end"]
        if gap > 4:
            bad.append(f"no music for {gap:.1f} s after {a['name']}")
    for c in cues:
        if not 0 <= c["start"] < c["end"] <= length + 0.05:
            bad.append(f"{c['name']} has wrong times ({c['start']} to {c['end']}, film is {length:.2f} s)")
    for s, e in sheet.get("silences", []):
        if not 0 <= s < e:
            bad.append(f"silence {s} to {e} is the wrong way round")
        elif e - s > 2.5:
            bad.append(f"silence at {s} s is {e - s:.1f} s long, keep it under 2.5 s")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sheet")
    ap.add_argument("--out", required=True)
    ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args()
    here = os.path.dirname(os.path.abspath(a.sheet))
    sheet = json.load(open(a.sheet))
    path = lambda p: os.path.join(here, p)
    voice = load(path(sheet["voice"]))
    length = sheet.get("length") or len(voice) / SR
    N = round(length * SR)
    voice = fit(voice, N)

    problems = check(sheet, length)
    for p in problems:
        print("CHECK:", p)
    if a.check_only:
        sys.exit(1 if problems else 0)

    target = loudness(voice) - sheet.get("under_voice_db", 10)
    bed = np.zeros((N, 2))
    for c in sheet["cues"]:
        m = load(path(c["file"]))
        m = m[first_sound(m) + round(c.get("from", 0) * SR):]
        i, n = round(c["start"] * SR), round((c["end"] - c["start"]) * SR)
        n = min(n, N - i)
        if len(m) < n:
            sys.exit(f"{c['name']}: the music is {len(m) / SR:.1f} s but the cue needs {n / SR:.1f} s. "
                     "Shorten the cue or make a longer piece; do not leave a hole.")
        m = m[:n].copy()
        if c.get("lowpass"):
            m = sosfiltfilt(butter(2, c["lowpass"], "low", fs=SR, output="sos"), m, axis=0)
        # every cue ends up equally loud, whatever the file's own loudness was
        m *= 10 ** ((target + c.get("level", 0) - loudness(fit(m, max(n, SR)))) / 20)
        fi, fo = (min(round(c.get(k, d) * SR), n // 2) for k, d in (("fade_in", 0.02), ("fade_out", 0.25)))
        g = np.ones(n)
        g[:fi] *= ramp(fi)
        if fo:
            g[-fo:] *= ramp(fo)[::-1]
        bed[i:i + n] += m * g[:, None]

    # make room for the words: a gentle dip where speech is clearest (1 to 4 kHz)
    band = sosfiltfilt(butter(1, [1000, 4000], "band", fs=SR, output="sos"), bed, axis=0)
    bed -= band * (1 - 10 ** (-4 / 20))

    mute = np.ones(N)
    f = round(0.03 * SR)
    for s, e in sheet.get("silences", []):
        i, j = round(s * SR), min(round(e * SR), N)
        mute[i:j] = 0
        k = max(0, i - f)
        mute[k:i] = np.minimum(mute[k:i], np.linspace(1, 0, i - k))
        k = min(N, j + f)
        mute[j:k] = np.minimum(mute[j:k], np.linspace(0, 1, k - j))
    bed *= mute[:, None]

    sfx = fit(load(path(sheet["sfx"])), N) if sheet.get("sfx") else np.zeros((N, 2))
    mix = voice + sfx + bed
    # one fixed gain for the whole film, never a compressor: the voice must keep its natural sound
    peak = np.abs(mix).max()
    trim = min(1.0, 10 ** (-1 / 20) / peak)

    os.makedirs(a.out, exist_ok=True)
    out = lambda n: os.path.join(a.out, n)
    sf.write(out("music_bed.wav"), bed * trim, SR, subtype="PCM_16")
    sf.write(out("mix.wav"), mix * trim, SR, subtype="PCM_16")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out("mix.wav"), "-b:a", "320k", out("mix.mp3")], check=True)

    ve, be = rms_env(voice), rms_env(bed)
    spoken = ve > ve.max() * 10 ** (-30 / 20)
    if sheet.get("captions"):
        words, lines = json.load(open(path(sheet["captions"]))), {}
        for w in words:
            if w["start"] < length:
                lines.setdefault(w["line"], []).append(w)
        spans = [(v[0]["start"], min(v[-1]["end"], length), " ".join(w["text"] for w in v)) for v in lines.values()]
    else:
        spans = [(t, min(t + 5, length), "") for t in np.arange(0, length, 5)]
    rep = [f"length {N / SR:.2f} s, loudness {loudness(mix * trim):.1f} LUFS, peak {db(np.abs(mix * trim).max()):.1f} dB, "
           f"whole film turned down {-db(trim):.1f} dB", "seconds   voice above music   line"]
    weak = 0
    for s, e, text in spans:
        k = slice(round(s * SR), round(e * SR))
        on = spoken[k]
        if not on.any():
            continue
        music = np.sqrt((be[k][on] ** 2).mean())
        gap = db(np.sqrt((ve[k][on] ** 2).mean())) - db(music)
        quiet = music < 1e-5
        flag = "" if quiet or gap >= 7 else "  <- music too loud"
        weak += bool(flag)
        rep.append(f"{s:6.1f}   {'no music' if quiet else f'{gap:5.1f} dB':>8}   {text[:70]}{flag}")
    rep.append(f"lines where the music is too loud: {weak}")
    rep += ["CHECK: " + p for p in problems]
    open(out("report.txt"), "w").write("\n".join(rep) + "\n")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
