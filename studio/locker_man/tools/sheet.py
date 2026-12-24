"""python sheet.py folder first last out.jpg [cols]: all pictures of the folder that belong to clips first..last, three per clip, with the clip number."""
import sys, json, os, glob
from PIL import Image, ImageDraw
d, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; W = 212; H = 377; C = int(sys.argv[5]) if len(sys.argv) > 5 else 12
F = [round(c * 30) for c in json.load(open("../source/cuts.json"))]; P = []
for n in range(a, b + 1): P += [(n, f) for f in range(F[n - 1], F[n]) if os.path.exists(f"{d}/{f:04d}.jpg")]
S = Image.new("RGB", (W * C, H * ((len(P) + C - 1) // C)))
for i, (n, f) in enumerate(P):
    im = Image.open(f"{d}/{f:04d}.jpg"); im.draft("RGB", (W * 2, H * 2)); im = im.convert("RGB").resize((W - 2, H - 2), Image.LANCZOS); g = ImageDraw.Draw(im); g.rectangle((0, 0, 52, 13), fill=(0, 0, 0)); g.text((3, 1), f"{n} {f}", fill=(255, 255, 0)); S.paste(im, (i % C * W, i // C * H))
S.save(out, quality=88); print(len(P), S.size)
