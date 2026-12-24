"""python new_check.py <folder>: three stills of every newly recorded clip (../t_new_1..n.jpg) and single pictures that jump inside the new takes."""
import json, os, sys
from PIL import Image, ImageDraw, ImageChops, ImageStat
from multiprocessing import Pool
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; D = R + sys.argv[1] + "/"; WANT = "541-634,1034-1120,1795-1814,1884-2173,2210-2302,2445-2542,2800-2880,2900-2910,3035-3092,3168-3351,3466-3619,3794-4046,4233-4831,4996-5029"
C = [round(c * 30) for c in json.load(open(R + "source/cuts.json"))]; W = [i for q in WANT.split(",") for i in range(int(q.split("-")[0]), int(q.split("-")[1]) + 1)]
def g(i):
    if not os.path.exists(D + f"{i:04d}.jpg"): return None
    im = Image.open(D + f"{i:04d}.jpg"); im.draft("RGB", (270, 480)); return im.convert("RGB").resize((180, 320))
if __name__ == "__main__":
    with Pool(4) as p: I = dict(zip(W, p.map(g, W, 30)))
    print("missing", [i for i in W if I[i] is None]); T = []
    for n in range(1, 154):
        q = [i for i in range(C[n - 1], C[n]) if I.get(i) and i not in range(4341, 4347)]
        if len(q) > 2: T += [(n, q[k]) for k in (0, len(q) // 2, -1)]
    P = 36
    for s in range(0, len(T), P):
        o = Image.new("RGB", (12 * 182, 3 * 342)); d = ImageDraw.Draw(o)
        for k, (n, i) in enumerate(T[s:s + P]): x, y = k % 12 * 182, k // 12 * 342; o.paste(I[i], (x, y + 18)); d.text((x + 3, y + 3), f"clip {n}  {i}", fill="white")
        o.save(R + f"t_new_{s // P + 1}.jpg", quality=88)
    print("sheets", (len(T) + P - 1) // P); S = set(C); G = {i: im.convert("L").resize((68, 120)) for i, im in I.items() if im}; M = {i: ImageStat.Stat(x).mean[0] for i, x in G.items()}
    df = lambda a, b: ImageStat.Stat(ImageChops.difference(G[a], G[b])).mean[0]; out = []
    for i in W:
        if any(k not in G for k in (i - 1, i, i + 1)) or {i, i + 1} & S: continue
        a, b, c = df(i - 1, i), df(i, i + 1), df(i - 1, i + 1)
        if min(a, b) > 1.5 and c < .75 * min(a, b): out.append((i, round(a, 1), round(b, 1), round(c, 1)))
    print("single pictures that do not fit", out)
    print("jump", [(i, round(df(i - 1, i), 1)) for i in W if all(k in G for k in (i - 2, i - 1, i, i + 1)) and not {i - 1, i, i + 1} & S and df(i - 1, i) > 2.5 * max(df(i - 2, i - 1), df(i, i + 1), 1)])
    print("light", [(i, round(M[i] - M[i - 1], 1)) for i in W if i - 1 in G and i in G and i not in S and abs(M[i] - M[i - 1]) > 2.5])
