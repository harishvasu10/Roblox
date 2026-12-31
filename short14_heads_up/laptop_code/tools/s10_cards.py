"""Hand-made pictures: cards, blackboard, poster, badge, Dad as a drawing. python s10_cards.py <version letter>  -> s10_<v>_pic_<name>.png in Studio's folder + safety copy"""
import sys, os, math, random, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = sys.argv[1]; C = os.path.join(os.environ["LOCALAPPDATA"], r"Roblox\Versions\version-f5b76192db064e09\content\bubbleboy"); R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); F = "C:/Windows/Fonts/"
def save(im, n): f = f"s10_{V}_pic_{n}.png"; im.save(os.path.join(C, f)); shutil.copy2(os.path.join(C, f), os.path.join(R, "assets", "bubbleboy")); im.convert("RGB").resize((im.width // 2, im.height // 2)).save(os.path.join(R, "peek", f"pic_{n}.jpg")); print(f, im.size)
os.makedirs(os.path.join(R, "peek"), exist_ok=True); rnd = random.Random(4)
def stroke(im, pts, w, col, grain=.30, jit=1.6):
    """a crayon or chalk line: many short wobbling dabs with holes in them"""
    d = ImageDraw.Draw(im)
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 1.6))
        for i in range(n):
            t = i / n; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            for _ in range(int(w * .8)):
                a, q = rnd.uniform(0, 6.283), w / 2 * math.sqrt(rnd.random())
                if rnd.random() > grain: px, py = x + math.cos(a) * q + rnd.uniform(-jit, jit) * .4, y + math.sin(a) * q; r = rnd.uniform(1.0, 2.2); k = rnd.uniform(.88, 1.08); d.ellipse((px - r, py - r, px + r, py + r), fill=tuple(min(255, int(c * k)) for c in col) + (255,))
LET = {"S": [[(.86, .18), (.62, .03), (.30, .06), (.14, .24), (.26, .42), (.66, .54), (.86, .72), (.72, .93), (.38, .98), (.12, .82)]], "L": [[(.20, .02), (.20, .96), (.84, .96)]], "A": [[(.06, .98), (.48, .02), (.92, .98)], [(.24, .64), (.76, .64)]], "P": [[(.18, .98), (.18, .03), (.62, .04), (.84, .24), (.66, .48), (.18, .52)]], "D": [[(.18, .03), (.18, .97), (.56, .92), (.86, .56), (.72, .18), (.18, .03)]], "T": [[(.05, .05), (.95, .05)], [(.5, .05), (.5, .98)]], "C": [[(.86, .20), (.58, .03), (.24, .16), (.12, .52), (.26, .84), (.60, .97), (.88, .80)]]}
def letter(im, ch, x, y, w, h, th, col, **k):
    for s in LET[ch]: stroke(im, [(x + a * w + rnd.uniform(-3, 3), y + b * h + rnd.uniform(-3, 3)) for a, b in s], th, col, **k)
def heart(im, cx, cy, s, col, th=22):
    P = [(cx + s * 16 * math.sin(t) ** 3 / 17, cy - s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17) for t in [i / 40 * 6.283 for i in range(41)]]; stroke(im, P, th, col)
    for k in range(-9, 10):
        y = cy + k * s * .09; w = []
        for (x0, y0), (x1, y1) in zip(P[:-1], P[1:]):
            if (y0 > y) != (y1 > y): w.append(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
        w.sort(); [stroke(im, [(a + 3, y), (b - 3, y - 4)], th * .7, col, .45) for a, b in zip(w[::2], w[1::2]) if b - a > 8]
def card(name, word, cols, base=(250, 240, 214)):
    im = Image.new("RGBA", (1024, 640), base + (255,)); n = len(word); w = 1024 / (n + .5)
    for i, ch in enumerate(word): letter(im, ch, w * .32 + i * w * 1.02, 120 + (i % 2) * 14, w * .78, 380, 40, cols[i % len(cols)], grain=.16)
    save(im, name)
BL, RD, GR, OR = (30, 74, 190), (206, 30, 40), (24, 130, 62), (226, 110, 10)
card("slap", "SLAP", [BL, RD, GR, OR]); card("pals", "PALS", [OR, GR, RD, BL]); card("blank", "", [BL]); im = Image.new("RGBA", (1024, 640), (250, 240, 214, 255))
for i, ch in enumerate("DAD"): letter(im, ch, 60 + i * 325, 90 + (i % 2) * 10, 250, 330, 44, [BL, RD, BL][i], grain=.16)
heart(im, 512, 540, 62, RD, 14); save(im, "dad")
im = Image.new("RGBA", (512, 640), (204, 34, 42, 255)); heart(im, 256, 300, 160, (255, 226, 120), 24); save(im, "front"); im = Image.new("RGBA", (512, 640), (44, 104, 196, 255)); heart(im, 256, 300, 160, (255, 226, 120), 24); save(im, "front2")
# blackboard: TAC and a cat
im = Image.new("RGBA", (1024, 512), (32, 66, 54, 255)); d = ImageDraw.Draw(im)
for _ in range(160): x, y = rnd.uniform(0, 1024), rnd.uniform(0, 512); q = rnd.uniform(30, 120); e = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(e).ellipse((x - q, y - q * .3, x + q, y + q * .3), fill=(150, 180, 168, 5)); im = Image.alpha_composite(im, e)
W = (246, 246, 238)
for i, ch in enumerate("TAC"): letter(im, ch, 60 + i * 172, 110, 142, 260, 26, W)
cx, cy = 800, 250; circ = lambda x, y, r, a0=0, a1=6.283: [(x + math.sin(a0 + (a1 - a0) * i / 24) * r, y + math.cos(a0 + (a1 - a0) * i / 24) * r) for i in range(25)]
for p in (circ(cx, cy, 92), [(cx - 86, cy - 36), (cx - 84, cy - 140), (cx - 28, cy - 88)], [(cx + 86, cy - 36), (cx + 84, cy - 140), (cx + 28, cy - 88)], circ(cx - 34, cy - 14, 13), circ(cx + 34, cy - 14, 13), [(cx - 12, cy + 20), (cx + 12, cy + 20), (cx, cy + 34), (cx - 12, cy + 20)], [(cx, cy + 34), (cx - 24, cy + 52)], [(cx, cy + 34), (cx + 24, cy + 52)], *[[(cx + s * 40, cy + 24 + k * 13), (cx + s * 128, cy + 10 + k * 24)] for s in (-1, 1) for k in (0, 1)], circ(cx, cy + 175, 78, 1.2, 5.1), [(cx + 74, cy + 190), (cx + 140, cy + 160), (cx + 130, cy + 90)]): stroke(im, p, 11, W)
save(im, "board")
# poster with the red sign (its word is made of real letters in the film), small badge
im = Image.new("RGBA", (512, 640), (248, 238, 210, 255)); d = ImageDraw.Draw(im); P = [(256 + 214 * math.sin(math.pi / 8 + i * math.pi / 4), 262 + 214 * math.cos(math.pi / 8 + i * math.pi / 4)) for i in range(8)]; d.polygon(P, fill=(250, 250, 246, 255)); P = [(256 + 196 * math.sin(math.pi / 8 + i * math.pi / 4), 262 + 196 * math.cos(math.pi / 8 + i * math.pi / 4)) for i in range(8)]; d.polygon(P, fill=(204, 34, 40, 255)); f = ImageFont.truetype(F + "ariblk.ttf", 40); d.text((256, 560), "LOOK BOTH WAYS", font=f, fill=(40, 44, 60, 255), anchor="mm"); save(im, "stopsign")
im = Image.new("RGBA", (512, 200), (250, 246, 230, 255)); d = ImageDraw.Draw(im); d.rectangle((6, 6, 505, 193), outline=(170, 30, 38, 255), width=12); d.text((256, 98), "SPELLER", font=ImageFont.truetype(F + "ariblk.ttf", 92), fill=(28, 28, 34, 255), anchor="mm"); save(im, "badge")
im = Image.new("RGBA", (1024, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.text((512, 100), "LIBRARY", font=ImageFont.truetype(F + "timesbd.ttf", 176), fill=(48, 40, 38, 255), anchor="mm"); save(im, "libsign")
