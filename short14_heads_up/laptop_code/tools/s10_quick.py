"""python s10_quick.py tag 1-3,18-29 [folder] : look at filmed clips: one picture (60 %) of every clip on sheets of 24 -> look/tag_N.jpg. python s10_quick.py tag files a.jpg b.jpg: these pictures side by side"""
import sys, json
from PIL import Image, ImageDraw
R = r"SHORT14_FOLDER" + "\\"; S = [c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))] + [4993]; tag = sys.argv[1]; I = []
if sys.argv[2] == "files": I = [(p, "") for p in sys.argv[3:]]
else:
    fo = sys.argv[3] if len(sys.argv) > 3 else "frames_v1"
    for q in sys.argv[2].split(","):
        a, *b = q.split("-")
        for n in range(int(a), int(b[0] if b else a) + 1): f = S[n - 1] + int((S[n] - S[n - 1]) * .6); I.append((R + f"{fo}\\{f:04d}.jpg", str(n)))
C = 8 if len(I) > 8 else len(I); w, h = (252, 448) if len(I) > 8 else (330, 587)
for k in range(0, len(I), 24):
    b = I[k:k + 24]; sh = Image.new("RGB", (w * C, h * ((len(b) + C - 1) // C)))
    for i, (p, t) in enumerate(b):
        im = Image.open(p); im.draft("RGB", (540, 960)); im = im.convert("RGB").resize((w, h)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 34, 14), fill=(0, 0, 0)); d.text((4, 2), t, fill=(255, 255, 255)); sh.paste(im, (i % C * w, i // C * h))
    sh.save(R + f"look/{tag}_{k // 24 + 1}.jpg", quality=87); print(f"look/{tag}_{k // 24 + 1}.jpg")
