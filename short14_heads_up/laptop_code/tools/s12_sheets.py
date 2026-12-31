"""Sheets of first, middle and last picture of every finished shot: python s12_sheets.py <folder> <first shot> <last shot> -> <folder>_sheets/s_<n>.jpg (8 shots each)"""
import sys, os
F, A, B = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); sys.argv = ["x", "x"]
from s12_look import shots
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; O = f"{R}{F}_sheets/"; os.makedirs(O, exist_ok=True)
T = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 18); w, h = 216, 384; none = []
for s in range(A, B + 1, 8):
    sh = Image.new("RGB", (w * 12, h * 2), (20, 20, 24)); d = ImageDraw.Draw(sh)
    for i, n in enumerate(range(s, min(B, s + 7) + 1)):
        a, z = shots[n - 1][0], (shots[n][0] - 1 if n < len(shots) else 5228)
        for k, f in enumerate((a, (a + z) // 2, z)):
            x, y = (i % 4 * 3 + k) * w, i // 4 * h; p = f"{R}{F}/{f:04d}.jpg"
            if os.path.exists(p):
                im = Image.open(p); im.draft("RGB", (w * 2, h * 2)); sh.paste(im.convert("RGB").resize((w, h), Image.LANCZOS), (x, y))
            else: none.append(f)
            d.rectangle((x, y, x + 88, y + 22), fill=(0, 0, 0)); d.text((x + 3, y + 1), f"{n} {'amz'[k]} {f}", font=T, fill=(255, 255, 255))
    sh.save(f"{O}s_{s:03d}.jpg", quality=86); print(f"s_{s:03d}.jpg", flush=True)
print("not there:", none)
