"""night sky (stars, moon, glow at the horizon) as six skybox faces + the show stage behind the host. Our own pictures, local only."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops
O = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy") + "/"; rnd = random.Random(5); N = 256; S = 1024
def ray(face, u, v): return {"Ft": (u, -v, -1), "Bk": (-u, -v, 1), "Lf": (-1, -v, -u), "Rt": (1, -v, u), "Up": (u, 1, v), "Dn": (u, -1, -v)}[face]
top, mid, hor = (9, 14, 38), (24, 36, 84), (74, 84, 142)
def col(el): # elevation -1..1
    e = max(0, el); k = min(1, e / .5) ** .6; a = [h + (m - h) * min(1, k * 1.7) for h, m in zip(hor, mid)]; j = max(0, k - .45) / .55; return tuple(int(x + (t - x) * j) for x, t in zip(a, top))
for f in ("Ft", "Bk", "Lf", "Rt", "Up", "Dn"):
    im = Image.new("RGB", (N, N)); p = im.load()
    for y in range(N):
        for x in range(N): d = ray(f, (x + .5) / N * 2 - 1, (y + .5) / N * 2 - 1); p[x, y] = col(d[1] / math.sqrt(sum(q * q for q in d)))
    im = im.resize((S, S), Image.BICUBIC); d = ImageDraw.Draw(im)
    if f != "Dn":
        for _ in range(420):
            x, y = rnd.uniform(0, S), rnd.uniform(0, S if f == "Up" else S * .5); r = rnd.choice([.8, .8, 1, 1.2, 1.7]); b = rnd.randint(130, 255); d.ellipse((x - r, y - r, x + r, y + r), fill=(b, b, 255 if b > 200 else b + 30))
    if f in ("Ft", "Bk"):
        cx, cy, R = S * .43, S * .345, 27; g = Image.new("L", (S, S), 0); q = ImageDraw.Draw(g); q.ellipse((cx - 80, cy - 80, cx + 80, cy + 80), fill=70); g = g.filter(ImageFilter.GaussianBlur(48)); im.paste((150, 170, 230), (0, 0), g)
        m = Image.new("L", (S * 2, S * 2), 0); ImageDraw.Draw(m).ellipse([2 * v for v in (cx - R, cy - R, cx + R, cy + R)], fill=255); m = m.resize((S, S), Image.LANCZOS); t = Image.new("RGB", (S, S), (196, 196, 184)); q = ImageDraw.Draw(t)
        for a, b, r in ((-14, -10, 9), (10, 6, 12), (-6, 16, 7), (16, -16, 5), (-22, 6, 5), (2, -22, 4)): q.ellipse((cx + a - r, cy + b - r, cx + a + r, cy + b + r), fill=(168, 168, 158))
        im.paste(t.filter(ImageFilter.GaussianBlur(2)), (0, 0), m)
    im.save(O + f"night_{f}.png")
# ---- show stage: sunburst, spot beams, curtains, lamp border (33 x 25)
W, H = 1320, 1000; im = Image.new("RGB", (W, H), (58, 30, 112)); d = ImageDraw.Draw(im); c = (W / 2, H * .62)
for i in range(32):
    if i % 2: a, b = i / 32 * 2 * math.pi, (i + 1) / 32 * 2 * math.pi; d.polygon([c, (c[0] + 1500 * math.cos(a), c[1] + 1500 * math.sin(a)), (c[0] + 1500 * math.cos(b), c[1] + 1500 * math.sin(b))], fill=(76, 42, 140))
g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse((c[0] - 330, c[1] - 330, c[0] + 330, c[1] + 330), fill=170); im.paste((214, 104, 190), (0, 0), g.filter(ImageFilter.GaussianBlur(130)))
for x, t in ((300, 520), (620, 700), (1020, 800), (700, 560)): g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).polygon([(x - 14, 0), (x + 14, 0), (t + 120, H), (t - 120, H)], fill=60); im.paste((255, 236, 210), (0, 0), g.filter(ImageFilter.GaussianBlur(16)))
d = ImageDraw.Draw(im)
for s in (0, 1): # curtains
    for i in range(9): x = i * 26; w = 26; k = .62 + .38 * math.sin(i * 1.9) ** 2; X = x if s == 0 else W - x - w; d.rectangle((X, 0, X + w, H), fill=(int(150 * k), int(26 * k), int(58 * k)))
for i in range(14): x = i * W / 13; d.pieslice((x - 74, -96, x + 74, 96), 0, 180, fill=(168, 32, 64) if i % 2 else (134, 24, 52))
d.line((0, 6, W, 6), fill=(232, 190, 96), width=12)
gl = Image.new("L", (W, H), 0); q = ImageDraw.Draw(gl); P = [(x, 118) for x in range(290, W - 260, 62)]
for x, y in P: q.ellipse((x - 20, y - 20, x + 20, y + 20), fill=190)
im.paste((255, 206, 120), (0, 0), gl.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im); [d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 244, 208)) for x, y in P]
im.filter(ImageFilter.GaussianBlur(1)).save(O + "stage.png"); a = Image.new("RGB", (1700, 512)); a.paste(Image.open(O + "night_Ft.png").resize((512, 512)), (0, 0)); a.paste(Image.open(O + "night_Up.png").resize((512, 512)), (512, 0)); a.paste(im.resize((676, 512)), (1024, 0)); a.save("../sky_look.jpg")
