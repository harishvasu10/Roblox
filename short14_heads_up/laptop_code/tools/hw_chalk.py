"""The two chalk drawings of clips 12 and 13 (transparent, own files): a child with its head down and one eye open; a giant hand over two empty shoes."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops
OUT = r"HOME_FOLDER\AppData\Local\Roblox\Versions\version-0f7d2691d8c34f57\content\bubbleboy"; SAFE = r"SHORT14_FOLDER\assets\bubbleboy"; R = random.Random(5); N = 1024
def chalk(lay, name):
    im = Image.new("L", (N // 2, N // 2)); im.putdata([R.randint(70, 255) for _ in range(N * N // 4)]); gr = im.resize((N, N), Image.BILINEAR).point(lambda v: 90 if v < 118 else 255)
    a = ImageChops.multiply(lay.filter(ImageFilter.GaussianBlur(1.6)), gr).filter(ImageFilter.GaussianBlur(.6)); q = Image.new("RGBA", (N, N), (244, 246, 236, 0)); q.putalpha(a); [q.save(os.path.join(d, name)) for d in (OUT, SAFE)]; return q
def wob(d, P, w=17, f=235):
    Q = [(x + R.uniform(-2.5, 2.5), y + R.uniform(-2.5, 2.5)) for x, y in P]; d.line(Q, fill=f, width=w, joint="curve"); [d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=f) for x, y in (Q[0], Q[-1])]
arc = lambda cx, cy, rx, ry, a, b, n=26: [(cx + rx * math.cos(math.radians(a + (b - a) * i / n)), cy + ry * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]
# the child that peeks
l = Image.new("L", (N, N), 0); d = ImageDraw.Draw(l)
wob(d, arc(500, 470, 235, 215, 20, 340, 50)); wob(d, arc(500, 470, 235, 215, -20, 20, 10))
for x, y, X, Y in ((330, 320, 280, 190), (420, 268, 400, 120), (520, 254, 540, 104), (620, 286, 680, 150)): wob(d, [(x, y), (X, Y), (x + 70, y - 22)])
wob(d, arc(405, 450, 56, 30, 10, 170), 15); [wob(d, [(405 + x * 24, 480), (405 + x * 34, 512)], 10) for x in (-1, 0, 1)]
wob(d, arc(600, 450, 74, 74, 0, 360, 40), 16); d.ellipse((578, 432, 634, 488), fill=240)
wob(d, arc(500, 590, 66, 28, 200, 340), 14)
wob(d, [(110, 720), (930, 720)], 20); wob(d, [(170, 720), (170, 930)], 18); wob(d, [(870, 720), (870, 930)], 18); wob(d, [(250, 716), (300, 650), (400, 672)], 16)
wob(d, [(770, 712), (770, 620), (850, 620), (850, 712)], 16); wob(d, arc(800, 560, 30, 62, 180, 360), 16); wob(d, [(770, 560), (770, 620)], 16); wob(d, [(830, 560), (830, 620)], 16); wob(d, [(772, 650), (840, 650)], 9); wob(d, [(772, 682), (840, 682)], 9)
A = chalk(l, "hw_d_chalkkid.png")
# the giant hand, two shoes are left
l = Image.new("L", (N, N), 0); d = ImageDraw.Draw(l)
wob(d, [(360, 20), (350, 170), (300, 250)], 20); wob(d, [(690, 20), (700, 170), (760, 260)], 20)
P = [(300, 250)]
for x, top, L, w in ((262, 300, 330, 78), (392, 350, 380, 84), (528, 350, 390, 84), (660, 320, 340, 80)): P += [(x, top)] + [(x + 4, top + L * .5)] + arc(x + w / 2, top + L, w / 2, 46, 180, 0, 12) + [(x + w - 4, top + L * .5), (x + w, top + 20)]
P += [(790, 380), (850, 470)] + arc(888, 500, 40, 40, 150, -30, 10) + [(860, 330), (760, 260)]; wob(d, P, 19)
for x, top, L, w in ((262, 300, 330, 78), (392, 350, 380, 84), (528, 350, 390, 84), (660, 320, 340, 80)): wob(d, arc(x + w / 2, top + L + 12, 20, 26, 180, 360, 12), 9); wob(d, [(x + 18, top + L * .55), (x + w - 18, top + L * .55)], 9)
for x, m in ((360, 1), (560, 1)): wob(d, [(x, 850), (x, 925), (x + 150, 925)] + arc(x + 120, 900, 36, 30, 40, -80, 8) + [(x + 60, 850), (x, 850)], 15); wob(d, [(x + 62, 870), (x + 92, 862)], 9); wob(d, [(x + 74, 886), (x + 104, 878)], 9)
for x, y in ((250, 860), (300, 800), (790, 850), (750, 800)): wob(d, [(x, y), (x + (18 if x < 500 else -18), y + 34)], 10)
C = chalk(l, "hw_d_chalkhand.png")
s = Image.new("RGB", (N, N // 2), (40, 64, 52)); [s.paste(q.resize((N // 2, N // 2)), (k * N // 2, 0), q.resize((N // 2, N // 2))) for k, q in enumerate((A, C))]; s.save(r"SHORT14_FOLDER\look\chalk.jpg")
