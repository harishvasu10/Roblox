"""(Blender's python) v2_flickmap.py first last [tag] [folder] : flicker in the FILMED pictures (not the film). For every picture n inside a clip: |n - (n-1 + n+1)/2| where the picture is calm (n-1 and n+1 alike after small movement).
Prints the value by n mod 3 (pass 1 = 0) and saves a heat picture look/flick_<tag>.jpg: picture beside the places that flicker."""
import sys, os, json, time
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
a, b = int(sys.argv[1]), int(sys.argv[2]); tag = sys.argv[3] if len(sys.argv) > 3 else str(a); R = "SHORT14_FOLDER/"; D = R + (sys.argv[4] if len(sys.argv) > 4 else "frames_k2") + "/"
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); cut = {c["startFrame"] for c in C}
def rd(i):
    if not os.path.exists(D + f"{i:04d}.jpg"): return None
    im = Image.open(D + f"{i:04d}.jpg"); im.draft("RGB", (450, 800)); return np.asarray(im.convert("L").resize((450, 800), Image.BOX)).astype(np.float32), os.path.getmtime(D + f"{i:04d}.jpg")
with ThreadPoolExecutor(4) as ex: P = dict(zip(range(a, b), ex.map(rd, range(a, b))))
G = {0: [], 1: [], 2: []}; heat = np.zeros((800, 450), np.float32); m = 0; rows = []
for n in range(a + 1, b - 1):
    if n in cut or n + 1 in cut or any(P[k] is None for k in (n - 1, n, n + 1)): continue
    x, y, z = (P[k][0] for k in (n - 1, n, n + 1)); e = np.abs(y - (x + z) / 2); s = np.abs(y - x); s2 = np.abs(z - y); d = np.abs(z - x)
    f = np.where((s > 2) & (s2 > 2), np.maximum(np.minimum(s, s2) - d, 0), 0)  # changes and comes back
    heat += f; m += 1; G[n % 3].append((float(f.mean()), float(y.mean() - (x.mean() + z.mean()) / 2))); rows.append((n, round(float(f.mean()), 2)))
for k in G: print("n mod 3 =", k, "" if not G[k] else f"flicker {np.mean([q[0] for q in G[k]]):.3f}  brightness against neighbours {np.mean([q[1] for q in G[k]]):+.3f}", "pass 1" if k == 0 else "pass 2")
print("strongest pictures", sorted(rows, key=lambda q: -q[1])[:8], "written", time.strftime("%H:%M", time.localtime(min(P[k][1] for k in P if P[k]))), "-", time.strftime("%H:%M", time.localtime(max(P[k][1] for k in P if P[k]))))
heat /= max(m, 1); h = np.clip(heat * 22, 0, 255).astype(np.uint8); mid = P[(a + b) // 2][0].astype(np.uint8); Image.fromarray(np.hstack([mid, h])).save(R + f"look/flick_{tag}.jpg", quality=90)
by = heat.reshape(8, 100, 5, 90).mean((1, 3)); print("rows from the top, 5 columns:\n", np.round(by, 1))
