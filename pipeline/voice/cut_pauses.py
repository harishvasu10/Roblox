"""Shorten every pause in a voice take to KEEP seconds (default 0.12), with short crossfades.
Usage: python voice/cut_pauses.py in.wav out.wav [keep=0.12] [thresh_db=-42]"""
import sys, numpy as np, soundfile as sf
src, dst = sys.argv[1], sys.argv[2]
keep = float(sys.argv[3]) if len(sys.argv) > 3 else 0.12
th = 10 ** ((float(sys.argv[4]) if len(sys.argv) > 4 else -42) / 20)
y, sr = sf.read(src)
mono = y if y.ndim == 1 else y.mean(1)
hop = int(sr * 0.01)
rms = np.array([np.sqrt(np.mean(mono[i:i + hop] ** 2)) for i in range(0, len(mono), hop)])
quiet = rms < th * np.max(rms) * 0 + th
out, i, n = [], 0, len(rms)
segs = []  # (start_frame, end_frame) of quiet runs
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        segs.append((i, j)); i = j
    else: i += 1
keep_f = int(round(keep / 0.01))
cur = 0; pieces = []
for a, b in segs:
    if b - a <= keep_f: continue
    lead = a == 0
    s = a * hop if lead else (a + keep_f // 2) * hop
    e = (b - keep_f // 2) * hop if b < n else len(mono)
    if lead: s, e = 0, max(0, (b - 2) * hop)
    pieces.append(y[cur:s]); cur = e
pieces.append(y[cur:])
fade = int(sr * 0.006)
res = pieces[0]
for p in pieces[1:]:
    if len(res) > fade and len(p) > fade:
        r = np.linspace(1, 0, fade); r = r if y.ndim == 1 else r[:, None]
        res = np.concatenate([res[:-fade], res[-fade:] * r + p[:fade] * (1 - r), p[fade:]])
    else: res = np.concatenate([res, p])
sf.write(dst, res, sr)
print(f'{len(y)/sr:.2f}s -> {len(res)/sr:.2f}s, {len(pieces)-1} pauses cut')
