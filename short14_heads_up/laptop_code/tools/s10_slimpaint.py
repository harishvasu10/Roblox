"""python s10_slimpaint.py : new colours for the slim Inkjaw. Reads the paint of the old one, writes NEW files s10_s_*_c.png (gold paper, blue-black ink, crimson covers, brass nibs, emerald book). Old files stay."""
import os, glob
from PIL import Image, ImageFilter
B = max((d for d in glob.glob(os.path.expandvars("%LOCALAPPDATA%/Roblox/Versions/*/content/bubbleboy"))), key=os.path.getmtime) + "/"; S = "SHORT14_FOLDER/assets_raw/slim_paint/"; os.makedirs(S, exist_ok=True)
def lut(stops): # stops = brightness 0..255 -> colour
    out = [[], [], []]
    for v in range(256):
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= v <= b: k = (v - a) / max(1, b - a); break
        for i in range(3): out[i].append(round(ca[i] + (cb[i] - ca[i]) * k))
    return out[0] + out[1] + out[2]
INK = [(0, (4, 5, 13)), (26, (9, 12, 28)), (60, (18, 23, 48))]
JOB = {
 "gold": ("s10_l_ring", INK + [(84, (54, 26, 8)), (140, (122, 66, 14)), (200, (172, 104, 24)), (255, (196, 130, 40))]),
 "arm": ("s10_l_ring", [(0, (3, 4, 11)), (40, (8, 11, 26)), (140, (16, 21, 46)), (255, (28, 35, 68))]),
 "red": ("s10_l_hcover", [(0, (8, 2, 4)), (12, (22, 3, 6)), (28, (84, 5, 13)), (70, (124, 9, 19)), (150, (150, 18, 26)), (255, (176, 60, 44))]),
 "nib": ("s10_l_nib", [(0, (14, 14, 34)), (30, (40, 30, 34)), (70, (168, 106, 26)), (120, (236, 174, 58)), (255, (255, 214, 120))]),
 "tnib": ("s10_l_tnib", [(0, (14, 14, 34)), (24, (44, 30, 28)), (60, (172, 108, 26)), (110, (240, 178, 60)), (255, (255, 214, 120))]),
 "paper": ("s10_l_paper", [(0, (3, 2, 3)), (50, (66, 40, 18)), (130, (172, 122, 62)), (205, (224, 180, 112)), (255, (236, 198, 134))]),
 "green": ("s10_d_leather", None)}
for n, (src, st) in JOB.items():
    im = Image.open(B + src + "_c.png").convert("RGB")
    if st: im = im.convert("L").convert("RGB").point(lut(st))
    else:
        r, g, b = im.split(); r2 = r.point(lambda v: min(255, int(v * .85))); im = Image.merge("RGB", (r2, g.point(lambda v: min(255, int(v * 1.0 + 4))), b.point(lambda v: min(255, int(v * .92 + 2)))))
    if n in ("gold", "arm"): im = im.resize((1024, 768) if n == "gold" else (512, 384), Image.LANCZOS)
    for d in (B, S): im.save(f"{d}s10_s_{n}_c.png", optimize=True)
s = Image.new("RGB", (len(JOB) * 300, 300))
for k, n in enumerate(JOB): s.paste(Image.open(f"{S}s10_s_{n}_c.png").resize((296, 296)), (k * 300, 0))
s.save("SHORT14_FOLDER/look/slimpaint.jpg", quality=88); print("painted", len(JOB))
