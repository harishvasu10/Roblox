"""python s12_motion.py [folder ...] : how much the picture moves, per clip, in % of the picture WIDTH per second (median of a 6 x 10 grid of patches, picture to picture)"""
import sys, os, json, subprocess
try: import numpy as np
except ImportError: np = None # small pictures are made here, the numbers in Blender's python
from concurrent.futures import ThreadPoolExecutor
R = r"SHORT14_FOLDER" + "\\"; S = [c["startFrame"] for c in json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8"))] + [5229]
W, H, B = 216, 384, 36
TMP = os.environ["TEMP"] + "\\s12_gray_"
if np is None:
    from PIL import Image
    def g(p):
        i = int(os.path.basename(p)[:4]); L = os.environ.get('CLIPS')
        if L and not any(S[int(q.split('-')[0]) - 1] <= i < S[int(q.split('-')[-1])] for q in L.split(',')): return bytes(W * H)
        if not os.path.exists(p): return bytes(W * H)
        im = Image.open(p); im.draft("L", (225, 400)); return im.convert("L").resize((W, H), Image.BILINEAR).tobytes()
    for d in sys.argv[1:]:
        with ThreadPoolExecutor(3) as ex: open(TMP + d.replace('\\', '_').replace('/', '_'), "wb").write(b"".join(ex.map(lambda i: g(f"{R}{d}\\{i:04d}.jpg"), range(5229))))
    sys.exit(subprocess.call([r"C:\Program Files\Blender Foundation\Blender 5.3\5.3\python\bin\python.exe", __file__] + sys.argv[1:]))
win = np.outer(np.hanning(B), np.hanning(B))
def mv(a, b): # patches by phase correlation
    A = np.stack([a[y:y + B, x:x + B] for y in range(0, H - B + 1, 38) for x in range(0, W - B + 1, B)]); C = np.stack([b[y:y + B, x:x + B] for y in range(0, H - B + 1, 38) for x in range(0, W - B + 1, B)])
    ok = A.std((1, 2)) > 6; A = (A - A.mean((1, 2), keepdims=True)) * win; C = (C - C.mean((1, 2), keepdims=True)) * win; F = np.fft.fft2(A).conj() * np.fft.fft2(C); c = np.fft.ifft2(F / (np.abs(F) + 1e-3)).real; k = c.reshape(len(c), -1).argmax(1); y, x = k // B, k % B
    def sub(l, m, r): d = l - 2 * m + r; return np.where(np.abs(d) > 1e-9, .5 * (l - r) / np.where(np.abs(d) > 1e-9, d, 1), 0)
    i = np.arange(len(c)); dy = y + sub(c[i, (y - 1) % B, x], c[i, y, x], c[i, (y + 1) % B, x]); dx = x + sub(c[i, y, (x - 1) % B], c[i, y, x], c[i, y, (x + 1) % B]); dy = np.where(dy > B / 2, dy - B, dy); dx = np.where(dx > B / 2, dx - B, dx); m = np.hypot(dx, dy)[ok]; return float(np.median(m)) / W * 100 * 30 if len(m) else 0
for d in sys.argv[1:]:
    a = np.memmap(TMP + d.replace('\\', '_').replace('/', '_'), np.uint8, "r").reshape(5229, H, W); OK = [bool(x.any()) for x in a]; g_ = lambda i: a[i].astype(np.float32)
    M = [[mv(g_(i), g_(i + 1)) for i in range(S[n], S[n + 1] - 1) if OK[i] and OK[i + 1]] for n in range(153)]; C = [round(float(np.median(m)), 1) if m else None for m in M]; Q = [c for c in C if c is not None]
    print(d, "per clip", " ".join(f"{n + 1}:{c}" for n, c in enumerate(C) if c is not None)); print("   median of clips", np.median(Q), " under 8:", [n + 1 for n, c in enumerate(C) if c is not None and c < 8])
