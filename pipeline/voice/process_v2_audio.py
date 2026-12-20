"""APPROVED voice V2 recipe (Harish 2026-12-17, Short #7): gaps > 0.15 s cut to min(g*0.6, 0.5) at their midpoint with
12 ms crossfades; rubberband CLI `-3 -T 1.157 -p 3` ONE pass; fixed gain to -16 LUFS (pyloudnorm), peak <= 0.89.
Gaps found from the audio itself (no word timings needed).  python voice/process_v2_audio.py raw.mp3 out.wav"""
import subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
src, dst = sys.argv[1:3]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "44100", "/tmp/pva_in.wav"], check=True)
y, sr = sf.read("/tmp/pva_in.wav")
hop = int(sr * 0.01)
rms = np.array([np.sqrt(np.mean(y[i:i + hop] ** 2) + 1e-12) for i in range(0, len(y), hop)])
quiet = 20 * np.log10(rms / rms.max()) < -38
cuts, i, n = [], 0, len(quiet)
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        g = (j - i) * 0.01
        if g > 0.15 and i > 0 and j < n:
            keep = min(g * 0.6, 0.5); mid = (i + j) / 2 * 0.01
            cuts.append((mid - (g - keep) / 2, mid + (g - keep) / 2))
        i = j
    else: i += 1
fade = int(sr * 0.012); res = y[:int(cuts[0][0] * sr)] if cuts else y; cur = None
segs = []; last = 0
for s, e in cuts:
    segs.append(y[last:int(s * sr)]); last = int(e * sr)
segs.append(y[last:])
res = segs[0]
for seg in segs[1:]:
    f = min(fade, len(res), len(seg)); t = np.linspace(0, 1, f)
    res = np.concatenate([res[:-f], res[-f:] * np.cos(t * np.pi / 2) + seg[:f] * np.sin(t * np.pi / 2), seg[f:]])
sf.write("/tmp/pva_cut.wav", res, sr)
subprocess.run(["rubberband", "-3", "-q", "-T", "1.157", "-p", "3", "/tmp/pva_cut.wav", "/tmp/pva_rb.wav"], check=True)
z, sr2 = sf.read("/tmp/pva_rb.wav")
meter = pyln.Meter(sr2); L = meter.integrated_loudness(z)
z = z * 10 ** ((-16 - L) / 20)
if np.abs(z).max() > 0.89: z = z * 0.89 / np.abs(z).max()
sf.write(dst, z, sr2)
print("cuts", len(cuts), "dur", len(z) / sr2, "LUFS", round(meter.integrated_loudness(z), 2))
