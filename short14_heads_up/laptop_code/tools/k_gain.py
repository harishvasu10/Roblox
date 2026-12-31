"""(python of Blender) k_gain.py : finds Studio's jumps in exposure in frames_k -> look/gain_k.json {picture: factor}, made from v2_gain.py + v2_gain2.py. Also lists missing, dark and flashing pictures."""
import json, statistics as st, os, sys, ctypes
import numpy as np
sys.path.append(r"C:\Python313\Lib\site-packages")
from collections import Counter
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
R = r"SHORT14_FOLDER" + "\\"; END = 4993; D = .0625
P = np.load(R + "look\\k_small.npy")
cuts = {c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))} | {207}
rows = {}
for f in range(1, END):
    a, b = P[f - 1].astype(np.float32), P[f].astype(np.float32); ok = (a > 12) & (a < 225) & (b > 12) & (b < 225); r = np.log(np.where(ok, b, 1) / np.where(ok, a, 1)); q = []
    for y in range(4):
        for x in range(3):
            v = r[y*40:y*40+40, x*30:x*30+30][ok[y*40:y*40+40, x*30:x*30+30]]
            if v.size > 300: q.append(float(np.median(v)))
    q = np.array(q) if q else np.zeros(1); rows[f] = (f, float(np.median(q)), float(np.percentile(q, 20)), float(np.percentile(q, 80)))
hard = {0} | {f for f in cuts if f and (rows[f][3] - rows[f][2] > .10 or abs(rows[f][1]) > .1)}
def tr(f): v = [rows[g][1] for g in range(f - 4, f + 5) if g != f and g in rows and g not in hard]; return st.median(v) if v else 0
step = {}
for f, r in rows.items():
    if f in hard: continue
    t = tr(f); d = r[1] - t; lo, hi = r[2] - t, r[3] - t
    if .045 <= abs(d) <= .085 and (lo > .022 if d > 0 else hi < -.022) and r[3] - r[2] < .075: step[f] = 1 if d > 0 else -1
G = {}; h = sorted(hard) + [END]; amb = []
for a, b in zip(h, h[1:]):
    q = [f for f in range(a + 1, b) if f in step]
    if not q: continue
    bad = [1 for x, y in zip(q, q[1:]) if step[x] == step[y]]; s = 0; lev = {}
    for f in range(a, b): s += step.get(f, 0); lev[f] = s
    vals = sorted(set(lev.values())); ref = max(vals, key=lambda v: sum(x == v for x in lev.values()))
    if bad or len(vals) > 2: amb.append((a, b, [(f, step[f]) for f in q])); continue
    for f, v in lev.items():
        if v != ref: G[f] = round(2.718281828 ** (-D * (v - ref)), 4)
print("steps", len(step), "corrected pictures", len(G), "not clear:", amb); json.dump(G, open(R + "look\\gain_k.json", "w"))
L = P.astype(np.float32).mean((1, 2, 3)); d = lambda x, y: float(np.abs(P[x].astype(np.float32) - P[y].astype(np.float32)).mean())
print("dark", [i for i in range(END) if L[i] < 14])
odd = []
for i in range(1, END - 1):
    if i in cuts or i + 1 in cuts: continue
    x, y, z = d(i, i - 1), d(i, i + 1), d(i - 1, i + 1)
    if min(x, y) > 5 and z < .7 * min(x, y): odd.append((i, round(x, 1), round(y, 1), round(z, 1)))
print("unlike both neighbours", odd); print("same as the one before", [i for i in range(1, END) if d(i, i - 1) < .02])
print("first pictures of a shot unlike the second", [(c, round(d(c, c + 1), 1), round(d(c + 1, c + 2), 1)) for c in sorted(cuts) if c + 2 < END and d(c, c + 1) > 2.2 * d(c + 1, c + 2) + 2])
