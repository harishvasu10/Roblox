"""(Blender's python) v2_nbr.py first last : pictures of frames_k2 that look unlike both neighbours (wrong picture, flash), quick."""
import sys, os, json
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
R = "SHORT14_FOLDER/"; a, b = int(sys.argv[1]), int(sys.argv[2])
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); CUT = {c["startFrame"] for c in C}
F = [f for f in range(a, b) if os.path.exists(f"{R}frames_k2/{f:04d}.jpg")]
def small(f): im = Image.open(f"{R}frames_k2/{f:04d}.jpg"); im.draft("RGB", (225, 400)); return np.asarray(im.convert("RGB").resize((45, 80), Image.BOX)).astype(np.float32)
with ThreadPoolExecutor(3) as T: P = dict(zip(F, T.map(small, F)))
d = lambda x, y: float(np.abs(P[x] - P[y]).mean()); bad = []
for x, y, z in zip(F, F[1:], F[2:]):
    if any(c in CUT for c in range(x + 1, z + 1)): continue
    p, q, r = d(x, y), d(y, z), d(x, z)
    if min(p, q) > 4 and r < .75 * min(p, q): bad.append((y, round(p, 1), round(q, 1), round(r, 1)))
print(len(F), "pictures looked at, unlike both neighbours:", bad)
