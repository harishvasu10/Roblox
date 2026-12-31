"""24 painted paper hands with names for the hallway wall: hw_h_hand00.png ... + strip of chalk pictures for the gate wall. Only PIL. Puts them in Studio's picture folder and a safety copy in assets/bubbleboy"""
import os, glob, math, random, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = "SHORT14_FOLDER/"; OUT = max(glob.glob(os.environ["LOCALAPPDATA"] + "/Roblox/Versions/*/content/bubbleboy"), key=os.path.getmtime) + "/"
N = "Lily Ben Mia Sam Zoe Max Ava Me Ella Jake Ruby Omar Nina Theo Ivy Kai Rosa Penny Maya Tom Leo Noah Finn Hugo".split(); assert len(set(N)) == 24
C = [(196, 48, 44), (44, 92, 168), (72, 138, 62), (222, 160, 40), (126, 78, 150), (208, 104, 46), (38, 134, 140), (176, 62, 104)]; F = ImageFont.truetype("C:/Windows/Fonts/segoeprb.ttf", 74)
for k, n in enumerate(N):
    r = random.Random(k + 3); W, H = 384, 448; im = Image.new("RGB", (W * 2, H * 2), (244, 238, 222)); c = C[(k * 5 + k // 6) % 8]; m = Image.new("L", im.size, 0); d = ImageDraw.Draw(m); cx, cy = W, 520; g = 1 if r.random() < .5 else -1; tilt = r.uniform(-7, 7)
    d.ellipse((cx - 118, cy - 130, cx + 118, cy + 130), fill=255)
    for i, (a, l, w) in enumerate([(-27, 300, 56), (-9, 352, 60), (8, 340, 58), (26, 280, 50), (-66, 262, 62)]):
        a = math.radians(a * g + tilt + r.uniform(-3, 3)); x, y = cx + math.sin(a) * l, cy - math.cos(a) * l; x0, y0 = cx + math.sin(a) * 60, cy - math.cos(a) * 60; d.line((x0, y0, x, y), fill=255, width=w); d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(5)).point(lambda v: 255 if v > 120 else 0).filter(ImageFilter.GaussianBlur(1.5)); no = Image.effect_noise((W // 6, H // 6), 90).resize(im.size, Image.BICUBIC); col = Image.composite(Image.new("RGB", im.size, c), Image.new("RGB", im.size, tuple(int(v * .84 + 30) for v in c)), no.point(lambda v: 255 if v > 112 else 60)); im.paste(col, (0, 0), m)
    d = ImageDraw.Draw(im); d.text((W, 800), n, font=ImageFont.truetype("C:/Windows/Fonts/segoeprb.ttf", 118), fill=(44, 40, 48), anchor="mm"); d.rectangle((0, 0, W * 2 - 1, H * 2 - 1), outline=(206, 194, 168), width=8); im = im.resize((W, H), Image.LANCZOS); f = f"hw_h_hand{k:02d}.png"; im.save(OUT + f); shutil.copy2(OUT + f, R + "assets/bubbleboy/" + f)
# chalk pictures on the brick of the gate: a kid with two eyes / the same kid asleep; white lines on nothing
def chalk(name, draw, size=(640, 640)):
    m = Image.new("L", size, 0); draw(ImageDraw.Draw(m)); no = Image.effect_noise(size, 120).point(lambda v: 255 if v > 96 else 70); im = Image.new("RGBA", size, (246, 244, 236, 0)); a = Image.composite(m, Image.new("L", size, 0), no); im.putalpha(a); im.save(OUT + name); shutil.copy2(OUT + name, R + "assets/bubbleboy/" + name)
def kid(eyes):
    def f(d):
        w = 14; d.ellipse((190, 60, 450, 310), outline=255, width=w); d.line((320, 310, 320, 480), fill=255, width=w); d.line((320, 480, 240, 610), fill=255, width=w); d.line((320, 480, 400, 610), fill=255, width=w); d.line((320, 360, 200, 440), fill=255, width=w); d.line((320, 360, 440, 300), fill=255, width=w); d.line((440, 300, 440, 230), fill=255, width=20)
        for x in (265, 375):
            if eyes: d.ellipse((x - 30, 140, x + 30, 200), outline=255, width=12); d.ellipse((x - 9, 161, x + 9, 179), fill=255)
            else: d.arc((x - 32, 130, x + 32, 190), 10, 170, fill=255, width=12)
        d.arc((260, 180, 380, 270), 20, 160, fill=255, width=12) if not eyes else d.ellipse((295, 230, 345, 280), outline=255, width=12)
    return f
chalk("hw_h_chalk0.png", kid(True)); chalk("hw_h_chalk1.png", kid(False))
S = Image.new("RGB", (6 * 192, 4 * 224)); [S.paste(Image.open(OUT + f"hw_h_hand{k:02d}.png").resize((192, 224)), (k % 6 * 192, k // 6 * 224)) for k in range(24)]; S.save(R + "look/hands.jpg", quality=88); print("24 hands,", OUT)
