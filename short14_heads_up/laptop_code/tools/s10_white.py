"""python s10_white.py folder [1-184] [step] : share (in %) of the picture that is burnt white (R, G and B all 250 or more) and nearly white (238+), worst picture of every clip"""
import sys, os, json
from PIL import Image, ImageChops
R = r"SHORT14_FOLDER" + "\\"; C = json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8")); S = [c["startFrame"] for c in C] + [4993]
d = R + sys.argv[1]; a, z = map(int, (sys.argv[2] if len(sys.argv) > 2 else "1-184").split("-")); st = int(sys.argv[3]) if len(sys.argv) > 3 else 6
for n in range(a, z + 1):
    b = (0, 0, 0)
    for f in range(S[n - 1], S[n], st):
        p = f"{d}/{f:04d}.jpg"
        if not os.path.exists(p): continue
        im = Image.open(p); im.draft("RGB", (270, 480)); r, g, l = im.convert("RGB").split(); h = ImageChops.darker(ImageChops.darker(r, g), l).histogram(); t = sum(h); b = max(b, (round(100 * sum(h[250:]) / t, 2), round(100 * sum(h[238:]) / t, 2), f))
    if b[2] or b[1]: print(f"{n}:{b[0]}/{b[1]}@{b[2]}", end="  ")
print()
