"""Takes the one-picture sky haze out of the hallway pictures by calculation (Blender's python, PYTHONPATH tools/pylib).
dehaze.py find a b        : brightness step between every two neighbours after lining them up -> look/dh_<a>.json {picture: is it hazy}
dehaze.py fix k n         : writes repaired hazy pictures to film/k4fix (part k of n)
dehaze.py test            : prints how well single pictures fit their neighbours before and after"""
import sys, json, os, glob
import numpy as np
from PIL import Image, ImageFilter
R = "SHORT14_FOLDER/"; K = R + "film/k4/"; FX = R + "film/k4fix/"
SH = [(470, 542), (1426, 1458), (1458, 1489), (1489, 1511), (1511, 1556), (1556, 1604), (1604, 1656), (1656, 1707), (1707, 1742), (1742, 1791), (4656, 4714), (4714, 4754)]
def rd(p, w, h):
    q = Image.open(p); q.draft("RGB", (w, h)); return np.asarray(q.convert("RGB").resize((w, h), Image.BOX)).astype(np.float32)
def box(a, r):   # mean over (2r+1) squared, edges repeated
    for ax in (0, 1):
        p = np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(a.ndim)], mode="edge").cumsum(ax, dtype=np.float64)
        n = a.shape[ax]; a = ((np.take(p, range(2 * r + 1, 2 * r + 1 + n), ax) - np.take(p, range(0, n), ax)) / (2 * r + 1)).astype(np.float32)
    return a
def hp(g): return g - box(g, 6)
def shift(a, b):   # whole-picture shift that puts b on a (phase correlation of the fine structure)
    A, B = np.fft.rfft2(hp(a)), np.fft.rfft2(hp(b)); X = A * B.conj(); X /= np.abs(X) + 1e-3; c = np.fft.irfft2(X, a.shape); y, x = np.unravel_index(c.argmax(), c.shape)
    return int(y if y < a.shape[0] // 2 else y - a.shape[0]), int(x if x < a.shape[1] // 2 else x - a.shape[1]), float(c.max())
def roll(b, dy, dx):   # moved copy, nan where there is nothing
    o = np.full(b.shape, np.nan, np.float32); H, W = b.shape[:2]; o[max(0, dy):H + min(0, dy), max(0, dx):W + min(0, dx)] = b[max(0, -dy):H - max(0, dy), max(0, -dx):W - max(0, dx)]; return o
if sys.argv[1] == "find":
    a, b = int(sys.argv[2]), int(sys.argv[3]); W, H = 216, 384; out = {}
    for s, e in SH:
        if not (a <= s < b): continue
        prev = None; st = [0.0]
        for f in range(s, e):
            c = rd((FX if os.path.exists(FX + "%05d.jpg" % f) else K) + "%05d.jpg" % f, W, H)
            if prev is not None:
                g0, g1 = prev.mean(2), c.mean(2); dy, dx, q = shift(g1, g0); d = c[:, :, 2] - roll(prev, dy, dx)[:, :, 2]; dk = roll(g0, dy, dx) < 70; v = d[dk & ~np.isnan(d)]; v2 = d[~np.isnan(d)]; st.append((round(float(np.median(v)) if len(v) > 300 else float(np.median(v2)), 1), dy, dx, round(q, 3)))
            prev = c
        out[s] = st
    json.dump(out, open(R + f"look/dh2_{a}.json", "w"))
if sys.argv[1] == "fix":
    L = sorted(json.load(open(R + "look/dh_bad.json"))); bad = set(L); k, n = int(sys.argv[2]), int(sys.argv[3]); L = L[k::n]; w, h = 540, 960; os.makedirs(FX, exist_ok=True)
    def shot(f): return next((s, e) for s, e in SH if s <= f < e)
    for f in L:
        s, e = shot(f); N = [next((f + d * j for j in range(1, 5) if s <= f + d * j < e and f + d * j not in bad), None) for d in (-1, 1)]; c = rd(K + "%05d.jpg" % f, w, h); g = c.mean(2); D = np.zeros((h, w, 3), np.float32); M = np.zeros((h, w), np.float32)
        for nb in N:
            if nb is None: continue
            q = rd(K + "%05d.jpg" % nb, w, h); y0, x0, _ = shift(g, q.mean(2)); T = 120; r = roll(q, y0, x0); gh = hp(g); W1 = np.zeros((h, w), np.float32); al = np.zeros_like(c)
            # finer: every tile looks for its own best place within 10 points
            for ty in range(0, h, T):
                for tx in range(0, w, T):
                    best = None; y1, x1 = min(h, ty + T), min(w, tx + T); G = gh[ty:y1, tx:x1]
                    for step, rg in ((3, range(-9, 10, 3)), (1, range(-2, 3))):
                        by, bx = (best[1], best[2]) if best else (0, 0)
                        for dy in rg:
                            for dx in rg:
                                Y, X = ty - y0 - by - dy, tx - x0 - bx - dx
                                if Y < 0 or X < 0 or Y + y1 - ty > h or X + x1 - tx > w: continue
                                p = q[Y:Y + y1 - ty, X:X + x1 - tx].mean(2); v = float(np.abs(G - (p - p.mean()) + (G * 0) + (g[ty:y1, tx:x1].mean() - g[ty:y1, tx:x1] + G) * 0)[::3, ::3].mean()) if False else float(np.abs((g[ty:y1, tx:x1] - g[ty:y1, tx:x1].mean()) - (p - p.mean()))[::3, ::3].mean())
                                if best is None or v < best[0]: best = (v, by + dy, bx + dx)
                    if best:
                        Y, X = ty - y0 - best[1], tx - x0 - best[2]
                        if 0 <= Y and 0 <= X and Y + y1 - ty <= h and X + x1 - tx <= w: al[ty:y1, tx:x1] = q[Y:Y + y1 - ty, X:X + x1 - tx]; W1[ty:y1, tx:x1] = 1
            d = al - c; ok = W1 * (np.abs(d - np.array([-6.3, -8.5, -10.5], np.float32)).max(2) < 14); D += np.where(ok[:, :, None] > 0, d, 0); M += ok
        d = D / np.maximum(M, 1)[:, :, None]; m = (M > 0).astype(np.float32)
        # smooth inside surfaces of one brightness: guided by the picture itself
        G = g / 255; rr = 14; eps = .0012; mw = box(m, rr) + 1e-3; mg = box(G * m, rr) / mw; vg = box(G * G * m, rr) / mw - mg * mg; res = np.zeros_like(d); glob_ = (d * m[:, :, None]).sum((0, 1)) / max(1, m.sum()) if m.sum() > 2000 else np.array([-6.3, -8.5, -10.5], np.float32)
        for ch in range(3):
            md = box(d[:, :, ch] * m, rr) / mw; cv = box(d[:, :, ch] * m * G, rr) / mw - md * mg; A = cv / (vg + eps); B = md - A * mg; v = box(A, rr // 2) * G + box(B, rr // 2); t = np.clip(mw * 4, 0, 1); res[:, :, ch] = np.clip(v * t + glob_[ch] * (1 - t), -20, 2)
        q = Image.open(K + "%05d.jpg" % f).convert("RGB"); X = np.asarray(q); o = np.empty_like(X)
        for ch in range(3): u = np.asarray(Image.fromarray(res[:, :, ch]).resize(q.size, Image.BILINEAR)); o[:, :, ch] = np.clip(X[:, :, ch] + u + .5, 0, 255).astype(np.uint8)
        Image.fromarray(o).save(FX + "%05d.jpg" % f, quality=95, subsampling=2); print(f, N, "mean change", res.mean((0, 1)).round(1), "covered %.0f %%" % (m.mean() * 100), flush=True)
