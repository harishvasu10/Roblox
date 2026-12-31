"""page with the three grounds to choose from -> look/page8"""
import os
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; O = R + "look/page8/"; os.makedirs(O, exist_ok=True)
F = lambda s: ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", s)
T = {"a": ("Smooth slabs", "Large, light stone slabs with thin joints."), "b": ("Smooth road", "One plain grey road. The square is one plain, light surface."), "c": ("Flat brick", "Small, warm red bricks, completely flat.")}
P = (("square", 40, "Town square at sunset"), ("street", 2820, "Main street by day")); im = {}
for k in T:
    for n, f, _ in P:
        q = Image.open(R + f"film/road_{k}/{f:05d}.jpg").convert("RGB"); d = ImageDraw.Draw(q)
        d.rounded_rectangle((36, 36, 236, 236), 28, fill=(16, 18, 26)); d.text((136, 136), k.upper(), font=F(150), fill=(255, 255, 255), anchor="mm"); q.save(O + f"{k}_{n}.jpg", quality=88); im[k, n] = q
S = Image.new("RGB", (1080, 1290), (16, 18, 26))
for r, (n, _, _) in enumerate(P):
    for c, k in enumerate(T): S.paste(im[k, n].resize((356, 633), Image.LANCZOS), (c * 362, r * 645))
S.save(O + "sheet.jpg", quality=88)
if os.path.exists(R + "film/review/00040.jpg"): Image.open(R + "film/review/00040.jpg").convert("RGB").resize((540, 960), Image.LANCZOS).save(O + "old.jpg", quality=85)
h = "".join(f'<section><h2>{k.upper()}: {a}</h2><p>{b}</p><div class=g>' + "".join(f'<figure><img src="{k}_{n}.jpg" width=1080 height=1920 loading=lazy alt="{a}, {t}"><figcaption>{t}</figcaption></figure>' for n, _, t in P) + "</div></section>" for k, (a, b) in T.items())
open(O + "index.html", "w", encoding="utf-8").write('''<!DOCTYPE html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Egg Hunt: pick a road</title><meta name="claude:search" content="Egg Hunt Short 13 three road styles A B C to choose from"><style>
:root{--b:#f6f4f0;--t:#22242a;--m:#646770}@media(prefers-color-scheme:dark){:root{--b:#17181c;--t:#efeeea;--m:#a5a8b0}}body{margin:0;background:var(--b);color:var(--t);font:17px/1.45 system-ui,sans-serif}main{max-width:900px;margin:auto;padding:24px 16px 60px}h1{font-size:28px;margin:0 0 6px}h2{font-size:22px;margin:36px 0 4px}p{margin:0 0 12px;color:var(--m)}img{width:100%;height:auto;display:block;border-radius:6px}.g{display:grid;grid-template-columns:1fr 1fr;gap:12px}figure{margin:0}figcaption{font-size:14px;color:var(--m);margin-top:6px}.old{max-width:260px}</style></head><body><main><h1>Pick a road: A, B or C</h1><p>All three are flat and clean, with no round stones and only a few leaves.</p><img src="sheet.jpg" width=1080 height=1290 alt="The three roads side by side. Top row the square, bottom row the street.">''' + h + '<section><h2>The old road</h2><div class=old><img src="old.jpg" width=540 height=960 loading=lazy alt="Old round stones"></div></section></main></body></html>')
a = Image.open(R + "film/road_a/00040.jpg"); a.crop((0, 1150, 700, 1850)).save(R + "look/q_contact.jpg", quality=90)
print(sorted(os.listdir(O)), sum(os.path.getsize(O + x) for x in os.listdir(O)) // 1024, "KB")
