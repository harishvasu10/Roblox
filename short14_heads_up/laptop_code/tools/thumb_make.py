"""python thumb_make.py in.png out.jpg "IF IT" "POPS..."   bubble, text and final sharpening for the thumbnail"""
import sys, math, os
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
src, out, l1, l2 = sys.argv[1:5]; W, H = 1080, 1920; im = Image.open(src).convert("RGB")
CX, CY, R = 540, int(os.environ.get("CY", 1480)), 500; S = 2 * R
im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.08)).enhance(1.1)
hue = [(120, 235, 255), (190, 150, 255), (255, 130, 215), (255, 215, 130), (130, 255, 205)]; n = 500; ang = Image.new("RGB", (n, n)); rim = Image.new("L", (n, n)); P, Q = ang.load(), rim.load()
for y in range(n):
    for x in range(n):
        dx, dy = (x + .5) / (n / 2) - 1, (y + .5) / (n / 2) - 1; r = math.hypot(dx, dy); a = (math.atan2(dy, dx) / math.tau % 1) * 5; i = int(a); u = a - i; c, d = hue[i % 5], hue[(i + 1) % 5]
        P[x, y] = tuple(int(c[k] + (d[k] - c[k]) * u) for k in range(3)); Q[x, y] = int(255 * max(0, min(1, (1 - r) * 120)) * min(1, .92 * r ** 26 + .30 * r ** 6)) if r < 1 else 0
full = Image.new("L", (W, H)); full.paste(rim.resize((S, S), Image.BICUBIC), (CX - R, CY - R)); col = Image.new("RGB", (W, H)); col.paste(ang.resize((S, S), Image.BICUBIC), (CX - R, CY - R)); im = Image.composite(col, im, full)
hl = Image.new("L", (W * 2, H * 2)); d = ImageDraw.Draw(hl); c = lambda r: [2 * (CX - r), 2 * (CY - r), 2 * (CX + r), 2 * (CY + r)]
d.arc(c(R - 38), 205, 238, 245, 44); d.arc(c(R - 38), 243, 249, 245, 44); d.arc(c(R - 34), 28, 62, 170, 20)
hl = hl.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.LANCZOS); im = Image.composite(Image.new("RGB", (W, H), (255, 255, 255)), im, hl)
im = im.filter(ImageFilter.UnsharpMask(1.6, 70, 2))
top = Image.new("L", (1, H)); [top.putpixel((0, y), int(200 * max(0, 1 - y / 560))) for y in range(H)]; im = Image.composite(Image.new("RGB", (W, H), (6, 6, 22)), im, top.resize((W, H)))
F = os.path.join(os.path.dirname(os.path.abspath(src)), "Anton-Regular.ttf"); d = ImageDraw.Draw(im)
def line(t, size, y, col):
    f = ImageFont.truetype(F, size); b = d.textbbox((0, 0), t, font=f); x = (W - b[2] - b[0]) // 2; y0 = y - b[1]; sh = Image.new("L", (W, H)); ImageDraw.Draw(sh).text((x + 4, y0 + 10), t, font=f, fill=210, stroke_width=6, stroke_fill=210)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(9))); d.text((x, y0), t, font=f, fill=col, stroke_width=6, stroke_fill=(8, 8, 14)); return y + b[3] - b[1], x
y, _ = line(l1, int(os.environ.get("S1", 110)), int(os.environ.get("Y", 70)), (255, 255, 255)); y, x = line(l2, int(os.environ.get("S2", 215)), y + 26, (255, 214, 40)); print("text ends", y, "left", x)
im.save(out, quality=95, subsampling=0); im.resize((180, 320), Image.LANCZOS).save(out.replace(".jpg", "_phone.png"))
