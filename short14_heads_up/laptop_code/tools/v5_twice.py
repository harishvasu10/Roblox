"""same picture filmed twice (look/f2_first against look/f2) and against the film (frames_k2): python v5_twice.py n,n,...  -> table, look/twice.jpg"""
import sys
from PIL import Image, ImageChops, ImageStat, ImageFilter
R = "SHORT14_FOLDER/"; L = [int(x) for x in sys.argv[1].split(",")]
def g(p, d=False):
    i = Image.open(p)
    if d: i.draft("RGB", (450, 800))
    return i.convert("RGB").resize((180, 320), Image.BOX).filter(ImageFilter.GaussianBlur(1))
def cmp(a, b): d = ImageChops.difference(a, b).convert("L"); h = d.histogram(); return round(ImageStat.Stat(d).mean[0], 2), round(100 * sum(h[24:]) / 57600, 2), d
o = Image.new("RGB", (180 * len(L), 960))
for k, n in enumerate(L):
    a, b, f = g(R + f"look/f2_first/{n:04d}.jpg"), g(R + f"look/f2/{n:04d}.jpg"), g(R + f"frames_k2/{n:04d}.jpg", True); x, y = cmp(a, b), cmp(a, f)
    print(n, "twice: mean", x[0], "over 24:", x[1], "% | against the film: mean", y[0], "over 24:", y[1], "%"); o.paste(f, (180 * k, 0)); o.paste(a, (180 * k, 320)); o.paste(y[2].point(lambda v: min(255, v * 5)).convert("RGB"), (180 * k, 640))
o.save(R + "look/twice.jpg")
