import sys, glob, numpy as np
from PIL import Image
for d in sys.argv[1:]:
    fs = sorted(glob.glob(d + '/f_*.jpg'))
    if len(fs) < 3: continue
    A = [np.asarray(Image.open(f).convert('L').resize((216, 384)), dtype=np.int16)[192:] for f in fs]
    worst, wf = 0, 0
    for i in range(1, len(A) - 1):
        a, b, c = A[i-1], A[i], A[i+1]
        m = (np.abs(a - b) > 25) & (np.abs(b - c) > 25) & (np.abs(a - c) < 10)
        p = m.mean() * 100
        if p > worst: worst, wf = p, i
    print(f"{d.split('/')[-1]}: max {worst:.2f}% at f{wf}")
