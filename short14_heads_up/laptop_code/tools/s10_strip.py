"""python s10_strip.py frames_folder out.jpg a-b,c-d [step] : small pictures of the recorded frames in a sheet, to look at with your own eyes"""
import sys, os
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"; D = R + sys.argv[1]; st = int(sys.argv[4]) if len(sys.argv) > 4 else 8; F = []
for p in sys.argv[3].split(","): x, y = p.split("-"); F += list(range(int(x), int(y) + 1, st)) + [int(y)]
F = sorted(set(F)); gone = [f for f in F if not os.path.exists(f"{D}/{f:04d}.jpg")]; print("missing", gone); C, w, h = 14, 170, 302
s = Image.new("RGB", (C * w, h * ((len(F) + C - 1) // C)))
for k, f in enumerate(F):
    if f in gone: continue
    im = Image.open(f"{D}/{f:04d}.jpg"); im.draft("RGB", (270, 480)); s.paste(im.convert("RGB").resize((w - 2, h - 2)), (k % C * w, k // C * h)); ImageDraw.Draw(s).text((k % C * w + 4, k // C * h + 4), str(f), fill="white", stroke_width=2, stroke_fill="black")
s.save(R + "look/" + sys.argv[2], quality=86)
