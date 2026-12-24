"""python seq.py <folder> <first clip> <last clip> [cols] [per clip]: start, middle and end of each clip on one sheet -> ../t_seq.jpg"""
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; S = [round(c * 30) for c in json.load(open(R + "source/cuts.json"))]; a, b = int(sys.argv[2]), int(sys.argv[3]); C = int(sys.argv[4]) if len(sys.argv) > 4 else 15; P = int(sys.argv[5]) if len(sys.argv) > 5 else 3
L = [(n, S[n - 1] + 1 + round((S[n] - S[n - 1] - 3) * k / max(1, P - 1))) for n in range(a, b + 1) for k in range(P)]; W, H = 170, 302; f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15)
s = Image.new("RGB", (W * C, H * -(-len(L) // C))); d = ImageDraw.Draw(s); no = []
for j, (n, i) in enumerate(L):
    p = f"{R}{sys.argv[1]}/{i:04d}.jpg"; x, y = j % C * W, j // C * H
    if not os.path.exists(p): no.append(i); continue
    s.paste(Image.open(p).convert("RGB").resize((W - 2, H - 2), Image.LANCZOS), (x, y)); d.rectangle((x, y, x + 74, y + 17), fill=0); d.text((x + 2, y), f"{n} f{i}", font=f, fill=(255, 230, 90))
s.save(R + "t_seq.jpg", quality=88); print(s.size, "not there", no)
