"""python sheet_k.py 1-10 tag  -> look/tag_N.jpg: first, second, middle and last picture of every row of LookRows (rest = clips outside the hall), 24 pictures a sheet"""
import re, sys, os
from PIL import Image, ImageDraw
A = sys.argv[1:]; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "film6.py"), encoding="utf-8").read().split("env = dict")[0]
sys.argv = ["x", A[0]]; exec(src); w, h = 270, 480; it = []
for x, y in rows: it += [x, min(x + 1, y), (x + y) // 2, y]
for k in range(0, len(it), 24):
    b = it[k:k + 24]; sh = Image.new("RGB", (w * 8, h * ((len(b) + 7) // 8)))
    for i, f in enumerate(b):
        p = f"{R}{OUT}/{f:04d}.jpg"
        if not os.path.exists(p): continue
        im = Image.open(p); im.draft("RGB", (450, 800)); im = im.convert("RGB").resize((w - 2, h - 2), Image.LANCZOS); d = ImageDraw.Draw(im); d.rectangle((0, 0, 34, 13), fill=(0, 0, 0)); d.text((2, 1), str(f), fill=(255, 255, 255)); sh.paste(im, (i % 8 * w, i // 8 * h))
    sh.save(f"{R}look/{A[1]}_{k // 24 + 1}.jpg", quality=86); print(f"{A[1]}_{k // 24 + 1}.jpg", b[0], b[-1])
