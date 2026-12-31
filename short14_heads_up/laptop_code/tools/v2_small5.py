"""small surfaces that change colour for one or two pictures (faces, decals, animals): Blender python v2_small5.py first last [folder]
At 450x800 every pixel must lie inside the range of colours found around the same spot (+-6 px = 24 px of the big picture) in the picture before OR after.
Whatever lies outside both by more than 26 levels and forms a patch (8x8 block at least half full) is listed. Single pictures and pairs of pictures are tested.
Writes look/small5_<first>.json {picture: [blocks, y, x]}; env N = processes"""
import sys, os, json, time
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
R = "SHORT14_FOLDER/"; W, T = 6, 26
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; CUT = sorted(c["startFrame"] for c in C) + [5229]
def load(d, n):
    p = f"{R}{d}/{n:04d}.jpg"
    if not os.path.exists(p): return None
    im = Image.open(p); im.draft("RGB", (450, 800)); im = im.convert("RGB"); return np.asarray(im if im.size == (450, 800) else im.resize((450, 800), Image.BOX))
def env(a):
    lo = hi = a
    for ax in (0, 1):
        for s in (1, 2, 3): # shifts 1+2+3 = 6, both ways
            q = [slice(None)] * 3; A = np.pad(lo, [(s, s) if k == ax else (0, 0) for k in range(3)], "edge"); B = np.pad(hi, [(s, s) if k == ax else (0, 0) for k in range(3)], "edge"); n = a.shape[ax]
            def c(X, o): r = list(q); r[ax] = slice(o, o + n); return X[tuple(r)]
            lo = np.minimum(np.minimum(c(A, 0), c(A, s)), c(A, 2 * s)); hi = np.maximum(np.maximum(c(B, 0), c(B, s)), c(B, 2 * s))
    return lo, hi
def out(a, e): d = np.maximum(np.maximum(e[0], a) - a, a - np.minimum(e[1], a)); return np.maximum(np.maximum(d[..., 0], d[..., 1]), d[..., 2])
def moved(a, b, by, bx): # the same 16x16 patch somewhere within +-44 px of the other picture? then it only moved
    y, x = by * 8 - 4, bx * 8 - 4; y = min(max(y, 0), 784); x = min(max(x, 0), 434); p = a[y:y+16:2, x:x+16:2].astype(np.int16); Y, X = max(0, y - 44) // 2 * 2 + y % 2, max(0, x - 44) // 2 * 2 + x % 2
    r = b[Y:y+60:2, X:x+60:2].astype(np.int16); w = np.lib.stride_tricks.sliding_window_view(r, (8, 8), (0, 1)); return np.abs(w - p.transpose(2, 0, 1)[None, None]).mean((2, 3, 4)).min() < 14
def blocks(m): return (m[:800, :448] > T).reshape(100, 8, 56, 8).mean((1, 3)) >= .5
def clip(job):
    d, a, b = job; P, E, res = {}, {}, {}
    for n in range(a, b):
        P[n] = load(d, n); E[n] = env(P[n]) if P[n] is not None else None
        P.pop(n - 4, None); E.pop(n - 4, None)
        for w in (1, 2): # w pictures between n-w-1 and n
            i = n - w - 1
            if i < a or any(P.get(k) is None for k in range(i, n + 1)): continue
            m = None; same = np.maximum(out(P[i], E[n]), out(P[n], E[i])) < 12
            for k in range(i + 1, n):
                o = np.minimum(out(P[k], E[i]), out(P[k], E[n])); m = o if m is None else np.minimum(m, o)
            f = blocks(np.where(same, m, 0))
            if f.any() and f.sum() < 1500:
                q = np.argwhere(f)
                if len(q) > 200: q = q[np.random.default_rng(0).permutation(len(q))[:100]]; f = np.zeros_like(f); f[q[:, 0], q[:, 1]] = True # fast camera: a sample is enough
                for y, x in q:
                    if moved(P[i + 1], P[i], y, x) or moved(P[i + 1], P[n], y, x): f[y, x] = False
            if f.any():
                y, x = np.argwhere(f).mean(0); v = [int(f.sum()), round((y + .5) / 100, 2), round((x + .5) / 56.25, 2), w]
                if v[0] > res.get(i + 1, [0])[0]: res[i + 1] = v
    return res
if __name__ == "__main__":
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
    a, b = int(sys.argv[1]), int(sys.argv[2]); d = sys.argv[3] if len(sys.argv) > 3 else "frames_k2"; t = time.time()
    J = [(d, x, y) for x, y in zip(CUT, CUT[1:]) if x < b and y > a]; res = {}
    with ProcessPoolExecutor(int(os.environ.get("N", 3))) as ex:
        for r in ex.map(clip, J): res.update(r)
    json.dump(res, open(f"{R}look/small5_{a:04d}.json", "w")); top = sorted(res.items(), key=lambda k: -k[1][0])
    print(f"{J[0][1]}-{J[-1][2] - 1}: {len(res)} pictures with a patch, {time.time() - t:.0f} s"); print("  ".join(f"{n}:{v[0]}@{v[1]},{v[2]}/{v[3]}" for n, v in top[:36]))
