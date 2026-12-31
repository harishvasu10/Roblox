"""one page with only the corrected clips, from pictures already in look/f2 -> look/sheet6/"""
import os, json
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/look/"; O = R + "sheet6/"; os.makedirs(O, exist_ok=True)
L = {4: [120, 152, 160], 8: [300, 316], 29: [985], 31: [1050], 35: [1177], 57: [1920, 1968], 58: [1990], 59: [2000, 2012, 2026], 61: [2055, 2060], 70: [2363, 2372], 72: [2425, 2445, 2456], 81: [2734], 82: [2753], 85: [2850], 86: [2877, 2899], 87: [2915, 2945], 92: [3105], 93: [3140], 94: [3165], 95: [3190], 96: [3222, 3240], 97: [3272], 104: [3512, 3530], 109: [3701], 116: [3949], 117: [3990], 119: [4058], 120: [4085, 4099], 121: [4140], 122: [4155], 123: [4192], 125: [4254], 127: [4317], 130: [4425], 131: [4463], 136: [4616], 137: [4640], 138: [4672, 4690, 4706], 139: [4722], 144: [4893, 4899], 146: [4990], 147: [5030, 5042], 148: [5047, 5052]}
I = [(c, n) for c, q in L.items() for n in q]; W, H, N = 300, 533, 15; F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 24); S = []
for k in range(0, len(I), N):
    b = I[k:k + N]; sh = Image.new("RGB", (W * 5, H * ((len(b) + 4) // 5)))
    for i, (c, n) in enumerate(b):
        p = R + f"f2/{n:04d}.jpg"
        if not os.path.exists(p): print("missing", c, n); continue
        im = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im); d.rectangle((0, 0, 176, 30), fill=(0, 0, 0)); d.text((6, 1), f"clip {c}  {n}", fill=(255, 255, 255), font=F); d.line((0, H // 4, 14, H // 4), fill=(255, 0, 0), width=2); sh.paste(im, (i % 5 * W, i // 5 * H))
    n = f"round2_{k // N + 1}.jpg"; sh.save(O + n, quality=86); S.append((n, b[0][0], b[-1][0])); print(n, round(os.path.getsize(O + n) / 1e6, 2), "MB")
h = open(R + "sheet5/index.html", encoding="utf-8").read(); head = h[:h.index("<h1>")]
open(O + "index.html", "w", encoding="utf-8").write(head + "<h1>Winner Pays: second round, corrected clips</h1><p>The red mark at the left shows the line a quarter from the top.</p>" + "".join(f'<h2>Clips {a} to {b}</h2><img src="{n}" alt="Corrected clips {a} to {b}">' for n, a, b in S) + "</body></html>")
