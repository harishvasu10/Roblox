#!/usr/bin/env python3
"""Short #6 thumbnails v3 = v2 layouts, cleaner (Harish 2026-12-17: v2 "too childish, outline very spreading"):
no glow halos round characters or text, Anton condensed type with a tight edge, calmer cinematic grade.
Original v2 notes: Short #6 thumbnails v2 (Harish 2026-12-17: v1 "not clickable", match his "We Live In A Snow Globe" + "Zombies"
thumbs). What those do: ONE huge key word (horror font, bright gradient, heavy black edge), a giant threat filling
the top with the small kid below it, HDR-style grade (crushed blacks, strong local contrast, rich colour, vignette),
red arrow to the key detail.
Layers are cut from 1080x1920 film frames with rembg (birefnet-general-lite) -> cut_<frame>.png next to the frames.
usage: make_short06_thumbs_v2.py WORK_DIR OUT_DIR   (WORK_DIR holds full/t*.png and cut_t*.png)"""
import sys, os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops

W, H = 1080, 1920
FD = os.path.join(os.path.dirname(__file__), '..', 'assets', 'fonts')
CREEP = LUCKY = os.path.join(FD, 'Anton-Regular.ttf')
WORK = OUT = None


def frame(n): return Image.open(f'{WORK}/full/{n}.png').convert('RGB').resize((W, H), Image.LANCZOS)
def cut(n, native=False):
    """cutout layer; stray bits (confetti etc.) dropped: only the biggest alpha island is kept"""
    import numpy as np, scipy.ndimage as nd
    im = Image.open(f'{WORK}/cut_{n}.png').convert('RGBA'); a = np.asarray(im).copy()
    lab, k = nd.label(a[..., 3] > 40)
    if k > 1:
        big = np.argmax(nd.sum(np.ones_like(lab), lab, range(1, k + 1))) + 1
        keep = nd.binary_dilation(lab == big, iterations=6); a[..., 3] = np.where(keep, a[..., 3], 0); im = Image.fromarray(a)
    return im if native else im.resize((W, H), Image.LANCZOS)


def hdr(im, clarity=55, sat=1.35, con=1.18):
    clarity, sat, con = min(clarity, 38), 1 + (sat - 1) * 0.5, 1 + (con - 1) * 0.7
    """local contrast ('clarity') + saturation + contrast, blacks crushed a little"""
    im = im.filter(ImageFilter.UnsharpMask(radius=40, percent=clarity, threshold=0))
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    return im.point(lambda v: max(0, int((v - 10) * 255 / 245)))


def vignette(im, k=0.62):
    v = Image.new('L', (108, 192), 0); d = ImageDraw.Draw(v)
    for i in range(46): d.ellipse((-34 + i, -24 + i, 142 - i, 216 - i), fill=int(255 * min(1, i / 34)))
    v = v.resize((W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(40))
    return Image.composite(im, ImageEnhance.Brightness(im).enhance(k), v)


def shift(im, f):
    """push the frame down by f*H; fill above with its own top strip stretched + blurred (no seam)"""
    if f <= 0: return im
    s, fade = int(H * f), 220
    top = im.crop((0, 0, W, int(H * 0.05))).resize((W, s + fade), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))
    out = Image.new(im.mode, (W, H)); out.paste(top, (0, 0))
    body = im.crop((0, 0, W, H - s)); m = Image.new('L', body.size, 255); m.paste(Image.linear_gradient('L').resize((W, fade)), (0, 0))
    out.paste(body, (0, s), m); return out


def move(layer, scale=1.0, cx=540, cy=960, to=(540, 960), rot=0):
    """scale/rotate an RGBA layer (any size; cx,cy in its own pixels) about (cx,cy) and put that point at `to`"""
    l = layer
    if rot: l = l.rotate(rot, center=(cx, cy), resample=Image.BICUBIC)
    l = l.resize((int(l.width * scale), int(l.height * scale)), Image.LANCZOS)
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    out.paste(l, (int(to[0] - cx * scale), int(to[1] - cy * scale)), l); return out


def glow(layer, col, rad=28, gain=2.2):
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))
    a = layer.split()[3].filter(ImageFilter.GaussianBlur(rad)).point(lambda v: min(255, int(v * gain)))
    g = Image.new('RGBA', (W, H), col + (0,)); g.putalpha(a); return g


def tint(layer, col, k):
    rgb = Image.blend(layer.convert('RGB'), Image.new('RGB', (W, H), col), k); rgb.putalpha(layer.split()[3]); return rgb


def word(txt, font, size, cols, max_w, stroke_k=0.085, glow_col=None):
    stroke_k = min(stroke_k, 0.035); glow_col = None
    f = ImageFont.truetype(font, size)
    while f.getlength(txt) > max_w and size > 50: size -= 4; f = ImageFont.truetype(font, size)
    st = max(8, int(size * stroke_k)); pad = st + 40
    l, t, r, b = f.getbbox(txt, stroke_width=st); w, h = r - l + 2 * pad, b - t + 2 * pad
    org = (pad - l, pad - t)
    fill_m = Image.new('L', (w, h), 0); ImageDraw.Draw(fill_m).text(org, txt, font=f, fill=255)
    st_m = Image.new('L', (w, h), 0); ImageDraw.Draw(st_m).text(org, txt, font=f, fill=255, stroke_width=st)
    grad = Image.linear_gradient('L').resize((w, h)).crop((0, 0, w, h))
    top = int(pad * 0.9); g2 = Image.new('L', (w, h), 0); g2.paste(Image.linear_gradient('L').resize((w, max(1, h - 2 * top))), (0, top))
    fill = Image.composite(Image.new('RGB', (w, h), cols[1]), Image.new('RGB', (w, h), cols[0]), g2)
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    stroke_k = min(stroke_k, 0.035); glow_col = None
    if glow_col:
        gm = st_m.filter(ImageFilter.GaussianBlur(st * 1.6)).point(lambda v: min(255, int(v * 1.8)))
        out.paste(glow_col + (255,), (0, 0), gm)
    sh = st_m.filter(ImageFilter.GaussianBlur(10)); out.paste((0, 0, 0, 255), (4, 8), sh.point(lambda v: int(v * 0.7)))
    out.paste((0, 0, 0, 255), (0, 0), st_m)
    # bevel: lighter top edge of the fill
    out.paste(fill, (0, 0), fill_m)
    hi = ImageChops.subtract(fill_m, fill_m.transform(fill_m.size, Image.AFFINE, (1, 0, 0, 0, 1, -max(3, size // 40)))).filter(ImageFilter.GaussianBlur(1.5))
    pass
    return out, pad


def put(im, wd, cx, top):
    layer, pad = wd; im.alpha_composite(layer, (int(cx - layer.width / 2), int(top - pad))); return top - pad + layer.height - pad


def arrow(im, a, b, w=20):
    d = ImageDraw.Draw(im); (x0, y0), (x1, y1) = a, b; ang = math.atan2(y1 - y0, x1 - x0); hl = 3.6 * w
    for col, ww, grow in (((0, 0, 0, 255), w + 22, 13), ((240, 22, 22, 255), w, 0)):
        sx, sy = x1 - 0.8 * hl * math.cos(ang), y1 - 0.8 * hl * math.sin(ang)
        d.line((x0, y0, sx, sy), fill=col, width=ww)
        tip = [(x1 + grow * math.cos(ang), y1 + grow * math.sin(ang))]
        for sgn in (-1, 1):
            px, py = x1 - hl * math.cos(ang + sgn * 0.48), y1 - hl * math.sin(ang + sgn * 0.48)
            tip.append((px + grow * math.cos(ang + sgn * 2.2), py + grow * math.sin(ang + sgn * 2.2)))
        d.polygon([tip[0], tip[1], tip[2]], fill=col)


RED, YEL, WHT, GRN = ((236, 40, 30), (168, 8, 8)), ((255, 214, 90), (232, 150, 30)), ((255, 255, 255), (236, 236, 236)), ((150, 230, 90), (70, 170, 50))


def kid_over(base, kidcut, dark=0.35, warm=(255, 120, 40)):
    """darken everything but the kid, warm rim glow round the kid"""
    bg = ImageEnhance.Brightness(base).enhance(dark).convert('RGBA')
    bg.alpha_composite(glow(kidcut, warm, 22, 1.6)); return bg


def t1_empty():
    """kid with the empty box; the Taker's grin peeks over his shoulder"""
    base, kid = shift(frame('t36.5'), 0.13), shift(cut('kid_birefnet-general-lite'), 0.13)
    base = hdr(base)
    im = ImageEnhance.Brightness(base).enhance(0.45).convert('RGBA')
    tk = move(cut('t18.5_4k', True), 0.62, 940, 820, (830, 690), rot=-12)
    im.alpha_composite(glow(tk, (255, 30, 10), 26, 1.7)); im.alpha_composite(tk)
    km = kid.split()[3].filter(ImageFilter.MaxFilter(5))
    lowk = Image.new('L', (W, H), 0); lowk.paste(255, (0, int(H * 0.56), W, H)); lowk = lowk.filter(ImageFilter.GaussianBlur(50))  # arms are lost in the cut -> lower frame from the base
    k = base.convert('RGBA'); k.putalpha(ImageChops.lighter(km, lowk))
    im.alpha_composite(glow(kid, (255, 140, 40), 14, 1.0)); im.alpha_composite(k)
    im = vignette(im.convert('RGB')).convert('RGBA')
    arrow(im, (180, 980), (420, 1250))
    y = put(im, word('MY GIFT WAS', LUCKY, 140, WHT, 1000, 0.1), 540, 40)
    put(im, word('EMPTY', CREEP, 380, RED, 1040, 0.07, (255, 200, 0)), 540, y - 20)
    return im


def t2_dont_open():
    """kid lit by the box, the Taker's grin right behind him"""
    base, kid = hdr(shift(frame('t110.6'), 0.12)), shift(cut('t110.6'), 0.12)
    im = ImageEnhance.Brightness(base).enhance(0.38).convert('RGBA')
    tk = move(cut('t18.5_4k', True), 0.66, 940, 820, (280, 640), rot=10)
    im.alpha_composite(glow(tk, (90, 255, 40), 26, 1.6)); im.alpha_composite(tk)
    kb = base.convert('RGBA'); kb.putalpha(kid.split()[3]); im.alpha_composite(glow(kid, (255, 190, 60), 14, 1.0)); im.alpha_composite(kb)
    im = vignette(im.convert('RGB')).convert('RGBA')
    y = put(im, word("DON'T", LUCKY, 150, WHT, 1000, 0.1), 540, 36)
    put(im, word('OPEN IT', CREEP, 320, RED, 1040, 0.07, (0, 0, 0)), 540, y - 25)
    return im


def t3_taker_moon():
    """the Taker on the roof, pushed in, mask big against the moon"""
    b = frame('t18.5'); b = b.resize((int(W * 1.45), int(H * 1.45)), Image.LANCZOS).crop((int(470 * 1.45 - 560), int(410 * 1.45 - 720), int(470 * 1.45 - 560) + W, int(410 * 1.45 - 720) + H))
    im = vignette(hdr(b, 70, 1.5, 1.25), 0.5).convert('RGBA')
    y = put(im, word('THE', LUCKY, 140, WHT, 1000, 0.1), 540, 40)
    put(im, word('GIFT TAKER', CREEP, 300, RED, 1040, 0.07, (255, 200, 0)), 540, y - 20)
    return im


def t4_run():
    """Taker grabbing Sam, zombies-style: one huge word + red arrow"""
    b = hdr(frame('t99.8'), 60, 1.45, 1.22)
    im = vignette(b, 0.5).convert('RGBA')
    put(im, word('RUN!', CREEP, 460, RED, 900, 0.07, (255, 210, 0)), 540, 30)
    arrow(im, (930, 640), (820, 1120))
    return im


def t5_empty_close():
    """giant grin fills the middle, scared kid small at the bottom (snow-globe layout)"""
    base = hdr(frame('t110.6'), 60)
    im = ImageEnhance.Brightness(base).enhance(0.22).convert('RGBA')
    tk = move(cut('t18.5_4k', True), 1.45, 940, 820, (540, 700))
    im.alpha_composite(glow(tk, (255, 30, 10), 40, 2.0)); im.alpha_composite(tk)
    kid = move(cut('t37.5'), 0.9, 540, 1250, (540, 1500))
    im.alpha_composite(glow(kid, (255, 170, 60), 14, 1.0)); im.alpha_composite(kid)
    im = vignette(im.convert('RGB'), 0.55).convert('RGBA')
    y = put(im, word('MY GIFT WAS', LUCKY, 120, WHT, 900, 0.1), 540, 36)
    put(im, word('EMPTY', CREEP, 300, YEL, 900, 0.07, (255, 40, 0)), 540, y - 20)
    return im


if __name__ == '__main__':
    WORK, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
    only = sys.argv[3].split(',') if len(sys.argv) > 3 else None
    for fn in (t1_empty, t2_dont_open, t3_taker_moon, t4_run, t5_empty_close):
        if only and fn.__name__ not in only: continue
        fn().convert('RGB').save(f'{OUT}/short06_thumb_v3_{fn.__name__[3:]}.jpg', quality=94); print(fn.__name__)
