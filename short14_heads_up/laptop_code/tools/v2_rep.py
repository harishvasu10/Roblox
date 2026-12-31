"""are two filmings of the same pictures alike? v2_rep.py folderA folderB first last [jump picture for a crop sheet]"""
import sys, os, datetime
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
R = "SHORT14_FOLDER/"; A, B, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
f = lambda p: np.asarray(Image.open(p).resize((225, 400), Image.BOX).convert("RGB"), float)
for n in range(a, b):
    p, q = f"{R}{A}/{n:04d}.jpg", f"{R}{B}/{n:04d}.jpg"
    if not (os.path.exists(p) and os.path.exists(q)): continue
    x, y = f(p), f(q); d = np.abs(x - y).mean(2); print(n, "mean", round(d.mean(), 2), "| over 8:", round(float((d > 8).mean() * 100), 1), "% |", *(datetime.datetime.fromtimestamp(os.path.getmtime(z)).strftime("%H:%M:%S") for z in (p, q)))
if len(sys.argv) > 5:
    L = [int(v) for v in sys.argv[5].split(",")]; S = Image.new("RGB", (len(L) * 3 * 260, 462))
    for i, n in enumerate(L):
        for k in range(3): S.paste(Image.open(f"{R}{A}/{n - 1 + k:04d}.jpg").resize((256, 455)), ((i * 3 + k) * 260, 3))
    S.save(R + "look/rep.jpg")
