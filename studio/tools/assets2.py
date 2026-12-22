"""Extra pictures for the full film: windows, bubble, cracks, lava, posters, paintings, more faces."""
import os, math, random, re
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont
OUT = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy")
def save(im, n): im.save(os.path.join(OUT, n + ".png"))
def grad(w, h, a, b): im = Image.new("RGB", (1, h)); [im.putpixel((0, y), tuple(int(p + (q - p) * y / (h - 1)) for p, q in zip(a, b))) for y in range(h)]; return im.resize((w, h))
# windows: a room behind the glass with curtains
def window(name, wall0, wall1, curtain, lamp, glare):
    S = 384; im = grad(S, S, wall0, wall1).convert("RGB"); d = ImageDraw.Draw(im)
    if lamp:
        g = Image.new("L", (S, S), 0); ImageDraw.Draw(g).ellipse((150, 90, 350, 290), fill=200); g = g.filter(ImageFilter.GaussianBlur(50)); im.paste((255, 238, 190), (0, 0), g); d = ImageDraw.Draw(im)
        d.polygon([(222, 150), (282, 150), (300, 205), (204, 205)], fill=(255, 244, 214)); d.rectangle((248, 205, 256, 300), fill=(96, 62, 40))
    d.rectangle((60, 120, 140, 190), fill=tuple(int(c * .7) for c in wall1)); d.rectangle((68, 128, 132, 182), fill=tuple(int(c * .9) for c in wall0)); d.rectangle((0, 300, S, S), fill=tuple(int(c * .55) for c in wall1))
    for s in (0, 1):
        for i in range(7):
            x0 = i * 16; c = tuple(int(v * (.78 + .22 * (i % 2))) for v in curtain); q = [(x0, 0), (x0 + 16, 0), (x0 * .8 + 13, S), (x0 * .8, S)]
            if s: q = [(S - x, y) for x, y in q]
            d.polygon(q, fill=c)
    d.rectangle((0, 0, S, 34), fill=tuple(int(v * .85) for v in curtain))
    if glare: o = Image.new("L", (S, S), 0); q = ImageDraw.Draw(o); q.polygon([(60, S), (230, 0), (300, 0), (130, S)], fill=glare); q.polygon([(190, S), (350, 0), (372, 0), (212, S)], fill=glare); im.paste((225, 240, 252), (0, 0), o)
    save(im, name)
window("win_lit", (250, 206, 140), (226, 164, 100), (236, 214, 184), True, 0); window("win_day", (92, 116, 136), (60, 78, 96), (206, 212, 214), False, 70)
# bubble
S = 512; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); p = im.load()
for y in range(S):
    for x in range(S):
        dx, dy = (x - 255.5) / 250, (y - 255.5) / 250; r = math.hypot(dx, dy)
        if r > 1: continue
        a = math.atan2(dy, dx); h = a * 1.5 + r * 6; c = [int(200 + 55 * math.sin(h + k)) for k in (0, 2.1, 4.2)]; e = r ** 7; al = 22 + 205 * e
        if r > .985: al *= (1 - r) / .015
        p[x, y] = (*c, int(al))
hl = Image.new("RGBA", (S, S), (255, 255, 255, 0)); d = ImageDraw.Draw(hl); d.ellipse((110, 82, 215, 150), fill=(255, 255, 255, 235)); d.ellipse((92, 158, 122, 190), fill=(255, 255, 255, 215)); d.arc((60, 60, 452, 452), 20, 75, fill=(255, 255, 255, 170), width=12)
hl = hl.rotate(12).filter(ImageFilter.GaussianBlur(3)); im = Image.alpha_composite(im, hl); save(im, "bubble")
# cracks
random.seed(4); im = Image.new("RGBA", (S, S), (255, 255, 255, 0)); d = ImageDraw.Draw(im); cx, cy = 270, 240; rays = []
for i in range(13):
    a = i / 13 * 2 * math.pi + random.uniform(-.15, .15); x, y, L = cx, cy, [(cx, cy)]
    for k in range(7): a += random.uniform(-.28, .28); x += math.cos(a) * 52; y += math.sin(a) * 52; L.append((x, y))
    rays.append(L); d.line(L, fill=(20, 24, 34, 255), width=9); d.line(L, fill=(255, 255, 255, 255), width=4)
for k in (1, 2, 4):
    for i in range(13): d.line([rays[i][k], rays[(i + 1) % 13][k]], fill=(255, 255, 255, 235), width=4)
save(im, "crack")
# lava (tiles)
random.seed(9); N = 256; P = [(random.random() * N, random.random() * N) for _ in range(20)]; im = Image.new("RGB", (N, N)); p = im.load()
for y in range(N):
    for x in range(N):
        ds = sorted((min(abs(x - a), N - abs(x - a)) ** 2 + min(abs(y - b), N - abs(y - b)) ** 2) ** .5 for a, b in P)[:2]; g = max(0, 1 - (ds[1] - ds[0]) / 17); k = g ** 1.3
        p[x, y] = (int(120 + 135 * k), int(26 + 190 * k ** 1.5), int(10 + 70 * k ** 3))
save(im.resize((1024, 1024), Image.BICUBIC), "lava")
# floor checks, wallpaper, rug
im = Image.new("RGB", (256, 256), (226, 224, 214)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 127, 127), fill=(150, 176, 182)); d.rectangle((128, 128, 255, 255), fill=(150, 176, 182)); save(im, "checks")
im = Image.new("RGBA", (256, 256), (255, 255, 255, 0)); d = ImageDraw.Draw(im); [d.rectangle((x, 0, x + 31, 256), fill=(255, 255, 255, 55)) for x in (0, 64, 128, 192)]
for x, y in ((48, 40), (112, 168), (176, 40), (240, 168)): d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 255, 255, 130)); d.ellipse((x - 5, y + 9, x + 5, y + 30), fill=(120, 150, 120, 110))
save(im, "wallpaper")
im = Image.new("RGBA", (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i, c in enumerate(((52, 96, 128), (240, 226, 196), (208, 98, 84), (240, 226, 196), (74, 132, 140), (244, 206, 120))): d.ellipse((i * 38, i * 38, 511 - i * 38, 511 - i * 38), fill=c)
save(im, "rug")
F = lambda s, n="impact": ImageFont.truetype(f"C:/Windows/Fonts/{n}.ttf", s)
def poster(name, bg, txt, col, art):
    im = Image.new("RGB", (384, 512), bg); d = ImageDraw.Draw(im); art(d); f = F(64); w = d.textbbox((0, 0), txt, font=f)[2]; d.text((192 - w / 2, 420), txt, font=f, fill=col); d.rectangle((0, 0, 383, 511), outline=(250, 250, 245), width=12); save(im, name)
def star(d, cx, cy, r, c): d.polygon([(cx + (r if i % 2 == 0 else r * .43) * math.sin(i * math.pi / 5), cy - (r if i % 2 == 0 else r * .43) * math.cos(i * math.pi / 5)) for i in range(10)], fill=c)
poster("poster1", (40, 56, 104), "SPACE", (255, 226, 120), lambda d: (d.ellipse((92, 120, 292, 320), fill=(232, 140, 90)), d.ellipse((40, 196, 344, 250), outline=(250, 220, 170), width=14), [star(d, x, y, 14, (255, 255, 255)) for x, y in ((60, 70), (320, 90), (300, 370), (70, 360))]))
poster("poster2", (208, 70, 66), "GO TEAM", (255, 255, 255), lambda d: star(d, 192, 230, 150, (255, 214, 90)))
poster("poster3", (70, 150, 120), "READ", (255, 255, 255), lambda d: (d.polygon([(60, 170), (188, 210), (188, 380), (60, 340)], fill=(250, 246, 230)), d.polygon([(324, 170), (196, 210), (196, 380), (324, 340)], fill=(250, 246, 230)), star(d, 192, 110, 44, (255, 226, 120))))
im = grad(512, 384, (150, 200, 236), (236, 226, 200)); d = ImageDraw.Draw(im); d.polygon([(0, 300), (140, 120), (260, 270), (370, 160), (512, 300), (512, 384), (0, 384)], fill=(92, 120, 130)); d.rectangle((0, 296, 512, 384), fill=(98, 146, 90)); d.ellipse((380, 40, 440, 100), fill=(255, 236, 170)); save(im, "painting")
im = grad(512, 512, (18, 24, 62), (70, 74, 130)); d = ImageDraw.Draw(im); random.seed(2); [d.ellipse((x, y, x + r, y + r), fill=(255, 255, 240)) for x, y, r in ((random.randrange(500), random.randrange(420), random.choice((3, 4, 6))) for _ in range(70))]; d.ellipse((340, 60, 430, 150), fill=(250, 246, 222)); d.ellipse((318, 50, 404, 136), fill=(26, 32, 74)); save(im, "nightwin")
# more faces, same drawing code
src = open("make_assets.py", encoding="utf-8-sig").read(); a = src.index("K = 1024; BLK"); b = src.index('face("smile")')
def save_(im, n): im.save(os.path.join(OUT, n))
ns = {"Image": Image, "ImageDraw": ImageDraw, "ImageFilter": ImageFilter, "ImageChops": ImageChops, "math": math, "save": save_}; exec(src[a:b], ns); face = ns["face"]
face("evil", brow=(24, -2), mouth="smirk"); face("sure", brow=(16, 0), mouth="smile"); face("sad", eye=1.05, look=(0, .3), brow=(-26, 8), mouth="sad"); face("shy", look=(.6, .3), brow=(-14, 6), mouth="wavy")
face("hosthappy", closed="happy", mouth="biggrin"); face("hostyell", eye=1.15, pupil=.45, brow=(34, -10), mouth="yell"); face("hiccup", eye=1.25, pupil=.7, brow=(0, 30), mouth="smallo")
print(len(os.listdir(OUT)))
