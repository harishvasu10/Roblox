"""(Blender's python) v2_match.py : do the pictures of pass 1 (0, 3, 6 ...) fit between the pictures of pass 2? Per shot: how much bigger the step to a pass 1 picture is than the step between two pass 2 pictures. 1.0 = fits. Copies are kept in look/match.npz, so the next run is quick."""
import sys, os, json
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
R = "SHORT14_FOLDER/"; D = R + "frames_k2/"
S = json.load(open(R + "kit_v2b/winner_pays_camera_v2_frames.json", encoding="utf-8")); S = S if isinstance(S, list) else S["shots"]
CUT = {c["startFrame"] for c in json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8"))}
N = R + "look/match.npz"; old = dict(np.load(N)) if os.path.exists(N) else {}
key = lambda f: f"{f}_{int(os.path.getmtime(f'{D}{f:04d}.jpg'))}"
F = [int(x[:4]) for x in sorted(os.listdir(D)) if x.endswith(".jpg")]
def small(f):
    k = key(f)
    if k not in old: im = Image.open(f"{D}{f:04d}.jpg"); im.draft("L", (225, 400)); old[k] = np.asarray(im.convert("L").resize((90, 160), Image.BOX))
    return old[k].astype(np.float32)
with ThreadPoolExecutor(3) as T: P = dict(zip(F, T.map(small, F)))
F = [f for f in F if os.path.exists(f"{D}{f:04d}.jpg")]; np.savez(N, **{key(f): old[key(f)] for f in F})
d = lambda a, b: float(np.abs(P[a] - P[b]).mean()); bad = []; single = []
for s in S:
    q = []
    for y in range(s["startFrame"] + 2, s["endFrame"] - 2):
        if y % 3 or any(f not in P for f in range(y - 2, y + 3)) or any(c in CUT for c in range(y - 1, y + 3)): continue
        st = (d(y - 2, y - 1) + d(y + 1, y + 2)) / 2; m = (d(y - 1, y) + d(y, y + 1)) / 2; j = d(y - 1, y + 1); e = (m - max(st, j / 2)); q.append((m / (max(st, j / 2) + .15), e, y))
        if e > 1.5 and m > 1.6 * max(st, j / 2): single.append((y, round(m, 1), round(st, 1), round(j, 1)))
    if q:
        r = float(np.median([x[0] for x in q])); e = float(np.median([x[1] for x in q]))
        if r > 1.25 and e > .4: bad.append((s["n"], s["startFrame"], s["endFrame"], round(r, 2), round(e, 1)))
lum = []
for s in S:
    q = []
    for y in range(s["startFrame"] + 1, s["endFrame"] - 1):
        if y % 3 or any(f not in P for f in (y - 1, y, y + 1)) or any(c in CUT for c in (y, y + 1)): continue
        n = (P[y - 1] + P[y + 1]) / 2; g = np.log((P[y] + 2) / (n + 2)); still = np.abs(P[y - 1] - P[y + 1]) < 8; o = []
        for lo, hi in ((6, 70), (70, 140), (140, 230)):
            m = still & (n > lo) & (n < hi); o.append(float(np.median(g[m])) if m.sum() > 250 else 0.)
        q.append(o)
    if q:
        e = np.median(np.array(q), 0); mx = np.percentile(np.abs(np.array(q)), 75, axis=0)
        if max(abs(e)) > .025 or max(mx) > .05: lum.append((s["n"], s["startFrame"], s["endFrame"], [round(float(v), 3) for v in e], [round(float(v), 3) for v in mx]))
print("shots with other brightness in pass 1 (dark, middle, bright | upper quarter):"); [print("  ", x) for x in lum]
print(len(F), "pictures"); print("shots where pass 1 does not fit (shot, first, end, ratio, size):", bad); print("single pictures:", single)
