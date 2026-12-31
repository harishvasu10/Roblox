"""Flicker of every picture against BOTH neighbours, by blocks: python v2_flick4.py first last [folder]
Picture n is compared with n-1 and n+1 of the same clip (224x400, blocks of 8x8 = 64 pixels of the big picture). The camera's slide is taken out for each block (best shift within +-1 pixel).
A block FLICKERS when it differs from both neighbours while the two neighbours are like each other (a thing that moves goes on; a flicker comes back).
Second look at every such block: is its content anywhere within 14 pixels (112 of the big picture) in the picture before or after? Then it only moved (fast camera, hit shake, limbs) and does not count.
-> look/flick4_<first>.json {picture: [flicker blocks, worst value, x, y]}; prints pictures with 3 or more such blocks, black / white / flat / repeated pictures. Several processes run at once."""
import sys, os, json
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
R = "SHORT14_FOLDER/"
S = json.load(open(R + "kit_v2b/winner_pays_camera_v2_frames.json", encoding="utf-8")); S = S if isinstance(S, list) else S["shots"]
starts = {s["startFrame"] for s in S}
B = 8
def load(d, n):
    p = f"{R}{d}/{n:04d}.jpg"
    if not os.path.exists(p): return None
    im = Image.open(p); im.draft("RGB", (450, 800)); return np.asarray(im.convert("RGB").resize((224, 400), Image.BOX), np.int16)
def bl(a): h, w = a.shape[0] // B, a.shape[1] // B; return a[:h * B, :w * B].reshape(h, B, w, B).mean((1, 3))
def diff(a, b):
    best = None
    for dy in range(-1, 2):
        for dx in range(-1, 2):
            q = bl(np.abs(a - np.roll(b, (dy, dx), (0, 1))).sum(2, dtype=np.int32)); best = q if best is None else np.minimum(best, q)
    return best / 3
def found(c, o, by, bx, w=14):
    y, x = by * B, bx * B; y0, x0 = max(0, y - w), max(0, x - w); A = o[y0:y + B + w, x0:x + B + w]
    V = np.lib.stride_tricks.sliding_window_view(A, (B, B), (0, 1)); k = c[y:y + B, x:x + B].transpose(2, 0, 1)
    return float(np.abs(V - k).mean((2, 3, 4)).min())
def part(a):
    d, x, y = a; out = {}; bad = []; P = {}
    M = {}
    def dd(i, j):
        if (i, j) not in M: M[i, j] = diff(g(i), g(j))
        return M[i, j]
    def g(n):
        if n not in P: P[n] = load(d, n)
        return P[n]
    for n in range(x, y):
        c = g(n)
        if c is None: continue
        m, s = float(c.mean()), float(c.std())
        if m < 6 or m > 246 or s < 6: bad.append([n, "flat", round(m), round(s)])
        for k in [k for k in P if k < n - 1]: del P[k]
        if n not in starts and g(n - 1) is not None: # the light of the whole picture jumps
            v = float(np.abs(np.median((c - g(n - 1)).reshape(50, B, 28, B, 3).mean((1, 3)), axis=(0, 1))).max())
            if v > 1.5: bad.append([n, 'light', round(v, 1), 0])
        if n in starts or n + 1 in starts: continue
        p, q = g(n - 1), g(n + 1)
        if p is None or q is None: continue
        if float(np.abs(c - p).max()) < 3: bad.append([n, "repeated", 0, 0])
        d1, d2 = dd(n - 1, n), dd(n, n + 1); d3 = dd(n - 1, n + 1); [M.pop(k) for k in [k for k in M if k[0] < n]]; f = np.minimum(d1, d2) - 1.15 * d3; f[f < 0] = 0
        
        for by, bx in np.argwhere(f > 4): f[by, bx] = min(f[by, bx], found(c, p, by, bx), found(c, q, by, bx))
        k = (f > 7); w = np.unravel_index(f.argmax(), f.shape); out[n] = [int(k.sum()), round(float(f.max()), 1), round((w[1] + .5) / f.shape[1], 2), round((w[0] + .5) / f.shape[0], 2)]
    return out, bad
if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2]); d = sys.argv[3] if len(sys.argv) > 3 else "frames_k2"; N = int(os.environ.get("N", 5)); st = max(1, -(-(b - a) // (N * 4))); O, X = {}, []
    with ProcessPoolExecutor(N) as ex:
        for o, x in ex.map(part, [(d, i, min(b, i + st)) for i in range(a, b, st)]): O.update(o); X += x
    json.dump({"flick": O, "bad": X}, open(R + f"look/flick4_{a}.json", "w")); L = sorted((v[0], v[1], n, v[2], v[3]) for n, v in O.items() if v[0] >= 3)[::-1]
    print(len(O), "pictures compared |", len(L), "with 3+ flickering blocks |", sum(v[0] for v in O.values()), "blocks of", len(O) * 1400, "| flat, black, repeated:", X[:20])
    for k, w, n, x, y in L[:25]: print(f"  {n}: {k} blocks, worst {w} at {x} {y}")
