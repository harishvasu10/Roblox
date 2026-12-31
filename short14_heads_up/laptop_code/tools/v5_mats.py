"""Pictures of the new materials of the fix round: sand, water (colour, bumps, roughness), foam, wet sand, depth colours of the sea. Every picture joins itself without a seam.
python v5_mats.py folder folder   (Blender's python)"""
import numpy as np, sys, time
sys.path.append(r"C:\Python313\Lib\site-packages")
from PIL import Image
R = r"SHORT14_FOLDER" + "\\"; OUT = [R + "source\\"] + [a.rstrip("\\/") + "\\" for a in sys.argv[1:]]; n = 1024; T0 = time.time()
def nz(b, seed, h=n, w=n, ax=1., ay=1., lo=0):
    r = np.random.default_rng(seed); f = np.fft.rfft2(r.normal(size=(h, w))); ky, kx = np.meshgrid(np.fft.fftfreq(h) * h * ay, np.fft.rfftfreq(w) * w * ax, indexing="ij"); k = np.hypot(kx, ky); k[0, 0] = 1; m = k ** -b * (k >= lo); m[0, 0] = 0; g = np.fft.irfft2(f * m, s=(h, w)); return (g - g.mean()) / g.std()
def sm(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def save(a, name):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    for o in OUT: im.save(o + "s12_q5_" + name + ".png")
def bumps(h, k, name): # h = height, k = strength
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k; l = np.sqrt(dx * dx + dy * dy + 1); save(np.dstack([-dx / l, dy / l, 1 / l]) * 127.5 + 127.5, name)
g8 = lambda a: np.dstack([a, a, a])
yy, xx = np.mgrid[0:n, 0:n] / n * 2 * np.pi
# sand: grains, soft wind ripples that come and go, small dents, a few dark and pale grains
gr, md, bg = nz(.15, 1, lo=60), nz(1.5, 2, lo=6), nz(2.3, 3, lo=3); wr = nz(2.6, 4) * .9; rip = np.sin(yy * 26 + wr * 3.0 + np.sin(xx * 2) * .8) * sm(nz(2.2, 5), -.3, 1.1); h = rip * .55 + md * .9 + gr * .26; bumps(h, .62, "sand_n")
c = np.array([238., 214, 166]) * (1 + md * .022 + gr * .040 + rip * .008)[..., None]; c = c * (1 - .20 * sm(nz(.05, 6, lo=120), 2.5, 3.3))[..., None]; c = c + 26 * sm(nz(.05, 7, lo=120), 2.7, 3.4)[..., None]; save(c, "sand_c"); save(g8(222 - 14 * sm(gr, 1, 3)), "sand_r")
# water: many waves of different length and direction, sharper on top than below
r = np.random.default_rng(8); H = np.zeros((n, n))
for i in range(110):
    k = 3 * (22 / 3) ** r.random() if i < 70 else r.uniform(18, 60); a = r.normal(np.pi / 2, .62); kx, ky = round(k * np.cos(a)), round(k * np.sin(a)); q = np.hypot(kx, ky)
    if q < 2: continue
    H += (1 - np.abs(np.sin((kx * xx + ky * yy) / 2 + r.uniform(0, 6.28))) ** 1.3) * q ** -1.15 * 6
H = (H - H.mean()) / H.std(); bumps(H, 5.2, "sea_n"); save(np.array([232., 240, 243]) * (1 + H * .035)[..., None] + (22 * sm(H, 1.6, 3.4))[..., None], "sea_c"); save(g8(34 + 20 * sm(nz(2, 9), -1, 2)), "sea_r"); li = (np.roll(H, -2, 0) - np.roll(H, 2, 0)) * 1.6 + (np.roll(H, -2, 1) - np.roll(H, 2, 1)) * .8; save(np.array([214., 224, 228]) * (1 + np.clip(H * .05 + li * .30, -.30, .16))[..., None] + (60 * sm(H + li * 1.2, 2.0, 4.2))[..., None], "sea_t")
# foam: lace with holes, the front (top of the picture, to the beach) is a bright rounded edge
def cells(seed, m, h, w):
    r = np.random.default_rng(seed); P = np.c_[r.random(m) * w, r.random(m) * h]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); a = np.full((h, w), 1e9, np.float32); b = a.copy()
    for px, py in P: dx = np.abs(X - px); dx = np.minimum(dx, w - dx); d = np.hypot(dx, Y - py); s = d < a; b = np.where(s, a, np.minimum(b, d)); a = np.where(s, d, a)
    return b - a
hh, ww = 256, 1024; Y, X = np.mgrid[0:hh, 0:ww]; u = X / ww * 2 * np.pi; ce, cf = cells(1, 150, hh, ww), cells(2, 520, hh, ww); fo = nz(1.4, 10, hh, ww); w1 = nz(2.0, 11, hh, ww) * 5
for j, (p, q) in enumerate(((3, 7), (2, 5))):
    e = 44 + 13 * np.sin(u * p + j) + 9 * np.sin(u * q + 1 + j) + 4 * np.sin(u * 17 + 2 * j) + w1 * .5; d = Y - e; lace = np.maximum(1 - sm(ce, 3, 11 + d * .02), .8 * (1 - sm(cf, 1.5, 6))); front = np.exp(-(np.maximum(d - 5, 0) / 13.) ** 1.2) * sm(d, -2, 3); back = sm(d, 0, 6) * (1 - sm(d + fo * 16, 60, 175)); al = np.clip(np.maximum(front * (.86 + fo * .08), lace * back * np.clip(.72 + fo * .22, 0, 1)), 0, 1); save(np.dstack([np.full((hh, ww), 250.), np.full((hh, ww), 253.), np.full((hh, ww), 252.), al * 255]), f"foam{j}")
# wet sand: dark near the water, uneven dry edge at the top
e = 70 + 26 * np.sin(u * 2) + 15 * np.sin(u * 5 + 1) + 8 * np.sin(u * 11 + 2) + w1; al = sm(Y, e - 26, e + 40) * .62; save(np.dstack([np.full((hh, ww), 120.), np.full((hh, ww), 92.), np.full((hh, ww), 58.), al * 255]), "wet")
# depth colours across the whole sea: 1024 points over 2020 studs, shore on top
d = (np.arange(n) + .5) / n * 2020; K = [0, 5, 14, 34, 70, 150, 420, 2020]; col = np.stack([np.interp(d, K, v) for v in ([206, 160, 112, 66, 34, 22, 20, 40], [214, 222, 216, 196, 164, 130, 112, 128], [178, 200, 206, 204, 190, 172, 160, 172])], -1); tex = nz(2.0, 12, n, 256, 1, .25)[..., None] * np.interp(d, [0, 30, 200, 2020], [2, 7, 5, 0])[:, None, None]; save(col[:, None, :] + tex, "sea_d")
print("ok", round(time.time() - T0, 1), "s")
