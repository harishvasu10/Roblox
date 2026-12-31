"""does the camera jump inside a clip? python v5_jump.py [first last] -> look/jump.json. Shift of the picture from n to n+1 (phase correlation at 112x200, up to half a picture); a jump = the shift differs
from the shift before AND after by more than 5 % of the picture height. Lists them. Blender python."""
import sys, json, os
FO = os.environ.get("FO", "frames_k2")
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
R = "SHORT14_FOLDER/"
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; CUT = sorted(c["startFrame"] for c in C) + [5229]
def ld(n):
    im = Image.open(R + f"{FO}/{n:04d}.jpg"); im.draft("L", (225, 400)); a = np.asarray(im.convert("L").resize((112, 200), Image.BOX)).astype(float); return a
def shift(a, b): # best integer shift by plain comparison on a coarse then fine grid
    best = (1e9, 0, 0)
    def cost(dy, dx):
        y0, y1, x0, x1 = max(0, dy), min(200, 200 + dy), max(0, dx), min(112, 112 + dx); return np.abs(b[y0:y1:2, x0:x1:2] - a[y0 - dy:y1 - dy:2, x0 - dx:x1 - dx:2]).mean()
    for dy in range(-90, 91, 6):
        for dx in range(-48, 49, 6): best = min(best, (cost(dy, dx) * (1 + .002 * (abs(dy) + abs(dx))), dy, dx))
    _, y, x = best; best = min((cost(dy, dx) * (1 + .002 * (abs(dy) + abs(dx))), dy, dx) for dy in range(y - 5, y + 6) for dx in range(x - 5, x + 6)); return best
def clip(q):
    a, b = q; P = [ld(n) for n in range(a, b)]; return [(a + i, *map(float, shift(P[i], P[i + 1]))) for i in range(len(P) - 1)]
if __name__ == "__main__":
    f, l = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, 5229); J = [(x, y) for x, y in zip(CUT, CUT[1:]) if x < l and y > f]; out = []
    with ProcessPoolExecutor(4) as ex: D = list(ex.map(clip, J))
    json.dump(D, open(R + "look/jump.json", "w"))
    for (a, b), S in zip(J, D):
        for i in range(len(S)):
            n, c, y, x = S[i]; nb = [S[k] for k in (i - 1, i + 1) if 0 <= k < len(S)]
            if nb: v = min(np.hypot((y - q[2]) / 200, (x - q[3]) / 200) for q in nb); (v > .05) and out.append((round(float(v), 2), CUT.index(a) + 1, n, int(y), int(x), round(c)))
    out.sort(reverse=True); print(len(out), "jumps (size, clip, picture n to n+1, shift y x of 200x112, rest)"); print(out[:70]); FO != "frames_k2" and [print(CUT.index(a) + 1, [(int(q[0]), int(q[2]), int(q[3])) for q in S]) for (a, b), S in zip(J, D)]
