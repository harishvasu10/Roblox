"""python strip2.py n,n,..: new_r7 (top) against the old film picture (bottom) -> ../t_strip2.jpg"""
import sys, os
from PIL import Image, ImageDraw
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; L = sys.argv[1].split(","); o = Image.new("RGB", (len(L) * 242, 890)); d = ImageDraw.Draw(o)
for k, n in enumerate(L):
    for r, f in enumerate(("new_r7", "frames_rv3")):
        p = f"{R}{f}/{int(n):04d}.jpg"
        if os.path.exists(p): o.paste(Image.open(p).convert("RGB").resize((240, 427)), (k * 242, 16 + r * 444))
    d.text((k * 242 + 3, 2), n, fill="white")
o.save(R + "t_strip2.jpg", quality=88)
