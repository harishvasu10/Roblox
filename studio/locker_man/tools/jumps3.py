"""python jumps3.py folder: jumps inside every camera take of the film; missing pictures are left out. Prints only takes with something."""
import re, json, os, sys
from PIL import Image, ImageChops, ImageStat
D = "C:/Users/Admin/Downloads/roblox_studio_locker_man/" + sys.argv[1]
C = [round(c * 30) for c in json.load(open("../source/cuts.json"))]
T = [(1, 2), (3, 3), (4, 5), (29, 30), (31, 32), (33, 34), (35, 37), (38, 40), (41, 42), (43, 45), (46, 46)] + [(int(a), int(b)) for a, b in re.findall(r"^take\((\d+), (\d+),", open("v2parts/film_takes.luau", encoding="utf-8").read(), re.M)]
def g(i):
    im = Image.open(f"{D}/{i:04d}.jpg"); im.draft("L", (270, 480)); return im.convert("L").resize((68, 120))
for a, b in sorted(T):
    I = [i for i in range(C[a - 1], C[b]) if os.path.exists(f"{D}/{i:04d}.jpg")]; L = [g(i) for i in I]; m = [ImageStat.Stat(x).mean[0] for x in L]
    d = [ImageStat.Stat(ImageChops.difference(L[k], L[k + 1])).mean[0] / (I[k + 1] - I[k]) ** .5 for k in range(len(L) - 1)]
    bad = [(I[k + 1], round(d[k], 1), round(m[k + 1] - m[k], 1)) for k in range(len(d)) if (0 < k < len(d) - 1 and d[k] > 2.0 * max(d[k - 1], d[k + 1], 1)) or abs(m[k + 1] - m[k]) > 2.5]
    if bad: print("clips", a, b, bad[:16], flush=True)
print("done")
