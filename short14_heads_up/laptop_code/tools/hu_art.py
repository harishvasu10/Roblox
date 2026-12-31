"""Pictures that hang in the classroom, all drawn here (nothing copied): world map, eight drawings by children, alphabet, week plan, clock face, book backs.
python hu_art.py <version letter>   needs PIL (C:/Python313/python.exe). Writes hu_<v>_<name>.png"""
import sys, os, math, random, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = sys.argv[1]; OUT = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-0f7d2691d8c34f57", "content", "bubbleboy"); SAFE = "SHORT14_FOLDER/assets/bubbleboy"
F = lambda s, n="comicbd.ttf": ImageFont.truetype("C:/Windows/Fonts/" + n, s)
def out(im, n): im.save(f"{OUT}/hu_{V}_{n}.png"); shutil.copy2(f"{OUT}/hu_{V}_{n}.png", SAFE); print(n, im.size)
S = 2
# ---- map and globe: simple own outlines, longitude -180..180, latitude 80..-80
W, H = 1024 * S, 512 * S; im = Image.new("RGB", (W, H), (122, 176, 204)); d = ImageDraw.Draw(im); P = lambda L: [((x + 180) / 360 * W, (85 - y) / 170 * H) for x, y in L]
LAND = [((214, 178, 104), [(-168, 66), (-150, 71), (-120, 70), (-95, 73), (-80, 68), (-64, 60), (-56, 52), (-66, 45), (-75, 38), (-81, 27), (-90, 30), (-97, 26), (-96, 18), (-87, 16), (-79, 8), (-85, 11), (-105, 20), (-114, 30), (-124, 40), (-128, 52), (-145, 60)]), ((150, 184, 108), [(-79, 9), (-62, 10), (-50, 1), (-35, -7), (-40, -22), (-52, -33), (-62, -40), (-70, -54), (-74, -45), (-70, -20), (-81, -5)]), ((226, 158, 98), [(-17, 15), (-10, 32), (10, 37), (32, 31), (43, 12), (51, 11), (40, -5), (38, -20), (28, -33), (18, -34), (12, -15), (9, 4), (-8, 5)]), ((188, 196, 120), [(-10, 37), (-9, 44), (0, 49), (8, 55), (8, 62), (20, 70), (45, 68), (70, 73), (105, 77), (140, 73), (178, 68), (160, 58), (142, 52), (130, 42), (121, 30), (108, 20), (104, 9), (98, 16), (88, 22), (79, 8), (72, 20), (58, 25), (48, 30), (36, 36), (26, 38), (12, 44), (0, 40)]), ((222, 176, 120), [(114, -22), (130, -12), (143, -12), (153, -27), (146, -39), (130, -32), (115, -34)]), ((236, 236, 230), [(-52, 60), (-24, 70), (-20, 80), (-60, 80), (-68, 76)]), ((236, 236, 230), [(-180, -74), (-60, -70), (20, -70), (110, -67), (180, -73), (180, -85), (-180, -85)]), ((188, 196, 120), [(-6, 50), (1, 52), (-3, 58), (-7, 56)]), ((188, 196, 120), [(131, 32), (141, 36), (144, 43), (138, 38)]), ((150, 184, 108), [(96, 4), (106, -6), (118, -8), (140, -8), (148, -10), (134, -2), (118, 5), (108, 0)]), ((226, 158, 98), [(44, -14), (50, -16), (46, -25)])]
for x in range(-180, 181, 30): d.line(P([(x, 85), (x, -85)]), fill=(148, 194, 216), width=2)
for y in range(-60, 61, 30): d.line(P([(-180, y), (180, y)]), fill=(148, 194, 216), width=2)
for c, L in LAND: d.polygon(P(L), fill=c); d.line(P(L + L[:1]), fill=tuple(int(q * .62) for q in c), width=5, joint="curve")
im = im.resize((1024, 512), Image.LANCZOS); out(im, "map")
# ---- eight drawings on paper, wax crayon lines
def paper(bg=(250, 247, 238)): i = Image.new("RGB", (768, 768), bg); return i, ImageDraw.Draw(i)
rnd = random.Random(5)
def wob(L, k=5): return [(x + rnd.uniform(-k, k), y + rnd.uniform(-k, k)) for x, y in L]
def line(d, L, c, w=16):
    for j in range(2): d.line(wob(L, 4), fill=tuple(min(255, int(q * (1 + .08 * j))) for q in c), width=w - 5 * j, joint="curve")
def ring(x, y, r, n=22, sy=1.): return [(x + r * math.cos(a / n * 6.283), y + r * sy * math.sin(a / n * 6.283)) for a in range(n + 1)]
def scrib(d, box, c, step=20, w=13): x0, y0, x1, y1 = box; L = []; y = y0
def fill(d, box, c, step=22, w=15):
    x0, y0, x1, y1 = box; y = y0; k = 0
    while y < y1: d.line(wob([(x0, y), (x1, y + step * .5)], 6), fill=c, width=w); y += step * .72
BL, GR, OR, YE, BR, PK, BK = (70, 130, 196), (92, 160, 84), (232, 136, 56), (240, 194, 62), (136, 92, 60), (232, 146, 160), (62, 58, 60)
def house(d): fill(d, (240, 400, 540, 620), (244, 208, 150)); line(d, [(230, 390), (550, 390), (550, 630), (230, 630), (230, 390)], BR); line(d, [(200, 392), (390, 230), (580, 392)], OR, 24); line(d, [(350, 630), (350, 510), (430, 510), (430, 630)], BR); line(d, ring(150, 150, 62), YE, 24); fill(d, (20, 640, 750, 740), GR)
def cat(d): fill(d, (250, 380, 520, 600), OR); line(d, ring(385, 480, 150, sy=.8), BR); line(d, ring(385, 270, 105), BR); line(d, [(300, 210), (290, 110), (350, 170)], BR); line(d, [(420, 170), (480, 110), (470, 210)], BR); [d.ellipse((x - 12, 245, x + 12, 278), fill=BK) for x in (345, 425)]; line(d, [(345, 310), (385, 330), (425, 310)], BK, 10); line(d, [(530, 520), (640, 470), (630, 340)], BR, 22)
def rocket(d): fill(d, (320, 250, 450, 560), (190, 200, 210)); line(d, [(310, 570), (310, 250), (385, 90), (460, 250), (460, 570), (310, 570)], BL, 20); line(d, ring(385, 300, 42), YE, 18); line(d, [(310, 470), (230, 590), (310, 570)], OR, 20); line(d, [(460, 470), (540, 590), (460, 570)], OR, 20); [line(d, [(330 + k * 36, 585), (320 + k * 42, 700)], (YE, OR)[k % 2], 20) for k in range(4)]; [line(d, [(x - 14, y), (x + 14, y)], YE, 9) or line(d, [(x, y - 14), (x, y + 14)], YE, 9) for x, y in ((120, 160), (640, 200), (150, 460), (650, 480))]
def fish(d): fill(d, (20, 60, 750, 730), (168, 210, 226), 60); fill(d, (260, 320, 510, 470), OR); line(d, ring(385, 395, 160, sy=.62), BR, 18); line(d, [(545, 395), (670, 300), (670, 490), (545, 395)], BR, 18); d.ellipse((290, 350, 320, 382), fill=BK); [line(d, ring(170, 330 - k * 80, 20 + 6 * k), BL, 9) for k in range(3)]
def tree(d): fill(d, (350, 430, 420, 690), BR); [fill(d, (x - 90, y - 70, x + 90, y + 70), GR) for x, y in ((300, 300), (470, 300), (385, 200), (385, 340))]; line(d, ring(385, 280, 200, sy=.8), (60, 120, 62), 18); [d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=OR) for x, y in ((290, 250), (460, 220), (400, 350), (500, 340), (270, 350))]; fill(d, (20, 690, 750, 750), GR)
def bow(d): [line(d, [(384 + (330 - k * 38) * math.cos(a / 14 * 3.1416), 600 - (330 - k * 38) * math.sin(a / 14 * 3.1416)) for a in range(15)], c, 34) for k, c in enumerate(((226, 112, 84), OR, YE, GR, BL))]; [line(d, ring(x, 610, 60, sy=.6), (190, 200, 212), 20) for x in (80, 150, 620, 690)]
def car(d): fill(d, (130, 380, 640, 520), BL); line(d, [(120, 530), (120, 380), (250, 370), (320, 250), (500, 250), (560, 370), (650, 390), (650, 530), (120, 530)], (40, 84, 140), 18); [line(d, ring(x, 540, 56), BK, 24) for x in (240, 530)]; line(d, [(20, 610), (750, 610)], BK, 12)
def flower(d): line(d, [(385, 400), (380, 700)], GR, 26); line(d, [(382, 580), (500, 500), (400, 620)], GR, 20); [line(d, ring(385 + 120 * math.cos(k * 1.047), 270 + 120 * math.sin(k * 1.047), 62), PK, 30) for k in range(6)]; fill(d, (335, 225, 435, 320), YE); fill(d, (20, 700, 750, 750), GR)
for k, fn in enumerate((house, cat, rocket, fish, tree, bow, car, flower)): i, dd = paper([(250, 247, 238), (246, 242, 226), (240, 246, 248)][k % 3]); fn(dd); out(i.resize((384, 384), Image.LANCZOS), f"art{k}")
# ---- alphabet strip, week plan, clock face, book backs
i = Image.new("RGB", (2048, 128), (250, 244, 226)); d = ImageDraw.Draw(i)
for k in range(26): x = k * 2048 / 26; d.rectangle((x + 4, 6, x + 2048 / 26 - 4, 122), fill=[(236, 214, 160), (190, 216, 190), (186, 208, 226), (240, 200, 168)][k % 4]); d.text((x + 2048 / 52, 64), chr(65 + k) + chr(97 + k), font=F(50), fill=(62, 56, 56), anchor="mm")
out(i, "abc"); i = Image.new("RGB", (512, 640), (250, 247, 238)); d = ImageDraw.Draw(i); d.text((256, 44), "OUR WEEK", font=F(52), fill=(66, 96, 84), anchor="mm")
for r, t in enumerate(("Mon", "Tue", "Wed", "Thu", "Fri")): y = 92 + r * 106; d.rectangle((24, y, 488, y + 92), fill=[(240, 214, 160), (196, 220, 196), (190, 212, 228), (242, 206, 176), (232, 222, 170)][r]); d.text((40, y + 46), t, font=F(44), fill=(62, 56, 56), anchor="lm"); [d.line((200, y + 24 + q * 22, 200 + rnd.randint(150, 270), y + 24 + q * 22), fill=(112, 104, 100), width=6) for q in range(3)]
out(i, "week"); i = Image.new("RGB", (512, 512), (250, 248, 240)); d = ImageDraw.Draw(i)
for k in range(60): a = k / 60 * 6.2832; r = 214 if k % 5 else 200; d.line((256 + r * math.sin(a), 256 - r * math.cos(a), 256 + 234 * math.sin(a), 256 - 234 * math.cos(a)), fill=(44, 42, 46), width=4 if k % 5 else 11)
for k in range(1, 13): a = k / 12 * 6.2832; d.text((256 + 164 * math.sin(a), 256 - 164 * math.cos(a)), str(k), font=F(56, "arialbd.ttf"), fill=(44, 42, 46), anchor="mm")
out(i, "clock"); i = Image.new("RGB", (1024, 256), (40, 30, 24)); d = ImageDraw.Draw(i); x = 0; C = [(170, 96, 60), (74, 110, 146), (196, 166, 92), (88, 130, 96), (214, 200, 170), (120, 82, 60), (206, 130, 70), (96, 104, 120), (150, 160, 110)]
while x < 1020: w = rnd.randint(18, 40); h = rnd.randint(178, 246); c = rnd.choice(C); d.rectangle((x, 256 - h, x + w - 2, 256), fill=c); d.rectangle((x + w * .7, 256 - h, x + w - 2, 256), fill=tuple(int(q * .8) for q in c)); [d.rectangle((x + 2, 256 - h * q, x + w - 4, 256 - h * q + 7), fill=tuple(min(255, int(z * 1.3 + 20)) for z in c)) for q in (.82, .22)]; x += w
out(i, "books")
