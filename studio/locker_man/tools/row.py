"""python row.py <tag> f,f,f [height]: chosen test pictures of t2_<tag> side by side -> ../t_row.jpg"""
import sys
from PIL import Image
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; h = int(sys.argv[3]) if len(sys.argv) > 3 else 900
import os; D = R + ("" if os.path.isdir(R + sys.argv[1]) else "t2_") + sys.argv[1]; I = [Image.open(f"{D}/{int(f):04d}.jpg") for f in sys.argv[2].split(",")]; I = [i.resize((h * i.width // i.height, h)) for i in I]
s = Image.new("RGB", (sum(i.width + 6 for i in I), h)); x = 0
for i in I: s.paste(i, (x, 0)); x += i.width + 6
s.save(R + "t_row.jpg"); print(s.size)
