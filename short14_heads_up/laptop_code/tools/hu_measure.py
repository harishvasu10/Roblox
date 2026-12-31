"""Measures filmed pictures and the camera of Short 14 (run with Blender's python, PYTHONPATH=pylib: it has numpy).
hu_measure.py cam cams.json [a,b ...]      speed in % of the picture height a second and change from picture to picture, per shot, from the exact camera (hu_check.py cam)
hu_measure.py flicker film/<folder> first last [cut,cut]   what is in one picture and in neither neighbour; writes look/flicker_<folder>.jpg with the 8 strongest places
hu_measure.py size film/<folder> first last      black, repeated or missing pictures"""
import sys, os, json, math, hashlib
R = "SHORT14_FOLDER/"
def cam():
    A = {int(k): v for k, v in json.load(open(sys.argv[2])).items()}; SH = [(0, 91), (91, 119), (119, 155)] if len(sys.argv) < 4 else [tuple(map(int, x.split(","))) for x in sys.argv[3:]]
    # row: x y z  right(3) up(3) back(3)  vertical fov  depth of the subject; the picture is already upright
    def proj(c, p): d = [p[i] - c[i] for i in range(3)]; q = [sum(c[3 + 3 * k + i] * d[i] for i in range(3)) for k in range(3)]; th = math.tan(math.radians(c[12]) / 2); z = max(.3, -q[2]); return q[0] / z / th / 2, q[1] / z / th / 2
    def move(a, b):
        th = math.tan(math.radians(a[12]) / 2); D = a[13]; s = 0
        for x in (-.2, 0, .2):
            for y in (-.3, 0, .3):
                l = (x * 2 * th * D, y * 2 * th * D, -D); p = [a[i] + sum(a[3 + 3 * k + i] * l[k] for k in range(3)) for i in range(3)]; u, v = proj(b, p); s += math.hypot(u - x, v - y)
        return s / 9 * 100
    for a, b in SH:
        sp = [move(A[i], A[i + 1]) * 30 for i in range(a, b - 1)]; top = max(max(sp), 7.5); ch = [abs(y - x) / top * 100 for x, y in zip(sp, sp[1:])]
        print(f"shot {a}-{b - 1}: speed first {sp[0]:.0f}, top {max(sp):.0f}, last {sp[-1]:.0f} %/s, slowest {min(sp):.1f} | biggest change picture to picture {max(ch):.1f} % at {a + ch.index(max(ch))} | every 10th:", [round(x) for x in sp[::10]])
def flicker():
    import numpy as np; from PIL import Image, ImageDraw
    fo, a, b = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); cut = set(map(int, sys.argv[5].split(","))) if len(sys.argv) > 5 else set(); W, H = 540, 960
    def rd(i): return np.asarray(Image.open(R + f"{fo}/{i:05d}.jpg").convert("L").resize((W, H), Image.BOX), dtype=np.int16)
    t = np.empty((H - 6, W - 6), np.int16)
    def lo(x, f, m, r=3): # nearest value of the neighbour x inside a small window: what moved a little is no flicker (whole numbers and one buffer: same result, much quicker)
        g = f[3:-3, 3:-3]
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1): np.subtract(g, x[3 - dy:H - 3 - dy, 3 - dx:W - 3 - dx], out=t); np.abs(t, out=t); np.minimum(m, t, out=m)
        return m
    Q = [None, rd(a), rd(a + 1)]; P = []
    for i in range(a + 1, b - 1):
        Q = [Q[1], Q[2], rd(i + 1)]
        if i in cut or i + 1 in cut: continue
        d = np.zeros((H, W), np.int16); d[3:-3, 3:-3] = lo(Q[2], Q[1], lo(Q[0], Q[1], np.full((H - 6, W - 6), 9999, np.int16))); d[:6] = 0; d[-6:] = 0; d[:, :6] = 0; d[:, -6:] = 0; k = 12; bl = d[:H // k * k, :W // k * k].reshape(H // k, k, W // k, k).mean((1, 3)); y, x = np.unravel_index(bl.argmax(), bl.shape); P.append((float(bl.max()), i, int(x * k + 6), int(y * k + 6), float((bl > 8).sum())))
    P.sort(reverse=True); print("strongest:", [(round(p[0], 1), p[1], p[2] * 2, p[3] * 2, int(p[4])) for p in P[:12]]); print("median", round(sorted(p[0] for p in P)[len(P) // 2], 2), "pictures with a spot over 8:", sum(p[0] > 8 for p in P), "of", len(P))
    S = Image.new("RGB", (3 * 240 * 2, 4 * 262)); dr = ImageDraw.Draw(S)
    for n, p in enumerate(P[:8]):
        X, Y = n % 2 * 720, n // 2 * 262; dr.text((X + 4, Y + 2), f"picture {p[1]}  at {p[2] * 2},{p[3] * 2}  strength {p[0]:.1f}", fill="white")
        for j in (-1, 0, 1): im = Image.open(R + f"{fo}/{p[1] + j:05d}.jpg"); cx, cy = min(max(p[2] * 2, 120), 960), min(max(p[3] * 2, 120), 1800); S.paste(im.crop((cx - 120, cy - 120, cx + 120, cy + 120)), (X + (j + 1) * 240, Y + 20))
    o = R + "look/flicker_" + fo.split("/")[-1] + os.environ.get("TAG", "") + ".jpg"; S.save(o, quality=90); print(o)
def size():
    from PIL import Image, ImageStat
    fo, a, b = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); last = None; bad = []
    for i in range(a, b):
        p = R + f"{fo}/{i:05d}.jpg"
        if not os.path.exists(p): bad.append((i, "missing")); continue
        im = Image.open(p); h = hashlib.md5(im.resize((270, 480)).tobytes()).hexdigest(); m = ImageStat.Stat(im.convert("L").resize((54, 96))).mean[0]
        if im.size[0] * 16 != im.size[1] * 9: bad.append((i, im.size))
        if m < 8: bad.append((i, "black"))
        if h == last: bad.append((i, "repeated"))
        last = h
    print("pictures", b - a, "bad:", bad)
if __name__ == "__main__": {"cam": cam, "flicker": flicker, "size": size}[sys.argv[1]]()
