"""python s10_batch.py sheet a b tag : two pictures of every completely filmed shot a..b (frames_v4) -> look/tag_N.jpg
python s10_batch.py best out.jpg frame,frame,.. : six pictures on one sheet"""
import sys, os
A = sys.argv[:]; sys.argv = ["x"]
from s10_pass import shots, R
from PIL import Image, ImageDraw
def op(p, w, h): im = Image.open(p); im.draft("RGB", (w, h)); return im.convert("RGB").resize((w, h), Image.LANCZOS)
if A[1] == "best":
    s = Image.new("RGB", (3 * 540, 2 * 960), (12, 14, 24))
    for i, f in enumerate(A[3].split(",")): s.paste(op(R + f"frames_v4/{int(f):04d}.jpg", 536, 953), (i % 3 * 540 + 2, i // 3 * 960 + 2))
    s.save(A[2], quality=88); print(s.size, os.path.getsize(A[2]))
else:
    S = shots(); a0, b0 = int(A[2]), int(A[3]); L = []; part = []
    for n in range(a0, b0 + 1):
        a, b = S[n - 1]; miss = [f for f in range(a, b + 1) if not os.path.exists(R + f"frames_v4/{f:04d}.jpg")]
        if miss: part.append(n); continue
        L += [(n, a + int((b - a) * k)) for k in (.15, .85)]
    print("full", len(L) // 2, "not full", part)
    for q in range(0, len(L), 24):
        s = Image.new("RGB", (252 * 8, 448 * 3))
        for i, (n, f) in enumerate(L[q:q + 24]):
            im = op(R + f"frames_v4/{f:04d}.jpg", 250, 446); d = ImageDraw.Draw(im); d.rectangle((0, 0, 24, 13), fill=(0, 0, 0)); d.text((3, 1), str(n), fill=(255, 255, 0)); d.line((0, 310, 8, 310), fill=(0, 255, 0)); s.paste(im, (i % 8 * 252, i // 8 * 448))
        s.save(R + f"look/{A[4]}_{q // 24 + 1}.jpg", quality=88)
