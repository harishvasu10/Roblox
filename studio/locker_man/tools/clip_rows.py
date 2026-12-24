"""python clip_rows.py n,n,..: 12 pictures of each clip from the finished film, one row a clip -> ../t_rows.jpg"""
import sys, json
from PIL import Image, ImageDraw
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; C = [round(c * 30) for c in json.load(open(R + "source/cuts.json"))]; N = [int(x) for x in sys.argv[1].split(",")]; o = Image.new("RGB", (12 * 182, len(N) * 340)); d = ImageDraw.Draw(o)
for r, n in enumerate(N):
    a, b = C[n - 1], C[n] - 1
    for k in range(12): i = round(a + (b - a) * k / 11); o.paste(Image.open(R + f"frames_rv3/{i:04d}.jpg").convert("RGB").resize((180, 320)), (k * 182, r * 340 + 16)); d.text((k * 182 + 3, r * 340 + 2), f"clip {n}  {(i - a) / 30:.2f} s", fill="white")
o.save(R + "t_rows.jpg", quality=90)
