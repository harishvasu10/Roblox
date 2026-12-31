"""python s10_three.py folder tag 1-70 : sheets look\\<tag>_n.jpg with three pictures (1/5, middle, last) of every clip"""
import json, sys, os
from PIL import Image, ImageDraw
R = "SHORT14_FOLDER/"; C = json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8")); S = [c["startFrame"] for c in C] + [4993]
fo, tag, rg = sys.argv[1:4]; N = []; W, H = 180, 320
for p in rg.split(","): a, *b = p.split("-"); N += range(int(a), int(b[0] if b else a) + 1)
it = [(n, f) for n in N for f in (S[n - 1] + (S[n] - 1 - S[n - 1]) // 5, (S[n - 1] + S[n] - 1) // 2, S[n] - 1)]
for k in range(0, len(it), 36):
    sh = Image.new("RGB", (W * 12, H * 3))
    for i, (n, f) in enumerate(it[k:k + 36]):
        p = f"{R}{fo}/{f:04d}.jpg"
        if not os.path.exists(p): continue
        im = Image.open(p); im.draft("RGB", (270, 480)); im = im.convert("RGB").resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im); d.rectangle((0, 0, 52, 11), fill=(0, 0, 0)); d.text((1, 0), f"{n} {f}", fill=(255, 255, 255)); sh.paste(im, (i % 12 * W, i // 12 * H))
    sh.save(f"{R}look/{tag}_{k // 36 + 1}.jpg", quality=88); print(tag, k // 36 + 1)
