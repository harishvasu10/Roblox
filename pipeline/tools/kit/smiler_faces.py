"""Short #9 'The Smilers' hunger faces, in the approved round-eye style (round_faces.py):
smiler_w0..w2 = the grin keeps going (wider each step, more teeth), smiler_eyes = eyes only (the mouth is then the
3D band that wraps past the ears, smiler_band.png).  python3 tools/kit/smiler_faces.py"""
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import round_faces as rf
from round_faces import P, bez, stroke, K, BLACK, WHITE

RED = (120, 14, 22, 255)

def grin(d, x0, x1, cy, h, ntooth):
    up = bez((x0, cy - 22), (256, cy - 22 + 0.5 * h), (x1, cy - 22), 80)
    lo = bez((x0, cy - 22), (256, cy - 22 + 2.0 * h), (x1, cy - 22), 80)
    poly = [P(*q) for q in up + lo[::-1]]
    d.polygon(poly, fill=RED)
    layer = Image.new("RGBA", d.im.size if hasattr(d, "im") and False else (rf.S, rf.S), (0, 0, 0, 0)); dt = ImageDraw.Draw(layer)
    mask = Image.new("L", (rf.S, rf.S), 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
    def row(curve, down):                            # pointed teeth hanging from the top lip / standing on the bottom lip
        n = len(curve) - 1
        for i in range(ntooth):
            a, b = curve[int(n * i / ntooth)], curve[int(n * (i + 1) / ntooth)]
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            tip = (mx, my + (h * 0.42 if down else -h * 0.40))
            dt.polygon([P(*a), P(*b), P(*tip)], fill=WHITE)
    row(up, True); row(lo, False)
    d._image.paste(layer, (0, 0), Image.composite(layer, Image.new("RGBA", layer.size), mask).split()[3])
    stroke(d, up, 9); stroke(d, lo, 9)

def make(key):
    im = Image.new("RGBA", (rf.S, rf.S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if key == "smiler_eyes":
        rf.eyes(d, 1.12, (0, 0))
    else:
        rf.eyes(d, 1.0 + 0.06 * int(key[-1]), (0, 0))
        x0, x1, cy, h, n = {"smiler_w0": (150, 362, 330, 70, 9), "smiler_w1": (100, 412, 326, 92, 13),
                            "smiler_w2": (26, 486, 320, 118, 19)}[key]
        grin(d, x0, x1, cy, h, n)
    return im.resize((512, 512), Image.LANCZOS)

def band(w=2048, hgt=256):
    """Mouth strip for the 3D wrap: u = angle across the span, the slit tapers to points at both ends."""
    k = 2; W, H = w * k, hgt * k
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    import math
    n = 200
    top = [(W * i / n, H * (0.50 - 0.28 * math.sin(math.pi * i / n) ** 0.6 - 0.12 * (1 - math.sin(math.pi * i / n)))) for i in range(n + 1)]
    bot = [(W * i / n, H * (0.50 - 0.12 * (1 - math.sin(math.pi * i / n)) + 0.42 * math.sin(math.pi * i / n) ** 0.6)) for i in range(n + 1)]
    d.polygon(top + bot[::-1], fill=RED)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(layer)
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon(top + bot[::-1], fill=255)
    teeth = 34
    for row, sgn in ((top, 1), (bot, -1)):
        for t in range(teeth):
            a, b = row[int(n * t / teeth)], row[int(n * (t + 1) / teeth)]
            hh = abs(bot[int(n * (t + .5) / teeth)][1] - top[int(n * (t + .5) / teeth)][1])
            dt.polygon([a, b, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sgn * hh * 0.40)], fill=WHITE)
    im.paste(layer, (0, 0), Image.composite(layer, Image.new("RGBA", layer.size), mask).split()[3])
    d.line(top, fill=BLACK, width=9 * k); d.line(bot, fill=BLACK, width=9 * k)
    return im.resize((w, hgt), Image.LANCZOS)

if __name__ == "__main__":
    for k_ in ("smiler_w0", "smiler_w1", "smiler_w2", "smiler_eyes"):
        make(k_).save(os.path.join(rf.OUT, f"{k_}.png"))
    band().save(os.path.join(rf.OUT, "smiler_band.png"))
    print("ok")
