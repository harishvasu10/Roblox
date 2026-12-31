# check sheets from finished pictures: sheet_v2.py c1-c2 pics_per_clip name [folder]   (upright, 270x480 each, 8 in a row, 32 per sheet)
import sys, os
from PIL import Image, ImageDraw
import json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUTS = [int(x) for x in open(os.path.join(R, 'tools', 'v2_cuts.txt')).read().split(',')] + [5070]
def main():
    a, b = (sys.argv[1].split('-') * 2)[:2]; k = int(sys.argv[2]); name = sys.argv[3]; fo = os.path.join(R, sys.argv[4] if len(sys.argv) > 4 else 'frames_v2')
    fs = sorted(x for x in os.listdir(fo) if x.endswith('.jpg')); num = {int(''.join(c for c in x if c.isdigit())): x for x in fs}; base = 0 if 0 in num else 1
    l = []
    for c in range(int(a), int(b) + 1):
        s, e = CUTS[c - 1], CUTS[c]
        for i in range(k): l.append((c, s + round((e - 1 - s) * (i / (k - 1) if k > 1 else .5))))
    for p in range(0, len(l), 32):
        q = l[p:p + 32]; S = Image.new('RGB', (2160, 480 * ((len(q) + 7) // 8)))
        for i, (c, f) in enumerate(q):
            if f + base not in num: continue
            im = Image.open(os.path.join(fo, num[f + base])); im.draft('RGB', (540, 960)); im = im.convert('RGB').resize((270, 480)); ImageDraw.Draw(im).text((4, 3), f'{c} {f}', fill=(255, 255, 0)); S.paste(im, ((i % 8) * 270, (i // 8) * 480))
        o = os.path.join(R, 'look', f'{name}_{p // 32 + 1}.jpg'); S.save(o, quality=88); print(o)
main()
