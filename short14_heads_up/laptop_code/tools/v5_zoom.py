"""python v5_zoom.py tag cols n:x0,y0,x1,y1 ...   parts of the single pictures (fractions 0..1), 620 high each -> look/<tag>.jpg"""
import sys, os
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/look/"; tag, cols = sys.argv[1], int(sys.argv[2]); T = []
for a in sys.argv[3:]:
    n, b = a.split(":"); x0, y0, x1, y1 = map(float, b.split(",")); im = Image.open(R + "f2/%04d.jpg" % int(n)).convert("RGB"); W, H = im.size
    c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))); s = min(620 / c.height, 620 / c.width); c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))), Image.LANCZOS); t = Image.new("RGB", (626, 626)); t.paste(c, (0, 0)); ImageDraw.Draw(t).text((6, 6), n, fill=(255, 0, 0)); T.append(t)
r = (len(T) + cols - 1) // cols; o = Image.new("RGB", (626 * cols, 626 * r))
for i, t in enumerate(T): o.paste(t, (626 * (i % cols), 626 * (i // cols)))
o.save(R + tag + ".jpg", quality=88); print(tag, len(T), im.size)
