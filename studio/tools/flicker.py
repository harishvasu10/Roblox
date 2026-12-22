"""python flicker.py <folder> a,b a,b ...   map of flicker: each picture against the mean of its two neighbours -> ../flicker.jpg (left: picture, right: flicker)"""
import sys, os
from PIL import Image, ImageChops
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; D = R + sys.argv[1] + "\\"; A = [tuple(map(int, a.split(","))) for a in sys.argv[2:]]; W, H = 450, 800
o = Image.new("RGB", (2 * W * min(2, len(A)), H * ((len(A) + 1) // 2)))
for j, (a, b) in enumerate(A):
    im = [Image.open(D + f"{f:04d}.jpg").convert("RGB").resize((W * 2, H * 2), Image.BOX) for f in range(a, b + 1)]; s = Image.new("RGB", im[0].size); tot = 0
    for x, y, z in zip(im, im[1:], im[2:]):
        # only where the neighbours agree with each other and the middle one does not: real flicker, not movement
        d = ImageChops.subtract(ImageChops.difference(y, Image.blend(x, z, .5)), ImageChops.difference(x, z)); s = ImageChops.lighter(s, d); tot += sum(i * v for i, v in enumerate(d.convert("L").histogram())) / (W * H * 4)
    print(a, b, "flicker", round(tot / max(1, len(im) - 2), 3)); x, y = j % 2 * 2 * W, j // 2 * H
    o.paste(im[len(im) // 2].resize((W, H)), (x, y)); o.paste(s.point(lambda v: min(255, v * 5)).resize((W, H), Image.BOX), (x + W, y))
o.save(R + "flicker.jpg", quality=90)
