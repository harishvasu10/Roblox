"""Camera speed the N0vix way: how far the picture slides and tilts, in % of the WIDTH per second. Zoom and roll are taken out and listed apart.
First run: python s12_motion.py <folder>  (makes the small grey pictures). Then with Blender's python: s12_camcheck.py <folder> [clips 2,5,16]"""
import sys, os, json, numpy as np
from concurrent.futures import ThreadPoolExecutor
R = r"SHORT14_FOLDER" + "\\"; S = [c["startFrame"] for c in json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8"))] + [5229]
W, H, B = 216, 384, 48; d = sys.argv[1]; a = np.memmap(os.environ["TEMP"] + "\\s12_gray_" + d.replace("\\", "_").replace("/", "_"), np.uint8, "r").reshape(5229, H, W)
CL = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else range(1, 154); win = np.outer(np.hanning(B), np.hanning(B)); P = [(x, y) for y in range(0, H - B + 1, 28) for x in range(0, W - B + 1, 24)]; C = np.array([(x + B / 2 - W / 2, y + B / 2 - H / 2) for x, y in P])
def flow(i, j):
    A, Q = [np.stack([a[k][y:y + B, x:x + B] for x, y in P]).astype(np.float32) for k in (i, j)]; ok = (A.std((1, 2)) > 7) & (Q.std((1, 2)) > 7); A = (A - A.mean((1, 2), keepdims=True)) * win; Q = (Q - Q.mean((1, 2), keepdims=True)) * win
    F = np.fft.rfft2(A).conj() * np.fft.rfft2(Q); c = np.fft.irfft2(F / (np.abs(F) + 1e-3)); f = c.reshape(len(c), -1); k = f.argmax(1); pk = f.max(1); y, x = k // B, k % B; n = np.arange(len(c))
    def sub(l, m, r): z = l - 2 * m + r; return np.where(np.abs(z) > 1e-9, .5 * (l - r) / np.where(np.abs(z) > 1e-9, z, 1), 0).clip(-.5, .5)
    dy = y + sub(c[n, (y - 1) % B, x], pk, c[n, (y + 1) % B, x]); dx = x + sub(c[n, y, (x - 1) % B], pk, c[n, y, (x + 1) % B]); D = np.stack([np.where(dx > B / 2, dx - B, dx), np.where(dy > B / 2, dy - B, dy)], 1); ok &= pk > .05; return C[ok], D[ok]
def fit(i, j): # picture move = slide + zoom + roll; the largest group of patches that agree wins
    c, D = flow(i, j)
    if len(c) < 12: return None
    rng = np.random.default_rng(i); best = None
    def solve(m): x, y = c[m].T; o = np.ones(len(x)); z = o * 0; M = np.r_[np.c_[o, z, x, -y], np.c_[z, o, y, x]]; return np.linalg.lstsq(M, np.r_[D[m, 0], D[m, 1]], rcond=None)[0]
    def err(q): x, y = c.T; return np.hypot(D[:, 0] - q[0] - q[2] * x + q[3] * y, D[:, 1] - q[1] - q[2] * y - q[3] * x)
    for _ in range(60):
        q = solve(rng.choice(len(c), 2, replace=False)); n = (err(q) < 1.0).sum()
        if best is None or n > best[0]: best = (n, q)
    m = err(best[1]) < 1.0
    if m.sum() < max(6, .25 * len(c)): return None
    q = solve(m); return np.hypot(q[0], q[1]) / W * 3000, abs(q[2]) * 3000, abs(q[3]) * 1718.9, m.mean()
def clip(n):
    ok = [i for i in range(S[n - 1], S[n]) if a[i].any()]; v = [fit(i, i + 1) for i in ok if i + 1 < S[n] and a[i + 1].any()]; g = np.array([x for x in v if x]); return n, len(v), g
with ThreadPoolExecutor(4) as ex: L = list(ex.map(clip, CL))
M = []
for n, k, g in L:
    if len(g) < 4: print(f"{n:4d}  not measurable ({len(g)} of {k} pairs)") if k else None; continue
    s = g[:, 0]; t = max(1, len(s) // 3); M.append(np.median(s)); print(f"{n:4d}  slide+tilt {np.median(s):5.1f}   first third {np.median(s[:t]):5.1f}  last third {np.median(s[-t:]):5.1f}   zoom {np.median(g[:, 1]):5.1f} %/s  roll {np.median(g[:, 2]):4.1f} deg/s   pairs {len(g)} of {k}")
M = np.array(M); print("MIDDLE", round(float(np.median(M)), 1), " half of them", np.round(np.percentile(M, [25, 75]), 1), " under 3:", int((M < 3).sum()), " over 40:", int((M > 40).sum()), "of", len(M))
