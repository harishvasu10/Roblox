"""Draw shirt "prints" (Roblox-style printed clothing) as transparent PNG decals for the torso front.

Run: python tools/make_prints.py  ->  assets/prints/<name>.png  (512 x 512, torso front = whole image)
"""
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "assets" / "prints"
N = 512


def shade(rgb, k):
    return tuple(max(0, min(255, int(c * k))) for c in rgb) + (255,)


def hoodie(base=(34, 92, 64)):
    """Kangaroo pocket, drawstrings with metal tips, seams, and a small moon-and-stars chest print."""
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # pocket
    d.polygon([(110, 330), (402, 330), (440, 500), (72, 500)], fill=shade(base, 0.82))
    d.line([(110, 330), (402, 330)], fill=shade(base, 0.6), width=6)
    for x0, x1 in ((110, 72), (402, 440)):
        d.line([(x0, 330), (x1, 500)], fill=shade(base, 0.6), width=6)
    # stitching (dashed)
    for i in range(0, 290, 18):
        d.line([(114 + i, 344), (124 + i, 344)], fill=shade(base, 1.25), width=3)
    # neckline + drawstrings
    d.arc([176, -60, 336, 70], 0, 180, fill=shade(base, 0.55), width=14)
    for x, sway in ((222, -8), (290, 10)):
        d.line([(x, 60), (x + sway, 200)], fill=(240, 240, 235, 255), width=10)
        d.rounded_rectangle([x + sway - 7, 196, x + sway + 7, 226], 4, fill=(190, 190, 200, 255))
    # chest print: crescent moon + stars
    d.ellipse([318, 110, 388, 180], fill=(250, 245, 230, 255))
    d.ellipse([336, 100, 404, 168], fill=(0, 0, 0, 0))
    for sx, sy, r in ((392, 196, 9), (360, 214, 6), (410, 150, 5)):
        pts = []
        for k in range(10):
            a = math.pi / 2 + k * math.pi / 5
            rr = r if k % 2 == 0 else r * 0.45
            pts.append((sx + rr * math.cos(a), sy - rr * math.sin(a)))
        d.polygon(pts, fill=(250, 245, 230, 255))
    # side seams and hem rib
    d.rectangle([0, 488, N, N], fill=shade(base, 0.75))
    for x in range(0, N, 10):
        d.line([(x, 490), (x, N)], fill=shade(base, 0.62), width=3)
    return im.filter(ImageFilter.SMOOTH)


def cardigan(base=(236, 178, 56)):
    """Knit cardigan: white collar, button placket, little daisies, rib hem."""
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rnd = random.Random(4)
    # knit texture: tiny V rows
    for y in range(20, 480, 16):
        for x in range(0, N, 16):
            d.line([(x, y), (x + 8, y + 8), (x + 16, y)], fill=shade(base, 0.9 + 0.05 * rnd.random()), width=2)
    # placket + buttons
    d.rectangle([242, 0, 270, 500], fill=shade(base, 0.85))
    d.line([(256, 60), (256, 500)], fill=shade(base, 0.65), width=3)
    for y in (150, 250, 350, 440):
        d.ellipse([245, y - 12, 267, y + 12], fill=(250, 240, 225, 255), outline=(150, 120, 90, 255), width=3)
    # peter-pan collar
    for cx, s in ((196, 1), (316, -1)):
        d.chord([cx - 70, -40, cx + 70, 90], 0, 180, fill=(252, 250, 245, 255), outline=(200, 190, 180, 255), width=4)
    # daisies
    for cx, cy in ((120, 210), (390, 180), (150, 380), (370, 330), (90, 300), (420, 420)):
        for k in range(6):
            a = k * math.pi / 3
            px, py = cx + 15 * math.cos(a), cy + 15 * math.sin(a)
            d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=(255, 255, 255, 255))
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(245, 120, 150, 255))
    # rib hem
    d.rectangle([0, 482, N, N], fill=shade(base, 0.8))
    for x in range(0, N, 10):
        d.line([(x, 484), (x, N)], fill=shade(base, 0.66), width=3)
    return im.filter(ImageFilter.SMOOTH)


def pajamas(base=(242, 150, 186)):
    """Pajama top: piped collar, buttons, little stars and moons all over."""
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rnd = random.Random(9)
    for k in range(26):
        x, y = rnd.randint(20, 490), rnd.randint(70, 470)
        if abs(x - 256) < 30:
            continue
        if k % 3 == 0:                                   # crescent moon
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(255, 250, 235, 255))
            d.ellipse([x - 8, y - 20, x + 22, y + 10], fill=(0, 0, 0, 0))
        else:                                            # star
            pts = []
            for j in range(10):
                a = math.pi / 2 + j * math.pi / 5
                r = 14 if j % 2 == 0 else 6
                pts.append((x + r * math.cos(a), y - r * math.sin(a)))
            d.polygon(pts, fill=(255, 250, 235, 255))
    d.rectangle([244, 0, 268, 512], fill=shade(base, 0.85))
    for y in (130, 230, 330, 430):
        d.ellipse([245, y - 11, 267, y + 11], fill=(255, 255, 255, 255), outline=shade(base, 0.6), width=3)
    for cx in (196, 316):                                # white piped collar
        d.chord([cx - 66, -40, cx + 66, 86], 0, 180, fill=shade(base, 1.05), outline=(255, 255, 255, 255), width=8)
    d.rectangle([0, 492, N, N], fill=(255, 255, 255, 255))
    return im.filter(ImageFilter.SMOOTH)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    hoodie().save(OUT / "hoodie.png")
    cardigan().save(OUT / "cardigan.png")
    pajamas().save(OUT / "pajamas.png")
    print("wrote", OUT)
