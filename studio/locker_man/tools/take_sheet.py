"""python take_sheet.py folder out.jpg [cols]: every picture in the folder that belongs to the sample clips, ordered by film time, big enough to judge."""
import sys, os, glob, json
from PIL import Image, ImageDraw
CUT = [round(c * 30) for c in json.load(open("../source/cuts.json"))]; T = [(1, 2), (3, 3), (4, 5), (29, 30), (31, 32), (33, 34), (35, 37), (38, 40), (41, 42), (43, 45), (46, 46)]
L = sorted(int(os.path.basename(f)[:-4]) for f in glob.glob(sys.argv[1] + "/*.jpg")); W, H, C = 256, 455, int(sys.argv[3]) if len(sys.argv) > 3 else 9
S = Image.new("RGB", (W * C, H * ((len(L) + C - 1) // C)))
for i, f in enumerate(L):
    n = max(k for k in range(153) if f >= CUT[k]) + 1; t = next((j + 1 for j, (a, b) in enumerate(T) if a <= n <= b), 0)
    im = Image.open(f"{sys.argv[1]}/{f:04d}.jpg"); im.draft("RGB", (W * 2, H * 2)); im = im.convert("RGB").resize((W - 2, H - 2), Image.LANCZOS); g = ImageDraw.Draw(im); g.rectangle((0, 0, 118, 13), fill=(0, 0, 0)); g.text((3, 1), f"take {t} clip {n} f{f}", fill=(255, 255, 0)); S.paste(im, (i % C * W, i // C * H))
S.save(sys.argv[2], quality=88); print(len(L), S.size)
