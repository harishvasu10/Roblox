"""python haze.py a b out.json : one-picture jumps of the whole brightness. For each picture: the 5 % and 25 % darkest level, the mean (0-255). A haze lifts the dark parts, a camera move hardly does."""
import sys, os, json
from PIL import Image
R = "SHORT14_FOLDER/"; a, b = int(sys.argv[1]), int(sys.argv[2]); o = {}
for f in range(a, b + 1):
    n = "%05d.jpg" % (f + (10000 if f < 91 else 0)); p = R + "film/k4fix/" + n; p = p if os.path.exists(p) else R + "film/k4/" + n
    q = Image.open(p); q.draft("L", (270, 480)); h = q.convert("L").histogram(); s = sum(h); c = 0; r = []
    for i, v in enumerate(h):
        c += v
        while len(r) < 3 and c >= s * (.05, .25, .5)[len(r)]: r.append(i)
    o[f] = r + [round(sum(i * v for i, v in enumerate(h)) / s, 2)]
json.dump(o, open(sys.argv[3], "w"))
