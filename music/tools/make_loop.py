#!/usr/bin/env python3
"""Turn a short piece of music into a long file that repeats without a bump.

  python make_loop.py piece.mp3 out.mp3 --bpm 120 [--beats 4] [--length 180] [--lufs -16]

It looks for two moments, a whole number of bars apart, that sound the same, and repeats what lies between them.
Prints the loop points and how well they match (1.0 = the same sound). Below 0.85, listen to the join.
Needs ffmpeg, numpy, soundfile, pyloudnorm.
"""
import argparse, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln

SR, HOP, WIN = 48000, 480, 4096


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, "<f4").reshape(-1, 2).astype(np.float64)


def features(mono):
    """Loudness of 48 pitch bands, 100 times a second."""
    pad = np.pad(mono, (0, WIN))
    fr = np.lib.stride_tricks.sliding_window_view(pad, WIN)[::HOP][:len(mono) // HOP] * np.hanning(WIN)
    mag = np.abs(np.fft.rfft(fr))
    f = np.fft.rfftfreq(WIN, 1 / SR)
    edges = np.geomspace(50, 10000, 49)
    bands = np.stack([mag[:, (f >= a) & (f < max(b, a + SR / WIN))].sum(1) for a, b in zip(edges, edges[1:])], 1)
    return np.log1p(bands)


def similar(a, b):
    a, b = a - a.mean(), b - b.mean()
    return float((a * b).sum() / (np.sqrt((a ** 2).sum() * (b ** 2).sum()) + 1e-9))


def find_loop(x, bpm, beats):
    mono = x.mean(1)
    level = np.array([np.sqrt((mono[i:i + SR // 2] ** 2).mean()) for i in range(0, len(mono) - SR // 2, SR // 10)])
    alive = np.nonzero(level > np.median(level) * 0.3)[0]
    end = alive[-1] * SR // 10 + SR // 2                    # ignore a fade-out or a final silence
    F, bar, span = features(mono), 60 / bpm * beats, 150    # compare 1.5 s of sound
    best = (-1, 0, 0)
    for bars in range(4, 200):
        if bars * bar * SR + 1.6 * SR > end:
            break
        # longer loops repeat less often, so they win when the match is about as good
        bonus = 0.10 * bars * bar * SR / end
        for drift in np.arange(-0.06, 0.0601, 0.01):        # the real tempo can be a little off
            lag = round((bars * bar + drift) * 100)
            for s in range(0, min(round(bar * 200), end // HOP - lag - span), 5):
                m = similar(F[s:s + span], F[s + lag:s + lag + span])
                if m + bonus > best[0]:
                    best = (m + bonus, s, lag, m)
    if best[0] < 0:
        sys.exit("the piece is too short to loop")
    _, s, lag, match = best
    s, e = s * HOP, (s + lag) * HOP
    # line up the two waves to the sample, so the crossfade does not smear the beat
    r, n = SR // 80, SR // 5
    ref = mono[s:s + n]
    e = max(range(max(e - r, 0), e + r, 4), key=lambda k: float(np.dot(ref, mono[k:k + n])) if k + n <= len(mono) else -9e9)
    return s, e, match


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("piece"), ap.add_argument("out")
    ap.add_argument("--bpm", type=float, required=True)
    ap.add_argument("--beats", type=int, default=4, help="beats in a bar")
    ap.add_argument("--length", type=float, default=180)
    ap.add_argument("--lufs", type=float, default=-16)
    a = ap.parse_args()
    x = load(a.piece)
    s, e, match = find_loop(x, a.bpm, a.beats)
    N, xf = round(a.length * SR), round(0.04 * SR)
    up = np.sin(np.linspace(0, np.pi / 2, xf))[:, None] ** 2    # the two sides match, so their volumes add to 1
    out = np.zeros((N + e + xf, 2))
    out[:e + xf] = x[:e + xf]
    joins, pos = [], e
    while pos < N:
        out[pos:pos + xf] *= up[::-1]
        part = x[s:e + xf].copy()
        part[:xf] *= up
        out[pos:pos + len(part)] += part[:len(out) - pos]
        joins.append(pos / SR)
        pos += e - s
    out = out[:N]
    fade = 2 * SR
    out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    out *= 10 ** ((a.lufs - pyln.Meter(SR).integrated_loudness(out)) / 20)
    peak = np.abs(out).max()
    if peak > 0.89:
        out *= 0.89 / peak
    with tempfile.TemporaryDirectory() as t:
        w = os.path.join(t, "x.wav")
        sf.write(w, out, SR, subtype="PCM_16")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-b:a", "320k", a.out], check=True)
    print(f"{os.path.basename(a.out)}: loop {s / SR:.2f} to {e / SR:.2f} s ({(e - s) / SR:.2f} s), match {match:.2f}, "
          f"{len(joins)} joins, first at {joins[0]:.2f} s, {pyln.Meter(SR).integrated_loudness(out):.1f} LUFS")


if __name__ == "__main__":
    main()
