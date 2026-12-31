"""sheet straight from the FILM pictures (frames_k2, never test pictures): python v5_real.py tag cols n,n,..."""
import sys, os, time
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"
tag, cols, ns = sys.argv[1], int(sys.argv[2]), [int(x) for x in sys.argv[3].split(",")]
w, h = 270, 480; o = Image.new("RGB", (w * cols, h * -(-len(ns) // cols)))
for i, n in enumerate(ns):
    p = R + "frames_k2/%04d.jpg" % n
    if not os.path.exists(p): print("missing", n); continue
    im = Image.open(p); im.draft("RGB", (540, 960)); im = im.convert("RGB").resize((w, h)); ImageDraw.Draw(im).text((4, 4), f"{n} {time.strftime('%H:%M', time.localtime(os.path.getmtime(p)))}", fill=(255, 0, 0)); o.paste(im, (i % cols * w, i // cols * h))
o.save(R + f"look/{tag}.jpg", quality=88); print(o.size)
