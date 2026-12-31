"""python k_sheet.py out.jpg clipA-clipB [per clip 3] [cols 12] : start, middle, end of the clips out of frames_k with numbers, -> look/out.jpg"""
import sys, os, json
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"; S = [c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))] + [4993]
a, b = map(int, sys.argv[2].split("-")); n = int(sys.argv[3]) if len(sys.argv) > 3 else 3; C = int(sys.argv[4]) if len(sys.argv) > 4 else 12; W = 2400 // C; H = W * 16 // 9
L = [(k, f) for k in range(a, b + 1) for f in ([S[k - 1] + 1, (S[k - 1] + S[k]) // 2, S[k] - 2] if n == 3 else [(S[k - 1] + S[k]) // 2])]
s = Image.new("RGB", (W * C, (H + 2) * ((len(L) + C - 1) // C)), (60, 0, 0)); d = ImageDraw.Draw(s)
for i, (k, f) in enumerate(L):
    p = f"{R}frames_k/{f:04d}.jpg"; x, y = i % C * W, i // C * (H + 2)
    if os.path.exists(p): im = Image.open(p); im.draft("RGB", (450, 800)); s.paste(im.convert("RGB").resize((W - 2, H)), (x, y))
    d.rectangle((x, y, x + 58, y + 12), fill=(0, 0, 0)); d.text((x + 2, y), f"{k}  {f}", fill=(255, 255, 0))
s.save(R + "look/" + sys.argv[1], quality=86)
