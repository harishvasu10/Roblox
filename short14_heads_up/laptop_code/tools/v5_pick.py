"""one sheet of pictures that are already in look/f2: python v5_pick.py tag cols n,n,n"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/look/"; tag, cols = sys.argv[1], int(sys.argv[2]); L = [int(x) for x in sys.argv[3].split(",")]
W, H = 270, 480; F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20); S = Image.new("RGB", (W * cols, H * ((len(L) + cols - 1) // cols)))
for i, n in enumerate(L):
    p = R + f"f2/{n:04d}.jpg"
    if not os.path.exists(p): print("missing", n); continue
    im = Image.open(p).resize((W, H)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 60, 24), fill=(0, 0, 0)); d.text((4, 1), str(n), font=F, fill=(255, 255, 255)); S.paste(im, (i % cols * W, i // cols * H))
S.save(R + tag + ".jpg", quality=88); print(S.size)
