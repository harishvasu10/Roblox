"""python strip.py 1305,8 1596,8 ...   rows of neighbouring pictures -> ../strip.jpg"""
import sys, os
from PIL import Image, ImageDraw
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; w, h = 180, 320; A = [tuple(map(int, a.split(","))) for a in sys.argv[1:]]; C = max(n for _, n in A)
o = Image.new("RGB", (C * w, len(A) * h)); d = ImageDraw.Draw(o)
for j, (s, n) in enumerate(A):
    for k in range(n):
        p = R + f"frames_final/{s + k:04d}.jpg"
        if os.path.exists(p): o.paste(Image.open(p).resize((w, h)), (k * w, j * h))
        d.text((k * w + 4, j * h + 3), str(s + k), fill="yellow")
o.save(R + "strip.jpg", quality=88)
