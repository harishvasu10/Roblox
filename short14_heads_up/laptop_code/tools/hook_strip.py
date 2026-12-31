"""python bf_strip.py out 143-160[:step],...  finished pictures side by side -> look/out.jpg"""
import sys, os
from PIL import Image, ImageDraw
R = r"SHORT14_FOLDER" + "\\"; F = []
for p in sys.argv[2].split(","): q, *s = p.split(":"); a, *b = q.split("-"); F += range(int(a), int(b[0] if b else a) + 1, int(s[0]) if s else 1)
W = int(sys.argv[3]) if len(sys.argv) > 3 else 180; H = W * 16 // 9; C = min(len(F), 2160 // W); o = Image.new("RGB", (W * C, H * ((len(F) + C - 1) // C)))
for i, f in enumerate(F):
    p = R + f"frames_hook/{f:04d}.jpg"
    if os.path.exists(p): im = Image.open(p); im.draft("RGB", (540, 960)); im = im.convert("RGB").resize((W, H), Image.LANCZOS); ImageDraw.Draw(im).text((3, 1), str(f), fill=(255, 255, 0)); o.paste(im, (i % C * W, i // C * H))
o.save(R + f"look/{sys.argv[1]}.jpg", quality=88)