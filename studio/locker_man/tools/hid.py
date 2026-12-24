"""python hid.py <folder> <a> <b>: pictures just before and after he is taken out of the room (a pop would be seen here) -> t_look.jpg"""
import re, os, sys
from PIL import Image, ImageDraw
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; h = sorted(map(int, re.findall(r"\[(\d+)\]=true", open(R + "src/Aim.luau").read().split("hide={")[1]))); A, B = int(sys.argv[2]), int(sys.argv[3]); r = []
for i in h:
    if r and i == r[-1][1] + 1: r[-1][1] = i
    else: r.append([i, i])
print(len(h), r); L = []
for a, b in r:
    if A <= a < B: L += [a - 4, a - 2, a - 1, a, a + 1]
    if A <= b < B: L += [b, b + 1]
P = lambda i: f"{R}{sys.argv[1]}/{i:04d}.jpg"; L = [i for i in L if os.path.exists(P(i))]; C = 14; s = Image.new("RGB", (C * 180, 322 * -(-len(L) // C))); d = ImageDraw.Draw(s)
for j, i in enumerate(L): x, y = j % C * 180, j // C * 322; s.paste(Image.open(P(i)).resize((178, 318)), (x, y)); d.text((x + 4, y + 4), f"{i}{' OUT' if i in h else ''}", fill=(255, 255, 0))
s.save(R + "t_look.jpg"); print(s.size)
