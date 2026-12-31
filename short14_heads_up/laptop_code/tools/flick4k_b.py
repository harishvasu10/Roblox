"""python flick4k_b.py a b : second pass over the pictures flagged by flick4k.py (strength over 8). Real flicker = a spot in picture i that is in neither neighbour, WHILE both neighbours agree there (small shift allowed).
Writes look/flick4kb_<a>.json : [score, picture, x, y, pixels] ; at most 30000 pixels per picture are looked at."""
import sys, json, time
import numpy as np
src = open("SHORT14_FOLDER/tools/flick4k.py", encoding="utf8").read().split("Q = [None")[0]; exec(src)
P = []
for n in ("0", "2599"): P += json.load(open(R + f"look/flick4k_{n}.json"))
L = sorted({p[1] for p in P if p[0] > 8 and a <= p[1] <= b}); out = []; t0 = time.time(); C = {}; r2 = 5; rng = np.random.default_rng(1)
def get(f):
    if f not in C:
        for k in [k for k in C if k < f - 2]: del C[k]
        C[f] = rd(f)
    return C[f]
off = [(dy, dx) for dy in range(-r2, r2 + 1) for dx in range(-r2, r2 + 1)]
for j, i in enumerate(L):
    p0, p1, p2 = get(i - 1), get(i), get(i + 1)
    d = np.zeros((H, W), np.int16); d[3:-3, 3:-3] = lo(p2, p1, lo(p0, p1, np.full((H - 6, W - 6), 9999, np.int16))); d[:8] = 0; d[-8:] = 0; d[:, :8] = 0; d[:, -8:] = 0
    y, x = np.nonzero(d > 10); full = len(y)
    if full > 30000: s = rng.choice(full, 30000, replace=False); y, x = y[s], x[s]
    if not full: continue
    m = np.full(len(y), 999, np.int16); v = p0[y, x]; keep = {}
    for dy, dx in off: np.minimum(m, np.abs(p2[y + dy, x + dx] - v), out=m)
    # the two neighbours must also agree in the exact place, or nearly: otherwise something is moving
    ok = (m <= 4) & (np.abs(p2[y, x] - v) <= 12); w = np.where(ok, d[y, x], 0).astype(float) * (full / len(y))
    g = np.zeros((H // 12, W // 12)); np.add.at(g, (y // 12, x // 12), w / 144); by, bx = np.unravel_index(g.argmax(), g.shape)
    out.append((round(float(g.max()), 1), i, int(bx * 12 + 6) * 4, int(by * 12 + 6) * 4, int(ok.sum() * full / len(y))))
    if j % 100 == 0: print(j, "of", len(L), "%.2f s/picture" % ((time.time() - t0) / (j + 1)), flush=True)
json.dump(out, open(R + f"look/flick4kb_{a}.json", "w")); print("ready", a, b, len(out), flush=True)
