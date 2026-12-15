"""The Gift Taker's face for Short #6: "a face like a smile someone cut out of paper".

An off-white paper mask with torn edges, creases and a little soot, two thin slanted eye slits and one huge
crescent smile cut out with jagged scissor teeth. Holes are fully transparent so the black soot head shows through.
Writes assets/s6_taker_mask.png (1024 x 1024, RGBA). Run: python tools/make_short06_mask.py
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

N = 1024
OUT = Path(__file__).resolve().parent.parent / "assets" / "s6_taker_mask.png"
rnd = random.Random(6)


def torn_outline(cx, cy, rx, ry, n=220, jag=0.03):
    pts = []
    for i in range(n):
        a = i / n * 2 * math.pi
        r = 1 + rnd.uniform(-jag, jag) + 0.02 * math.sin(a * 7)
        pts.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    return pts


def main(scared=False):
    paper = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(paper)
    d.polygon(torn_outline(N / 2, N / 2 + 10, N * 0.47, N * 0.47), fill=(236, 230, 214, 255))
    # paper grain + soot smudges + fold creases
    px = paper.load()
    for y in range(N):
        for x in range(N):
            r, g, b, a = px[x, y]
            if a:
                n = rnd.randint(-9, 9)
                px[x, y] = (r + n, g + n, b + n - 2, a)
    sm = Image.new("L", (N, N), 0)
    ds = ImageDraw.Draw(sm)
    for _ in range(18):
        x, y, s = rnd.uniform(80, N - 80), rnd.uniform(80, N - 80), rnd.uniform(30, 110)
        ds.ellipse((x - s, y - s * 0.6, x + s, y + s * 0.6), fill=rnd.randint(30, 80))
    ds.rectangle((0, 0, N, 70), fill=120)                       # soot along the top edge
    sm = sm.filter(ImageFilter.GaussianBlur(28))
    dark = Image.new("RGBA", (N, N), (40, 36, 32, 255))
    paper = Image.composite(dark, paper, Image.eval(sm, lambda v: int(v * 0.6))).convert("RGBA")
    alpha = Image.new("L", (N, N), 0)
    ImageDraw.Draw(alpha).polygon(torn_outline(N / 2, N / 2 + 10, N * 0.47, N * 0.47), fill=255)
    d = ImageDraw.Draw(paper)
    for k in range(3):                                          # creases
        y0 = rnd.uniform(200, 800)
        d.line((60, y0, N - 60, y0 + rnd.uniform(-90, 90)), fill=(214, 206, 188, 255), width=3)
    # cut-outs: eye slits (slanted down to the middle) and the crescent smile with scissor teeth
    holes = Image.new("L", (N, N), 0)
    dh = ImageDraw.Draw(holes)
    if scared:   # v10 (Harish F3257): the SCARED face: wide round eyes pulled up at the middle, a tall jagged gasp instead of the smile
        for sx in (-1, 1):
            cx = N / 2 + sx * 185
            dh.polygon(torn_outline(cx, 370, 78, 105, n=90, jag=0.05), fill=255)
            dh.polygon([(cx - sx * 120, 230), (cx + sx * 80, 285), (cx + sx * 75, 300), (cx - sx * 120, 250)], fill=255)   # worried brow slits, inner end UP
        dh.polygon(torn_outline(N / 2, 730, 105, 165, n=120, jag=0.07), fill=255)
        alpha = Image.composite(Image.new("L", (N, N), 0), alpha, holes)
        rim = holes.filter(ImageFilter.MaxFilter(9))
        paper = Image.composite(Image.new("RGBA", (N, N), (70, 62, 52, 255)), paper, Image.eval(rim, lambda v: v))
        paper.putalpha(alpha)
        out = OUT.with_name("s6_taker_mask_scared.png"); paper.save(out); print("wrote", out); return
    for sx in (-1, 1):
        cx = N / 2 + sx * 190
        dh.polygon([(cx - sx * 100, 395), (cx + sx * 95, 320), (cx + sx * 85, 360), (cx - sx * 90, 440)], fill=255)   # inner end low
    top, bot = [], []
    for i in range(41):
        t = i / 40
        x = 150 + t * (N - 300)
        u = (t - 0.5) * 2
        yt = 560 + 150 * (1 - u * u) - 120 * (1 - abs(u)) ** 0.2 * 0     # upper lip curve
        yb = 600 + 300 * (1 - u * u)                                     # lower lip, deeper
        top.append((x, yt - 110 * (u * u)))
        bot.append((x, yb - 140 * (u * u)))
    lip = top + bot[::-1]
    dh.polygon(lip, fill=255)
    # jagged scissor teeth pointing into the mouth from both lips
    for i in range(3, 38, 2):
        (x0, y0), (x1, y1) = top[i - 1], top[i + 1]
        dh.polygon([(x0, y0 - 2), (x1, y1 - 2), ((x0 + x1) / 2, (y0 + y1) / 2 + 46)], fill=0)
        (x0, y0), (x1, y1) = bot[i - 1], bot[i + 1]
        dh.polygon([(x0, y0 + 2), (x1, y1 + 2), ((x0 + x1) / 2, (y0 + y1) / 2 - 40)], fill=0)
    alpha = Image.composite(Image.new("L", (N, N), 0), alpha, holes)
    # thin dark rim around every cut so the holes read from far away
    rim = holes.filter(ImageFilter.MaxFilter(9))
    paper = Image.composite(Image.new("RGBA", (N, N), (70, 62, 52, 255)), paper, Image.eval(rim, lambda v: v))
    paper.putalpha(alpha)
    paper.save(OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    import sys
    main(scared="--scared" in sys.argv)
