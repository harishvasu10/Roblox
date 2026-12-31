"""slow clips with a steady flicker value: where it is. python v5_flickslow.py clip,clip,... -> look/slow.jpg
per clip: whole picture n with the changing places in red (n differs from n-1 and n+1, those two alike), and that place in n-1, n, n+1"""
import sys, json
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image, ImageDraw, ImageFont
_a = sys.argv; sys.argv = ["x", "x"]
from s12_look import cut, R
sys.argv = _a
F = {int(k): v for k, v in json.load(open(R + "look/flick4_0.json"))["flick"].items()}; L = [int(x) for x in _a[1].split(",")]
f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20); W, H = 225, 400; S = Image.new("RGB", (4 * W * 2, H * ((len(L) + 1) // 2)))
def ld(n, s): im = Image.open(R + f"frames_k2/{n:04d}.jpg"); im.draft("RGB", s); return im.convert("RGB")
for i, c in enumerate(L):
    q = sorted((F[n][0], n) for n in range(cut[c - 1], cut[c]) if n in F); n = q[len(q) // 2][1]
    A = [np.asarray(ld(k, (450, 800)).resize((450, 800))).astype(np.int16) for k in (n - 1, n, n + 1)]
    d = np.minimum(np.abs(A[1] - A[0]).max(2), np.abs(A[1] - A[2]).max(2)) - 1.15 * np.abs(A[0] - A[2]).max(2); d[d < 0] = 0
    b = d.reshape(100, 8, 50, 9).mean((1, 3)); y, x = np.unravel_index(b.argmax(), b.shape); im = A[1].astype(np.uint8).copy() // 2 + 60; im[d > 12] = (255, 0, 0)
    x0, y0 = i % 2 * 4 * W, i // 2 * H; p = Image.fromarray(im).resize((W, H)); ImageDraw.Draw(p).text((4, 2), f"c{c} {n}", fill=(255, 255, 0), font=f); S.paste(p, (x0, y0))
    cx, cy = min(max(int((x + .5) * 36), 112), 1688), min(max(int((y + .5) * 32), 200), 3000)
    for j in range(3): S.paste(Image.open(R + f"frames_k2/{n - 1 + j:04d}.jpg").crop((cx - 112, cy - 200, cx + 113, cy + 200)), (x0 + (j + 1) * W, y0))
    print(c, n, "share of the picture that changes back:", round(float((d > 12).mean()) * 100, 3), "%")
S.save(R + "look/slow.jpg", quality=90)
