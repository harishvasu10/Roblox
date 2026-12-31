"""Flat pictures of the Old wood classroom: old map, group photos, prints, clock, drawings on old paper, chalkboard, stickers. C:\\Python313\\python.exe hw_pics.py <version letter>"""
import sys, os, random, math, shutil
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageEnhance, ImageOps
V = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); SAFE = os.path.join(HERE, "..", "assets", "bubbleboy"); import eh_build
OUT = eh_build.OUT if hasattr(eh_build, "OUT") else None
if not OUT:
    import glob; OUT = max(glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Roblox\Versions\*\content\bubbleboy")), key=os.path.getmtime)
R = random.Random(5); F = lambda n, s: ImageFont.truetype("C:/Windows/Fonts/" + n, s)
def save(im, n):
    for d in (OUT, SAFE): im.convert("RGB").save(os.path.join(d, f"hw_{V}_{n}.png"))
def noise(w, h, s, blur=0): im = Image.effect_noise((w, h), s); return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def cloud(w, h, f, seed=0): q = Image.effect_noise((max(2, w // f), max(2, h // f)), 90).resize((w, h), Image.BICUBIC); return q
def old(im, k=.5, tint=(226, 200, 150)):
    """yellowed, stained, creased, darker at the rim"""
    w, h = im.size; im = im.convert("RGB"); im = Image.blend(im, ImageChops.multiply(im, Image.new("RGB", (w, h), tint)), k); c = ImageOps.autocontrast(cloud(w, h, 90)).point(lambda v: 205 + v // 5); im = ImageChops.multiply(im, Image.merge("RGB", (c, c, c.point(lambda v: v - 4)))); n = noise(w, h, 14).point(lambda v: min(255, v + 118)); im = ImageChops.multiply(im, Image.merge("RGB", (n, n, n))); m = Image.new("L", (w, h), 150); ImageDraw.Draw(m).rectangle((w * .04, h * .04, w * .96, h * .96), fill=255); m = m.filter(ImageFilter.GaussianBlur(w * .035)); return ImageChops.multiply(im, Image.merge("RGB", (m, m, m)))
# ---- world map: the outlines of our own map picture, new old colours
m = Image.open(os.path.join(SAFE, "hu_a_map.png")).convert("RGB"); w, h = 1024, 540; m = m.resize((w, h), Image.LANCZOS); hsv = m.convert("HSV"); H_, S_, V_ = hsv.split(); land = H_.point(lambda v: 255 if v < 118 else 0); sat = S_.point(lambda v: 255 if v > 40 else 0); land = ImageChops.multiply(land, sat).filter(ImageFilter.MedianFilter(5))
sea = Image.new("RGB", (w, h), (120, 162, 168)); cols = [(206, 178, 110), (190, 146, 98), (164, 172, 108), (214, 190, 140), (180, 160, 120)]; ter = Image.new("RGB", (w, h), cols[0]); d = ImageDraw.Draw(ter); pts = [(R.uniform(0, w), R.uniform(0, h), R.choice(cols)) for _ in range(150)]
small = Image.new("RGB", (w // 4, h // 4)); px = small.load()
for y in range(h // 4):
    for x in range(w // 4): X, Y = x * 4 + 9 * math.sin(y / 5), y * 4 + 9 * math.sin(x / 6); px[x, y] = min(pts, key=lambda p: (p[0] - X) ** 2 + (p[1] - Y) ** 2)[2]
ter = small.resize((w, h), Image.NEAREST).filter(ImageFilter.MedianFilter(5)); e = ter.convert("L").filter(ImageFilter.FIND_EDGES).point(lambda v: 110 if v > 8 else 0); ter.paste((110, 78, 54), mask=e); im = sea.copy(); halo = land.filter(ImageFilter.GaussianBlur(9)).point(lambda v: v // 2); im.paste((176, 204, 198), mask=halo); im.paste(ter, mask=land); im.paste((92, 70, 50), mask=land.filter(ImageFilter.FIND_EDGES).point(lambda v: 200 if v > 60 else 0)); d = ImageDraw.Draw(im)
for k in range(1, 18): d.line((k * w / 18, 0, k * w / 18, h), fill=(140, 164, 158))
for k in range(1, 9): d.line((0, k * h / 9, w, k * h / 9), fill=(140, 164, 158))
im = Image.blend(im, Image.composite(im, im, land), .5); q = Image.new("RGB", (w, 600), (226, 208, 166)); q.paste(im.resize((w - 48, 500), Image.LANCZOS), (24, 68)); d = ImageDraw.Draw(q); d.rectangle((22, 66, w - 24, 568), outline=(96, 70, 46), width=4); d.text((w / 2, 34), "THE WORLD", font=F("georgiab.ttf", 44), fill=(86, 58, 40), anchor="mm")
for _ in range(110): X, Y = R.uniform(60, w - 60), R.uniform(100, 540); d.line((X, Y, X + R.uniform(12, 34), Y), fill=(80, 60, 46), width=2)
q = old(q, .35)
for X in (w * .33, w * .66): d = ImageDraw.Draw(q); d.line((X, 0, X, 600), fill=(150, 128, 96), width=3); d.line((X + 3, 0, X + 3, 600), fill=(226, 212, 180), width=2)
save(q, "map")
# ---- photos: block people in rows in front of the school, sepia
def person(d, x, y, s, t):
    c = lambda v: (v, v, v); d.rounded_rectangle((x - .62 * s, y + .55 * s, x + .62 * s, y + 2.4 * s), .1 * s, fill=c(t)); d.rounded_rectangle((x - 1.0 * s, y + .6 * s, x - .66 * s, y + 2.2 * s), .1 * s, fill=c(max(20, t - 26))); d.rounded_rectangle((x + .66 * s, y + .6 * s, x + 1.0 * s, y + 2.2 * s), .1 * s, fill=c(max(20, t - 26))); f = R.randint(150, 225); d.rounded_rectangle((x - .42 * s, y - .35 * s, x + .42 * s, y + .5 * s), .22 * s, fill=c(f)); hh = R.randint(30, 110); d.pieslice((x - .52 * s, y - .62 * s, x + .52 * s, y + .5 * s), 180, 360, fill=c(hh))
    if R.random() < .4: d.rectangle((x - .52 * s, y - .1 * s, x - .36 * s, y + .75 * s), fill=c(hh)); d.rectangle((x + .36 * s, y - .1 * s, x + .52 * s, y + .75 * s), fill=c(hh))
    d.ellipse((x - .22 * s, y + .0 * s, x - .12 * s, y + .14 * s), fill=c(25)); d.ellipse((x + .12 * s, y + .0 * s, x + .22 * s, y + .14 * s), fill=c(25)); d.arc((x - .18 * s, y + .06 * s, x + .18 * s, y + .34 * s), 20, 160, fill=c(40), width=max(1, int(s * .06)))
def photo(n, w, h, rows, s):
    im = Image.new("RGB", (w, h), (168, 168, 168)); d = ImageDraw.Draw(im); d.rectangle((0, 0, w, h * .62), fill=(188, 188, 188)); d.rectangle((w * .06, h * .10, w * .94, h * .62), fill=(120, 120, 120))
    for k in range(7): x = w * (.11 + k * .118); d.rectangle((x, h * .16, x + w * .07, h * .40), fill=(66, 66, 66)); d.line((x + w * .035, h * .16, x + w * .035, h * .40), fill=(150, 150, 150), width=3)
    d.rectangle((0, h * .62, w, h), fill=(138, 138, 138))
    for r in range(rows):
        k = int(w * .84 / (2.2 * s)) - r % 2
        for i in range(k): person(d, w / 2 + (i - (k - 1) / 2) * 2.2 * s, h * .86 - 2.2 * s - (rows - 1 - r) * 1.5 * s, s, R.choice((40, 60, 84, 110, 150, 190)))
    im = ImageOps.colorize(im.convert("L"), (44, 30, 20), (246, 230, 196), (160, 128, 92)); b = Image.new("RGB", (w, h), (236, 224, 196)); g = int(w * .05); b.paste(im.resize((w - 2 * g, h - 2 * g), Image.LANCZOS), (g, g)); save(old(b, .25), n)
photo("photo0", 768, 548, 4, 24); photo("photo1", 640, 466, 3, 26); photo("photo2", 512, 400, 2, 34); photo("photo3", 400, 512, 1, 60)
# ---- prints: tree, leaf, bird house plan
for n in range(3):
    w, h = 384, 512; im = Image.new("RGB", (w, h), (236, 226, 200)); d = ImageDraw.Draw(im); g1, g2 = ((74, 104, 66), (110, 134, 82)), (92, 66, 46)
    if n == 0:
        d.polygon([(178, 440), (206, 440), (200, 250), (184, 250)], fill=g2)
        for _ in range(240): a, r = R.uniform(0, 6.28), 120 * R.random() ** .5; x, y = 192 + r * math.cos(a), 190 + r * math.sin(a) * 1.05; s = R.uniform(8, 20); d.ellipse((x - s, y - s * .8, x + s, y + s * .8), fill=R.choice((g1[0], g1[1], (90, 118, 72))))
    elif n == 1:
        d.line((192, 450, 192, 90), fill=g2, width=5)
        for k in range(9):
            for s in (1, -1): y = 120 + k * 36; L = 40 + 80 * math.sin((k + 1) / 10 * 3.14); d.polygon([(192, y + 24), (192 + s * L * .5, y - 12), (192 + s * L, y - 26), (192 + s * L * .7, y + 12)], fill=g1[k % 2])
    else:
        for k, (x, y, r) in enumerate(((192, 180, 86), (192, 180, 60), (192, 180, 30))): d.ellipse((x - r, y - r, x + r, y + r), outline=(90, 74, 60), width=3); d.ellipse((x + r - 7, y - 7, x + r + 7, y + 7), fill=((176, 110, 66), (96, 124, 140), (190, 150, 80))[k])
        d.ellipse((178, 166, 206, 194), fill=(210, 160, 70)); [d.line((100, 320 + k * 26, 284 - 30 * (k % 3), 320 + k * 26), fill=(120, 104, 84), width=3) for k in range(5)]
    d.text((w / 2, 478), ("Oak", "Fern", "Planets")[n], font=F("georgiai.ttf", 28), fill=(90, 70, 54), anchor="mm"); save(old(im, .3), f"print{n}")
# ---- clock face 512, cream with black numbers
n = 512; im = Image.new("RGB", (n, n), (240, 228, 198)); d = ImageDraw.Draw(im)
for k in range(60): a = k * math.pi / 30; r0 = 214 if k % 5 else 200; d.line((256 + r0 * math.sin(a), 256 - r0 * math.cos(a), 256 + 230 * math.sin(a), 256 - 230 * math.cos(a)), fill=(38, 34, 32), width=3 if k % 5 else 8)
for k in range(1, 13): a = k * math.pi / 6; d.text((256 + 164 * math.sin(a), 256 - 164 * math.cos(a)), str(k), font=F("georgiab.ttf", 58), fill=(38, 34, 32), anchor="mm")
c = ImageOps.autocontrast(cloud(n, n, 100)).point(lambda v: 222 + v // 8); save(ImageChops.multiply(im, Image.merge("RGB", (c, c, c))), "clock")
q = Image.open(os.path.join(SAFE, f"hw_{V}_clock.png")).convert("RGBA"); m2 = Image.new("L", q.size, 0); ImageDraw.Draw(m2).ellipse((8, 8, 504, 504), fill=255); q.putalpha(m2); [q.save(os.path.join(d_, f"hw_{V}_clockr.png")) for d_ in (OUT, SAFE)]
# ---- cork with a rim, drawings on slightly aged paper
n = 512; im = Image.new("RGB", (n, n), (176, 128, 80)); a = noise(n, n, 60, 1.2).point(lambda v: max(0, min(255, 128 + (v - 128) * 3))); im = Image.composite(im, Image.new("RGB", (n, n), (120, 80, 48)), a.point(lambda v: 90 + v // 2)); dd = noise(n, n, 90, .8).point(lambda v: 255 if v > 168 else 0); im.paste((214, 170, 118), mask=dd); save(im, "cork")
for k in range(8):
    p = os.path.join(SAFE, f"hu_a_art{k}.png"); q = Image.open(p).convert("RGB"); q = ImageEnhance.Color(q).enhance(.72); save(old(q.resize((384, 384), Image.LANCZOS), .22), f"art{k}")
# ---- green chalkboard 2:1: old wiped chalk, sums, and the name of the game
w, h = 1536, 576; im = Image.new("RGB", (w, h), (46, 74, 60)); c = ImageOps.autocontrast(cloud(w, h, 160)).point(lambda v: 200 + v // 5); im = ImageChops.multiply(im, Image.merge("RGB", (c, c, c))); lay = Image.new("L", (w, h), 0); d = ImageDraw.Draw(lay)
for _ in range(46): x, y, L = R.uniform(-60, w), R.uniform(10, h - 40), R.uniform(120, 420); s = Image.new("L", (w, h), 0);
g = Image.new("L", (w, h), 0); d2 = ImageDraw.Draw(g)
for _ in range(60): x, y, L, t = R.uniform(-60, w), R.uniform(0, h), R.uniform(120, 420), R.uniform(-60, 60); d2.line((x, y, x + L, y + t), fill=R.randint(16, 42), width=R.randint(16, 44))
g = g.filter(ImageFilter.GaussianBlur(9)); ft = lambda s: F("segoeprb.ttf", s)
for t, x, y, s, v in (("7 + 8 = 15", 70, 60, 46, 70), ("Monday", 1290, 40, 46, 95), ("a  b  c  d  e", 70, 470, 48, 60), ("12 - 5 = 7", 1210, 470, 46, 66), ("read page 14", 1130, 400, 34, 50)): d.text((x, y), t, font=ft(s), fill=v)
ghost = lay.filter(ImageFilter.GaussianBlur(3)); lay = Image.new("L", (w, h), 0); d = ImageDraw.Draw(lay); d.text((w / 2, 200), "Heads Up,", font=ft(118), fill=225, anchor="mm"); d.text((w / 2, 345), "Seven Up", font=ft(118), fill=225, anchor="mm"); d.line((470, 440, 1070, 428), fill=200, width=9)
gr = noise(w, h, 80, 1.1).point(lambda v: max(110, min(255, (v - 60) * 3))); lay = ImageChops.multiply(lay.filter(ImageFilter.GaussianBlur(.8)), gr)
empty = im.copy(); empty.paste((206, 216, 206), mask=ImageChops.add(g, ghost)); save(empty, "board0"); full = empty.copy(); full.paste((240, 242, 232), mask=lay); save(full, "board1")
# ---- stickers on the front of the desks (transparent picture would need alpha: kept as RGBA)
def sticker(n, draw): im = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im); draw(d); ho = noise(256, 256, 120, 2.2).point(lambda v: 0 if v > 146 else 255); al = ImageChops.multiply(im.split()[3], ho); im.putalpha(al.point(lambda v: int(v * .86))); [im.save(os.path.join(q, f"hw_{V}_stick{n}.png")) for q in (OUT, SAFE)]
star = lambda cx, cy, r: [(cx + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5), cy - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5)) for k in range(10)]
sticker(0, lambda d: (d.ellipse((20, 20, 236, 236), fill=(120, 150, 150)), d.polygon(star(128, 128, 88), fill=(226, 204, 150)))); sticker(1, lambda d: (d.rounded_rectangle((14, 60, 242, 196), 24, fill=(196, 150, 84)), d.ellipse((60, 90, 110, 140), fill=(90, 66, 50)), d.ellipse((146, 90, 196, 140), fill=(90, 66, 50)), d.arc((80, 100, 176, 180), 10, 170, fill=(90, 66, 50), width=10))); sticker(2, lambda d: (d.polygon([(128, 14), (238, 226), (18, 226)], fill=(104, 128, 96)), d.ellipse((92, 120, 164, 192), fill=(222, 206, 160))))
# ---- one long crack in the plaster, clear background
for n in range(2):
    im = Image.new("RGBA", (1024, 480), (120, 98, 72, 0)); d = ImageDraw.Draw(im); rr = random.Random(20 + n)
    def crack(x, y, a, L, w):
        while L > 0 and 10 < x < 1014 and 10 < y < 470:
            s = rr.uniform(8, 26); a += rr.uniform(-.5, .5); a = max(-.9, min(.9, a)); X, Y = x + s * math.cos(a), y + s * math.sin(a); d.line((x, y, X, Y), fill=(112, 90, 64, 190), width=max(1, int(w))); d.line((x + 1, y + w, X + 1, Y + w), fill=(250, 242, 220, 90), width=1)
            if rr.random() < .05 and w > 1.6: crack(X, Y, a + rr.choice((-.8, .8)), L * .3, w * .6)
            x, y, L = X, Y, L - s; w = max(1, w * .985)
    crack(20, 90 if n == 0 else 380, .35 if n == 0 else -.35, 1000, 4); im = im.filter(ImageFilter.GaussianBlur(.6)); [im.save(os.path.join(q, f"hw_{V}_crack{n}.png")) for q in (OUT, SAFE)]
# ---- the side glance to the other side
q = Image.open(os.path.join(OUT, "aw_face_side.png")); [ImageOps.mirror(q).save(os.path.join(d_, "hw_face_side_r.png")) for d_ in (OUT, SAFE)]
print("done pics", OUT)
