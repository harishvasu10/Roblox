"""python flick4k.py a b : flicker test over the finished 4K pictures a..b (same measure as hu_measure.py flicker, pictures decoded at half size, k4fix used where it exists, opening = 10000+).
Writes look/flick4k_<a>.json : [strength, picture, x, y, spots over 8] for every picture that is not beside a cut."""
import sys, os, re, json, time
import numpy as np
from PIL import Image
R = "SHORT14_FOLDER/"; a, b = int(sys.argv[1]), int(sys.argv[2]); W, H = 540, 960
cut = {int(x) for x in re.findall(r"\{(\d+),\d+,move=", open(R + "src/Data14.luau", encoding="utf8").read())}
def path(f):
    n = f"{f + (10000 if f < 91 else 0):05d}.jpg"; p = R + "film/k4fix/" + n
    return p if os.path.exists(p) else R + "film/k4/" + n
def rd(f):
    q = Image.open(path(f)); q.draft("L", (1080, 1920)); return np.asarray(q.convert("L").resize((W, H), Image.BOX), dtype=np.int16)
t = np.empty((H - 6, W - 6), np.int16)
def lo(x, f, m, r=3):
    g = f[3:-3, 3:-3]
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1): np.subtract(g, x[3 - dy:H - 3 - dy, 3 - dx:W - 3 - dx], out=t); np.abs(t, out=t); np.minimum(m, t, out=m)
    return m
Q = [None, rd(a), rd(a + 1)]; P = []; t0 = time.time()
for i in range(a + 1, b):
    Q = [Q[1], Q[2], rd(i + 1)]
    if i in cut or i + 1 in cut: continue
    d = np.zeros((H, W), np.int16); d[3:-3, 3:-3] = lo(Q[2], Q[1], lo(Q[0], Q[1], np.full((H - 6, W - 6), 9999, np.int16))); d[:6] = 0; d[-6:] = 0; d[:, :6] = 0; d[:, -6:] = 0
    k = 12; bl = d.reshape(H // k, k, W // k, k).mean((1, 3)); y, x = np.unravel_index(bl.argmax(), bl.shape); P.append((round(float(bl.max()), 1), i, int(x * k + 6) * 4, int(y * k + 6) * 4, int((bl > 8).sum())))
    if i % 100 == 0: json.dump(P, open(R + f"look/flick4k_{a}.json", "w")); print(i, "%.2f s/picture" % ((time.time() - t0) / (i - a)), flush=True)
json.dump(P, open(R + f"look/flick4k_{a}.json", "w")); print("ready", a, b, len(P), flush=True)
