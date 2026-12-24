"""python flash.py: pictures or short blocks from the second recordings whose light differs from the ones around them (a window that was not loaded yet, other lamp state)."""
import json, os
from PIL import Image, ImageStat
from multiprocessing import Pool
D = "C:/Users/Admin/Downloads/roblox_studio_locker_man/frames_rv3/"
C = [round(c * 30) for c in json.load(open("../source/cuts.json"))]
def g(i):
    im = Image.open(D + f"{i:04d}.jpg"); im.draft("L", (270, 480)); im = im.convert("L"); w, h = im.size
    v = [ImageStat.Stat(im.crop((w * x // 3, h * y // 4, w * (x + 1) // 3, h * (y + 1) // 4))).mean[0] for y in range(4) for x in range(3)]; t = im.crop((0, 0, w, h // 2)).histogram(); return v, sum(t[232:]) * 1000 / (w * h // 2)
if __name__ == "__main__":
    with Pool(3) as p: M = p.map(g, range(1034, 4896), 40)
    M = dict(zip(range(1034, 4896), M)); S = set(C); out = []
    for i in range(1035, 4895):
        if {i, i + 1} & S: continue
        a, b, c = M[i - 1][0], M[i][0], M[i + 1][0]; e = sum(abs(y - (x + z) / 2) for x, y, z in zip(a, b, c)) / 12; n = sum(abs(x - z) for x, z in zip(a, c)) / 12
        if e > 1.6 and e > .9 * n: out.append((i, round(e, 1), round(n, 1)))
    print("single", out)
    print("white in the upper half", [(i, round(M[i - 1][1], 1), round(M[i][1], 1)) for i in range(1035, 4896) if i not in S and abs(M[i][1] - M[i - 1][1]) > 3])
