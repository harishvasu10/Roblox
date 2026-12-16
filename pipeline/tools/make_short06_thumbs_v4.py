#!/usr/bin/env python3
"""Short #6 thumbnails v4, MrBeast-style (Harish 2026-12-17 02:02 IST: "more clickable ... like MrBeast / IShowSpeed,
realistic and clear"). Real 4K re-renders of the film set (render/thumb6.mjs + THUMBHOOK: bright exposure, scared
face, the Gift Taker placed right behind the kid) -> clean bright grade, no halos, 1-3 words of clean white type
(thin black edge + soft shadow) at the top, like MrBeast's "DAY 148".
usage: make_short06_thumbs_v4.py RENDER_DIR OUT_DIR   (RENDER_DIR has F1.png.. at 2160x3840)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1080, 1920
FONT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'fonts', 'Anton-Regular.ttf')
# name, render, lines [(text, size, colour)]
JOBS = [
    ('1_empty_behind', 'F1', [('MY GIFT WAS', 120, (255, 255, 255)), ('EMPTY', 300, (255, 214, 64))]),
    ('2_dont_turn', 'F2', [("DON'T", 130, (255, 255, 255)), ('TURN AROUND', 210, (255, 60, 50))]),
    ('3_its_behind_you', 'F3', [('IT WAS', 130, (255, 255, 255)), ('EMPTY...', 260, (255, 214, 64))]),
    ('4_clean', 'F1', []),
]


def grade(im):
    im = im.resize((W, H), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=24, percent=25, threshold=0))   # gentle local contrast
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=80, threshold=2))  # crisp detail
    im = ImageEnhance.Color(im).enhance(1.18); im = ImageEnhance.Contrast(im).enhance(1.08)
    return ImageEnhance.Brightness(im).enhance(1.04)


def text(im, txt, size, col, y):
    f = ImageFont.truetype(FONT, size)
    while f.getlength(txt) > W - 100: size -= 6; f = ImageFont.truetype(FONT, size)
    st = max(4, size // 30); l, t, r, b = f.getbbox(txt, stroke_width=st); x = (W - (r - l)) // 2 - l
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).text((x, y - t), txt, font=f, fill=255, stroke_width=st)
    im.paste((0, 0, 0), (5, 9), sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.65)))
    ImageDraw.Draw(im).text((x, y - t), txt, font=f, fill=col, stroke_width=st, stroke_fill=(0, 0, 0))
    return y + (b - t) - size // 14


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    for name, r, lines in JOBS:
        im = grade(Image.open(f'{src}/{r}.png').convert('RGB')); y = 44
        for txt, size, col in lines: y = text(im, txt, size, col, y)
        im.save(f'{out}/short06_thumb_v4_{name}.jpg', quality=95); print(name)
