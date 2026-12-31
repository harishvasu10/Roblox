"""sheets for the check before filming: python v5_sheet.py list -> picture numbers ; python v5_sheet.py page -> look/sheet5/index.html + sheet_N.jpg (under 3.8 MB)
two pictures where something moves, one where not. The 25 % line is a thin red mark at both sides."""
import sys, os, json
_a = sys.argv; sys.argv = ["x", "x"]
from s12_look import cut, R
sys.argv = _a
ONE = [1, 6, 13, 22, 26, 31, 32, 33, 34, 35, 36, 44, 45, 46, 49, 56, 57, 62, 63, 65, 66, 69, 70, 74, 75, 78, 79, 82, 87, 101, 103, 104, 105, 108, 109, 110, 111, 112, 113, 117, 119, 120, 121, 124, 125, 131, 132, 149, 150, 152, 153]
TWO = [4, 8, 14, 29, 30, 39, 43, 52, 58, 59, 60, 61, 72, 81, 86, 90, 91, 92, 93, 94, 95, 96, 97, 100, 116, 118, 122, 123, 126, 127, 128, 130, 136, 137, 138, 139, 140, 141, 142, 146, 147, 148]
IT = []
for c in sorted(ONE + TWO):
    a, n = cut[c - 1], cut[c] - cut[c - 1]
    IT += [(c, a + int(n * q)) for q in ((.6,) if c in ONE else (.25, .85))]
if _a[1] == "list": print(",".join(str(f) for _, f in IT)); sys.exit()
from PIL import Image, ImageDraw, ImageFont
O = R + "look/sheet5/"; os.makedirs(O, exist_ok=True); W, H, N = 300, 533, 15; F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 26); S = []
for k in range(0, len(IT), N):
    b = IT[k:k + N]; sh = Image.new("RGB", (W * 5, H * ((len(b) + 4) // 5)))
    for i, (c, f) in enumerate(b):
        p = f"{R}look/f2/{f:04d}.jpg"
        if not os.path.exists(p): print("missing", c, f); continue
        im = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im); d.rectangle((0, 0, 118, 32), fill=(0, 0, 0)); d.text((6, 1), f"clip {c}", fill=(255, 255, 255), font=F)
        d.line((0, H // 4, 14, H // 4), fill=(255, 0, 0), width=2); d.line((W - 14, H // 4, W, H // 4), fill=(255, 0, 0), width=2); sh.paste(im, (i % 5 * W, i // 5 * H))
    n = f"sheet_{k // N + 1}.jpg"; sh.save(O + n, quality=86); S.append((n, b[0][0], b[-1][0])); print(n, b[0][0], b[-1][0], round(os.path.getsize(O + n) / 1e6, 2), "MB")
open(O + "index.html", "w", encoding="utf-8").write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Winner Pays test pictures</title><meta name="claude:search" content="Sheets of test pictures from a short animated film, one or two pictures for each repaired clip with the clip number on it. The reader scrolls through the sheets to check them before filming."><meta name="viewport" content="width=device-width"><style>body{margin:0;background:#111;color:#eee;font:16px/1.5 Arial,sans-serif;padding:16px}h1{font-size:32px;margin:0 0 8px}img{width:100%;max-width:1500px;display:block;margin:0 0 24px}h2{font-size:20px;margin:0 0 6px}</style></head><body><h1>Winner Pays: test pictures of the repaired clips</h1><p>The red marks at the sides show the line a quarter from the top.</p>' + "".join(f'<h2>Clips {a} to {b}</h2><img src="{n}" alt="Test pictures of clips {a} to {b}">' for n, a, b in S) + "</body></html>")
