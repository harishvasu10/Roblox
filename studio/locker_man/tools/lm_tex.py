"""Surfaces of the Locker Man and the gym: colour, bumps, roughness, metal. python lm_tex.py <version> [names]   (Studio remembers names: new version = new files)"""
import sys, numpy as np
from lm_lib import png
VER = sys.argv[1]; ONLY = sys.argv[2].split(",") if len(sys.argv) > 2 else None
rng = np.random.default_rng(11)
def noise(b, h=1024, w=1024, ax=1., ay=1.):
    f = np.hypot(np.fft.fftfreq(h)[:, None] * h * ay, np.fft.rfftfreq(w)[None] * w * ax); f[0, 0] = 1
    n = np.fft.irfft2(np.fft.rfft2(rng.standard_normal((h, w))) / f ** b, (h, w)); return (n - n.mean()) / n.std()
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
C = lambda *c: np.array(c, float)[None, None]; mix = lambda a, b, k: a + (b - a) * k[..., None]
def save(n, col, H, R, M, k=6.):
    gx, gy = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * k, (np.roll(H, -1, 0) - np.roll(H, 1, 0)) * k; N = np.dstack([-gx, gy, np.ones_like(gx)]); N /= np.linalg.norm(N, axis=2, keepdims=True)
    g = lambda x: np.repeat(np.clip(np.broadcast_to(x, H.shape), 0, 1)[..., None] * 255, 3, 2)
    def small(a, k): h, w = a.shape[0] // k, a.shape[1] // k; return a[:h * k, :w * k].reshape(h, k, w, k, 3).mean((1, 3))   # Studio gives editable pictures little memory in Play
    q = {"plaster": 2}.get(n, 1); kn = {"door": 2, "brass": 1}.get(n, 1)
    for s, a, k in (("c", col.clip(0, 255), q), ("n", (N * .5 + .5) * 255, q * kn), ("r", g(R), q * 2 * kn), ("m", g(M), q * 2 * kn)): png(small(a, k), f"lm{VER}_{n}_{s}")
    print(n, flush=True)
def scratches(h, w, n, L=(40, 200), seed=3):
    s = np.zeros((h, w)); r = np.random.RandomState(seed)
    for _ in range(n):
        x, y, a, l = r.rand() * w, r.rand() * h, r.rand() * np.pi, r.randint(*L); t = np.arange(l); b = r.uniform(-.002, .002); X = (x + np.cos(a + b * t) * t).astype(int) % w; Y = (y + np.sin(a + b * t) * t).astype(int) % h
        s[Y, X] = np.maximum(s[Y, X], np.sin(np.pi * t / l) * r.uniform(.4, 1))
    return s
def rust(name, h=1024, w=1024, paint=(74, 30, 19), wear=0., edge=None, extra=None):
    big, mid, fine, run = noise(1.9, h, w), noise(1.25, h, w), noise(.35, h, w), noise(1.2, h, w, 1.3, .16)
    x = mid * .75 + big * .55 + run * .25 + fine * .10 + wear
    if edge is not None: x = x + edge
    chip = sm(x, .98, 1.10); halo = sm(x, .45, 1.05) * (1 - chip); deep = sm(x, 1.5, 2.2); s = scratches(h, w, int(90 * h * w / 1e6))
    col = mix(C(*paint) * (1 + .16 * big + .10 * mid + .07 * fine)[..., None], C(108, 48, 21) * (1 + .22 * fine + .1 * mid)[..., None], halo * .62); col = mix(col, C(58, 33, 24) * (1 + .26 * fine + .2 * mid)[..., None], chip); col = mix(col, C(26, 21, 21), deep * .8)
    col = mix(col, C(18, 10, 9), sm(run, .7, 2.3) * .55); col = mix(col, C(130, 98, 80), s * .4 * (1 - chip))
    if extra is not None: col = mix(col, C(12, 8, 8), extra)
    H = (1 - chip) * .55 + fine * .035 * (1 + 2 * chip) + mid * .05 - s * .15; save(name, col, H, .44 + .10 * fine * .4 + .34 * chip + .18 * halo - .1 * sm(big, 0, 2), .25 + .25 * chip - .2 * halo, 3.2)
Y, X = np.mgrid[0:1024, 0:1024] / 1024.
def want(n): return ONLY is None or n in ONLY
if want("rust"): rust("rust", wear=.18)
if want("edge"): rust("edge", 512, 512, (46, 25, 18), .40)
if want("door"):    # one picture for the whole door face, worn at its edges, dirt running down from the vents
    h, w = 2048, 1024; y, x = np.mgrid[0:h, 0:w]; e = np.minimum(np.minimum(x, w - x), np.minimum(y, h - y)).astype(float); drip = np.zeros((h, w))
    for y0, y1 in ((.075, .24), (.76, .93)): yy = y / h; drip = np.maximum(drip, sm(yy, y0, y0 + .03) * np.where(yy > y1, np.exp(-(yy - y1) * 9), 1) * sm(np.minimum(x / w - .2, .8 - x / w), 0, .1))
    run = noise(1.0, h, w, 3, .12); rust("door", h, w, (76, 30, 19), .16, 1.25 * np.exp(-e / 42) + .30 * drip * sm(run, -.5, 1), .50 * drip * sm(run, -.6, 1.4) + .30 * np.exp(-e / 30))
if want("cable"):   # u = round the strand, 0 = outside; v = along it
    w, h = 256, 1024; y, x = np.mgrid[0:h, 0:w]; u, v = x / w, y / h; a, b, f = noise(1.5, h, w), noise(1.1, h, w, .5, 2.), noise(.4, h, w); g = np.abs(np.sin(np.pi * (u * 2 + v * 5 + .10 * a + .05 * b))); groove = sm(g, .42, .02); out = .5 + .5 * np.cos(2 * np.pi * u)
    col = mix(C(36, 28, 26) * (1 + .2 * f + .15 * b)[..., None], C(80, 43, 27) * (1 + .2 * f)[..., None], sm(a + .5 * b, .5, 1.7) * .75); col = mix(col, C(9, 7, 7), groove * .55); col = mix(col, C(118, 100, 90), sm(b + .4 * f, 1.3, 2.6) * out * .45)
    col = col * (.16 + .84 * out ** .8)[..., None]; save("cable", col, .5 * sm(g, 0, .7) + .05 * b + .02 * f, .40 + .12 * f * .3 + .3 * groove + .12 * (1 - out), .32, 5)
if want("claw"):    # v = 0 at the knuckle, 1 at the tip
    w, h = 256, 1024; y, x = np.mgrid[0:h, 0:w]; u, v = x / w, y / h; a, b, f = noise(1.5, h, w), noise(1.2, h, w, 1.6, .10), noise(.4, h, w); out = .5 + .5 * np.cos(2 * np.pi * u)
    col = mix(C(76, 38, 27) * (1 + .22 * f + .2 * b)[..., None], C(40, 31, 29) * (1 + .15 * b)[..., None], sm(v + .10 * a, .1, .75)); col = mix(col, C(14, 9, 9), sm(b, .7, 2) * .75); col = mix(col, C(150, 128, 112), sm(-b, 1.3, 2.4) * .5 * out)
    save("claw", col * (.35 + .65 * out)[..., None], b * .16 + a * .05 + f * .02, .30 + .06 * b + .22 * sm(a, .4, 1.6), .45, 3)
if want("tooth"):
    w, h = 256, 512; y, x = np.mgrid[0:h, 0:w]; u, v = x / w, y / h; a, b, f = noise(1.5, h, w), noise(1.1, h, w, 1.8, .10), noise(.4, h, w); q = v + .13 * a + .05 * b
    col = mix(C(58, 34, 22), C(150, 132, 104), sm(q, .05, .42)); col = mix(col, C(214, 204, 182), sm(q, .45, 1.)); col = col * (1 + .10 * b + .06 * f)[..., None]; col = mix(col, C(74, 40, 24), sm(b, 1.0, 2.1) * .7)
    save("tooth", col, b * .14 + a * .05 + f * .02, .36 + .12 * sm(b, .5, 1.8) + .2 * sm(-q, -.35, 0), .35, 3)
if want("chain"):
    a, f = noise(1.3, 256, 256), noise(.4, 256, 256); k = sm(a, .1, 1.2); save("chain", mix(C(62, 52, 50) * (1 + .2 * f)[..., None], C(112, 58, 32) * (1 + .25 * f)[..., None], k * .85), a * .1 + f * .05, .36 + .4 * k, .65 - .4 * k, 3)
if want("brass"):
    a, f = noise(1.3, 512, 512), noise(.4, 512, 512); s = scratches(512, 512, 70, (20, 110)); k = sm(a, -.4, 1.3); col = mix(C(132, 94, 48) * (1 + .08 * f + .06 * a)[..., None], C(62, 42, 26) * (1 + .2 * f)[..., None], k * .9); save("brass", mix(col, C(232, 196, 130), s * .5), a * .08 + f * .03 - s * .1, .34 + .35 * k, .6 - .3 * k, 3)
if want("skin"):    # the thin arms inside
    a, b, f = noise(1.5, 512, 512), noise(1.1, 512, 512, 1.8, .2), noise(.4, 512, 512); v = np.mgrid[0:512, 0:512][0] / 512; g = sm(v, .60, .86); save("skin", C(44, 37, 37) * ((1 + .22 * b + .12 * f + .1 * a) * g)[..., None], (b * .2 + f * .03) * g, 1 - (.28 - .05 * a) * g, 0., 3)   # black where the arm is still inside
if want("wood"):    # gym floor, 8 boards wide
    n = 10; bw = 1024 // n; row = (X * n).astype(int); off = rng.random(n)[row]; seg = ((Y * 2 + off) % 2).astype(int); tone = rng.uniform(-1, 1, (n, 2))[row, seg]; fx = X * n % 1; fy = (Y * 2 + off) % 1; gr = noise(1.05, 1024, 1024, 1.5, .05); f = noise(.4); gap = np.maximum(sm(np.minimum(fx, 1 - fx), .03, .008), sm(np.minimum(fy, 1 - fy), .004, .001)); big = noise(1.8)
    col = C(150, 92, 48) * (1 + .13 * tone + .07 * gr + .02 * f)[..., None]; col = mix(col, C(40, 22, 12), gap * .8); s = scratches(1024, 1024, 60, (30, 160), 5); save("wood", col, -gap * .35 + gr * .006 + big * .02, .20 + .05 * big * .5 + .03 * gr + .25 * s + .4 * gap, 0., 2.5)
if want("wall"):    # painted blocks
    r = (Y * 8).astype(int); fx = (X * 4 + (r % 2) * .5) % 1; fy = Y * 8 % 1; e = np.minimum(np.minimum(fx, 1 - fx) * 256, np.minimum(fy, 1 - fy) * 128); j = sm(e, 5, 1.5); a, f, b = noise(1.6), noise(.5), noise(1.2, 1024, 1024, 1.6, .2)
    col = C(118, 122, 134) * (1 + .05 * a + .02 * f - .06 * sm(b, .5, 2))[..., None]; col = mix(col, C(58, 60, 70), j * .7); save("wall", col, -j * .4 + f * .02, .62 + .04 * a, 0., 3)

if want("floor"):   # plain polished old stone tiles, very quiet
    n = 2; fx, fy = X * n % 1, Y * n % 1; e = np.minimum(np.minimum(fx, 1 - fx), np.minimum(fy, 1 - fy)) * 512; j = sm(e, 9, 0); t = rng.uniform(-1, 1, (n, n))[(Y * n).astype(int), (X * n).astype(int)]; a, b, f = noise(1.6), noise(1.1), noise(.4); vein = sm(np.abs(noise(1.5)), .06, .0)
    s = scratches(1024, 1024, 70, (30, 200), 5); col = C(50, 44, 42) * (1 + .07 * t + .05 * a + .06 * b + .03 * f)[..., None]; col = mix(col, C(112, 102, 94), vein * .10); col = mix(col, C(26, 22, 22), j * .55); save("floor", col, a * .02, .20 + .05 * np.clip(a, -1, 2) + .16 * s + .25 * j, 0., 2)
if want("plaster"):
    a, f, b = noise(1.7), noise(.5), noise(1.2, 1024, 1024, 1.6, .15); cr = sm(np.abs(noise(1.7)), .025, .0) * sm(a, .2, 1.2); col = C(92, 98, 100) * (1 + .10 * a + .02 * f)[..., None]; col = mix(col, C(40, 40, 40), .45 * sm(b, .3, 2.2) + .7 * cr); save("plaster", col, f * .02 + a * .05 - cr * .4, .72 + .04 * a, 0., 3)
