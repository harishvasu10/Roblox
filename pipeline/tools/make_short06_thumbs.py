#!/usr/bin/env python3
"""Short #6 thumbnails in Harish's own channel style (2026-12-17 reference: "We Live In A Snow Globe", "Zombies",
"Behind You..."): one strong film frame, punchier grade, and BIG two-line Lilita One text at the top (white line +
coloured gradient line, thick black stroke, drop shadow). Frames whose heads sit near the top are shifted down and
the gap above is filled with a blurred stretch of the frame's own top, under a dark gradient, so the text never
covers a face.
usage: make_short06_thumbs.py FRAMES_DIR OUT_DIR   (frames = 1080x1920 PNGs named t<seconds>.png)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1080, 1920
FONT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'fonts', 'LilitaOne-Regular.ttf')
WHITE = ((255, 255, 255), (235, 235, 235))
YELLOW = ((255, 236, 70), (255, 150, 0))
RED = ((255, 70, 50), (190, 0, 0))
GREEN = ((190, 255, 60), (40, 200, 40))

# name, frame, shift (fraction of height pushed down), lines [(text, colours)], arrow ((x0,y0),(x1,y1)) or None
THUMBS = [
    ('1_my_gift_was_empty', 't36.5.png', 0.15, [('MY GIFT', WHITE), ('WAS EMPTY', YELLOW)], ((0.90, 0.50), (0.70, 0.66))),
    ('2_gift_taker_roof', 't18.5.png', 0.13, [('THE GIFT', WHITE), ('TAKER', RED)], None),
    ('3_hear_bells_run', 't100.0.png', 0.02, [('HEAR BELLS?', WHITE), ('RUN!', RED)], None),
    ('4_dont_open_it', 't110.6.png', 0.14, [("DON'T", WHITE), ('OPEN IT...', YELLOW)], None),
    ('5_empty_taker', 't90.8.png', 0.17, [('MY GIFT', WHITE), ('WAS EMPTY', GREEN)], None),
]


def grade(im):
    im = ImageEnhance.Contrast(im).enhance(1.14)
    im = ImageEnhance.Color(im).enhance(1.28)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    # vignette (drawn small, scaled up)
    v = Image.new('L', (108, 192), 0); d = ImageDraw.Draw(v)
    for i in range(40):
        d.ellipse((-30 + i, -20 + i, 138 - i, 212 - i), fill=int(255 * min(1, i / 30)))
    v = v.resize((W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30))
    dark = ImageEnhance.Brightness(im).enhance(0.55)
    return Image.composite(im, dark, v)


def shift_down(im, f):
    if f <= 0:
        return im
    s = int(H * f); fade = 220
    # fill above = the frame's top 5 % stretched up (colours continue across the join, no mirrored ghosts), blurred
    top = im.crop((0, 0, W, int(H * 0.05))).resize((W, s + fade), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))
    out = Image.new('RGB', (W, H)); out.paste(top, (0, 0))
    body = im.crop((0, 0, W, H - s))
    m = Image.new('L', body.size, 255)
    m.paste(Image.linear_gradient('L').resize((W, fade)), (0, 0))   # body fades in over its first `fade` px
    out.paste(body, (0, s), m)
    return out


def top_shade(im, frac=0.36, strength=170):
    h = int(H * frac); g = Image.linear_gradient('L').resize((W, h)).point(lambda p: int(strength * (1 - p / 255) ** 1.4))
    sh = Image.new('L', (W, H), 0); sh.paste(g, (0, 0))
    return Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), im, sh)


def text_line(txt, cols, max_w, size):
    f = ImageFont.truetype(FONT, size)
    while f.getlength(txt) > max_w and size > 60:
        size -= 4; f = ImageFont.truetype(FONT, size)
    st = max(10, size // 11)
    l, t, r, b = f.getbbox(txt, stroke_width=st)
    w, h = r - l + 30, b - t + 30
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).text((15 - l, 15 - t), txt, font=f, fill=255)
    stroke = Image.new('L', (w, h), 0); ImageDraw.Draw(stroke).text((15 - l, 15 - t), txt, font=f, fill=255, stroke_width=st)
    grad = Image.linear_gradient('L').resize((w, h))
    fill = Image.composite(Image.new('RGB', (w, h), cols[1]), Image.new('RGB', (w, h), cols[0]), grad)
    layer = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    layer.paste((0, 0, 0, 255), (0, 0), stroke)
    layer.paste(fill, (0, 0), mask)
    shadow = Image.new('RGBA', (w, h), (0, 0, 0, 0)); shadow.paste((0, 0, 0, 170), (0, 0), stroke.filter(ImageFilter.GaussianBlur(6)))
    return layer, shadow


def arrow(im, a, b):
    d = ImageDraw.Draw(im); (x0, y0), (x1, y1) = (a[0] * W, a[1] * H), (b[0] * W, b[1] * H)
    import math
    ang = math.atan2(y1 - y0, x1 - x0); hl = 95
    tip = [(x1, y1), (x1 - hl * math.cos(ang - 0.5), y1 - hl * math.sin(ang - 0.5)),
           (x1 - hl * math.cos(ang + 0.5), y1 - hl * math.sin(ang + 0.5))]
    sx, sy = x1 - 0.8 * hl * math.cos(ang), y1 - 0.8 * hl * math.sin(ang)
    for col, wd, grow in (((0, 0, 0), 46, 12), ((235, 20, 20), 26, 0)):
        d.line((x0, y0, sx, sy), fill=col, width=wd)
        c = [(x1 + grow * math.cos(ang), y1 + grow * math.sin(ang))] + [
            (px + grow * math.cos(ang + s * 2.2), py + grow * math.sin(ang + s * 2.2)) for (px, py), s in zip(tip[1:], (-1, 1))]
        d.polygon(c, fill=col)


def make(frames, out):
    os.makedirs(out, exist_ok=True)
    for name, fr, sh, lines, arr in THUMBS:
        im = Image.open(os.path.join(frames, fr)).convert('RGB').resize((W, H), Image.LANCZOS)
        im = top_shade(grade(shift_down(im, sh)))
        if arr:
            arrow(im, *arr)
        im = im.convert('RGBA'); y = 70
        for txt, cols in lines:
            layer, shadow = text_line(txt, cols, W - 90, 230)
            x = (W - layer.width) // 2
            im.alpha_composite(shadow, (x + 8, y + 12)); im.alpha_composite(layer, (x, y))
            y += layer.height - 38
        im.convert('RGB').save(os.path.join(out, f'short06_thumb_{name}.jpg'), quality=93)
        print(name)


if __name__ == '__main__':
    make(sys.argv[1], sys.argv[2])
