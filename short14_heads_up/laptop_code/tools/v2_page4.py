"""python v2_page4.py : after v2_review4.py. Folder review_page_v4: film.mp4 (small, under 30 MB) + every clip once on two sheets + index.html."""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
R = r"SHORT14_FOLDER" + "\\"; P = R + "review_page_v4\\"; D = R + "frames_k2\\"; os.makedirs(P, exist_ok=True)
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); f2 = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
for part, L in enumerate((C[:80], C[80:]), 1):
    w, h, c = 200, 356, 10; sh = Image.new("RGB", (w * c, h * ((len(L) + c - 1) // c)), (16, 19, 28)); d = ImageDraw.Draw(sh)
    for i, q in enumerate(L):
        k = int(q["startFrame"] + (q["endFrame"] - q["startFrame"] - 1) * .6); im = Image.open(D + f"{k:04d}.jpg"); im.draft("RGB", (450, 800)); x, y = i % c * w, i // c * h
        sh.paste(im.convert("RGB").resize((w, h), Image.LANCZOS), (x, y)); t = str(q["n"]); d.rectangle((x, y, x + 12 + d.textlength(t, font=f2), y + 27), fill=(12, 14, 24)); d.text((x + 6, y + 1), t, font=f2, fill=(255, 255, 255))
    sh.save(P + f"sheet_{part}.jpg", quality=86)
open(P + "index.html", "w", encoding="utf-8").write("""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Winner Pays: smooth 720p with clip numbers</title><style>body{margin:0;background:#10131c;color:#f2f4fa;font:16px/1.5 system-ui,sans-serif}main{max-width:1000px;margin:0 auto;padding:20px 16px}h1{font-size:24px;margin:0 0 6px;text-wrap:balance}h2{font-size:19px;margin:28px 0 8px}p{margin:0 0 14px;color:#c3c9d8;max-width:66ch}video{display:block;width:min(100%,400px);aspect-ratio:9/16;background:#000;border-radius:10px;margin:0 auto}.w{overflow-x:auto}img{display:block;width:100%;min-width:900px;border-radius:8px;margin-bottom:10px}</style></head>
<body><main><h1>Winner Pays: smooth 720p with clip numbers</h1><p>The whole film with 30 pictures a second, the new name Water Wuggy, captions and sound. The number at the top left is the clip number: use it to tell me what to change. The 4K file has no numbers and is much sharper.</p><video controls playsinline preload="metadata" src="film.mp4"></video><h2>Every clip once</h2><div class="w"><img src="sheet_1.jpg" alt="Clips 1 to 80"><img src="sheet_2.jpg" alt="Clips 81 to 153"></div></main></body></html>""")
print({f: os.path.getsize(P + f) for f in os.listdir(P)})
