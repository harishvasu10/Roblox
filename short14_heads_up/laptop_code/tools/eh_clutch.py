"""Clutchmaw, the living henhouse of "Egg Hunt". python eh_build.py <version letter> [tex|body]
Writes eh_<v>_<piece>.mesh and the picture sets teal, wood, scale, eye. Studs at size 1. He looks to -z, his right = +x (picture left).
Zero point of the house = middle of its floor. Standing: floor 4.0 above the ground, ridge 12.3. doors: hinge, lids: hinge, legs: upper joint, run to -y; toes: run to -z; ramp pieces run to -z."""
import sys, os, json, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WHAT = a[1]; pre = f"eh_{V}_"; I3 = np.eye(3)
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "s12_crook.py"), encoding="utf-8").read(); exec(_src[_src.index("def save_set("):_src.index('if "tex" in WHAT')])
# ---------------------------------------------------------------- pictures
ORANGE, BARE = A3(206, 92, 28), A3(150, 92, 54)
def board(w, h, seed, paint, peel, bare=(A3(98, 66, 44), A3(156, 112, 76)), knots=2):
    """one weathered board, grain runs up and down: colour, height, roughness"""
    rs = np.random.RandomState(seed); y, x = np.mgrid[0:h, 0:w]; wav = noise(w, h, 2, seed + 1, 5) * 7 + noise(w, h, 4, seed + 2, 14) * 2.5; g = np.zeros((h, w))
    for f, k in ((11, .5), (23, .32), (47, .22)): t = np.interp((x + wav) / w * f % f, np.arange(f + 1), rs.uniform(-1, 1, f + 1)); g += t * k
    for _ in range(knots): cx, cy, r0 = rs.uniform(.25, .75) * w, rs.uniform(.05, .95) * h, rs.uniform(5, 9); d = np.hypot((x - cx) * 1.7, y - cy); g += np.exp(-(d / (r0 * 2.2)) ** 2) * np.sin(d * .9) * .9 - 1.1 * np.exp(-(d / r0) ** 2)
    wood = mix(bare[0], bare[1], np.clip(.5 + g * .5 + fbm(w, h, 3, 4, seed + 3) * .35, 0, 1)); hgt = g * .55; rough = np.full((h, w), .82)
    if paint is not None:
        lng = noise(w, h, 9, seed + 4, 14) * .55 + noise(w, h, 22, seed + 5, 40) * .40 + noise(w, h, 48, seed + 6, 150) * .22 + g * .22; edge = np.minimum(x, w - 1 - x) / w; big = fbm(w, h, 2, 3, seed + 7); m = lng + big * .55 + .55 * np.exp(-edge / .05) - peel; off = sm(m, .0, .10); rim = np.exp(-((m + .06) / .07) ** 2)
        p = np.asarray(paint, float) * (1 + .16 * fbm(w, h, 4, 5, seed + 8) + .05 * g)[..., None]; p = mix(p, p * .62, sm(big, .1, .9) * .5); p = mix(p, p * 1.35 + 8, rim * .5 * (off < .5)); c = mix(p, wood, off); hgt = hgt * (.35 + .65 * off) + (1 - off) * 1.5; rough = .62 + .22 * off
        streak = sm(noise(w, h, 18, seed + 9, 3), .35, .9); c = mix(c, c * .66, streak * .35)
    else: c = wood
    e = np.minimum(x, w - 1 - x); c = c * (1 - .62 * np.exp(-e / 2.6))[..., None]; hgt = hgt - 3.2 * np.exp(-e / 2.2); return c, hgt, rough
def strips(name, L):
    W = H = 1024; c = np.zeros((H, W, 3)); h = np.zeros((H, W)); r = np.full((H, W), .8)
    for k, q in enumerate(L): A = slice(k * 128, k * 128 + 128); c[:, A], h[:, A], r[:, A] = q
    save_set(name, c, h, np.clip(r, .04, 1), 1.5)
if WHAT == "tex":
    TE = [A3(q) * .80 + 13 for q in ((28, 94, 96), (24, 84, 90), (34, 104, 102), (22, 76, 84), (30, 98, 106), (26, 86, 86), (38, 106, 100), (20, 78, 86))]
    strips("teal", [board(128, 1024, 100 + k * 13, TE[k], .66 - .09 * (k % 3), (A3(112, 62, 36), A3(180, 100, 54))) for k in range(8)])
    grey = (A3(58, 48, 42), A3(118, 101, 86)); dark = (A3(9, 6, 5), A3(31, 22, 17)); sh = (A3(36, 37, 40), A3(92, 91, 92)); L = [board(128, 1024, 301, A3(176, 92, 46), .60, (A3(84, 54, 36), A3(140, 96, 64))), board(128, 1024, 317, A3(164, 84, 42), .52, (A3(84, 54, 36), A3(140, 96, 64))), board(128, 1024, 331, None, 0, grey, 4), board(128, 1024, 347, None, 0, (A3(92, 72, 54), A3(178, 146, 112)), 3)]
    for sd in (361, 379):
        c, h, r = board(128, 1024, sd, None, 0, sh, 1); ms = sm(fbm(128, 1024, 5, 5, sd + 5) + .25 * noise(128, 1024, 40, sd + 6, 300), .05, .60); c = mix(c, mix(A3(80, 88, 34), A3(136, 142, 58), np.clip(.5 + noise(128, 1024, 60, sd + 7, 460) * .6, 0, 1)), ms * .55); L.append((c, h + ms * 1.4, r + ms * .1))
    L.append(board(128, 1024, 397, None, 0, dark, 2)); c = np.zeros((1024, 128, 3)); h = np.zeros((1024, 128)); r = np.full((1024, 128), .8); y, x = np.mgrid[0:1024, 0:128]
    n = noise(128, 512, 30, 401, 3); c[:512] = mix(A3(112, 78, 34), A3(196, 156, 78), np.clip(.55 + n * .5, 0, 1)); h[:512] = n
    n, n2 = fbm(128, 256, 6, 5, 403), noise(128, 256, 50, 404); c[512:768] = mix(A3(46, 40, 40), A3(140, 70, 34), sm(n + n2 * .15, -.1, .5)); h[512:768] = n2 * .6 + n; r[512:768] = .55 + .2 * sm(n, -.1, .5)
    n, n2 = noise(128, 256, 26, 405, 5), fbm(128, 256, 3, 4, 406); v = (np.arange(256) / 255.)[:, None]; c[768:] = mix(mix(A3(124, 96, 74), A3(30, 27, 28), sm(v + n2 * .12, .05, .42)), A3(76, 70, 68), sm(n, .4, 1.) * .5); h[768:] = n * .5; r[768:] = .30; L.append((c, h, r)); strips("wood", L)
    # scales: 8 x 8, every second row pushed half a scale, repeats without a seam
    N = 1024; y, x = np.mgrid[0:N, 0:N] / N * 8; best = np.full((N, N), 9.); sec = best.copy(); idx = np.zeros((N, N)); rs = np.random.RandomState(9); J = rs.uniform(-.10, .10, (8, 8, 2))
    for j in range(-1, 9):
        for i in range(-1, 9): cx, cy = i + .5 * (j % 2) + .25 + J[j % 8, i % 8, 0], j + .5 + J[j % 8, i % 8, 1]; d = np.hypot((x - cx) * 1.0, (y - cy) * 1.08); k = d < best; sec = np.where(k, best, np.minimum(sec, d)); idx = np.where(k, (j % 8) * 8 + i % 8, idx); best = np.where(k, d, best)
    e = sm(sec - best, .0, .30); tone = rs.uniform(-1, 1, 64)[idx.astype(int)]; f1 = noise(N, N, 200, 77); c = mix(A3(118, 48, 18), A3(204, 104, 40), np.clip(e + tone * .16 * e, 0, 1)); c = mix(c, A3(246, 150, 62), np.exp(-((sec - best - .75) / .28) ** 2) * .28); c = c * (1 + f1 * .06)[..., None]; save_set("scale", c, e * 5 + f1 * .3, np.clip(.46 - .12 * e, .1, 1), 1.6)
    # eye: amber glass, tall slit, dark rim; second picture = what shines by itself
    n = 512; y, x = np.mgrid[0:n, 0:n] / 256. - 1; d = np.hypot(x, y) * 1.08; an = np.arctan2(y, x); rs = np.random.RandomState(5); f = np.interp((an + np.pi) / (2 * np.pi) * 220, np.arange(221), np.r_[(q := rs.uniform(-1, 1, 220)), q[:1]]); n1 = fbm(n, n, 8, 5, 6); q = mix(A3(255, 206, 60), A3(238, 128, 14), sm(d + f * .06 + n1 * .1, .10, .46)); q = mix(q, A3(255, 232, 130), sm(f + n1, .45, 1.) * (1 - sm(d, .3, .55)) * .55); q = mix(q, A3(150, 48, 8), sm(d + f * .03, .52, .68)); lid_ = fbm(n, n, 10, 5, 16); q = mix(q, mix(A3(66, 30, 16), A3(124, 62, 32), np.clip(.5 + lid_ * .6 + .35 * np.sin(d * 46), 0, 1)), sm(d, .70, .76)); q = mix(q, A3(24, 9, 6), np.exp(-((d - .72) / .035) ** 2) * .9); sl = np.abs(x) / np.maximum(.120 * np.sqrt(np.clip(1 - (y / .50) ** 2, 0, 1)), 1e-3); pu = 1 - sm(sl, .85, 1.12); q = mix(q, A3(8, 4, 4), pu); save_set("eye", q, d * 0, d * 0 + .07, 1.); em = (1 - sm(d, .50, .72)) * (1 - pu); png(np.repeat((em * 255)[..., None], 3, 2), pre + "eye_e")
# ---------------------------------------------------------------- boards
RS = np.random.RandomState(21)
def plank(m, L, w, th=.12, strip=0, R=I3, t=(0, 0, 0), bot=0., top=0., bow=0., taper=None, nx=6, v0=None, seed=None, fn=None):
    """board in its own axes: x across, y along 0..L, front looks to -z. bot / top = how ragged the ends are. taper(y 0..1) = width"""
    rs = np.random.RandomState(seed) if seed is not None else RS; ny = max(2, int(np.ceil(L / .7))) if taper is None and fn is None else 9; e = np.r_[-.5, np.linspace(-.5 + min(.10, .04 / w), .5 - min(.10, .04 / w), nx), .5]; n = len(e)
    def jag(k): return np.zeros(n) if not k else np.interp(np.arange(n), np.arange(n), rs.uniform(0, 1, n) ** 1.4 * k)
    b, tp = jag(bot), L - jag(top); q = np.linspace(0, 1, ny + 1)[:, None]; Y = b + (tp - b) * q; W_ = (np.ones_like(q) if taper is None else np.asarray([taper(z) for z in q[:, 0]])[:, None]) * w; X = e * W_; zf = np.zeros_like(Y); zf[:, 0] = zf[:, -1] = min(.035, th * .3); zz = bow * np.sin(np.pi * q) + 0 * Y
    F = np.dstack([X, Y, zz - th / 2 + zf]); B = np.dstack([X, Y, zz + th / 2 - zf]); nf = np.zeros_like(F); nf[..., 2] = -1; nf[:, 0] = [-.7, 0, -.7]; nf[:, -1] = [.7, 0, -.7]; nb = nf * [1, 1, -1]; o = Mesh(); v0 = rs.uniform(0, max(0., .98 - L / 8)) if v0 is None else v0; U = np.dstack([(strip + .045 + .91 * (e + .5) + 0 * Y) / 8, np.clip(v0 + Y / 8, .002, .998)])
    o.add(F.reshape(-1, 3), nf.reshape(-1, 3), U.reshape(-1, 2), grid(n, ny + 1)); o.add(B.reshape(-1, 3), nb.reshape(-1, 3), U.reshape(-1, 2), grid(n, ny + 1))
    for s, k in ((-1, 0), (1, -1)): G = np.stack([F[:, k], B[:, k]], 1); u = np.dstack([np.tile((strip + (.05 if k == 0 else .92) + np.array([0, .04])) / 8, (ny + 1, 1)), np.repeat(U[:, k, 1:], 2, 1)]); o.add(G.reshape(-1, 3), np.tile([s, 0, 0], (2 * ny + 2, 1)), u.reshape(-1, 2), grid(2, ny + 1))
    for s, k in ((-1, 0), (1, -1)): G = np.stack([F[k], B[k]], 0); u = np.stack([U[k], U[k] + [0, .012 * -s]], 0).clip(.002, .998); o.add(G.reshape(-1, 3), np.tile([0, s, 0], (2 * n, 1)), u.reshape(-1, 2), grid(n, 2))
    if fn is not None: o.warp(fn)
    m.join(o, np.asarray(R, float), t)
def ax3(x, y, z): return np.stack([np.asarray(q, float) for q in (x, y, z)], 1)   # where the board's own x, y, z go
UPR = I3; LAY = ax3((0, 1, 0), (-1, 0, 0), (0, 0, 1))   # LAY: board lies across the front, runs to -x
def jit(a): return rot("z", RS.uniform(-a, a)) @ rot("y", RS.uniform(-a, a))
def cell(m, P, N, U, F, z): u0, v0, u1, v1 = z; o = Mesh(); o.add(P, N, np.c_[u0 + (u1 - u0) * np.clip(U[:, 0], 0, 1), v0 + (v1 - v0) * np.clip(U[:, 1], 0, 1)], F); return o
IRON, HORN, STRAW = (.885, .505, .99, .745), (.885, .755, .99, .995), (.885, .005, .99, .495)
def zoned(o, z): return cell(None, *o.all(), z)
def nail(m, p, n=(0, 0, -1), r=.045): o = Mesh(); rivet(o, p, n, r); P, N, U, F = o.all(); m.add(P, N, np.c_[.90 + .08 * (U[:, 0] % 1), .55 + .15 * (U[:, 1] % 1)], F)
def straw(m, p, d, l, w=.045):
    d = nrm(A3(*d)); s = nrm(np.cross(d, RS.normal(size=3))); n = np.cross(d, s); t = np.linspace(0, 1, 5)[:, None]; b = RS.uniform(-.25, .25); C = A3(*p) + d * l * t + n * b * l * t ** 2 + A3(0, -1, 0) * .15 * l * t ** 2; W_ = w * A3(1, 1, .9, .7, .1)[:, None]; P = np.r_[C - s * W_, C + s * W_, C + n * w * .5]; u = RS.uniform(0, .8); U = np.r_[np.c_[np.full(5, u), t], np.c_[np.full(5, u + .15), t], np.c_[np.full(5, u + .07), t]]; F = [(i, i + 1, i + 11) for i in range(4)] + [(i, i + 11, i + 10) for i in range(4)] + [(i + 5, i + 10, i + 11) for i in range(4)] + [(i + 5, i + 11, i + 6) for i in range(4)]; N = np.r_[nrm(np.tile(n - s, (5, 1))), nrm(np.tile(n + s, (5, 1))), np.tile(n, (5, 1))]; m.join(cell(None, P, N, U, np.array(F), STRAW))
def sv(m, name, mat): n = len(m.all()[0]); assert n < 65000, f"{name}: {n} points"; m.save(pre + name, mat)
# ---------------------------------------------------------------- the house
HW, D0, RIDGE, SL = 4.70, 3.60, 7.95, .60; under = lambda x: RIDGE - .22 - SL * abs(x); BX = [3.24, 1.62, 0., -1.62, -3.24]; BY = [4.30, 4.46, 4.52, 4.46, 4.30]; MW, MH = 2.35, 3.10
if WHAT == "body":
    T, W_ = Mesh(), Mesh()
    # front wall: left and right of the mouth, over the mouth, gable over the eyes
    x = -HW + .05
    while x < HW - .1:
        w = min(RS.uniform(.50, .74), HW - .05 - x); cx = x + w / 2; st = RS.randint(8); R = rot("z", RS.uniform(-.7, .7)); z = -D0 + RS.uniform(-.03, .03)
        if abs(cx) > MW + .12: plank(T, 4.45, w * .97, .13, st, R, (cx, -.55, z), bot=.75, bow=RS.uniform(-.03, .03)); nail(W_, (cx, 3.55, z - .07)); nail(W_, (cx + .1, .35, z - .07))
        else: plank(T, .62, w * .97, .13, st, R, (cx, 3.12, z))
        up = under(cx) - 4.92
        if up > .25: plank(T, up, w * .97, .13, (st + 3) % 8, R, (cx, 4.92, z + .01), top=.06); nail(W_, (cx, 5.30, z - .07))
        x += w
    for s in (1, -1): # fields beside the outer eyes
        plank(T, 1.35, .70, .13, 2, I3, (s * 4.30, 3.72, -D0)); [plank(T, 1.45, .36, .13, 5, I3, (s * q, 3.66, -D0 + .01)) for q in (.81, 2.43)]
    for s in (1, -1): # side walls, corner posts, skirt of old shingles
        z = -D0 + .05; R = ax3((0, 0, -s), (0, 1, 0), (-s, 0, 0))
        while z < D0 - .1: w = min(RS.uniform(.52, .74), D0 - .05 - z); plank(T, 5.5, w * .97, .13, RS.randint(8), R @ rot("z", RS.uniform(-.6, .6)), (s * (HW + RS.uniform(-.03, .03)), -.45, z + w / 2), bot=.8); z += w
        for zz, wd in ((-D0 + .16, .50), (0.2, .40), (D0 - .2, .5)): plank(W_, 5.4, wd, .12, 0 if zz < 0 else 1, R, (s * (HW + .13), -.35, zz), bot=.5)
        plank(W_, 5.6, .58, .13, 0, rot("z", s * 1.), (s * (HW - .25), -.65, -D0 - .13), bot=.6); plank(W_, 7.0, .34, .10, 1, ax3((0, 1, 0), (0, 0, 1), (-s, 0, 0)), (s * (HW + .12), 2.05, -D0 + .02))
        for row in range(3):
            zz = -D0 + .25
            while zz < D0: w = RS.uniform(.36, .58); plank(W_, RS.uniform(.75, 1.05), w, .07, RS.choice([4, 5]), R @ rot("x", 9 + RS.uniform(-3, 5)) @ rot("z", RS.uniform(-6, 6)), (s * (HW + .20 + .05 * (2 - row)), -.78 + row * .50, zz), bot=.42, nx=4); zz += w * .93
    x = -HW + .05
    while x < HW - .1: w = min(RS.uniform(.5, .74), HW - .05 - x); cx = x + w / 2; plank(T, under(cx) + .45, w * .97, .13, RS.randint(8), ax3((-1, 0, 0), (0, 1, 0), (0, 0, -1)), (cx, -.45, D0), bot=.8); x += w
    # shingle rows on the front bottom, broken laths under the floor
    for s in (1, -1):
        x = 2.75
        while x < HW + .15: w = RS.uniform(.34, .52); plank(W_, RS.uniform(.8, 1.1), w, .07, RS.choice([4, 5]), rot("x", -8) @ rot("z", RS.uniform(-7, 7)), (s * x, -.80 + RS.uniform(-.1, .1), -D0 - .03), bot=.45, nx=4); x += w * .9
    for k in range(30): x, z = RS.uniform(-3.4, 3.4), RS.uniform(-3.0, 3.0); plank(W_, RS.uniform(.7, 1.5), RS.uniform(.22, .4), .09, RS.choice([2, 6, 4]), rot("y", RS.uniform(0, 180)) @ rot("z", 180 + RS.uniform(-22, 22)), (x, -.15, z), top=.5, nx=4)
    # floor, and the belly under the door like the bow of a boat
    for k in range(11): plank(W_, 2 * D0 - .1, .80, .16, 6 if k % 2 else 2, ax3((1, 0, 0), (0, 0, 1), (0, 1, 0)), (-4.05 + k * .81, -.12, -D0 + .05))
    for k in range(5):
        y0, z0, half = -.10 - k * .36, .74 - .08 * k - .045 * k * k, 3.05 - .05 * k * k
        fb = lambda P, z0=z0, half=half, k=k: np.c_[P[:, 0], P[:, 1], P[:, 2] - z0 * np.clip(1 - ((P[:, 1] - half) / half) ** 2, 0, 1) ** .8] + np.c_[-.10 * np.clip(1 - ((P[:, 1] - half) / half) ** 2, 0, 1), 0 * P[:, 0], 0 * P[:, 0]]
        plank(T, 2 * half, .37, .14, (k * 3 + 1) % 8, LAY, (half, y0 - .16, -D0 - .04 + .05 * k), fn=fb)
    for k in range(13): x = -3.0 + k * .5; dp = .74 * max(0, 1 - (x / 3.05) ** 2) ** .8 + .12; plank(W_, dp, .54, .08, 6, ax3((1, 0, 0), (0, 0, -1), (0, -1, 0)), (x, -.24, -D0 + .06), nx=3)   # dark top of the jaw
    for k in range(5): plank(W_, 6.3, .42, .08, 6, LAY, (3.15, .02 - k * .38, -D0 + .16), nx=3)   # dark wall behind the jaw
    # mouth: arched lintel, jambs, sill, battens over and under the eyes
    ar = lambda k, h: (lambda P: P + np.c_[k * np.clip(1 - ((P[:, 1] - h) / h) ** 2, 0, 1), 0 * P[:, 0], 0 * P[:, 0]])
    plank(W_, 5.7, .42, .20, 0, LAY, (2.85, MH + .16, -D0 - .20), fn=ar(.30, 2.85)); plank(W_, 5.0, .20, .16, 6, LAY, (2.5, MH + .02, -D0 - .02), fn=ar(.27, 2.5))
    for s in (1, -1): plank(W_, 3.35, .26, .22, 2, I3, (s * (MW + .13), -.10, -D0 - .08)); [nail(W_, (s * q, MH + .16 + .30 * (1 - (q / 2.85) ** 2), -D0 - .31), r=.06) for q in (2.6, 1.8, .9)]
    plank(W_, 5.0, .26, .5, 3, ax3((0, 0, 1), (-1, 0, 0), (0, -1, 0)), (2.5, .06, -D0 - .18));
    for y, x0, x1 in ((3.88, 3.95, 3.45), (3.88, -3.45, -3.95)): pass
    plank(T, 1.75, .24, .10, 3, LAY, (HW - .10, 3.32, -D0 - .12)); plank(T, 1.75, .24, .10, 6, LAY, (-2.87, 3.32, -D0 - .12))
    # five nest boxes: frame, dark inside, straw
    for i, (bx, by) in enumerate(zip(BX, BY)):
        zf = -D0 - .20
        for s in (1, -1): plank(W_, 1.22, .13, .42, 2 + i % 2, rot("z", RS.uniform(-1.5, 1.5)), (bx + s * .665, by - .61, zf), nx=3)
        plank(W_, 1.54, .18, .46, 3 - i % 2, LAY @ rot("z", RS.uniform(-1.5, 1.5)), (bx + .77, by - .63, zf - .02), nx=3); plank(W_, 1.50, .15, .40, 2, LAY, (bx + .75, by + .60, zf), nx=3)
        for q in ((ax3((1, 0, 0), (0, 1, 0), (0, 0, 1)), (bx, by - .6, -D0 + .72), 1.2, 1.3), (ax3((0, 0, 1), (0, 1, 0), (1, 0, 0)), (bx + .62, by - .6, -D0 + .35), 1.2, .8), (ax3((0, 0, 1), (0, 1, 0), (1, 0, 0)), (bx - .62, by - .6, -D0 + .35), 1.2, .8), (ax3((0, 0, 1), (1, 0, 0), (0, 1, 0)), (bx - .62, by - .58, -D0 + .35), 1.24, .8), (ax3((0, 0, 1), (1, 0, 0), (0, 1, 0)), (bx - .62, by + .57, -D0 + .35), 1.24, .8)): plank(W_, q[2], q[3], .05, 6, q[0], q[1], nx=3)
        for k in range(9): straw(W_, (bx + RS.uniform(-.52, .52), by - .53, -D0 - .22), (RS.uniform(-.5, .5), RS.uniform(-.5, .35), -1), RS.uniform(.22, .42), .022)
        for s in (1, -1): nail(W_, (bx + s * .665, by - .63, zf - .26), r=.04)
    # boards along the roof edge, king post with its brace, rafter ends
    th_ = np.arctan(SL); LS = (HW + .85) / np.cos(th_)
    for f in (-1, 1):
        for s in (1, -1):
            dn, nn = A3(s * np.cos(th_), -np.sin(th_), 0), A3(s * np.sin(th_), np.cos(th_), 0); zz = f * (D0 + .52); fr = A3(0, 0, -f); p = A3(0, RIDGE - .02, zz) + dn * (LS - .05)
            plank(W_, LS * .55, .56, .17, 0, ax3(nn, -dn, fr), p - nn * .10, bot=.12); plank(W_, LS * .47, .56, .17, 1, ax3(nn, -dn, fr), p - dn * LS * .54 - nn * .07 - fr * .0 + A3(0, 0, f * .03), bot=.10)
            for q in (.4, 1.5, 2.6, 3.7, 4.8, 5.8): nail(W_, p - dn * q - nn * .08 + A3(0, 0, f * .11), (0, 0, f), .05)
    plank(W_, 1.25, .62, .50, 2, I3, (0, RIDGE - .75, -D0 - .74), top=.10); plank(W_, 1.35, .46, .56, 3, LAY, (.67, RIDGE - 1.02, -D0 - .62)); plank(W_, 1.75, .42, .30, 2, rot("x", 24), (0, RIDGE - 2.62, -D0 - .16))
    for s in (1, -1):
        for zz in np.linspace(-D0 + .3, D0 - .3, 5): plank(W_, 1.1, .26, .30, 2, ax3((0, 0, 1), (-s * np.cos(th_), np.sin(th_), 0), (0, 1, 0)), (s * (HW + .72), under(HW) - .62, zz), nx=3)
    # the hall inside: boards, perches, straw nests, ladder
    for k in range(6): plank(W_, 3.6, .84, .08, 6, I3, (-2.1 + k * .84, 0, 1.7));
    for s in (1, -1):
        for k in range(6): plank(W_, 3.6, .84, .08, 6, ax3((0, 0, -s), (0, 1, 0), (-s, 0, 0)), (s * 2.55, 0, -3.0 + k * .84))
    for k in range(6): plank(W_, 5.0, .84, .08, 6, ax3((0, 0, 1), (1, 0, 0), (0, 1, 0)), (-2.5, 3.60, -3.0 + k * .84))
    for y, z in ((1.7, .9), (2.7, 1.3)): o = Mesh(); tube(o, [(-2.5, y, z), (0, y - .05, z), (2.5, y, z)], .09, 8, v01=True); P, N, U, F = o.all(); W_.add(P, N, np.c_[(3 + .1 + .8 * U[:, 0]) / 8, .1 + .5 * U[:, 1]], F)
    for k in range(300): an, q = RS.uniform(0, 6.28), RS.uniform(0, 1) ** .6; px, pz = 2.3 * q * np.cos(an), -.9 + 2.2 * q * np.sin(an); straw(W_, (px, .0 + .30 * (1 - q) + RS.uniform(0, .12), pz), (RS.normal(), RS.uniform(-.1, .35), RS.normal()), RS.uniform(.4, .9), .03)
    for k in range(34): straw(W_, (RS.uniform(-1.9, 1.9), .10, -D0 - .1), (RS.uniform(-.6, .6), RS.uniform(-.6, .2), -1), RS.uniform(.3, .75), .028)
    sv(T, "hullT", "teal"); sv(W_, "hullW", "wood")
    # roof: overlapping crooked shingles, dark boards under them, ridge caps, the comb of broken boards
    m = Mesh(); LR = LS + .12
    for s in (1, -1):
        dn, nn = A3(s * np.cos(th_), -np.sin(th_), 0), A3(s * np.sin(th_), np.cos(th_), 0); B0 = ax3((0, 0, 1), -dn, -nn)
        for k in range(9): plank(m, LR - .15, .92, .10, 6, B0, A3(0, RIDGE, 0) + dn * (LR - .15) + A3(0, 0, -D0 - .36 + .46 + k * .90 - .1) - nn * .03, nx=3)
        n = 9
        for r in range(n):
            q = LR - r * (LR - .25) / n; z = -D0 - .62 + RS.uniform(-.1, .02)
            while z < D0 + .55:
                w = RS.uniform(.55, .92); L = RS.uniform(1.05, 1.30); lift = 8 + RS.uniform(-3, 4) + (RS.rand() < .06) * 14; sag = .10 * np.sin(np.pi * q / LR) * np.cos(z / 4.4 * 1.5)
                if RS.rand() > .012: plank(m, L, w * .96, .10, RS.choice([4, 5]), B0 @ rot("x", lift) @ rot("z", RS.uniform(-4, 4)), A3(0, RIDGE + .10, z + w / 2) + dn * (q + RS.uniform(-.05, .08)) + nn * (.16 - sag), bot=.17, nx=4)
                z += w
        for k in range(12): plank(m, .85, .50, .08, 4 + k % 2, ax3(dn * .8 + nn * .1, (0, .10, -1), -nn), A3(0, RIDGE + .30, -D0 - .1 + .62 * (k + 1)) + dn * .16, bot=.12, nx=4)
    for k in range(24): # the comb: tall in the middle of the back, leaning out
        u = k / 23; s = 1 if k % 2 else -1; z = -1.0 + u * 5.0; h = (1.3 + 2.1 * np.sin(np.pi * min(1, .20 + u * .95)) ** 1.3) * RS.uniform(.75, 1.15); st = [4, 5, 0, 4, 5, 4, 1, 5][k % 8]; plank(m, h, RS.uniform(.40, .66), .14, st, rot("y", RS.uniform(-40, 40)) @ rot("x", 10 + 22 * u + RS.uniform(-6, 6)) @ rot("z", -s * RS.uniform(4, 22)), (s * RS.uniform(.05, .80), RIDGE - .45, z), top=.55, bow=RS.uniform(-.1, .1))
    for k in range(10): z = D0 + .35; x = -3.6 + k * .8; plank(m, RS.uniform(.9, 1.7), .42, .09, RS.choice([4, 5]), rot("x", 38 + RS.uniform(-10, 14)) @ rot("z", -np.sign(x) * RS.uniform(6, 26)), (x, RIDGE - SL * abs(x) - .1, z), top=.5)
    sv(m, "roof", "wood")
    # lid of a nest box: hinge at 0, closed = hangs down. The outside looks to -z
    m = Mesh()
    for k in range(4): plank(m, .98, .315, .07, 2 + (k * 3) % 2, rot("z", RS.uniform(-1.5, 1.5)), (-.465 + k * .31, -.98, -.02 * (k % 2)), bot=.10, nx=4)
    for k in range(4): plank(m, .52, .32, .05, 4 + k % 2, rot("x", -5) @ rot("z", RS.uniform(-3, 3)), (-.465 + k * .31, -.50, -.075), bot=.10, nx=4)
    plank(m, 1.24, .13, .07, 0, LAY, (.62, -.80, .055), nx=3); [nail(m, (x, -.12, -.12), r=.035) for x in (-.4, .4)]; sv(m, "lid", "wood")
    # doors. This one hangs at his right (+x), runs to -x; y 0 = its lower edge
    T, m = Mesh(), Mesh(); DW, DH = 2.33, 3.12
    for k in range(3): plank(T, DH - .06, .755, .12, (k * 3 + 1) % 8, rot("z", RS.uniform(-.4, .4)), (-.39 - k * .772, .03, 0), bot=.04, top=.04)
    for y in (.21, DH - .21): plank(m, DW - .02, .42, .10, 0, LAY, (-.01, y, -.10))
    for x in (.17, DW - .17): plank(m, DH, .34, .11, 1 if x < 1 else 0, I3, (-x, 0, -.11))
    [plank(m, DW - .02, .42, .09, 0, LAY, (-.01, y, .10)) for y in (.21, DH - .21)]; [plank(m, DH, .34, .10, 1 if x < 1 else 0, I3, (-x, 0, .11)) for x in (.17, DW - .17)]; plank(m, DW * .98, .24, .07, 2, LAY @ rot("z", 0), (-.02, DH / 2, .09))
    for y in (.62, DH - .62):
        o = Mesh(); rbox(o, (1.05, .17, .05), .02, .3, t=(-.52, y, -.185), uv=1.5); P, N, U, F = o.all(); m.add(P, N, np.c_[.89 + .09 * (U[:, 0] % 1), .52 + .2 * (U[:, 1] % 1)], F); o = Mesh(); tube(o, [(.03, y - .2, -.13), (.03, y + .2, -.13)], .075, 8, v01=True); m.join(zoned(o, IRON)); [nail(m, (-x, y, -.215), r=.04) for x in (.2, .55, .9)]
    for x in (.17, DW - .17):
        for y in (.2, 1.1, 2.2, DH - .2): nail(m, (-x, y, -.17), r=.04)
    sv(T, "doorT", "teal"); sv(m, "doorW", "wood"); T2, m2 = T.mirror(), m.mirror(); o = Mesh(); rbox(o, (.80, .13, .07), .03, .3, t=(2.10, 1.60, -.21), uv=1.5); rbox(o, (.13, .34, .06), .03, .3, t=(1.88, 1.60, -.19), uv=1.5); P, N, U, F = o.all(); m2.add(P, N, np.c_[.89 + .09 * (U[:, 0] % 1), .52 + .2 * (U[:, 1] % 1)], F); sv(T2, "doorTL", "teal"); sv(m2, "doorWL", "wood")
    # teeth: split boards. Upper: gum line at 0, down. Lower: up, free in the middle for the ramp
    tp = lambda z: 1.0 - .10 * z - .86 * max(0, (z - .30) / .70) ** 1.35
    def tooth(m, x, y0, l, w, up, z=0.):
        o = Mesh(); plank(o, l, w, .17, RS.choice([2, 3]), I3, (0, 0, 0), taper=tp, nx=5, bow=RS.uniform(-.05, .05)); R = rot("z", RS.uniform(-5, 5) + (0 if up else 180)); m.join(o, R, (x, y0, z + RS.uniform(-.05, .05))); nail(m, (x, y0 + (.13 if up else -.13), z - .10), r=.035)
    U_, L_ = Mesh(), Mesh()
    for k, x in enumerate(np.linspace(-2.10, 2.10, 10)): tooth(U_, x, .24 * (1 - (x / 2.4) ** 2) + .02, [1.15, 1.62, 1.30, 1.72, 1.46, 1.40, 1.78, 1.34, 1.60, 1.12][k], .50, False)
    for k, x in enumerate((-2.14, -1.82, -1.50, -1.20, 1.20, 1.50, 1.82, 2.14)): tooth(L_, x, 0, [1.35, 1.95, 1.55, 1.80, 1.62, 1.90, 1.50, 1.42][k], .40, True, -.24)
    for k, x in enumerate((-1.98, -1.66, -1.34, 1.35, 1.66, 1.98)): tooth(L_, x, 0, [1.1, .9, 1.2, 1.0, 1.25, .9][k], .34, True, -.03)
    sv(U_, "teethU", "wood"); sv(L_, "teethL", "wood")
    # ramp in pieces: each .72 long, runs from 0 to -z, top side up; rampS carries a slat; rampE = torn end
    def rp(nm, slat, end):
        m = Mesh(); FL = ax3((1, 0, 0), (0, 0, -1), (0, -1, 0))
        for k in range(4): plank(m, .80 if not end else RS.uniform(.62, 1.0), .46, .13, [3, 2, 3, 2][k], FL, (-.705 + k * .47, 0, .04), top=.45 if end else 0, nx=5, v0=.1 + .2 * k)
        if slat: plank(m, 1.98, .24, .13, 0, ax3((0, 0, 1), (-1, 0, 0), (0, -1, 0)), (.99, .125, -.36), bot=.05, top=.05); [nail(m, (x, .19, -.36), (0, 1, 0), .035) for x in (-.7, -.2, .25, .7)]
        for s in (1, -1): plank(m, .80, .14, .16, 2, FL, (s * .80, -.13, .04), nx=3)
        sv(m, nm, "wood")
    rp("rampP", False, False); rp("rampS", True, False); rp("rampE", False, True)
    m = Mesh(); t = np.linspace(0, 2 * np.pi, 21); C = np.c_[.105 * np.cos(t), .165 * np.sin(t) + .05 * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** .3, 0 * t]; o = Mesh(); tube(o, C, .036, 7, v01=True, closed=False); m.join(zoned(o, IRON)); sv(m, "link", "wood")
    E = surf(lambda u, v: .455 * np.stack([np.sin(v * np.pi) * np.sin(u * 2 * np.pi), np.cos(v * np.pi), -np.sin(v * np.pi) * np.cos(u * 2 * np.pi)], -1), 30, 20) if "surf" in globals() else None
    # ---------------------------------------------------------------- eye, legs
    exec(_src[_src.index("def surf("):_src.index("def limb(")]); exec(_src[_src.index("def limb("):_src.index("def egg(")])
    re_ = .69; E = surf(lambda u, v: re_ * np.stack([np.sin(v * np.pi) * np.sin(u * 2 * np.pi), np.cos(v * np.pi), -np.sin(v * np.pi) * np.cos(u * 2 * np.pi)], -1), 30, 20); P, N, U, F = E.all(); k = P[:, 2] < 0; q = P[:, :2] / re_; o = Mesh(); o.add(P, N, np.c_[.5 + np.where(k, q[:, 0], np.sign(q[:, 0]) * .97) * .49, .5 - np.where(k, q[:, 1], .97) * .49], F); sv(o, "eye", "eye")
    rs9 = np.random.RandomState(9); J = rs9.uniform(-.10, .10, (8, 8, 2))
    def bump(U_, V_): # the same scales as in the picture. U_, V_ in scales
        b = np.full(U_.shape, 9.); s2 = b.copy(); j0 = np.floor(V_).astype(int)
        for dj in (-1, 0, 1):
            j = j0 + dj; i0 = np.floor(U_ - .5 * (j % 2)).astype(int)
            for di in (-1, 0, 1): i = i0 + di; jj = J[j % 8, i % 8]; d = np.hypot(U_ - (i + .5 * (j % 2) + .25 + jj[..., 0]), (V_ - (j + .5 + jj[..., 1])) * 1.08); k = d < b; s2 = np.where(k, b, np.minimum(s2, d)); b = np.where(k, d, b)
        return sm(s2 - b, .0, .55)
    def scaled(R, nu, rows, amp, nseg=72, flat=1., axisz=False, ridge=0.):
        """limb of rows (y, radius x, radius z, x, z) with nu scales round and rows of scales along it"""
        f = limb(R); nv = max(20, int(rows * 9));
        def fn(u, v): P = f(u, np.clip(v, 0, 1)); C = f(0 * u, np.clip(v, 0, 1)) * .5 + f(0 * u + .5, np.clip(v, 0, 1)) * .5; d = P - C; b = bump(u * nu, np.clip(v, 0, 1) * rows); return C + d * (1 - amp * .5 + amp * b)[..., None]
        u, v = np.meshgrid(np.linspace(0, 1, nseg + 1), np.linspace(0, 1, nv + 1)); P = fn(u, v); e = 2e-3; du = fn(u + e, v) - fn(u - e, v); dv = fn(u, np.clip(v + e, 0, 1)) - fn(u, np.clip(v - e, 0, 1)); N = nrm(np.cross(du, dv)); C = P.mean(1, keepdims=True); s = np.sign((N * (P - C)).sum()); N = N * s; bad = np.linalg.norm(np.cross(du, dv), axis=-1) < 1e-10; N[bad] = nrm(P - C)[bad]; o = Mesh(); o.add(P.reshape(-1, 3), N.reshape(-1, 3), np.c_[u.ravel() * nu / 8, v.ravel() * rows / 8], grid(nseg + 1, nv + 1)); return o
    m = scaled([(.55, .30, .30, 0, 0), (.35, .85, .90, 0, 0), (-.2, 1.12, 1.18, 0, 0), (-1.0, 1.02, 1.05, 0, 0), (-1.8, .80, .84, 0, 0), (-2.5, .66, .72, 0, 0), (-2.8, .42, .46, 0, 0)], 16, 11, .13, 128); sv(m, "legU", "scale")
    m = scaled([(.42, .38, .42, 0, 0), (.1, .92, .98, 0, 0), (-.5, .84, .88, 0, 0), (-1.2, .76, .78, 0, 0), (-1.9, .78, .82, 0, 0), (-2.35, .92, .96, 0, 0), (-2.75, .60, .66, 0, 0)], 11, 12, .13, 100); sv(m, "legL", "scale")
    m = scaled([(.55, .30, .30, 0, 0), (.30, .74, .78, 0, 0), (-.10, .98, 1.02, 0, 0), (-.45, 1.02, 1.05, 0, 0), (-.68, .80, .84, 0, 0), (-.76, .20, .20, 0, 0)], 14, 6, .12, 112); sv(m, "palm", "scale")
    toz = rot("x", 90)
    def lay(m): o = Mesh(); o.join(m, ax3((1, 0, 0), (0, 0, 1), (0, 1, 0))); return o # -y becomes -z
    sv(lay(scaled([(.30, .30, .26, 0, 0), (.05, .52, .46, 0, 0), (-.5, .47, .42, 0, 0), (-1.0, .43, .39, 0, 0), (-1.3, .24, .22, 0, 0)], 8, 6, .13, 72)), "toeA", "scale"); sv(lay(scaled([(.28, .22, .20, 0, 0), (.05, .44, .40, 0, 0), (-.45, .41, .38, 0, 0), (-.85, .45, .42, 0, 0), (-1.06, .34, .32, 0, 0)], 8, 5, .13, 72)), "toeB", "scale")
    t = np.linspace(0, 1, 16)[:, None]; an = t[:, 0] * 1.05; C = np.c_[0 * an, .06 - .62 * (an / 1.05) ** 1.9 * 1.0 + .10 * np.sin(an * 2), -.70 - 1.42 * np.sin(an) / np.sin(1.05)]; o = Mesh(); tube(o, C, .335 * (1 - t[:, 0] ** 1.5) ** .85 + .008, 14, v01=True); sv(zoned(o, HORN), "claw", "wood")
    v = lambda q: "V(%s)" % ",".join("%g" % x for x in q); open(os.path.join(R0, "src", "EHManifest.luau"), "w").write("-- written by tools/eh_clutch.py\nlocal V = Vector3.new\nreturn {\n%s\n\t_pre = \"%s\", _box = {%s}, _d0 = %g, _mw = %g, _mh = %g,\n}\n" % ("\n".join('\t%s = {%s, %s, "%s", "%s"},' % (k.split("_", 2)[2], v(q["size"]), v(q["c"]), q["mat"], k) for k, q in MAN.items()), pre, ", ".join(v((x, y, -D0)) for x, y in zip(BX, BY)), D0, MW, MH)); print({k.split("_", 2)[2]: q["tris"] for k, q in MAN.items()}, sum(q["tris"] for q in MAN.values()))
for n in os.listdir(OUT):
    if n.startswith(pre): os.makedirs(SAFE, exist_ok=True); shutil.copy2(os.path.join(OUT, n), os.path.join(SAFE, n))
print("done", WHAT)
