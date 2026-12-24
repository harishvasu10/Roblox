"""Dial pictures 0-5, night window, hero hair glow pictures (PIL). python lm_pics.py"""
import os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
OUT = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy")
S = 512; random.seed(4)
for n in range(6):
    im = Image.new("RGB", (S * 2, S * 2), (13, 13, 15)); d = ImageDraw.Draw(im); c = S
    for r, k in ((500, (30, 29, 30)), (478, (10, 10, 12)), (330, (44, 42, 42)), (316, (8, 8, 9))): d.ellipse((c - r, c - r, c + r, c + r), fill=k)
    for i in range(60):
        a = i * math.pi / 30; r0 = 372 if i % 5 == 0 else 412; d.line((c + math.sin(a) * r0, c - math.cos(a) * r0, c + math.sin(a) * 462, c - math.cos(a) * 462), fill=(196, 192, 184) if i % 5 == 0 else (128, 124, 118), width=12 if i % 5 == 0 else 6)
    f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 520); d.text((c, c + 4), str(n), font=f, fill=(250, 248, 242), anchor="mm")
    im = im.resize((S, S), Image.LANCZOS); g = Image.effect_noise((S, S), 60).filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v < 118 else 0).filter(ImageFilter.GaussianBlur(1)).point(lambda v: int(v * .28)); im = Image.composite(Image.new("RGB", (S, S), (58, 36, 26)), im, g); im.save(f"{OUT}/lm_dial_{n}.png")
# night outside the window: moon, soft clouds, black trees
W, H = 1024, 1024; sky = Image.new("RGB", (1, H)); [sky.putpixel((0, y), (int(9 + 22 * y / H), int(17 + 38 * y / H), int(48 + 62 * y / H))) for y in range(H)]; im = sky.resize((W, H)); mx, my = 600, 250
gl = Image.new("L", (W, H), 0); ImageDraw.Draw(gl).ellipse((mx - 210, my - 210, mx + 210, my + 210), fill=120); im = Image.composite(Image.new("RGB", (W, H), (96, 124, 190)), im, gl.filter(ImageFilter.GaussianBlur(80)))
d = ImageDraw.Draw(im); [d.point((random.randrange(W), random.randrange(500)), fill=(170, 184, 220)) for _ in range(160)]; mo = Image.new("L", (W, H), 0); ImageDraw.Draw(mo).ellipse((mx - 66, my - 66, mx + 66, my + 66), fill=255); tex = Image.effect_noise((64, 64), 70).resize((W, H), Image.BICUBIC).point(lambda v: 190 + v // 5); im = Image.composite(Image.merge("RGB", [tex, tex, tex.point(lambda v: min(255, v + 14))]), im, mo.filter(ImageFilter.GaussianBlur(1.2)))
def pine(x, base, h, col):
    d = ImageDraw.Draw(im); d.rectangle((x - 5, base - h * .3, x + 5, base), fill=col)
    for k in range(26):
        y = base - h + h * k / 26; w = h * .25 * (k + 1) / 26
        for _ in range(9): a = random.uniform(-1, 1); d.polygon([(x, y - h * .03), (x + a * w * 1.15, y + h * .06 + random.uniform(0, h * .03)), (x + a * w * .5, y + h * .012)], fill=col)
for x in range(-20, W + 60, 92): pine(x + random.randint(-26, 26), H, random.randint(420, 700), (13, 21, 44))
for x in range(20, W + 60, 150): pine(x + random.randint(-40, 40), H + 20, random.randint(430, 800), (5, 8, 20))
im.save(f"{OUT}/gym_window1.png")
# hair: black stays black, streaks = Bright Glow ramp
t = Image.open("../assets_raw/hair_hero_tex.png").convert("RGB").resize((1024, 1024), Image.LANCZOS); r, g, b = t.split(); L = ImageChops.lighter(ImageChops.lighter(r, g), b)
def ss(v): x = max(0, min(1, (v / 255 - .12) / .48)); return x * x * (3 - 2 * x)
R = ((.58, .36, .07), (.98, .72, .22), (1., .90, .60))
def ramp(k, c): x = ss(k); a, m, z = R[0][c], R[1][c], R[2][c]; return a + (m - a) * x * 2 if x < .5 else m + (z - m) * (x - .5) * 2
mask = L.point([int(255 * ss(v)) for v in range(256)]); streak = Image.merge("RGB", [L.point([int(255 * ramp(v, c)) for v in range(256)]) for c in range(3)]); base = t.point(lambda v: int(v * .16 + 9))
im = Image.composite(streak, base, mask); im.save(f"{OUT}/hair_hero_glow2.png"); Image.merge("RGB", [mask] * 3).resize((512, 512), Image.LANCZOS).save(f"{OUT}/hair_hero_glow2_mask.png"); a = streak.convert("RGBA"); a.putalpha(mask); a.save(f"{OUT}/hair_hero_glow2_streaks.png")
sh = Image.new("RGB", (1536, 512)); sh.paste(im.resize((512, 512)), (0, 0)); sh.paste(Image.open(f"{OUT}/gym_window1.png").resize((512, 512)), (512, 0)); sh.paste(Image.open(f"{OUT}/lm_dial_5.png"), (1024, 0)); sh.save("../pics.jpg"); print("ok")
