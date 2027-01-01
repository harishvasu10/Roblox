# gain4k.py a-b ... : the pictures a..b (from a cut on) get one constant small colour gain per channel, so that b joins b+1 without a jump in light. Originals go to rec\film4k_gain_before
import sys, os, shutil, numpy as np
from PIL import Image
R = r'C:\Users\HP\Downloads\roblox_studio_short16\rec'; D = R + r'\film4k'; O = R + r'\film4k_gain_before'; os.makedirs(O, exist_ok=True)
def g(n):
    im = Image.open(D + rf'\{n:04d}.jpg'); im.draft('RGB', (540, 960)); return np.asarray(im.convert('RGB').resize((54, 96), Image.BOX)).astype(float) + 2
for w in sys.argv[1:]:
    a, b = map(int, w.split('-')); x, y = g(b), g(b + 1)
    usual = np.median(np.log(g(b + 2) / y), (0, 1)) if b + 2 < 4680 else 0
    r = np.exp(np.clip(np.median(np.log(y / x), (0, 1)) - usual, -.12, .12)); print(w, 'gain', r.round(3), 'before', x.mean((0, 1)).round(1), 'next', y.mean((0, 1)).round(1))
    lut = [int(min(255, round(i * r[c]))) for c in range(3) for i in range(256)]
    for n in range(a, b + 1):
        p = D + rf'\{n:04d}.jpg'; shutil.copy2(p, O) if not os.path.exists(O + rf'\{n:04d}.jpg') else None
        im = Image.open(O + rf'\{n:04d}.jpg').convert('RGB').point(lut); im.save(p + '.tmp', 'JPEG', quality=96, subsampling=2); os.replace(p + '.tmp', p)
    print('   after', g(b).mean((0, 1)).round(1), 'next', y.mean((0, 1)).round(1), 'picture change', abs(x - y).mean().round(2), '->', abs(g(b) - y).mean().round(2), 'usual', abs(g(b + 2) - y).mean().round(2))
