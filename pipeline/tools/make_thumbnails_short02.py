"""Short #2 thumbnails: 3 options, each vertical 1080x1920 (Shorts) + 1280x720 (feed/search).
Built from 2x stills of the Short itself (render/stills.mjs --scale 2 --query nocap=1, frames 1263 man, 1625 shocked
Sam, 3390 LEO tub, 1160 truck). Competitor style: one big readable face, bright contrast, 2-3 word text.
Usage: python3 tools/make_thumbnails_short02.py <stills_dir> <out_dir>
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps

SD, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
FONT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'fonts', 'LilitaOne-Regular.ttf')
YEL, RED, WHITE, BLK = (255, 214, 0), (235, 30, 40), (255, 255, 255), (0, 0, 0)


def still(f): return Image.open(os.path.join(SD, f's_{f:04d}.png')).convert('RGB')
MAN, SAM, TUB, TRUCK = still(1263), still(1625), still(3390), still(1160)


def crop(img, cx, cy, w, W, H):
    """Crop a W:H window of width w (source px) centred on (cx, cy), resized to W x H."""
    h = w * H / W
    x0, y0 = max(0, min(img.width - w, cx - w / 2)), max(0, min(img.height - h, cy - h / 2))
    return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.LANCZOS)


def pop(im, c=1.18, s=1.25, b=1.05):
    im = ImageEnhance.Contrast(im).enhance(c); im = ImageEnhance.Color(im).enhance(s)
    return ImageEnhance.Brightness(im).enhance(b).filter(ImageFilter.UnsharpMask(2, 80, 2))


def vignette(im, k=0.55):
    W, H = im.size
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse((-W * 0.25, -H * 0.2, W * 1.25, H * 1.2), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(W * 0.12))
    return Image.composite(im, Image.blend(im, Image.new('RGB', im.size, BLK), k), m)


def text(im, s, cx, cy, size, fill=YEL, stroke=None, angle=0, maxw=None):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, size)
    while maxw and d.textlength(s, font=f) > maxw:
        size -= 4; f = ImageFont.truetype(FONT, size)
    sw = stroke if stroke is not None else max(6, size // 9)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    # hard drop shadow, then stroked text (crisp, no glow)
    ld.text((cx + size * 0.06, cy + size * 0.08), s, font=f, anchor='mm', fill=(0, 0, 0, 200), stroke_width=sw, stroke_fill=(0, 0, 0, 200))
    ld.text((cx, cy), s, font=f, anchor='mm', fill=fill, stroke_width=sw, stroke_fill=BLK)
    if angle: layer = layer.rotate(angle, center=(cx, cy), resample=Image.BICUBIC)
    im.paste(layer, (0, 0), layer)


def circle_inset(im, src, cx, cy, r, ring=RED):
    src = src.resize((2 * r, 2 * r), Image.LANCZOS)
    m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r - 16, cy - r - 16, cx + r + 16, cy + r + 16), fill=BLK)
    d.ellipse((cx - r - 11, cy - r - 11, cx + r + 11, cy + r + 11), fill=ring)
    im.paste(src, (cx - r, cy - r), m)


def slash(im, y, h, col=YEL, tilt=60):
    """A tilted colour band (with black edges) to split two images."""
    d = ImageDraw.Draw(im); W = im.width
    d.polygon([(0, y - tilt - h / 2 - 10), (W, y + tilt - h / 2 - 10), (W, y + tilt + h / 2 + 10), (0, y - tilt + h / 2 + 10)], fill=BLK)
    d.polygon([(0, y - tilt - h / 2), (W, y + tilt - h / 2), (W, y + tilt + h / 2), (0, y - tilt + h / 2)], fill=col)


def split(top, bottom, y, tilt=60):
    """Top image above a tilted line at y, bottom image below."""
    W, H = top.size
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([(0, 0), (W, 0), (W, y + tilt), (0, y - tilt)], fill=255)
    return Image.composite(top, bottom, m)


# ---------- A: the grinning ice cream man + shocked Sam, "DON'T PAY?" ----------
def opt_a(W, H):
    if H > W:
        ys = int(H * 0.64)
        top = vignette(pop(crop(MAN, 1020, 1800, 2160, W, ys + 80), 1.2, 1.2), 0.4)
        bh = H - ys + 140
        bot = pop(crop(SAM, 1100, 1620, 1500, W, bh), 1.25, 1.1, 1.3)
        im = Image.new('RGB', (W, H)); im.paste(bot, (0, H - bh))
        canvas = Image.new('RGB', (W, H)); canvas.paste(top, (0, 0))
        im = split(canvas, im, ys)
        slash(im, ys, 26)
        text(im, "DON'T PAY?", W // 2, ys, 190, YEL, angle=3, maxw=W * 0.92)
    else:
        lw = W * 6 // 10
        left = vignette(pop(crop(MAN, 1020, 1850, 2160, lw, H), 1.2, 1.2), 0.35)
        right = pop(crop(SAM, 1100, 1500, 1600, W - lw, H), 1.25, 1.1, 1.3)
        im = Image.new('RGB', (W, H)); im.paste(left, (0, 0)); im.paste(right, (lw, 0))
        d = ImageDraw.Draw(im); x = lw
        d.polygon([(x - 18, 0), (x + 8, 0), (x + 8, H), (x - 18, H)], fill=BLK); d.polygon([(x - 12, 0), (x + 2, 0), (x + 2, H), (x - 12, H)], fill=YEL)
        text(im, "DON'T PAY?", int(W * 0.5), int(H * 0.86), 130, YEL, angle=2, maxw=W * 0.9)
    return im


# ---------- B: LEO's tub in the freezer + the man, "KIDS = FLAVORS" ----------
def opt_b(W, H):
    if H > W:
        im = vignette(pop(crop(TUB, 1450, 1900, 2000, W, H), 1.25, 1.2, 1.1), 0.5)
        circle_inset(im, crop(MAN, 1000, 1850, 1950, 600, 600), W // 2, int(H * 0.20), 250)
        text(im, 'KIDS =', W // 2, int(H * 0.72), 170, WHITE, maxw=W * 0.9)
        text(im, 'FLAVORS', W // 2, int(H * 0.83), 200, RED, angle=-2, maxw=W * 0.95)
    else:
        im = vignette(pop(crop(TUB, 1500, 1850, 1900, W, H), 1.25, 1.2, 1.1), 0.45)
        circle_inset(im, crop(MAN, 1000, 1850, 1950, 500, 500), int(W * 0.2), int(H * 0.42), 190)
        text(im, 'KIDS =', int(W * 0.25), int(H * 0.86), 120, WHITE)
        text(im, 'FLAVORS', int(W * 0.66), int(H * 0.86), 140, RED, angle=-2)
    return im


# ---------- C: the truck at midnight + big 11:59, the man in a circle ----------
def opt_c(W, H):
    if H > W:
        im = vignette(pop(crop(TRUCK, 1150, 1950, 1900, W, H), 1.2, 1.3, 1.15), 0.35)
        circle_inset(im, crop(MAN, 1000, 1850, 1950, 520, 520), int(W * 0.5), int(H * 0.24), 230)
        text(im, '11:59 PM', W // 2, int(H * 0.73), 200, RED, maxw=W * 0.92)
        text(im, "DON'T BUY", W // 2, int(H * 0.84), 150, YEL, angle=-2, maxw=W * 0.9)
    else:
        im = vignette(pop(crop(TRUCK, 1150, 1950, 2160, W, H), 1.2, 1.3, 1.15), 0.3)
        circle_inset(im, crop(MAN, 1000, 1850, 1950, 460, 460), int(W * 0.82), int(H * 0.38), 170)
        text(im, '11:59 PM', int(W * 0.3), int(H * 0.2), 130, RED)
        text(im, "DON'T BUY", int(W * 0.5), int(H * 0.86), 120, YEL, angle=-2)
    return im


for name, fn in (('A_dont_pay', opt_a), ('B_kids_flavors', opt_b), ('C_midnight', opt_c)):
    for W, H, tag in ((1080, 1920, 'vertical'), (1280, 720, 'landscape')):
        fn(W, H).save(os.path.join(OUT, f'short02_thumb_{name}_{tag}.jpg'), quality=92)
print('wrote', OUT)
