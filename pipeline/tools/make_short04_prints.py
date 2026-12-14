"""Short #4 ("The Red Chalk"): clothing prints for Mom, zombie Mom and the zombie crowd.

Each print is a transparent 512x512 decal for the torso front (same as tools/make_prints.py).
Zombie clothes = the same garments, faded, dirty and torn (rips show the grey skin underneath).
Run: python tools/make_short04_prints.py  ->  assets/prints/s4_<name>.png
"""
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_short03_prints as p3   # noqa: E402

OUT = p3.OUT
N = p3.N
ZSKIN = (150, 163, 172)            # zombie skin (blue-grey), shows through the rips


def mom_cardigan(base=(232, 178, 52)):
    """Mom's chunky mustard cardigan, open over a white tee, big wooden buttons, two patch pockets."""
    im, d = p3.new()
    d.rectangle([0, 0, N, N], fill=p3.shade(base, 1.0))
    for x in range(0, N, 22):                                # rib texture
        d.line([(x, 0), (x, N)], fill=p3.shade(base, 0.9), width=6)
    d.polygon([(170, 0), (342, 0), (300, N), (212, N)], fill=(246, 244, 238, 255))   # white tee in the opening
    d.polygon([(206, 0), (306, 0), (256, 70)], fill=p3.shade((246, 244, 238), 0.86))
    for sx in (-1, 1):                                        # cardigan front edges (button bands)
        x = 256 + sx * 60
        d.line([(x + sx * 30, 0), (x, N)], fill=p3.shade(base, 0.72), width=22)
    for y in range(120, 500, 80):
        d.ellipse([186, y, 210, y + 24], fill=(120, 80, 45, 255), outline=(80, 50, 25, 255), width=3)
    for x0 in (40, 362):
        d.rounded_rectangle([x0, 320, x0 + 110, 430], 12, fill=p3.shade(base, 0.92), outline=p3.shade(base, 0.7), width=5)
    return im.filter(ImageFilter.SMOOTH)


def tee(base, logo=None):
    im, d = p3.new()
    d.rectangle([0, 0, N, N], fill=p3.shade(base, 1.0))
    d.ellipse([186, -60, 326, 40], fill=p3.shade(base, 0.7))
    if logo:
        d.ellipse([196, 170, 316, 290], outline=logo + (255,), width=12)
        d.line([(220, 260), (292, 200)], fill=logo + (255,), width=12)
    return im


def office(shirt=(225, 228, 235), tie=(130, 30, 40)):
    im, d = p3.new()
    d.rectangle([0, 0, N, N], fill=shirt + (255,))
    d.polygon([(180, 0), (256, 80), (332, 0)], fill=p3.shade(shirt, 0.85))
    d.polygon([(240, 70), (272, 70), (290, 380), (256, 430), (222, 380)], fill=tie + (255,))
    for y in range(120, 500, 70):
        d.ellipse([292, y, 304, y + 12], fill=(240, 240, 240, 255))
    return im


def apron(shirt=(200, 200, 205), cloth=(70, 110, 150)):
    im, d = p3.new()
    d.rectangle([0, 0, N, N], fill=shirt + (255,))
    d.rectangle([110, 90, 402, N], fill=cloth + (255,))
    d.line([(110, 90), (170, 0)], fill=cloth + (255,), width=18)
    d.line([(402, 90), (342, 0)], fill=cloth + (255,), width=18)
    d.rounded_rectangle([190, 300, 322, 380], 8, outline=p3.shade(cloth, 0.6), width=5)
    return im


def fade(im, k=0.62, grey=0.55):
    """Wash the colours out: mix towards grey, darken a little (zombie clothes are old and dirty)."""
    px = im.load()
    for y in range(N):
        for x in range(N):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            l = (r + g + b) / 3
            r, g, b = [int((c * (1 - grey) + l * grey) * k) for c in (r, g, b)]
            px[x, y] = (r, g, b, a)
    return im


def tear(im, seed, rips=5, stains=9, skin=ZSKIN):
    """Jagged rips (skin shows through), dirt and old stains, a ragged hem."""
    rnd = random.Random(seed)
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(stains):
        x, y, r = rnd.randint(20, N - 20), rnd.randint(40, N - 20), rnd.randint(18, 60)
        col = rnd.choice([(70, 55, 40, 90), (60, 60, 55, 80), (90, 30, 30, 70)])
        d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=col)
    for _ in range(rips):
        cx, cy = rnd.randint(60, N - 60), rnd.randint(90, N - 40)
        w, h = rnd.randint(30, 70), rnd.randint(18, 50)
        pts = []
        for k in range(12):
            a = k / 12 * 6.283
            rr = 0.55 + rnd.random() * 0.6
            pts.append((cx + w * rr * __import__("math").cos(a), cy + h * rr * __import__("math").sin(a)))
        d.polygon(pts, fill=skin + (255,))
        d.line(pts + [pts[0]], fill=(40, 38, 36, 200), width=4)
    hem = [(0, N)]                                            # ragged bottom edge shows skin/pants gap
    x = 0
    while x < N:
        hem.append((x, N - rnd.randint(4, 34)))
        x += rnd.randint(18, 40)
    hem.append((N, N))
    d.polygon(hem, fill=(0, 0, 0, 0))
    return im


def patch_flannel():
    """v5 (Harish 2026-12-14 ref 'now'): patchwork plaid - a red check shirt with green and brown check patches sewn on."""
    base = p3.flannel((150, 60, 50))
    rnd = random.Random(21)
    for col, box in (((70, 100, 60), (40, 150, 230, 330)), ((120, 90, 55), (290, 60, 470, 220)), ((90, 70, 110), (250, 330, 440, 470))):
        pt = p3.flannel(col).crop(box)
        base.paste(pt, box[:2])
        d = ImageDraw.Draw(base)
        d.rectangle(box, outline=(30, 26, 22, 255), width=3)
        for k in range(box[0], box[2], 14):                     # stitches
            d.line([(k, box[1] - 4), (k + 6, box[1] + 4)], fill=(210, 200, 180, 255), width=2)
    return base


PRINTS = {
    "s4_cardigan_mom": lambda: mom_cardigan(),
    "s4_cardigan_mom_z": lambda: tear(fade(mom_cardigan(), k=0.82, grey=0.3), 41, rips=3, stains=7),
    "s4_rag_flannel": lambda: tear(fade(patch_flannel(), k=0.8, grey=0.35), 1),
    "s4_rag_tee_blue": lambda: tear(fade(tee((70, 100, 150), logo=(220, 220, 220))), 2),
    "s4_rag_office": lambda: tear(fade(office(), k=0.7, grey=0.4), 3, rips=4),
    "s4_rag_hoodie": lambda: tear(fade(p3.vest_hoodie((90, 95, 100), (60, 75, 90))), 4),
    "s4_rag_apron": lambda: tear(fade(apron()), 5),
    "s4_rag_tee_green": lambda: tear(fade(tee((80, 120, 80))), 6),
    "s4_rag_knit": lambda: tear(fade(p3.rib_knit((140, 120, 90))), 7),
    "s4_rag_coat": lambda: tear(fade(p3.wool_coat((90, 70, 55))), 8),
}


def lift(im, target=185.0):
    """v5 (Harish 2026-12-14 refs): the reference zombies wear LIGHT faded clothes; lift dark rag prints to a light mean."""
    import numpy as np
    a = np.asarray(im.convert("RGBA")).astype(float)
    m = a[..., 3] > 10
    mean = a[..., :3][m].mean()
    if mean < target:
        a[..., :3] = 255 - (255 - a[..., :3]) * (255 - target) / (255 - mean)
    return Image.fromarray(a.clip(0, 255).astype("uint8"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in PRINTS.items():
        im = fn()
        if name.startswith("s4_rag_"):
            im = lift(im, 130.0 if name == "s4_rag_flannel" else 185.0)   # the plaid keeps its pattern
        im.save(OUT / f"{name}.png")
        print("print", name)


if __name__ == "__main__":
    main()
