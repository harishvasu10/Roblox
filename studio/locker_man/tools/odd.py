"""python odd.py: finds missing, jumping (unlike both neighbours) and black pictures in frames_v1"""
import json, os
from PIL import Image
import numpy as np
from concurrent.futures import ThreadPoolExecutor
C = {round(c * 30) for c in json.load(open("../source/cuts.json"))}
def s(i):
    p = f"../frames_v1/{i:04d}.jpg"
    if not os.path.exists(p): return None
    im = Image.open(p); im.draft("L", (135, 240)); return np.asarray(im.convert("L").resize((68, 120)), float)
with ThreadPoolExecutor(4) as e: A = list(e.map(s, range(5093)))
print("missing", [i for i, x in enumerate(A) if x is None]); bad = []
for i in range(1, 5092):
    if any(x is None for x in A[i - 1:i + 2]) or i in C or i + 1 in C: continue
    a, b, c = A[i - 1], A[i], A[i + 1]; d = min(abs(a - b).mean(), abs(c - b).mean()); e2 = abs(a - c).mean()
    if d > 1.5 and d > 1.6 * e2: bad.append((i, round(d, 1), round(e2, 1)))
print("odd", bad); print("dark", [i for i, x in enumerate(A) if x is not None and x.mean() < 4])
