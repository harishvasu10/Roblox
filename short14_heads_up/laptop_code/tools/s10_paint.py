"""Pictures drawn with PIL: 64 book backs in one picture, the views behind the tall windows (night with moon, night without, dusk, sunrise). python s10_paint.py <version>"""
import os, random, math, sys, shutil
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageEnhance
V = sys.argv[1]; C = os.path.join(os.environ["LOCALAPPDATA"], r"Roblox\Versions\version-f5b76192db064e09\content\bubbleboy"); R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "bubbleboy")
def save(im, n): f = f"s10_{V}_{n}.png"; im.save(os.path.join(C, f)); shutil.copy2(os.path.join(C, f), R); print(f, im.size)
rd = random.Random(7)
def noise(w, h, cell, s): r = random.Random(s); n = Image.new("L", (max(2, w // cell), max(2, h // cell))); n.putdata([r.randrange(256) for _ in range(n.width * n.height)]); return n.resize((w, h), Image.BICUBIC)
# ---- book backs
S = 2; W = 1024 * S; im = Image.new("RGB", (W, W), (206, 184, 146)); d = ImageDraw.Draw(im)
cols = [(112, 26, 30), (26, 46, 84), (28, 72, 50), (128, 78, 32), (70, 40, 26), (30, 28, 34), (84, 34, 74), (24, 82, 88), (152, 104, 44), (92, 22, 22), (52, 60, 72), (140, 52, 30), (44, 58, 32), (168, 142, 98), (60, 26, 44), (36, 62, 104)]
for i in range(64):
    x0, y0 = (i % 16) * 64 * S, (i // 16) * 240 * S; x1, y1 = x0 + 64 * S - 1, y0 + 240 * S - 1; b = cols[(i * 7 + i // 16 * 3) % 16]; k = rd.uniform(.82, 1.25); b = tuple(int(min(255, q * k)) for q in b); d.rectangle([x0, y0, x1, y1], fill=b); g = rd.choice([(214, 170, 84), (214, 170, 84), (190, 150, 80), (226, 214, 190)]); dk = tuple(int(q * .6) for q in b); lt = tuple(int(min(255, q * 1.35 + 14)) for q in b)
    st = i % 6
    for y in ([.10, .13, .87, .90] if st < 3 else [.18, .36, .64, .82] if st < 5 else [.06, .94]):
        yy = y0 + int(y * 240 * S); d.rectangle([x0, yy, x1, yy + S * rd.choice([2, 3])], fill=g);
        if st in (3, 4): d.rectangle([x0, yy - 5 * S, x1, yy - 2 * S], fill=lt); d.rectangle([x0, yy + 5 * S, x1, yy + 8 * S], fill=dk)
    lab = rd.choice(cols); ty, tz = (.20, .34) if st < 3 else (.42, .58) if st < 5 else (.2, .75)
    if st != 5: d.rectangle([x0 + 5 * S, y0 + ty * 240 * S, x1 - 5 * S, y0 + tz * 240 * S], fill=tuple(int(q * .7) for q in lab), outline=g, width=S)
    for r in range(3 if st != 5 else 1):       # little gold strokes that look like a title
        yy = y0 + (ty + (tz - ty) * (r + .7) / 3.6) * 240 * S; x = x0 + 12 * S
        while x < x1 - 13 * S: w = rd.randint(2, 6) * S; d.rectangle([x, yy, x + w, yy + 4 * S], fill=g); x += w + 3 * S
    if st in (1, 4): cx, cy = (x0 + x1) // 2, y0 + int(.72 * 240 * S) if st == 1 else y0 + int(.27 * 240 * S); q = 9 * S; d.polygon([(cx, cy - q), (cx + q * .7, cy), (cx, cy + q), (cx - q * .7, cy)], outline=g, width=S)
n = ImageChops.add(noise(W, W, 6, 3), noise(W, W, 90, 5), 2); im = ImageChops.multiply(im, Image.merge("RGB", [n.point(lambda v: 200 + v * 55 // 255)] * 3))
sh = Image.new("L", (64 * S, 1)); sh.putdata([int(255 * (.62 + .38 * math.sin(math.pi * (.08 + .84 * x / (64 * S))) ** .7)) for x in range(64 * S)]); row = Image.new("L", (W, W), 255); [row.paste(sh.resize((64 * S, 960 * S)), (k * 64 * S, 0)) for k in range(16)]; im = ImageChops.multiply(im, Image.merge("RGB", [row] * 3)); d = ImageDraw.Draw(im)
for k in range(40): y = 962 * S + rd.randrange(60 * S); q = rd.uniform(.72, 1.05); d.line([0, y, W, y], fill=tuple(int(v * q) for v in (206, 184, 146)), width=S)
save(im.resize((1024, 1024), Image.LANCZOS), "books_c")
# ---- views
def grad(w, h, stops):
    im = Image.new("RGB", (1, 256)); px = []
    for i in range(256):
        t = i / 255
        for (a, c), (b, e) in zip(stops[:-1], stops[1:]):
            if a <= t <= b: k = (t - a) / (b - a); px.append(tuple(int(c[j] + (e[j] - c[j]) * k) for j in range(3))); break
    im.putdata(px); return im.resize((w, h), Image.BICUBIC)
def tree(d, x, y, l, a, w, col, r, n):
    x2, y2 = x + math.sin(a) * l, y - math.cos(a) * l; d.line([x, y, x2, y2], fill=col, width=max(1, int(w)))
    if n: [tree(d, x2, y2, l * r.uniform(.66, .84), a + r.uniform(-.62, .62), w * .68, col, r, n - 1) for _ in range(r.choice([2, 2, 3]))]
def view(name, stops, tint, moon=False, stars=0, sun=False, seed=1, w=768, h=2304):
    r = random.Random(seed); im = grad(w, h, stops); cl = ImageChops.multiply(noise(w, h, 150, seed), noise(w, h, 60, seed + 1)); cl = cl.resize((w, h // 3)).resize((w, h), Image.BICUBIC).point(lambda v: max(0, min(110, (v - 70) * 1.6))); im.paste(Image.new("RGB", (w, h), tint), (0, 0), cl); d = ImageDraw.Draw(im)
    for _ in range(stars): x, y, q = r.randrange(w), r.randrange(int(h * .7)), r.choice([1, 1, 1, 2]); k = r.randint(150, 255); d.ellipse([x - q, y - q, x + q, y + q], fill=(k, k, 255))
    if moon:
        cx, cy, q = int(w * .5), int(h * .40), 128; d.ellipse([cx - q, cy - q, cx + q, cy + q], fill=(236, 238, 246)); m = Image.new("L", (w, h), 0); e = ImageDraw.Draw(m)
        for _ in range(26): a, z, u = r.uniform(0, 6.28), r.uniform(0, q * .8), r.uniform(6, 30); e.ellipse([cx + math.cos(a) * z - u, cy + math.sin(a) * z - u, cx + math.cos(a) * z + u, cy + math.sin(a) * z + u], fill=r.randint(24, 70))
        k = Image.new("L", (w, h), 0); ImageDraw.Draw(k).ellipse([cx - q, cy - q, cx + q, cy + q], fill=255); im.paste(Image.new("RGB", (w, h), (166, 174, 200)), (0, 0), ImageChops.multiply(m.filter(ImageFilter.GaussianBlur(5)), k)); d = ImageDraw.Draw(im)
    if sun: q = 90; cx, cy = int(w * .5), int(h * .70); d.ellipse([cx - q, cy - q, cx + q, cy + q], fill=(255, 238, 190))
    for layer in range(3):
        c = tuple(int(stops[-1][1][j] * (.62 - .22 * layer)) for j in range(3)); y0 = h * (.80 + .06 * layer); d.polygon([(0, h)] + [(x, y0 + 26 * math.sin(x * .008 + layer * 2 + seed) + 10 * math.sin(x * .03)) for x in range(0, w + 9, 8)] + [(w, h)], fill=c)
        for _ in range(3 + layer): x = r.randrange(-40, w + 40); tree(d, x, y0 + 40, h * (.055 + .022 * layer) * r.uniform(.8, 1.2), r.uniform(-.1, .1), 13 + layer * 9, c, r, 7)
    save(im.resize((512, 1536), Image.LANCZOS), name)
N = [(0, (10, 16, 44)), (.45, (24, 42, 94)), (.8, (62, 92, 150)), (1, (40, 58, 100))]
view("view_moon", N, (92, 112, 160), True, 160, seed=3); view("view_nomoon", N, (92, 112, 160), False, 190, seed=8)
view("view_sunrise", [(0, (92, 120, 190)), (.35, (214, 150, 170)), (.62, (255, 178, 120)), (.78, (255, 214, 140)), (1, (150, 90, 90))], (255, 200, 186), seed=8, sun=False)
view("view_dusk", [(0, (24, 26, 70)), (.4, (84, 52, 116)), (.7, (226, 112, 74)), (.8, (250, 160, 84)), (1, (90, 50, 70))], (190, 110, 130), stars=60, seed=5)
