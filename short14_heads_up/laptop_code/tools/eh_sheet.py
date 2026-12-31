"""python eh_sheet.py folder tag columns width frame,frame,...|a-b-step : sheets of filmed pictures with their number, red marks at 25 % -> look/<tag>_1.jpg ..."""
import sys, os, json
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"; fo, tag, cols, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); h = w * 16 // 9; L = []
for p in sys.argv[5].split(","):
    q = [int(x) for x in p.split("-")]; L += range(q[0], q[1], q[2]) if len(q) == 3 else [q[0]]
L = [i for i in L if os.path.exists(R + f"film/{fo}/{i:05d}.jpg")]; C = [c["startFrame"] for c in json.load(open(R + "kit/egg_hunt_full_clips.json", encoding="utf-8"))]; per = cols * max(1, 1900 // h)
for k in range(0, len(L), per):
    b = L[k:k + per]; S = Image.new("RGB", (cols * w, h * ((len(b) + cols - 1) // cols)))
    for j, i in enumerate(b):
        im = Image.open(R + f"film/{fo}/{i:05d}.jpg").convert("RGB").resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im); d.rectangle((0, 0, 82, 13), fill=(0, 0, 0)); d.text((3, 1), f"c{sum(s <= i for s in C)} {i}", fill=(255, 255, 255))
        for x in ((0, 8), (w - 8, w)): d.line((x[0], h // 4, x[1], h // 4), fill=(255, 0, 0), width=2)
        S.paste(im, (j % cols * w, j // cols * h))
    S.save(R + f"look/{tag}_{k // per + 1}.jpg", quality=88); print(f"look/{tag}_{k // per + 1}.jpg", S.size, b[0], b[-1])
