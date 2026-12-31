# the pictures for street, walls, bricks, cloth and concrete. The old names pointed to files that do not exist, so these surfaces were bare.
# dark and light marks with transparency: the colour of the wall stays. Every picture fits to itself on all sides.
import sys, numpy as np
sys.path.append(r"C:\Python313\Lib\site-packages")
from PIL import Image
R = "SHORT14_FOLDER\\"; C = "HOME_FOLDER\\AppData\\Local\\Roblox\\Versions\\version-f5b76192db064e09\\content\\bubbleboy\\"
def noise(n, beta, seed, lo=0):
    r = np.random.RandomState(seed); f = np.fft.rfft2(r.normal(size=(n, n))); ky, kx = np.meshgrid(np.fft.fftfreq(n) * n, np.fft.rfftfreq(n) * n, indexing="ij"); k = np.hypot(kx, ky); k[0, 0] = 1; g = np.fft.irfft2(f * k ** -beta * (k > lo), s=(n, n)); return (g - g.mean()) / g.std()
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def save(name, v, dark=(58, 44, 36), light=(255, 250, 238)): # v < 0 darker, > 0 lighter, the size is the strength
    a = np.clip(np.abs(v), 0, .92); rgb = np.where((v < 0)[..., None], np.array(dark, float), np.array(light, float)); im = np.dstack([rgb, a * 255]).astype(np.uint8)
    for d in (C, R + "assets\\bubbleboy\\"): Image.fromarray(im, "RGBA").save(d + "s12_q5_" + name + ".png")
    print(name, im.shape, "strength", a.mean().round(3))
# street: laid stones, every one a little different, round edges, light from above left, sand in the joints
n, m = 1024, 9; r = np.random.RandomState(4); gy, gx = np.meshgrid(np.arange(m), np.arange(m), indexing="ij"); px = (gx + .5 + .5 * (gy % 2) * 0 + r.uniform(-.26, .26, (m, m))) / m; py = (gy + .5 + r.uniform(-.22, .22, (m, m))) / m; P = np.c_[px.ravel(), py.ravel()]
y, x = np.mgrid[0:n, 0:n] / n; x = x + .0022 * noise(n, 1.4, 5, 8); y = y + .0022 * noise(n, 1.4, 6, 8); d1 = np.full((n, n), 9.); d2 = d1.copy(); idx = np.zeros((n, n), int)
for i, (a, b) in enumerate(P):
    dx = np.abs(x - a); dx = np.minimum(dx, 1 - dx); dy = np.abs(y - b); dy = np.minimum(dy, 1 - dy); d = (dx ** 3.2 + dy ** 3.2) ** (1 / 3.2); c = d < d1; d2 = np.where(c, d1, np.minimum(d2, d)); idx[c] = i; d1 = np.where(c, d, d1)
e = (d2 - d1) * m; h = sm(e, .06, .42); tone = r.uniform(-.17, .10, len(P))[idx]; gz = (np.roll(h, 3, 0) - np.roll(h, -3, 0)) + .7 * (np.roll(h, 3, 1) - np.roll(h, -3, 1)); v = (tone + .05 * noise(n, 1.1, 7, 6) + .035 * noise(n, .4, 8, 60) - .55 * np.clip(gz, -.5, .5)) * sm(e, .05, .14) - .46 * (1 - sm(e, .03, .13)); save("cobble", v)
# plaster: trowel marks, soft stains, fine grain
n = 512; q = noise(n, 1.5, 11, 3); s = np.roll(q, 2, 0) - np.roll(q, -2, 0); save("plaster", .085 * s / s.std() + .07 * noise(n, 2.2, 12) + .05 * noise(n, .3, 13, 40))
save("concrete", .10 * noise(n, 1.9, 14) + .07 * noise(n, .2, 15, 60))
# brick: rows of bricks with mortar
y, x = np.mgrid[0:n, 0:n] / n; ro = np.floor(y * 12).astype(int); u = x * 4 + .5 * (ro % 2); co = np.floor(u).astype(int) % 4; fx, fy = (u % 1), (y * 12 % 1); e = np.minimum(np.minimum(fx, 1 - fx) * 3, np.minimum(fy, 1 - fy)); k = r.uniform(-.24, .10, (12, 4))[ro, co]; b = sm(e, .05, .12); g = sm(e, .05, .25); gz = np.roll(g, 2, 0) - np.roll(g, -2, 0); save("brick", (k + .06 * noise(n, .8, 16, 5) - .25 * gz) * b + .34 * (1 - b))
# cloth: woven threads
t = 64; w = np.sin(x * t * 2 * np.pi) * .5 + .5; z = np.sin(y * t * 2 * np.pi) * .5 + .5; ck = (np.floor(x * t) + np.floor(y * t)) % 2; save("fabric", -.17 * np.where(ck > 0, w, z) + .06 + .04 * noise(n, 1.6, 17))
