"""(Blender's python) v2_glitch.py : reads the small copy of the film (look/small.mp4, captions and tags cut out) and lists for every clip: places that change for ONE picture only (flicker, a part that jumps), and pictures where the movement suddenly jumps without a cut. -> look/glitch.json"""
import sys, json, subprocess, time
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
R = "SHORT14_FOLDER/"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; W, H = 216, 384; t0 = time.time()
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); P = subprocess.run([CC, "-v", "error", "-i", R + "look/small.mp4", "-map", "0:v", "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
A = np.frombuffer(P, np.uint8).reshape(-1, H, W).astype(np.int16); print("pictures", len(A)); out = []
def blocks(x): x = x[:384, :216].reshape(48, 8, 27, 8).mean((1, 3)); x[:3, :9] = 0; x[29:36] = 0; return x
for c in C:
    a, b = c["startFrame"], c["endFrame"]; d1 = [blocks(np.abs(A[i] - A[i - 1])) for i in range(a + 1, b)]; m = np.array([x.mean() for x in d1])
    for i in range(a + 1, b - 1):
        d2 = blocks(np.abs(A[i + 1] - A[i - 1])); p = np.minimum(d1[i - a - 1], d1[i - a]) - 1.6 * d2; k = int((p > 7).sum())
        if k >= 3: y, x = np.unravel_index(p.argmax(), p.shape); out.append(("one picture", c["n"], i, k, round(float(p.max()), 1), round((x + .5) / 27, 2), round((y + .5) / 48, 2)))
    for j in range(len(m)):
        nb = np.concatenate([m[max(0, j - 4):j], m[j + 1:j + 5]])
        if len(nb) >= 4 and m[j] > 4 and m[j] > 2.6 * np.median(nb) + 1.5: out.append(("jump", c["n"], a + 1 + j, 0, round(float(m[j]), 1), round(float(np.median(nb)), 1), 0))
json.dump(out, open(R + "look/glitch.json", "w")); D = {}
for q in out: D.setdefault((q[1], q[0]), []).append(q)
for (n, w), v in sorted(D.items()): print(f"c{n:<4}{w:12} {len(v)} pictures:", " ".join(f"{q[2]}({q[3]} blocks, {q[4]}, at {q[5]}/{q[6]})" if w[0] == "o" else f"{q[2]}({q[4]} instead of {q[5]})" for q in v[:9]))
print(round(time.time() - t0), "s")
