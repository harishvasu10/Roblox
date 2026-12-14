"""Short #2 2D art: shirt prints and a second face atlas.

Prints (512 x 512, torso front):  apron_toby, apron_sam, leo_hoodie, kid_tee_a/b/c
Face atlas 2 (assets/faces2.png, same 4 x 2 layout as faces.png, used as cells 8..15):
  8 grin (cocky)      9 dead stare (no smile)   10 giggle (huge grin, eyes squeezed)  11 determined
  12 lost (sad kid)   13 shivering              14 scream                             15 hollow smile
Run: python tools/make_short02_art.py
"""
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent / "assets"
PR = ROOT / "prints"
N = 512
C = 512
INK = (20, 20, 24, 255)
WHITE = (255, 255, 255, 255)
FONT = str(ROOT / "fonts" / "LilitaOne-Regular.ttf")


def shade(rgb, k):
    return tuple(max(0, min(255, int(c * k))) for c in rgb[:3]) + (255,)


# ------------------------------------------------------------------ prints
def apron(name, age, grime=0.0):
    """White soda-jerk shirt with a red/white striped apron bib, a name tag and (optionally) old stains."""
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # collar + buttons of the shirt underneath
    for cx in (200, 312):
        d.polygon([(256, 64), (cx, 0), (cx + (40 if cx < 256 else -40), 0)], fill=(235, 235, 230, 255), outline=(190, 190, 185, 255))
    # bib
    bib = [(120, 96), (392, 96), (420, 512), (92, 512)]
    mask = Image.new("L", (N, N), 0)
    ImageDraw.Draw(mask).polygon(bib, fill=255)
    stripes = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stripes)
    for i, x in enumerate(range(80, 440, 30)):
        sd.rectangle([x, 0, x + 15, N], fill=(196, 38, 48, 255))
        sd.rectangle([x + 15, 0, x + 30, N], fill=(246, 240, 228, 255))
    im.paste(stripes, (0, 0), mask)
    d.line(bib + [bib[0]], fill=(120, 20, 28, 255), width=6)
    # neck straps
    for x0, x1 in ((120, 150), (392, 362)):
        d.line([(x0, 96), (x1, 0)], fill=(196, 38, 48, 255), width=16)
    # pocket
    d.rectangle([196, 360, 316, 440], outline=(120, 20, 28, 255), width=6)
    # name tag
    tag = (262, 140, 382, 214)
    d.rounded_rectangle(tag, 10, fill=(250, 246, 236, 255), outline=(60, 60, 64, 255), width=5)
    f1 = ImageFont.truetype(FONT, 34)
    f2 = ImageFont.truetype(FONT, 22)
    d.text(((tag[0] + tag[2]) / 2, 164), name, font=f1, fill=(30, 30, 34, 255), anchor="mm")
    d.text(((tag[0] + tag[2]) / 2, 197), age, font=f2, fill=(170, 20, 28, 255), anchor="mm")
    if grime:
        rnd = random.Random(11)
        g = Image.new("RGBA", (N, N), (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        for _ in range(int(18 * grime)):
            x, y, r = rnd.randint(100, 400), rnd.randint(220, 500), rnd.randint(8, 26)
            gd.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=(110, 70, 40, int(110 * grime)))
        g = g.filter(ImageFilter.GaussianBlur(4))
        im = Image.alpha_composite(im, Image.composite(g, Image.new("RGBA", (N, N), (0, 0, 0, 0)), mask))
    return im.filter(ImageFilter.SMOOTH)


def leo_hoodie(base=(232, 112, 36)):
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(110, 330), (402, 330), (440, 500), (72, 500)], fill=shade(base, 0.82))
    d.line([(110, 330), (402, 330)], fill=shade(base, 0.6), width=6)
    d.arc([176, -60, 336, 70], 0, 180, fill=shade(base, 0.55), width=14)
    for x, sway in ((222, -6), (290, 8)):
        d.line([(x, 60), (x + sway, 190)], fill=(30, 30, 30, 255), width=10)
    # big lightning bolt graphic
    bolt = [(270, 120), (200, 240), (250, 240), (220, 320), (320, 190), (268, 190), (300, 120)]
    d.polygon([(x + 6, y + 6) for x, y in bolt], fill=(30, 30, 34, 255))
    d.polygon(bolt, fill=(255, 230, 40, 255), outline=(30, 30, 34, 255))
    d.rectangle([0, 488, N, N], fill=shade(base, 0.75))
    return im.filter(ImageFilter.SMOOTH)


def kid_tee(base, motif, seed):
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.arc([186, -50, 326, 60], 0, 180, fill=shade(base, 0.6), width=12)
    if motif == "star":
        pts = []
        for j in range(10):
            a = math.pi / 2 + j * math.pi / 5
            r = 110 if j % 2 == 0 else 46
            pts.append((256 + r * math.cos(a), 250 - r * math.sin(a)))
        d.polygon(pts, fill=(255, 245, 220, 255), outline=shade(base, 0.5))
    elif motif == "number":
        d.text((256, 260), "7", font=ImageFont.truetype(FONT, 230), fill=(255, 245, 230, 255), anchor="mm", stroke_width=8, stroke_fill=shade(base, 0.5))
    else:  # stripes
        for y in range(120, 420, 60):
            d.rectangle([0, y, N, y + 28], fill=shade(base, 1.35))
    d.rectangle([0, 492, N, N], fill=shade(base, 0.8))
    return im.filter(ImageFilter.SMOOTH)


# ------------------------------------------------------------------ faces 2
def cell(i):
    return (i % 4) * C, (i // 4) * C


def faces2():
    img = Image.new("RGBA", (4 * C, 2 * C), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # 0 grin (cocky): one eyebrow up, lopsided smirk
    ox, oy = cell(0)
    for sx in (-1, 1):
        cx = ox + 256 + sx * 92
        d.ellipse([cx - 24, oy + 165, cx + 24, oy + 235], fill=INK)
        d.ellipse([cx - 9, oy + 178, cx + 5, oy + 192], fill=WHITE)
    d.line([ox + 130, oy + 118, ox + 200, oy + 130], fill=INK, width=18)
    d.line([ox + 300, oy + 100, ox + 380, oy + 112], fill=INK, width=18)
    d.arc([ox + 180, oy + 250, ox + 360, oy + 360], 10, 120, fill=INK, width=16)
    # 1 dead stare: pale eyes with pin pupils, flat stitched mouth across the face
    ox, oy = cell(1)
    for sx in (-1, 1):
        cx = ox + 256 + sx * 100
        d.ellipse([cx - 46, oy + 160, cx + 46, oy + 240], fill=WHITE, outline=INK, width=8)
        d.ellipse([cx - 7, oy + 194, cx + 7, oy + 208], fill=INK)
    d.line([ox + 60, oy + 345, ox + 452, oy + 345], fill=INK, width=12)
    for x in range(80, 452, 34):
        d.line([ox + x, oy + 330, ox + x + 6, oy + 360], fill=INK, width=6)
    # 2 giggle: eyes squeezed shut (^ ^), a grin past the cheeks with two rows of teeth
    ox, oy = cell(2)
    for sx in (-1, 1):
        cx = ox + 256 + sx * 100
        d.arc([cx - 46, oy + 170, cx + 46, oy + 250], 200, 340, fill=INK, width=16)
    d.chord([ox + 24, oy + 230, ox + 488, oy + 470], 0, 180, fill=INK)
    for k in range(11):
        x = ox + 70 + k * 34
        d.rectangle([x, oy + 352, x + 26, oy + 380], fill=WHITE)
        d.rectangle([x + 4, oy + 412, x + 26, oy + 436], fill=WHITE)
    # 3 determined: flat focused eyes, angry brows, tight mouth
    ox, oy = cell(3)
    eyes(d, ox, oy, h=56)
    for sx in (-1, 1):
        cx = ox + 256 + sx * 95
        d.line([cx - 45 * sx, oy + 140, cx + 40 * sx, oy + 118], fill=INK, width=20)
    d.line([ox + 206, oy + 352, ox + 306, oy + 345], fill=INK, width=14)
    # 4 lost: big sad eyes with glints, brows up in the middle, small wobbly mouth
    ox, oy = cell(4)
    eyes(d, ox, oy, w=56, h=80, glint=True)
    for sx in (-1, 1):
        cx = ox + 256 + sx * 95
        d.line([cx + 40 * sx, oy + 138, cx - 30 * sx, oy + 112], fill=INK, width=14)
    d.arc([ox + 216, oy + 340, ox + 296, oy + 390], 200, 340, fill=INK, width=12)
    # 5 shivering: wide eyes, chattering teeth, blue frost cheeks
    ox, oy = cell(5)
    eyes(d, ox, oy, w=50, h=76, glint=True)
    d.rounded_rectangle([ox + 186, oy + 318, ox + 326, oy + 372], 10, fill=INK)
    for k in range(6):
        d.rectangle([ox + 194 + k * 22, oy + 324, ox + 210 + k * 22, oy + 344], fill=WHITE)
        d.rectangle([ox + 194 + k * 22, oy + 348, ox + 210 + k * 22, oy + 366], fill=WHITE)
    for cx in (ox + 120, ox + 392):
        d.ellipse([cx - 40, oy + 270, cx + 40, oy + 310], fill=(140, 200, 255, 150))
    # 6 scream: huge eyes, tall open mouth
    ox, oy = cell(6)
    for sx in (-1, 1):
        cx = ox + 256 + sx * 100
        d.ellipse([cx - 52, oy + 130, cx + 52, oy + 250], fill=WHITE, outline=INK, width=14)
        d.ellipse([cx - 10, oy + 180, cx + 10, oy + 200], fill=INK)
        d.line([cx - 48, oy + 92, cx + 42, oy + 80], fill=INK, width=18)
    d.ellipse([ox + 190, oy + 280, ox + 322, oy + 480], fill=INK)
    d.ellipse([ox + 220, oy + 400, ox + 292, oy + 470], fill=(200, 40, 60, 255))
    # 7 hollow smile: empty dark eye holes, thin polite smile (Sam at the end)
    ox, oy = cell(7)
    for sx in (-1, 1):
        cx = ox + 256 + sx * 96
        d.ellipse([cx - 34, oy + 170, cx + 34, oy + 240], fill=INK)
    d.arc([ox + 150, oy + 250, ox + 362, oy + 370], 25, 155, fill=INK, width=10)
    return img


def eyes(d, ox, oy, w=48, h=70, y=200, gap=95, glint=False):
    for sx in (-1, 1):
        cx = ox + 256 + sx * gap
        d.ellipse([cx - w // 2, oy + y - h // 2, cx + w // 2, oy + y + h // 2], fill=INK)
        if glint:
            d.ellipse([cx - 14, oy + y - 22, cx + 4, oy + y - 4], fill=WHITE)


if __name__ == "__main__":
    PR.mkdir(parents=True, exist_ok=True)
    apron("TOBY", "AGE 10", grime=1.0).save(PR / "apron_toby.png")
    apron("TOBY", "AGE 10", grime=0.0).save(PR / "apron_toby_clean.png")
    apron("SAM", "AGE 12", grime=0.4).save(PR / "apron_sam.png")
    leo_hoodie().save(PR / "leo_hoodie.png")
    kid_tee((70, 130, 200), "star", 1).save(PR / "kid_tee_a.png")
    kid_tee((60, 160, 90), "number", 2).save(PR / "kid_tee_b.png")
    kid_tee((150, 70, 170), "stripes", 3).save(PR / "kid_tee_c.png")
    faces2().save(ROOT / "faces2.png")
    print("wrote prints + faces2.png")
