"""python hu_cmp.py folderA folderB first last : is folder B the same as folder A? mean difference per picture (0-255), against the picture before, the same and the next; and the 5 % most different spots"""
import sys
from PIL import Image, ImageChops, ImageStat
R = "SHORT14_FOLDER/film/"; a, b = int(sys.argv[3]), int(sys.argv[4]); g = lambda f, i: Image.open(R + f"{f}/{i:05d}.jpg").convert("RGB").resize((540, 960), Image.BOX)
d = lambda x, y: round(sum(ImageStat.Stat(ImageChops.difference(x, y)).mean) / 3, 2); A = {i: g(sys.argv[1], i) for i in range(a, b)}; bad = []
for i in range(a, b):
    B = g(sys.argv[2], i); v = [d(B, A[k]) if k in A else None for k in (i - 1, i, i + 1)]; h = ImageChops.difference(B, A[i]).convert("L").histogram(); n = 0
    for q in range(255, -1, -1):
        n += h[q]
        if n > 540 * 960 * .01: break
    print(i, "before, same, next:", v, "| 1 % of the picture differs by more than", q); bad += [i] if v[1] > 2 or any(x is not None and x < v[1] for x in v) else []
print("NOT the same:", bad)
