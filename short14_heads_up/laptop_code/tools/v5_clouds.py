"""Realistic clouds for the fix round: a small 3D cloud (heaped, flat base, billows of many sizes) lit by a sun from the upper left in front, with its own shadow.
5 heaped clouds s12_c5_0..4.png and 2 thin high ones s12_c5_h0..1.png, 1024x512, see-through -> source and the folders given. Blender's python.
python v5_clouds.py [k,k,..|h] folder folder"""
import numpy as np, sys, time, os
sys.path.append(r"C:\Python313\Lib\site-packages")
from PIL import Image, ImageFilter
R = r"SHORT14_FOLDER" + "\\"; T0 = time.time(); W, H, D = 1024, 512, 72
WHAT = sys.argv[1] if len(sys.argv) > 1 else "0,1,2,3,4,h"; OUT = [R + "source\\"] + [a.rstrip("\\/") + "\\" for a in sys.argv[2:]]
def worley(n, c, seed): # tile n^3, c cells a side, 1 in the middle of a cell and 0 at its border
    r = np.random.default_rng(seed); P = r.random((c, c, c, 3)).astype(np.float32); g = (np.arange(n, dtype=np.float32) + .5) / n * c; i = np.floor(g).astype(int); f = g - i; best = np.full((n, n, n), 9., np.float32)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for d in (-1, 0, 1):
                q = P[np.ix_((i + a) % c, (i + b) % c, (i + d) % c)]; e = (q[..., 0] + a - f[:, None, None]) ** 2 + (q[..., 1] + b - f[None, :, None]) ** 2 + (q[..., 2] + d - f[None, None, :]) ** 2; np.minimum(best, e, out=best)
    return 1 - np.clip(np.sqrt(best), 0, 1)
def soft(n, seed, b=1.9): # smooth noise tile n^3
    r = np.random.default_rng(seed); f = np.fft.rfftn(r.normal(size=(n, n, n)).astype(np.float32)); k = np.sqrt(np.fft.fftfreq(n)[:, None, None] ** 2 + np.fft.fftfreq(n)[None, :, None] ** 2 + np.fft.rfftfreq(n)[None, None, :] ** 2) * n; k[0, 0, 0] = 1e9; g = np.fft.irfftn(f * k ** (-b - .5), s=(n, n, n), axes=(0, 1, 2)); return (g / g.std()).astype(np.float32)
def samp(t, x, y, z): # soft lookup in a tile; x, y arrays of a picture, z a number
    n = t.shape[0]; X, Y = x % n, y % n; Z = z % n; i, j, k = np.floor(X).astype(np.int32), np.floor(Y).astype(np.int32), int(Z); a, b, c = (X - i).astype(np.float32), (Y - j).astype(np.float32), Z - k; i1, j1, k1 = (i + 1) % n, (j + 1) % n, (k + 1) % n; i %= n; j %= n; k %= n
    A, B = t[k], t[k1]; f = lambda T: (T[j, i] * (1 - a) + T[j, i1] * a) * (1 - b) + (T[j1, i] * (1 - a) + T[j1, i1] * a) * b
    return f(A) * (1 - c) + f(B) * c
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def heaped(k):
    rng = np.random.default_rng(70 + k); base = 404.; dens = np.zeros((D, H, W), np.float32); zs = (np.arange(D) - D / 2 + .5) * 5.2 # depth step 5.2 points
    B = [] # big heaps: middle, radius
    for i in range(3 + k % 3): x = W * rng.uniform(.27, .73); h = rng.uniform(.55, 1) * (1 - abs(x / W - .5) * 1.1); r = 78 + 62 * h; B += [(x + rng.uniform(-30, 30), base - 46 - q * r * .95, rng.uniform(-45, 45), r * (1.0 - .17 * q)) for q in range(1 + int(h * 2.4))]
    for i in range(15): x = W * rng.uniform(.15, .85); e = 1 - (2 * x / W - 1) ** 2; B.append((x, base - 22 - rng.uniform(0, 44) * e, rng.uniform(-80, 80), 30 + 46 * e * rng.uniform(.6, 1)))
    ox, oy = rng.uniform(0, 500, 2)
    for d in range(D):
        z = zs[d]; s = np.full((H // 4, W // 4), 1e3, np.float32) # the rough shape on a small picture, then enlarged
        for bx, by, bz, r in B: e = np.sqrt((xx[::4, ::4] - bx) ** 2 + ((yy[::4, ::4] - by) * 1.10) ** 2 + (z - bz) ** 2) - r; s = -18 * np.logaddexp(-s / 18, -e / 18)
        s = np.asarray(Image.fromarray(s.astype(np.float32)).resize((W, H), Image.BICUBIC))
        m = s < 64
        if not m.any(): continue
        x, y = xx[m] + ox, yy[m] + oy; zz = z + 400.; wx = samp1(SO, x * .11, y * .11, zz * .11) * 7; x, y = x + wx, y - wx * .6
        b = samp1(W1, x * .30, y * .30, zz * .30) * 46 + samp1(W1, x * .74, y * .74, zz * .74) * 24 + samp1(W2, x * .95, y * .95, zz * .95) * 13 + samp1(SO, x * .9, y * .9, zz * .9) * 3.2
        v = -(s[m]) + b - 41 + np.clip(samp1(SO, x * .5, y * .34, zz * .5), 0, 3) * 5; low = np.clip((base + 4 + 5 * samp1(SO, x * .16, y * .02, zz * .16) - yy[m]) / 26, 0, 1); dens[d][m] = np.clip(v / 27, 0, 1) ** 1.6 * low
    # way of the light: from the upper left in front. every row is lit by the row over it, moved a bit
    od = np.zeros_like(dens); T = np.zeros((D, W), np.float32); fz = .10
    for r in range(H):
        T[:, 1:] = T[:, 1:] * .5 + T[:, :-1] * .5; T[1:] = T[1:] * (1 - fz) + T[:-1] * fz; od[:, r] = T; T = T + dens[:, r] * 1.24
    hi = np.clip((base - yy) / 300, 0, 1); C = np.zeros((H, W, 3), np.float32); tr = np.ones((H, W), np.float32)
    for d in range(D):
        a = 1 - np.exp(-dens[d] * .46); o = od[d]; sun = .62 * np.exp(-o * .085) + .30 * np.exp(-o * .022) + .08 * np.exp(-o * .006); sun = sun * (.72 + .28 * (1 - np.exp(-(o + .8) * .55))); amb = .34 + .36 * hi
        c = np.stack([sun * 1.10 + amb * .56, sun * 1.07 + amb * .64, sun * 1.01 + amb * .80], -1); C += c * (a * tr)[..., None]; tr *= 1 - a
    al = 1 - tr; c = C / np.maximum(al, 1e-3)[..., None]; c = 1 - np.exp(-c * 1.62); c = np.clip((c - .30) / .56, 0, 1.02); c = c * np.array([.60, .56, .47]) + np.array([.395, .43, .52]); return c, al
def samp1(t, x, y, z):
    n = t.shape[0]; X, Y = x % n, y % n; Z = z % n; i, j, k = np.floor(X).astype(np.int32), np.floor(Y).astype(np.int32), int(Z); a, b, c = X - i, Y - j, np.float32(Z - k); i1, j1, k1 = (i + 1) % n, (j + 1) % n, (k + 1) % n; i %= n; j %= n; k %= n
    f = lambda T: (T[j, i] * (1 - a) + T[j, i1] * a) * (1 - b) + (T[j1, i] * (1 - a) + T[j1, i1] * a) * b
    return (f(t[k]) * (1 - c) + f(t[k1]) * c).astype(np.float32)
def high(k): # thin high cloud: combed veils
    rng = np.random.default_rng(90 + k); n = 128; x = (xx - W / 2) * np.cos(.16) + yy * np.sin(.16); y = yy * np.cos(.16) - (xx - W / 2) * np.sin(.16); y = y + 22 * np.sin(x / 170 + k * 2) + samp1(SO, x * .05, y * .05, 3.3 + 20 * k) * 14
    a = samp1(SO, x * .035, y * .22, 7. + 30 * k) * .55 + samp1(SO, x * .07, y * .6, 40. + 9 * k) * .30 + samp1(SO, x * .16, y * 1.6, 11. + 9 * k) * .16; g = samp1(SO, x * .04, y * .06, 80. + 7 * k) * .5; a = np.clip(a * .5 + g * .55 + .08, 0, 1) ** 1.2 * .62
    e = np.clip(1 - (abs(xx / W - .5) * 2) ** 3, 0, 1) * np.clip(1 - (abs(yy / H - .5) * 2) ** 2.4, 0, 1); return np.ones((H, W, 3), np.float32) * np.array([.99, .99, 1.]), a * e
def save(c, al, n):
    edge = np.minimum(np.minimum(xx, W - 1 - xx) / 40, np.minimum(yy, H - 1 - yy) / 24).clip(0, 1); al = al * edge; rgb = np.clip(c, 0, .995); m = (al > .02).astype(np.float32); w = np.maximum(al, 1e-4)[..., None]; ims = [Image.fromarray((np.clip(rgb * w, 0, 1)[..., q] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)) for q in range(3)]; wb = np.asarray(Image.fromarray((w[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))).astype(np.float32) + .5
    fill = np.stack([np.asarray(q).astype(np.float32) / wb for q in ims], -1).clip(.6, .97); t = np.clip(al / .10, 0, 1)[..., None]; im = Image.fromarray((np.dstack([rgb * t + fill * (1 - t), al]) * 255).astype(np.uint8), "RGBA")
    for o in OUT: im.save(o + n)
    return im
SO = soft(128, 3); W1, W2 = worley(128, 6, 1), worley(128, 11, 2); print("noise", round(time.time() - T0, 1), flush=True)
sh = Image.new("RGB", (1024, 256 * 4), (86, 156, 224)); i = 0
for w in WHAT.split(","):
    L = [("h", 0), ("h", 1)] if w == "h" else [("c", int(w))]
    for a, k in L:
        c, al = high(k) if a == "h" else heaped(k); im = save(c, al, f"s12_c5_{'h' if a == 'h' else ''}{k}.png"); q = im.resize((512, 256), Image.LANCZOS); j = 5 + k if a == "h" else k; sh.paste(q, (j % 2 * 512, j // 2 * 256), q); print(a, k, "alpha", round(float(al.mean()), 3), round(time.time() - T0, 1), "s", flush=True)
sh.save(R + "look\\clouds5.jpg", quality=88)
