"""python v2_page3.py : run after v2_review3.py. Makes the page (film + one picture for each of the 106 shots) and the film in byte pieces under 4 MB."""
import json, os, hashlib
from PIL import Image, ImageDraw, ImageFont
R = r"SHORT14_FOLDER" + "\\"; P = R + "review_page_v3\\"; B = R + "review_bytes_v3\\"; D = R + "frames_k2\\"; os.makedirs(B, exist_ok=True); os.makedirs(P, exist_ok=True)
SH = json.load(open(R + "kit_v2b/winner_pays_camera_v2_frames.json", encoding="utf-8")); SH = SH if isinstance(SH, list) else SH["shots"]
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; S = [c["startFrame"] for c in C]
have = sorted(int(f[:4]) for f in os.listdir(D) if f.endswith(".jpg")); f2 = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
for part, L in enumerate((SH[:54], SH[54:]), 1):
    w, h, c = 216, 384, 9; sh = Image.new("RGB", (w * c, h * ((len(L) + c - 1) // c)), (16, 19, 28)); d = ImageDraw.Draw(sh)
    for i, s in enumerate(L):
        m = s["startFrame"] + (s["endFrame"] - s["startFrame"] - 1) * .6; k = min(have, key=lambda q: abs(q - m)); im = Image.open(D + f"{k:04d}.jpg"); im.draft("RGB", (450, 800))
        x, y = i % c * w, i // c * h; sh.paste(im.convert("RGB").resize((w, h), Image.LANCZOS), (x, y)); n = max(j for j in range(153) if S[j] <= k) + 1; d.rectangle((x, y, x + 116, y + 24), fill=(12, 14, 24)); d.text((x + 5, y + 1), f"{s['n']}  clip {n}", font=f2, fill=(255, 255, 255))
    sh.save(P + f"sheet_{part}.jpg", quality=86)
b = open(R + "winner_pays_v3_720p.mp4", "rb").read(); n = 0; assert len(b) < 31e6, len(b); open(P + "film.mp4", "wb").write(b)
for i in range(0, len(b), 3900000): open(B + f"part_{n:02d}.bin", "wb").write(b[i:i + 3900000]); n += 1
H = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
open(B + "index.html", "w", encoding="utf-8").write(H + f"<title>Winner Pays 720p: byte pieces</title></head><body><p>The film in {n} byte pieces, part_00.bin to part_{n - 1:02d}.bin. Join them in this order: {len(b)} bytes, sha256 {hashlib.sha256(b).hexdigest()}</p></body></html>")
open(P + "index.html", "w", encoding="utf-8").write(H + """<title>Winner Pays: whole film in 720p</title><style>body{margin:0;background:#10131c;color:#f2f4fa;font:16px/1.5 system-ui,sans-serif}main{max-width:1000px;margin:0 auto;padding:20px 16px}h1{font-size:24px;margin:0 0 6px;text-wrap:balance}h2{font-size:19px;margin:28px 0 8px}p{margin:0 0 14px;color:#c3c9d8;max-width:66ch}video{display:block;width:min(100%,400px);aspect-ratio:9/16;background:#000;border-radius:10px;margin:0 auto}.w{overflow-x:auto}img{display:block;width:100%;min-width:900px;border-radius:8px;margin-bottom:10px}</style></head>
<body><main><h1>Winner Pays: whole film in 720p</h1><p>All 153 clips with voice, captions and sound. The number at the top left is the clip number: use it to tell me what to change. This version shows 10 pictures a second, so it is less smooth than the final 4K.</p><video controls playsinline preload="metadata" src="film.mp4"></video><h2>One picture of every camera shot</h2><div class="w"><img src="sheet_1.jpg" alt="Shots 1 to 54"><img src="sheet_2.jpg" alt="Shots 55 to 106"></div></main></body></html>""")
print("pieces", n, len(b), "bytes, page ready in", P)
