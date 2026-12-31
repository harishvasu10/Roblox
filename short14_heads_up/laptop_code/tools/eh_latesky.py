"""<blender python> eh_latesky.py : sky for 'late sunset' = the pink-violet morning sky, darker and bluer towards the top, a few first stars -> s13_late_*.png beside the morning sky"""
import glob, os, shutil, numpy as np
from PIL import Image
S = "HOME_FOLDER/AppData/Local/Roblox/Versions/version-f5b76192db064e09/content/bubbleboy/"; A = "SHORT14_FOLDER/assets/bubbleboy/"
rs = np.random.RandomState(13)
for f in ("Bk", "Dn", "Ft", "Lf", "Rt", "Up"):
    im = np.asarray(Image.open(S + f"bf5_dawn_{f}.png").convert("RGB"), np.float32); n = im.shape[0]; g = (np.arange(n) + .5) / n * 2 - 1; X, Y = np.meshgrid(g, -g)
    el = np.arctan2(Y, np.sqrt(1 + X * X)) if f not in ("Up", "Dn") else (np.arctan2(1, np.sqrt(X * X + Y * Y)) * (1 if f == "Up" else -1))
    k = np.clip((np.degrees(el) - 4) / 50, 0, 1) ** .8; k = (k * k * (3 - 2 * k))[..., None]
    o = im * (.92 * (1 - k) + k * np.array([.36, .36, .60])) + k * np.array([4, 6, 26])
    if f != "Dn":
        for _ in range(9 if f != "Up" else 26):
            x, y = rs.randint(6, n - 6), rs.randint(6, int(n * .36) if f != "Up" else n - 6); r = rs.uniform(.9, 1.7) * n / 1024; yy, xx = np.mgrid[y - 5:y + 6, x - 5:x + 6]; b = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r))[..., None]; o[y - 5:y + 6, x - 5:x + 6] += b * np.array([190, 200, 225]) * rs.uniform(.5, 1)
    Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(S + f"s13_late_{f}.png"); shutil.copy(S + f"s13_late_{f}.png", A)
print("sky ok", n)
