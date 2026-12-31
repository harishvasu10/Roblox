"""Drawn pictures of "Winner Pays" (ordinary Python with PIL): python s12_pics.py [q1]   handprint, snail medal, hearts, flowers, bingo card, tinted skies ..."""
import sys, os, math, random, shutil
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
V = sys.argv[1] if len(sys.argv) > 1 else "q1"; P = f"s12_{V}_"; R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f5b76192db064e09", "content", "bubbleboy") + "/"; SAFE = R + "/assets/bubbleboy/"; F = lambda s, n="ariblk.ttf": ImageFont.truetype("C:/Windows/Fonts/" + n, s)
def save(im, n): im.save(OUT + P + n + ".png"); shutil.copy2(OUT + P + n + ".png", SAFE + P + n + ".png"); print(n, im.size)
def thick(d, L, w0, w1, col):
    n = 60; pts = []
    for i in range(len(L) - 1):
        for k in range(n): t = k / n; pts.append((L[i][0] * (1 - t) + L[i + 1][0] * t, L[i][1] * (1 - t) + L[i + 1][1] * t))
    for i, (x, y) in enumerate(pts): r = w0 + (w1 - w0) * i / len(pts); d.ellipse((x - r, y - r, x + r, y + r), fill=col)
def curve(a, b, c, n=24): return [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * b[0] + t * t * c[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * b[1] + t * t * c[1]) for t in [i / n for i in range(n + 1)]]
def hand():
    m = Image.new("L", (1024, 1024), 0); d = ImageDraw.Draw(m); d.ellipse((330, 520, 660, 880), fill=255)
    for a, b, c in (((420, 600), (380, 420), (330, 250)), ((500, 590), (505, 380), (510, 180)), ((580, 610), (640, 430), (700, 280))): L = curve(a, b, c); thick(d, L, 48, 34, 255); d.ellipse((c[0] - 54, c[1] - 54, c[0] + 54, c[1] + 54), fill=255); d.polygon([(c[0] - 22, c[1] - 40), (c[0] + 22, c[1] - 40), (c[0] * 1.02, c[1] - 110)], fill=255)
    d.polygon([(420, 640), (360, 380), (505, 460), (500, 640)], fill=150); d.polygon([(500, 640), (505, 460), (660, 420), (590, 660)], fill=150)
    thick(d, curve((610, 720), (900, 700), (890, 470)) + curve((890, 470), (880, 330), (770, 380)), 52, 24, 255) # the one long bent finger
    rs = random.Random(3)
    for x in (380, 450, 520, 600, 860): y = 860 if x < 700 else 640; l = rs.randint(60, 150); thick(d, [(x, y - 60), (x + rs.randint(-6, 6), y + l)], 13, 8, 255); d.ellipse((x - 17, y + l - 18, x + 17, y + l + 20), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(5)).point(lambda v: 0 if v < 70 else min(255, int((v - 70) * 1.9))); e = m.filter(ImageFilter.GaussianBlur(16)); hi = ImageOps.invert(e).point(lambda v: int(v * .8)); im = Image.new("RGBA", m.size, (24, 58, 74, 255)); im.paste((190, 236, 240, 255), (0, 0), hi); im.putalpha(m.point(lambda v: int(v * .82))); save(im, "print")
def snail(gold=False):
    im = Image.new("RGBA", (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((6, 6, 506, 506), fill=(196, 156, 96, 255)); d.ellipse((22, 22, 490, 490), fill=(252, 244, 222, 255)); d.ellipse((40, 40, 472, 472), outline=(214, 84, 70, 255), width=10)
    d.rounded_rectangle((96, 330, 410, 392), 30, fill=(116, 176, 96, 255), outline=(40, 60, 40, 255), width=8); thick(d, [(380, 350), (404, 250)], 30, 24, (40, 60, 40, 255)); thick(d, [(380, 350), (404, 250)], 23, 17, (116, 176, 96, 255))
    for x, y in ((388, 176), (430, 184)): d.line((404, 246, x, y), fill=(40, 60, 40, 255), width=9); d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(255, 255, 255, 255), outline=(40, 60, 40, 255), width=6)
    d.arc((388, 236, 424, 268), 20, 140, fill=(40, 60, 40, 255), width=6); d.ellipse((130, 130, 340, 346), fill=(236, 138, 74, 255), outline=(92, 44, 26, 255), width=10); L = [(235 + (92 - k * 1.6) * math.cos(k * .24), 238 + (92 - k * 1.6) * math.sin(k * .24)) for k in range(54)]; d.line(L, fill=(92, 44, 26, 255), width=11, joint="curve"); save(im, "snail")
def tiles():
    im = Image.new("RGB", (256, 256), (248, 150, 188)); d = ImageDraw.Draw(im)
    for x, y in ((64, 64), (192, 192)): k = 30; d.ellipse((x - k, y - k, x, y), fill=(214, 40, 90)); d.ellipse((x, y - k, x + k, y), fill=(214, 40, 90)); d.polygon([(x - k + 1, y - 9), (x + k - 1, y - 9), (x, y + 34)], fill=(214, 40, 90))
    save(im, "hearts"); im = Image.new("RGB", (512, 512), (250, 244, 224)); d = ImageDraw.Draw(im); rs = random.Random(8); pts = []
    while len(pts) < 62:
        x, y = rs.uniform(0, 512), rs.uniform(0, 512)
        if all(min(abs(x - a), 512 - abs(x - a)) ** 2 + min(abs(y - b), 512 - abs(y - b)) ** 2 > 44 ** 2 for a, b in pts): pts.append((x, y))
    for x, y in pts:
        for ox in (-512, 0, 512):
            for oy in (-512, 0, 512): X, Y = x + ox, y + oy; d.ellipse((X - 17, Y - 17, X + 17, Y + 17), fill=(238, 124, 156)); d.ellipse((X - 7, Y - 7, X + 7, Y + 7), fill=(252, 226, 120))
    save(im, "flowers")
    for full in (1, 0):
        im = Image.new("RGB", (512, 640), (255, 252, 240)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 512, 126), fill=(206, 44, 50)); d.text((256, 62), "BINGO", font=F(100), fill=(255, 244, 210), anchor="mm"); rs = random.Random(5)
        for r in range(5):
            for c in range(5):
                x, y = 6 + c * 100, 132 + r * 100; d.rectangle((x, y, x + 100, y + 100), outline=(90, 40, 40), width=4); d.text((x + 50, y + 50), str(rs.randint(1, 15) + c * 15), font=F(42), fill=(60, 40, 50), anchor="mm")
                if full: d.ellipse((x + 12, y + 12, x + 88, y + 88), outline=(40, 140, 90), width=13)
        save(im, "bingo%d" % full)
    im = Image.new("RGB", (1024, 256), (255, 226, 120)); d = ImageDraw.Draw(im); d.rectangle((8, 8, 1015, 247), outline=(190, 60, 50), width=14); d.text((512, 126), "LAST SUMMER", font=F(122), fill=(150, 34, 40), anchor="mm"); save(im, "lastsummer")
    im = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((8, 8, 1016, 1016), fill=(250, 246, 232, 255), outline=(70, 50, 44, 255), width=36)
    for k in range(12): a = k * math.pi / 6; d.text((512 + 390 * math.sin(a), 512 - 390 * math.cos(a)), ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"][k], font=F(92, "timesbd.ttf"), fill=(50, 34, 34, 255), anchor="mm")
    save(im, "clock"); im = Image.new("RGB", (512, 320), (246, 244, 236)); d = ImageDraw.Draw(im); d.text((24, 16), "TODAY", font=F(60), fill=(40, 38, 40)); [d.line((24, 110 + k * 26, 488 - (k % 3) * 60, 110 + k * 26), fill=(120, 118, 116), width=9) for k in range(8)]; save(im, "news")
def sky(a): # (new name, source, three curves, fog of the lower half)
    n, s, k, g, sat = a
    for f in ("Bk", "Dn", "Ft", "Lf", "Rt", "Up"):
        im = Image.open(OUT + f"{s}_{f}.png").convert("RGB"); im = Image.blend(ImageOps.grayscale(im).convert("RGB"), im, sat); r = im.split(); im = Image.merge("RGB", [c.point(lambda v, q=q, w=w: min(255, max(0, int(255 * (v / 255) ** g * q + w)))) for c, q, w in zip(r, k[:3], k[3:])]); im.save(OUT + P + f"{n}_{f}.png"); shutil.copy2(OUT + P + f"{n}_{f}.png", SAFE + P + f"{n}_{f}.png")
    print("sky", n, im.size)
if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex: J = [ex.submit(f) for f in (hand, snail, tiles)] + [ex.submit(sky, a) for a in (("tue", "bf5_day", (1.10, 1.0, .82, 6, 2, -8), .95, .85), ("thu", "bf5_dawn", (1.12, .74, .40, 10, 0, -4), 1.05, 1.0), ("fri", "bf5_day", (.50, .62, .58, 0, 2, 0), 1.35, .30), ("sat", "bf5_day", (1.0, 1.0, 1.0, 6, 8, 6), .8, .8), ("eve", "bf5_dawn", (1.1, .92, .70, 8, 4, 0), .95, 1.0), ("shade", "bf5_night", (.9, 1.1, 1.35, 4, 12, 26), .8, 1.0))]; [j.result() for j in J]
