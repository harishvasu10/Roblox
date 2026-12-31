"""python s10_slide.py folder [folder ..] : slide + tilt of the whole picture per clip, % of the picture WIDTH per second (middle of the shifts of 60 patches; a pure push gives about 0). Uses the small pictures that s10_motion.py has just made for the folder."""
import sys, os, json, subprocess
try: import numpy as np
except ImportError: sys.exit(subprocess.call([r"C:\Program Files\Blender Foundation\Blender 5.3\5.3\python\bin\python.exe", __file__] + sys.argv[1:]))
R = "SHORT14_FOLDER/"; S = [c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))] + [4993]
W, H, B = 216, 384, 36; STEP = int(os.environ.get("STEP", "1")); win = np.outer(np.hanning(B), np.hanning(B)); out = {}
def sh(a, b):
    ix = [(y, x) for y in range(0, H - B + 1, 38) for x in range(0, W - B + 1, B)]; A = np.stack([a[y:y + B, x:x + B] for y, x in ix]); C = np.stack([b[y:y + B, x:x + B] for y, x in ix]); ok = A.std((1, 2)) > 6
    if ok.sum() < 8: return None
    A = (A - A.mean((1, 2), keepdims=True)) * win; C = (C - C.mean((1, 2), keepdims=True)) * win; F = np.fft.fft2(A).conj() * np.fft.fft2(C); c = np.fft.ifft2(F / (np.abs(F) + 1e-3)).real; k = c.reshape(len(c), -1).argmax(1); y, x = k // B, k % B; i = np.arange(len(c))
    def sub(l, m, r): d = l - 2 * m + r; return np.where(np.abs(d) > 1e-9, .5 * (l - r) / np.where(np.abs(d) > 1e-9, d, 1), 0)
    dy = y + sub(c[i, (y - 1) % B, x], c[i, y, x], c[i, (y + 1) % B, x]); dx = x + sub(c[i, y, (x - 1) % B], c[i, y, x], c[i, y, (x + 1) % B]); dy = np.where(dy > B / 2, dy - B, dy); dx = np.where(dx > B / 2, dx - B, dx)
    return float(np.median(dx[ok])) / W * 3000, float(np.median(dy[ok])) / W * 3000
for d in sys.argv[1:]:
    a = np.memmap(os.environ["TEMP"] + "\\s10_gray_" + d, np.uint8, "r").reshape(4993, H, W); r = {}; XY = {}
    for n in range(184):
        q = [sh(a[i].astype(np.float32), a[i + 1].astype(np.float32)) for i in range(S[n], S[n + 1] - 1, STEP) if a[i].any() and a[i + 1].any()]; q = [v for v in q if v is not None]
        if q: r[n + 1] = round(float(np.median([np.hypot(*v) for v in q])), 1); XY[n + 1] = [round(float(np.median([v[0] for v in q])), 1), round(float(np.median([v[1] for v in q])), 1)]
    out[d] = r; json.dump({"speed": r, "xy": XY}, open(R + "source/film/slide_" + d + ".json", "w")); print(d, "middle", round(float(np.median(list(r.values()))), 1), "clips", len(r))
L = [out[d] for d in sys.argv[1:]]; K = sorted(set.intersection(*[set(r) for r in L]))
print(" ".join(f"{k}:" + "/".join(str(r[k]) for r in L) for k in K)); print("same clips", [round(float(np.median([r[k] for k in K])), 1) for r in L])