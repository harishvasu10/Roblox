"""Short #3 ("Never Smash A Snowman"): winter clothing prints for the cast look options.

Each print is a transparent 512x512 decal for the torso front (same as tools/make_prints.py).
Run: python tools/make_short03_prints.py  ->  assets/prints/s3_<name>.png
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "assets" / "prints"
N = 512


def shade(rgb, k):
    return tuple(max(0, min(255, int(c * k))) for c in rgb) + (255,)


def new():
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def zipper(d, x=256, y0=40, y1=512, metal=(200, 200, 210)):
    d.line([(x, y0), (x, y1)], fill=(40, 40, 45, 255), width=10)
    for y in range(y0, y1, 12):
        d.line([(x - 6, y), (x + 6, y)], fill=metal + (255,), width=4)
    d.rounded_rectangle([x - 10, y0 + 10, x + 10, y0 + 46], 5, fill=metal + (255,))


def collar(d, base, k=0.7):
    d.rounded_rectangle([150, -40, 362, 46], 30, fill=shade(base, k))


def puffer(base):
    """Quilted puffer jacket: horizontal baffles, centre zip, stand-up collar, slash pockets."""
    im, d = new()
    for i, y in enumerate(range(40, 512, 64)):
        d.rectangle([0, y, N, y + 64], fill=shade(base, 1.0 + 0.04 * (i % 2)))
        d.line([(0, y), (N, y)], fill=shade(base, 0.62), width=6)
        d.ellipse([-40, y + 10, N + 40, y + 58], outline=shade(base, 1.18), width=3)
    collar(d, base, 0.8)
    for x in (110, 402):
        d.line([(x - 30, 360), (x + 10, 440)], fill=shade(base, 0.55), width=7)
    zipper(d)
    return im.filter(ImageFilter.SMOOTH)


def parka(base, trim=(225, 215, 195)):
    """Parka: fur-trimmed collar, zip + storm flap with toggles, two big chest pockets."""
    im, d = new()
    d.rectangle([228, 30, 284, 512], fill=shade(base, 0.85))
    for y in range(90, 500, 70):
        d.rounded_rectangle([238, y, 274, y + 18], 8, fill=(70, 50, 35, 255))
    for x0 in (60, 310):
        d.rounded_rectangle([x0, 130, x0 + 142, 250], 10, fill=shade(base, 0.9), outline=shade(base, 0.6), width=5)
        d.rectangle([x0 - 4, 126, x0 + 146, 160], fill=shade(base, 0.78))
    rnd = random.Random(3)
    for _ in range(260):                                   # fluffy collar trim
        x, y = rnd.randint(110, 400), rnd.randint(-10, 45)
        r = rnd.randint(8, 16)
        d.ellipse([x - r, y - r, x + r, y + r], fill=shade(trim, 0.9 + 0.15 * rnd.random()))
    return im.filter(ImageFilter.SMOOTH)


def flannel(base, line=(30, 30, 30)):
    """Buffalo / tartan check flannel shirt with buttons and two chest pockets."""
    im, d = new()
    for x in range(0, N, 96):
        d.rectangle([x, 0, x + 40, N], fill=line + (110,))
    for y in range(0, N, 96):
        d.rectangle([0, y, N, y + 40], fill=line + (110,))
    for x in range(20, N, 96):
        d.line([(x, 0), (x, N)], fill=(255, 255, 255, 60), width=3)
    d.polygon([(186, 0), (256, 70), (326, 0)], fill=shade(base, 0.6))
    for y in range(100, 500, 70):
        d.ellipse([248, y, 264, y + 16], fill=(235, 230, 220, 255))
    for x0 in (90, 320):
        d.rectangle([x0, 130, x0 + 100, 230], outline=shade(base, 0.5), width=5)
    return im.filter(ImageFilter.SMOOTH)


def snowflake(d, cx, cy, r, col):
    for k in range(6):
        a = k * math.pi / 3
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        d.line([(cx, cy), (x, y)], fill=col, width=5)
        for s in (-1, 1):
            b = a + s * 0.6
            mx, my = cx + 0.6 * r * math.cos(a), cy + 0.6 * r * math.sin(a)
            d.line([(mx, my), (mx + 0.3 * r * math.cos(b), my + 0.3 * r * math.sin(b))], fill=col, width=4)


def xmas_sweater(base, accent=(245, 245, 240), band=(30, 110, 60)):
    """Knitted holiday jumper: zig-zag bands, a big snowflake, little trees, rib hem."""
    im, d = new()
    for y in range(0, N, 14):
        for x in range(0, N, 14):
            d.line([(x, y), (x + 7, y + 7), (x + 14, y)], fill=shade(base, 0.92), width=2)
    for yb in (40, 380):
        d.rectangle([0, yb, N, yb + 56], fill=band + (255,))
        for x in range(0, N, 32):
            d.polygon([(x, yb + 46), (x + 16, yb + 12), (x + 32, yb + 46)], fill=accent + (255,))
    snowflake(d, 256, 240, 92, accent + (255,))
    for x in (70, 442):
        d.polygon([(x, 170), (x - 34, 250), (x + 34, 250)], fill=band + (255,))
        d.rectangle([x - 6, 250, x + 6, 268], fill=(110, 70, 40, 255))
    d.rectangle([0, 470, N, N], fill=shade(base, 0.75))
    for x in range(0, N, 10):
        d.line([(x, 472), (x, N)], fill=shade(base, 0.6), width=3)
    return im.filter(ImageFilter.SMOOTH)


def wool_coat(base, button=(40, 35, 30)):
    """Double-breasted wool coat: wide lapels, two rows of buttons, flap pockets, belt."""
    im, d = new()
    d.polygon([(150, 0), (256, 170), (230, 0)], fill=shade(base, 0.75))
    d.polygon([(362, 0), (256, 170), (282, 0)], fill=shade(base, 0.75))
    d.polygon([(200, 0), (256, 150), (312, 0)], fill=(235, 230, 222, 255))   # shirt / sweater at the neck
    for y in (210, 290, 370):
        for x in (196, 316):
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=button + (255,))
    for x0 in (50, 342):
        d.rectangle([x0, 400, x0 + 120, 430], fill=shade(base, 0.8))
    d.rectangle([0, 330, N, 352], fill=shade(base, 0.7))
    return im.filter(ImageFilter.SMOOTH)


def granny_cardigan(base, beads=(240, 238, 230)):
    """Long knit cardigan over a blouse with a pearl necklace and a brooch."""
    im, d = new()
    rnd = random.Random(7)
    for y in range(0, N, 16):
        for x in range(0, N, 16):
            d.line([(x, y), (x + 8, y + 8), (x + 16, y)], fill=shade(base, 0.9 + 0.06 * rnd.random()), width=2)
    d.polygon([(170, 0), (256, 240), (342, 0)], fill=(238, 232, 222, 255))
    for i in range(15):
        a = math.pi * (0.15 + 0.7 * i / 14)
        x, y = 256 + 80 * math.cos(a), 30 + 90 * math.sin(a)
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=beads + (255,), outline=(180, 175, 170, 255))
    for y in range(270, 500, 60):
        d.ellipse([240, y, 272, y + 32], fill=shade(base, 0.6))
    d.ellipse([340, 120, 380, 160], fill=(190, 40, 60, 255), outline=(220, 190, 80, 255), width=6)
    return im.filter(ImageFilter.SMOOTH)


def vest_hoodie(hood, vest):
    """Quilted puffer vest worn over a hoodie: hoodie shows at the neck and in the middle."""
    im, d = new()
    d.rectangle([0, 0, N, N], fill=hood + (255,))
    for x0, x1 in ((0, 220), (292, N)):
        for i, y in enumerate(range(0, 512, 60)):
            d.rectangle([x0, y, x1, y + 60], fill=shade(vest, 1.0 + 0.05 * (i % 2)))
            d.line([(x0, y), (x1, y)], fill=shade(vest, 0.6), width=5)
    d.arc([176, -60, 336, 70], 0, 180, fill=shade(hood, 0.6), width=12)
    for x in (226, 286):
        d.line([(x, 60), (x, 190)], fill=(240, 240, 235, 255), width=8)
    return im.filter(ImageFilter.SMOOTH)


def rib_knit(base):
    """Chunky ribbed knit sweater: vertical cable ribs, crew neck, rib hem (Jake)."""
    im, d = new()
    d.rectangle([0, 0, N, N], fill=shade(base, 1.0))
    for x in range(0, N, 22):
        d.rectangle([x, 0, x + 9, N], fill=shade(base, 0.86))
        d.line([(x + 15, 0), (x + 15, N)], fill=shade(base, 1.12), width=3)
    d.arc([186, -50, 326, 50], 0, 180, fill=shade(base, 0.75), width=16)
    d.rectangle([0, 476, N, N], fill=shade(base, 0.82))
    for x in range(0, N, 9):
        d.line([(x, 478), (x, N)], fill=shade(base, 0.7), width=3)
    return im.filter(ImageFilter.SMOOTH)


def overalls(shirt=(250, 245, 228), flower=(230, 90, 110), denim=(70, 105, 165)):
    """Floral blouse with a frilly collar under denim overalls: bib, straps, buttons, pocket (Mia)."""
    im, d = new()
    d.rectangle([0, 0, N, N], fill=shirt + (255,))
    rnd = random.Random(11)
    for _ in range(70):
        x, y = rnd.randint(0, N), rnd.randint(0, 260)
        for k in range(5):
            a = k * 2 * math.pi / 5
            d.ellipse([x + 9 * math.cos(a) - 6, y + 9 * math.sin(a) - 6, x + 9 * math.cos(a) + 6, y + 9 * math.sin(a) + 6], fill=flower + (255,))
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(250, 210, 80, 255))
    for x0 in (80, 380):
        d.rectangle([x0, 0, x0 + 52, 230], fill=denim + (255,))
        d.ellipse([x0 + 12, 196, x0 + 40, 224], fill=(220, 190, 90, 255))
    d.rectangle([110, 220, 402, N], fill=denim + (255,))
    d.rounded_rectangle([190, 270, 322, 370], 8, outline=shade(denim, 0.6), width=5)
    for y in (232, 500):
        for x in range(116, 400, 14):
            d.line([(x, y), (x + 7, y)], fill=(230, 200, 120, 255), width=3)
    d.rectangle([0, 220, 110, N], fill=shade(denim, 0.9))
    d.rectangle([402, 220, N, N], fill=shade(denim, 0.9))
    return im.filter(ImageFilter.SMOOTH)


PRINTS = {
    "s3_knit_cream": lambda: rib_knit((236, 226, 200)),
    "s3_knit_sky": lambda: rib_knit((150, 190, 230)),
    "s3_knit_red": lambda: rib_knit((175, 45, 50)),
    "s3_overalls": lambda: overalls(),
    "s3_puffer_red": lambda: puffer((200, 40, 40)),
    "s3_puffer_yellow": lambda: puffer((240, 190, 40)),
    "s3_puffer_pink": lambda: puffer((240, 130, 170)),
    "s3_puffer_mint": lambda: puffer((120, 205, 180)),
    "s3_puffer_black": lambda: puffer((45, 47, 55)),
    "s3_parka_green": lambda: parka((70, 95, 60)),
    "s3_parka_navy": lambda: parka((40, 55, 95)),
    "s3_parka_purple": lambda: parka((120, 80, 160)),
    "s3_flannel_red": lambda: flannel((175, 35, 35)),
    "s3_flannel_blue": lambda: flannel((50, 90, 150), (20, 25, 40)),
    "s3_xmas_blue": lambda: xmas_sweater((40, 75, 150), band=(190, 40, 45)),
    "s3_xmas_red": lambda: xmas_sweater((185, 35, 45)),
    "s3_xmas_maroon": lambda: xmas_sweater((110, 30, 45), band=(40, 95, 60)),
    "s3_coat_green": lambda: wool_coat((50, 100, 70)),
    "s3_coat_navy": lambda: wool_coat((35, 45, 75), (200, 170, 80)),
    "s3_coat_brown": lambda: wool_coat((120, 80, 50)),
    "s3_cardigan_lilac": lambda: granny_cardigan((165, 130, 190)),
    "s3_vest_grey": lambda: vest_hoodie((150, 150, 155), (35, 70, 120)),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in PRINTS.items():
        fn().save(OUT / f"{name}.png")
        print("wrote", name)


if __name__ == "__main__":
    main()
