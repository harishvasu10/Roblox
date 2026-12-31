"""(Blender's python) v2_freeze.py [film] : every picture of a film (or piece: v2_freeze.py file first) against the filmed picture. Lists places where the film stands still or shows another picture although the original moves."""
import sys, os, json, subprocess, time
sys.path.append(r"C:\Python313\Lib\site-packages")
import guard; guard.start("freeze", 15, 1.5, 9)
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
F = sys.argv[1] if len(sys.argv) > 1 else "HOME_FOLDER/Downloads/Winner Pays.mp4"; A0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
R = "SHORT14_FOLDER/"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; W, H = 225, 400; t0 = time.time()
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); S = [c["startFrame"] for c in C]; clip = lambda i: sum(s <= i for s in S)
r = subprocess.run([CC, "-v", "error", "-hwaccel", "qsv", "-hwaccel_output_format", "qsv", "-c:v", "h264_qsv", "-i", F, "-map", "0:v", "-vf", f"vpp_qsv=w={W * 2 - 2}:h={H * 2}:format=nv12,hwdownload,format=nv12,scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True); A = np.frombuffer(r.stdout, np.uint8).reshape(-1, H, W); N = len(A); print("pictures", N, r.stderr[-300:].decode(errors="replace"), round(time.time() - t0), "s", flush=True)
def src(i): im = Image.open(R + f"frames_k2/{A0 + i:04d}.jpg"); im.draft("L", (W, H)); return np.asarray(im.convert("L").resize((W, H), Image.BOX))
with ThreadPoolExecutor(6) as ex: B = np.stack(list(ex.map(src, range(N))))
print("originals read", round(time.time() - t0), "s", flush=True)
d = lambda X, i, j: float(np.abs(X[i][:235].astype(np.int16) - X[j][:235]).mean()); bad = []
for i in range(1, N):
    f, o = d(A, i, i - 1), d(B, i, i - 1)
    if o > .35 and f < .3 * o: bad.append((A0 + i, round(f, 2), round(o, 2)))
g = []
for q in bad:
    if g and q[0] - g[-1][-1][0] <= 2: g[-1].append(q)
    else: g.append([q])
print("standing still:", len(bad), "pictures in", len(g), "places"); [print(f"  clip {clip(v[0][0])} at {v[0][0] / 30:.2f} s: pictures {v[0][0]}-{v[-1][0]} ({len(v)}), original moves {max(x[2] for x in v)}") for v in g]
json.dump(bad, open(R + "look/freeze.json", "w")); print(round(time.time() - t0), "s")
