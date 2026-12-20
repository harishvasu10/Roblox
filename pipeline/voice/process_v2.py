"""APPROVED voice processing v2 (Harish 2026-12-17): pauses > 0.15 s cut to 60 % (max 0.5 s, 12 ms crossfades),
ONE Rubber Band R3 pass at 1.157x speed + 3 semitones, fixed gain to -16 LUFS. Uses ElevenLabs word timings.
  python voice/process_v2.py raw.mp3 words.json out.wav out_words.json"""
import json, subprocess, sys
import numpy as np, soundfile as sf
src, wj, dst, wout = sys.argv[1:5]
SPEED, SEMI = 1.157, 3
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "44100", "/tmp/pv_in.wav"], check=True)
y, sr = sf.read("/tmp/pv_in.wav")
W = json.load(open(wj))
cuts = []                                 # (start, end) seconds to remove inside long gaps
for a, b in zip(W, W[1:]):
    g = b["start"] - a["end"]
    if g > 0.15:
        keep = min(g * 0.6, 0.5); rm = g - keep
        mid = a["end"] + keep / 2
        cuts.append((mid, mid + rm))
fade = int(sr * 0.012); out = []; cur = 0
for s, e in cuts:
    si, ei = int(s * sr), int(e * sr)
    seg = y[cur:si].copy()
    out.append(seg); cur = ei
out.append(y[cur:])
res = out[0]
for seg in out[1:]:                       # 12 ms equal-power crossfade
    f = min(fade, len(res), len(seg)); t = np.linspace(0, 1, f)
    res = np.concatenate([res[:-f], res[-f:] * np.cos(t * np.pi / 2) + seg[:f] * np.sin(t * np.pi / 2), seg[f:]])
sf.write("/tmp/pv_cut.wav", res, sr)
def remap(t):                             # time in raw take -> time after cuts and speed-up
    sh = 0.0
    for s, e in cuts:
        if t >= e: sh += e - s
        elif t > s: sh += t - s
    return (t - sh) / SPEED
subprocess.run(["rubberband", "-3", "-q", "-T", str(SPEED), "-p", str(SEMI), "/tmp/pv_cut.wav", "/tmp/pv_rb.wav"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/pv_rb.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:linear=true", "-ar", "48000", dst], check=True)
json.dump([dict(w, start=round(remap(w["start"]), 3), end=round(remap(w["end"]), 3)) for w in W], open(wout, "w"), indent=0)
print("cuts", len(cuts), "dur", sf.info(dst).duration)
