"""match sheet: three pictures of each match shot -> match_sheet_v2/"""
import os
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; O = R + "match_sheet_v2/"; os.makedirs(O, exist_ok=True)
G = [("Clips 1-2", 0, 14, 60), ("Clip 4", 115, 137, 160), ("Clips 5-6", 175, 196, 215), ("Clips 15-16", 525, 550, 560), ("Clip 17", 580, 603, 612), ("Clip 18", 632, 650, 656), ("Clip 22", 745, 752, 761)]
F = ImageFont.truetype("C:/Windows/Fonts/tahomabd.ttf", 22); w, h = 330, 587; names = []
for part, L in enumerate((G[:4], G[4:]), 1):
    im = Image.new("RGB", (len(L) * (w * 3 + 24) // (2 if len(L) > 2 else 1) + (0 if len(L) % 2 == 0 else (w * 3 + 24) // 2), 2 * (h + 44)), (24, 26, 32)); d = ImageDraw.Draw(im)
    for i, (n, *fr) in enumerate(L):
        x0, y0 = (i % 2) * (w * 3 + 24), (i // 2) * (h + 44); d.text((x0 + 8, y0 + 8), n + "   pictures " + ", ".join(map(str, fr)), font=F, fill=(255, 255, 255))
        for k, f in enumerate(fr): im.paste(Image.open(R + f"look/f2/{f:04d}.jpg").resize((w, h), Image.LANCZOS), (x0 + k * (w + 4), y0 + 40))
    p = O + f"match_{part}.jpg"; q = 88
    while True:
        im.save(p, quality=q)
        if os.path.getsize(p) < 950_000: break
        q -= 5
    names.append(f"match_{part}.jpg"); print(p, im.size, os.path.getsize(p))
open(O + "index.html", "w", encoding="utf-8").write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Winner Pays match sheet v2</title><style>body{margin:0;padding:24px;background:#181a20;color:#f2f2f2;font:16px/1.5 system-ui,sans-serif}img{width:100%;height:auto;display:block;margin:0 0 20px}h1{font-size:22px;margin:0 0 4px}p{margin:0 0 20px;color:#c9ccd4}</style></head><body><h1>Winner Pays: arm wrestling, test pictures</h1><p>Three pictures of each match shot. The person sits left, Crookfinger right, the table between them.</p>' + "".join(f'<img src="{n}" alt="Match shots, part {i + 1}">' for i, n in enumerate(names)) + "</body></html>")
