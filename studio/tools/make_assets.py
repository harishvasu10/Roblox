"""Writes our textures, faces and the real Roblox hair into Studio's local content folder (nothing is uploaded)."""
import os, io, json, gzip, math, random, urllib.request, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
OUT = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy")
os.makedirs(OUT, exist_ok=True); RAW = "../assets_raw"
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read()
    return gzip.decompress(r) if r[:2] == b"\x1f\x8b" else r
def asset(i):
    f = f"{RAW}/{i}.bin"
    if not os.path.exists(f):
        j = json.loads(get(f"https://assetdelivery.roblox.com/v2/assetId/{i}")); open(f, "wb").write(get(j["locations"][0]["location"]))
    return open(f, "rb").read()
save = lambda im, n: im.save(os.path.join(OUT, n))

# ---- hair
for n, mesh, tex in [("hero", 167549828, 295014681), ("lily", 387239435, 387239582), ("mom", 82186393, 82186433), ("dad", 12259089, 12259192)]:
    m = asset(mesh); open(os.path.join(OUT, f"hair_{n}.mesh"), "wb").write(m); print(n, m[:13], len(m))
    t = Image.open(io.BytesIO(asset(tex))).convert("RGB").resize((512, 512), Image.LANCZOS)
    g = t.convert("L"); hi = g.getextrema()[1]
    # neutral grey strands that can be tinted to any natural hair colour
    norm = g.point(lambda v: int(min(255, 120 + 135 * (v / max(1, hi)) ** 0.7)))
    for cn, (r, gg, b) in {"brown": (92, 58, 36), "ginger": (176, 84, 36), "blonde": (232, 196, 110), "dark": (44, 40, 42)}.items():
        save(Image.merge("RGB", [norm.point(lambda v, c=c: int(v / 255 * c * 1.15) if v / 255 * c * 1.15 < 255 else 255) for c in (r, gg, b)]), f"hair_{n}_{cn}.png")
    if n == "hero":
        k = g.point(lambda v: 255 if v > 70 else 0).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3.2))
        base = ImageChops.add(t.point(lambda v: v // 3), Image.new("RGB", t.size, (30, 29, 32)))
        gold = Image.new("RGB", t.size, (214, 150, 44)); core = Image.new("RGB", t.size, (255, 205, 92))
        im = Image.composite(gold, base, k); im = Image.composite(core, im, g.point(lambda v: 255 if v > 150 else 0).filter(ImageFilter.GaussianBlur(2)))
        save(im, "hair_hero_gold.png")

# ---- cloth folds overlay (soft lighter blotches, darker creases)
random.seed(8)
def folds(name, light, dark, seed):
    random.seed(seed); S = 512; a = Image.new("L", (S, S), 0); b = Image.new("L", (S, S), 0); da, db = ImageDraw.Draw(a), ImageDraw.Draw(b)
    for _ in range(13):
        x, y, L, w, th = random.random() * S, random.random() * S, random.randint(70, 190), random.randint(12, 38), random.uniform(1.0, 2.1)
        d = da if random.random() < .55 else db
        pts = [(x + math.cos(th) * L * t + 26 * math.sin(t * 5 + x), y + math.sin(th) * L * t) for t in [i / 14 for i in range(15)]]
        for i, (px, py) in enumerate(pts):
            r = w * math.sin(math.pi * (i + 1) / 16); d.ellipse([px - r, py - r, px + r, py + r], fill=255)
    a = a.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * .20)); b = b.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * .17))
    im = Image.new("RGBA", (S, S), light + (0,)); im.putalpha(a); d2 = Image.new("RGBA", (S, S), dark + (0,)); d2.putalpha(b)
    save(Image.alpha_composite(d2, im), name)
folds("folds1.png", (190, 245, 245), (0, 20, 30), 8); folds("folds2.png", (255, 255, 255), (10, 10, 20), 21)
d = Image.new("RGBA", (256, 32), (0, 0, 0, 0)); dd = ImageDraw.Draw(d)
for x in range(0, 256, 32): dd.rounded_rectangle([x + 4, 12, x + 22, 19], 3, fill=(20, 50, 52, 255))
save(d, "stitch.png")

# ---- faces: big round white eyes, thick outline, dot pupils
K = 1024; BLK = (22, 20, 24, 255)
def face(name, eye=1.0, pupil=1.0, look=(0, 0), brow=None, mouth="smile", closed=None, extra=None):
    im = Image.new("RGBA", (K, K), (0, 0, 0, 0)); d = ImageDraw.Draw(im); ey = 430
    for sx in (-1, 1):
        cx = K / 2 + sx * 150; rx, ry = 78 * eye, 98 * eye
        if closed == "happy": d.arc([cx - 78, ey - 40, cx + 78, ey + 90], 195, 345, fill=BLK, width=24)
        elif closed == "blink": d.arc([cx - 78, ey - 70, cx + 78, ey + 40], 20, 160, fill=BLK, width=24)
        else:
            d.ellipse([cx - rx - 17, ey - ry - 17, cx + rx + 17, ey + ry + 17], fill=BLK); d.ellipse([cx - rx, ey - ry, cx + rx, ey + ry], fill=(255, 255, 255, 255))
            p = 36 * pupil; px, py = cx + look[0] * (rx - p - 4), ey + look[1] * (ry - p - 4)
            d.ellipse([px - p, py - p * 1.15, px + p, py + p * 1.15], fill=BLK); q = p * .36
            d.ellipse([px + p * .15, py - p * .75, px + p * .15 + 2 * q, py - p * .75 + 2 * q], fill=(255, 255, 255, 255))
        if brow:
            tilt, up = brow; tilt = -tilt; by = ey - 98 * eye - 55 - up; d.line([(cx - 72, by - sx * tilt), (cx + 72, by + sx * tilt)], fill=BLK, width=26)
            for e in ((cx - 72, by - sx * tilt), (cx + 72, by + sx * tilt)): d.ellipse([e[0] - 13, e[1] - 13, e[0] + 13, e[1] + 13], fill=BLK)
    m = 715; c = K / 2; red = (206, 62, 76, 255); teeth = (255, 255, 255, 255); inside = (74, 18, 30, 255)
    def openm(w, h, flat=False, tongue=True, top=False):
        L = Image.new("L", (K, K), 0); l = ImageDraw.Draw(L)
        if flat: l.pieslice([c - w, m - h, c + w, m + h], 0, 180, fill=255)
        else: l.ellipse([c - w, m - h, c + w, m + h], fill=255)
        o = L.filter(ImageFilter.MaxFilter(25)); im.paste(BLK, (0, 0), o); im.paste(inside, (0, 0), L)
        if tongue:
            t = Image.new("L", (K, K), 0); ImageDraw.Draw(t).ellipse([c - w * .62, m + h * .35, c + w * .62, m + h * 1.5], fill=255); im.paste(red, (0, 0), ImageChops.multiply(t, L))
        if top:
            t = Image.new("L", (K, K), 0); ImageDraw.Draw(t).rectangle([0, m - h, K, m - h + h * (1.32 if flat else .42)], fill=255); im.paste(teeth, (0, 0), ImageChops.multiply(t, L))
    if mouth == "smile": d.arc([c - 130, m - 150, c + 130, m + 60], 25, 155, fill=BLK, width=24)
    if mouth == "sad": d.arc([c - 95, m - 10, c + 95, m + 130], 205, 335, fill=BLK, width=24)
    if mouth == "wavy":
        pts = [(c - 110 + i * 5.5, m + 16 * math.sin(i / 40 * math.pi * 4)) for i in range(41)]; d.line(pts, fill=BLK, width=24, joint="curve")
    if mouth == "smallo": openm(40, 50, tongue=False)
    if mouth == "open": openm(135, 105, flat=True)
    if mouth == "gasp": openm(82, 108)
    if mouth == "yell": openm(135, 135, top=True)
    if mouth in ("teeth", "biggrin"):
        w, h = (125, 44) if mouth == "teeth" else (205, 62)
        d.rounded_rectangle([c - w - 14, m - h - 14, c + w + 14, m + h + 14], h, fill=BLK); d.rounded_rectangle([c - w, m - h, c + w, m + h], h - 8, fill=teeth)
        d.line([(c - w, m), (c + w, m)], fill=BLK, width=10)
        for i in range(-3, 4): d.line([(c + i * w / 3.6, m - h), (c + i * w / 3.6, m + h)], fill=BLK, width=9)
    if mouth == "smirk": openm(140, 92, flat=True, top=True, tongue=False)
    if extra == "sweat":
        d.polygon([(806, 250), (776, 330), (836, 330)], fill=(120, 200, 255, 255)); d.ellipse([774, 300, 838, 372], fill=(120, 200, 255, 255))
    im = im.crop((112, 150, 912, 950)); save(im.resize((512, 512), Image.LANCZOS), f"face_{name}.png")
face("smile"); face("curious", look=(0, -.75), brow=(0, 22), mouth="smallo"); face("startled", eye=1.2, pupil=.6, look=(0, -.6), brow=(0, 30), mouth="gasp")
face("worried", look=(0, -.7), brow=(-22, 12), mouth="wavy"); face("nervgrin", eye=1.08, pupil=.8, look=(0, -.6), brow=(-24, 14), mouth="teeth", extra="sweat")
face("scared", eye=1.18, pupil=.55, brow=(-28, 18), mouth="wavy", extra="sweat"); face("host", eye=1.0, pupil=.7, brow=(26, -6), mouth="biggrin")
face("yell", eye=1.25, pupil=.45, brow=(-28, 26), mouth="yell"); face("gulp", eye=1.12, pupil=.75, look=(.1, .1), brow=(-26, 14), mouth="sad", extra="sweat")
face("amazed", eye=1.2, pupil=1.25, look=(0, .45), brow=(0, 26), mouth="open"); face("proud", look=(.5, 0), brow=(16, 2), mouth="smirk")
face("joy", closed="happy", mouth="open"); face("blink", closed="blink", mouth="wavy")

# ---- static noise + title + host screen
random.seed(1)
for i in range(4):
    n = Image.effect_noise((128, 128), 120).resize((512, 512), Image.NEAREST); save(n.convert("RGB"), f"static{i}.png")
print(len(os.listdir(OUT)), "files in", OUT)
sheet = Image.new("RGB", (512 * 5 // 2, 256 * 3), (240, 240, 240)); fs = sorted(f for f in os.listdir(OUT) if f.startswith("face_"))
for i, f in enumerate(fs): q = Image.open(os.path.join(OUT, f)).resize((256, 256)); sheet.paste(q, ((i % 5) * 256, (i // 5) * 256), q)
sheet.save("../faces_sheet.jpg")

