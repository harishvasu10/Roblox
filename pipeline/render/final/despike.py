"""OPTIONAL last-resort flicker filter (Short #4, 2026-12-15). Harish preferred the UNfiltered 4K in the end.
Replaces pixels that spike against BOTH neighbour frames (z-fight style flicker), keeps blobs >= 3x3, skips cuts,
and never touches the caption band (it blended caption words on word changes).
Usage: python3 despike.py FRAMES_DIR N_FRAMES > raw.rgb   (pipe into ffmpeg -f rawvideo -pix_fmt rgb24 -s 1080x1920)"""
import sys, numpy as np
from PIL import Image
from multiprocessing import Pool
from scipy import ndimage as nd
D, N = sys.argv[1], int(sys.argv[2])
CAP = (1000, 1560)   # caption rows at 1080x1920: never filtered
ST = np.ones((3, 3), bool)
def load(k): return np.asarray(Image.open(f'{D}/f_{min(max(k, 0), N - 1):04d}.png').convert('RGB'), dtype=np.int16)
def fix(p, c, n):
    lp, lc, ln = [(x[..., 0] * 3 + x[..., 1] * 6 + x[..., 2]) // 10 for x in (p, c, n)]
    a = lc - lp; b = ln - lc; e = np.abs(ln - lp)
    if np.abs(a).mean() > 20 or np.abs(b).mean() > 20: return c.astype(np.uint8)   # a cut: leave it
    m = (np.abs(a) > 6) & (np.abs(b) > 6) & (np.sign(a) != np.sign(b)) & (e < 0.5 * np.minimum(np.abs(a), np.abs(b)))
    m = nd.binary_dilation(nd.binary_opening(m, ST), ST, iterations=2); m[CAP[0]:CAP[1], :] = False
    out = c.copy(); avg = (p + n) // 2; out[m] = avg[m]; return out.astype(np.uint8)
if __name__ == '__main__':
    with Pool(3) as P:
        def gen():   # bounded read-ahead (an unbounded imap filled RAM and got OOM-killed)
            ks = list(range(-1, N + 1))
            for i in range(0, len(ks), 12):
                yield from P.map(load, ks[i:i + 12])
        it = gen(); p = next(it); c = next(it)
        for k in range(N):
            n = next(it); sys.stdout.buffer.write(fix(p, c, n).tobytes()); p, c = c, n
