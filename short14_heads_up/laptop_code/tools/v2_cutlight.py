"""light that settles only after a cut: for every clip the light of its first 6 pictures against the way it goes on. Blender python v2_cutlight.py first last
Lists clips where one of the first steps is a jump (the median over a 6x4 grid moves by more than 3 levels and at least 3 times the usual step of that clip)."""
import sys, json
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
R = "SHORT14_FOLDER/"; C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; CUT = [c["startFrame"] for c in C] + [5229]
def g(n): im = Image.open(f"{R}frames_k2/{n:04d}.jpg"); im.draft("L", (225, 400)); a = np.asarray(im.convert("L").resize((96, 160), Image.BOX)).astype(float); return np.median(a.reshape(8, 20, 6, 16).transpose(0, 2, 1, 3).reshape(8, 6, -1), 2)
def one(k):
    a, b = CUT[k], CUT[k + 1]; N = list(range(a, min(b, a + 14))); G = [g(n) for n in N]; s = [float(np.median(y - x)) for x, y in zip(G, G[1:])]
    if len(s) < 6: return None
    usual = np.median(np.abs(s[5:])) if len(s) > 7 else np.median(np.abs(s)); w = [(N[i + 1], round(v, 1)) for i, v in enumerate(s[:6]) if abs(v) > 3 and abs(v) > 3 * usual]
    return (k + 1, a, w, [round(v, 1) for v in s[:9]]) if w else None
if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one, [k for k in range(len(CUT) - 1) if a <= CUT[k] and CUT[k + 1] <= b]):
            if r: print("clip", r[0], "from", r[1], "jump", r[2], "steps", r[3])
