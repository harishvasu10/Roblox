"""Houses of the town of Egg Hunt: shops with a real room behind the window, homes, clock tower, school. Front stands at z = 0 and looks to -z, x = 0 is the middle, y = 0 the pavement.
"<blender python.exe>" eh_houses.py <version> [name,name]"""
import sys, numpy as np
from eh_mesh import *
VER = sys.argv[1]; ONLY = sys.argv[2].split(",") if len(sys.argv) > 2 else None
CREAM = (246, 236, 214); DARK = (58, 46, 44)
def wall(w, h, holes, z=0., th=.5, x0=0., y0=0., cell=1.3):
    """front wall with real openings: holes = [(x left, x right, y low, y high)]"""
    xs = sorted({-w / 2, w / 2, *[q for a in holes for q in a[:2]]}); ys = sorted({0, h, *[q for a in holes for q in a[2:]]})
    def cut(v): o = []; [o.extend(np.linspace(a, b, max(1, int(np.ceil((b - a) / cell))) + 1)[:-1]) for a, b in zip(v, v[1:])]; return np.array(o + [v[-1]])
    X, Y = cut(xs), cut(ys); S, T = [], []
    for a, b in zip(X, X[1:]):
        for c, d in zip(Y, Y[1:]):
            m, n = (a + b) / 2, (c + d) / 2
            if any(q[0] < m < q[1] and q[2] < n < q[3] for q in holes): continue
            S.append((b - a, d - c, th)); T.append((m + x0, n + y0, z + th / 2))
    return boxes(S, T)
def frame(T, x, y, w, h, c, z=-.10, t=.22, d=.34, sill=True): # wooden frame round an opening, middle x, foot y
    T += [(box((t, h + 2 * t, d), (x - w / 2 - t / 2 + .04, y + h / 2, z), .04), c), (box((t, h + 2 * t, d), (x + w / 2 + t / 2 - .04, y + h / 2, z), .04), c), (box((w, t, d - .06), (x, y + h + t / 2 - .04, z), .04), c)]
    if sill: T.append((box((w + .8, .20, .62), (x, y - .10, z - .12), .05), lt(c, .1)))
def pane(T, x, y, w, h, z=.30, tone=(96, 132, 160), warm=False):
    a = A3(*tone); f = lambda P, N: (a * (.62 + .55 * np.clip((P[:, 1] - y) / h + .25 * np.sin((P[:, 0] - x) * 1.7 + 1), 0, 1.2))[:, None]) if not warm else (A3(255, 206, 132) * (.70 + .30 * np.clip((P[:, 1] - y) / h, 0, 1))[:, None])
    o = surf(lambda u, v: np.stack([x - w / 2 + w * u, y + h * v, np.full_like(u, z)], -1), 6, 6); P, N, U, F = o.all(); m = Mesh(); m.add(P, np.tile(A3(0, 0, -1), (len(P), 1)), U, F); T.append((m, f))
def window(T, x, y, w, h, c, shut=None, box_=False, cur=(250, 244, 232), warm=False, sd=0):
    frame(T, x, y, w, h, c); pane(T, x, y, w, h, .34, warm=warm); T += [(box((.11, h, .12), (x, y + h / 2, .22), .02), c), (box((w - .1, .11, .10), (x, y + h * .58, .22), .02), c)]
    for s in (-1, 1): # curtains with folds behind the glass bars
        k = surf(lambda u, v: np.stack([x + s * (w / 2 - .02 - (w * .30) * u * (1 - .35 * np.sin(v * pi) ** 2)), y + .04 + (h - .08) * v, .30 - .025 * np.cos(u * 14)], -1), 12, 6); P, N, U, F = k.all(); m = Mesh(); m.add(P, nrm(np.c_[.5 * np.sin(P[:, 0] * 30), 0 * P[:, 0], -np.ones(len(P))]), U, F); T.append((m, cur))
    if shut:
        for s in (-1, 1):
            cx = x + s * (w / 2 + .30 + w * .24); T.append((box((w * .46, h + .1, .13), (cx, y + h / 2, -.14), .03), shut)); n = int(h / .24); T.append((boxes(np.tile([[w * .36, .11, .10]], (n, 1)), [(cx, y + .2 + (h - .4) * i / (n - 1), -.225) for i in range(n)], np.tile(rot("x", 24), (n, 1, 1))), dk(shut, .16)))
    if box_:
        T.append((box((w + .5, .46, .56), (x, y - .42, -.62), .05), (150, 92, 58))); rs = np.random.RandomState(sd + 3); m, c2 = leafball(260, (w / 2 + .30, .42, .32), (56, 122, 52), (124, 182, 80), .11, sd); T.append((move(m, (x, y - .20, -.62)), c2)); FL = [(250, 110, 150), (255, 210, 80), (255, 255, 255), (226, 60, 70)]
        for i in range(12): p = (x + rs.uniform(-w / 2 - .1, w / 2 + .1), y + .08 + rs.uniform(0, .18), -.62 + rs.uniform(-.28, .2)); T.append((ball(p, (.12, .08, .12), 6), FL[(i + sd) % 4])); T.append((ball((p[0], p[1] + .06, p[2] - .03), .05, 5), (255, 200, 60)))
def tiles(w, zl, yl, zh, yh, c, sd, back=False):
    """roof slope of overlapping tiles from (zl, yl) up to (zh, yh)"""
    rs = np.random.RandomState(sd); L = np.hypot(zh - zl, yh - yl); a = np.degrees(np.arctan2(yh - yl, abs(zh - zl))); s = 1 if zh > zl else -1; n = int(L / .62); k = int(w / .66); S, T, R, C = [], [], [], []
    for i in range(n):
        t = (i + .5) / n; y, z = yl + (yh - yl) * t, zl + (zh - zl) * t
        for j in range(k): S.append((w / k * .95, .13, L / n * 1.28)); T.append((-w / 2 + (j + .5) * w / k + (.16 if i % 2 else -.16), y + .14 + rs.uniform(-.015, .015), z)); R.append(rot("x", (-a - 5) * s) @ rot("y", rs.uniform(-2, 2))); C.append(A3(*c) * rs.uniform(.74, 1.16) * A3(1, rs.uniform(.96, 1.04), rs.uniform(.94, 1.06)))
    m = boxes(S, T, np.array(R)); return [(m, percol(m, C)), (boxes([(w + .3, .14, L)], [(0, (yl + yh) / 2 - .02, (zl + zh) / 2)], rot("x", -a * s)[None]), dk(c, .45))]
def awning(T, x, y, w, c1, c2, out=2.3, drop=1.05):
    n = int(round(w / .62)); T0 = []
    for i in range(n):
        xa = x - w / 2 + w * i / n; ww = w / n
        f = surf(lambda u, v: np.stack([xa + ww * u, y - drop * v ** 1.25, -.12 - out * v], -1), 1, 8); P, N, U, F = f.all(); N = N * np.sign(N[:, 1:2] + 1e-9); a, b = Mesh(), Mesh(); a.add(P, N, U, F); b.add(P - N * .05, -N, U, F); c = c1 if i % 2 else c2; T += [(a, c), (b, dk(c, .3))]
        g = surf(lambda u, v: np.stack([xa + ww * u, y - drop - v * (.16 + .26 * np.clip(np.sin(u * pi), 0, 1) ** .6), np.full_like(u, -.12 - out)], -1), 8, 2); P, N, U, F = g.all(); a, b = Mesh(), Mesh(); a.add(P, np.tile(A3(0, 0, -1), (len(P), 1)), U, F); b.add(P + A3(0, 0, .04), np.tile(A3(0, 0, 1), (len(P), 1)), U, F); T += [(a, c), (b, dk(c, .3))]
    for s in (-1, 1): T.append((pipe([[x + s * w / 2, y - drop - .02, -.12 - out], [x + s * w / 2, y - drop - 1.0, -.02]], .045, 7), GR))
GR = (54, 58, 64)
def goods(T, kind, x, y, w, sd):
    """what stands in the shop window: y = floor of the window"""
    rs = np.random.RandomState(sd); T += [(box((w, .12, 1.3), (x, y + .06, 1.3), .02), (170, 118, 74)), (box((w, .10, .8), (x, y + 1.62, 1.7), .02), (170, 118, 74)), (box((w, .10, .8), (x, y + 3.0, 1.8), .02), (170, 118, 74))]
    for lv, (yy, z) in enumerate(((y + .12, 1.15), (y + 1.67, 1.6), (y + 3.05, 1.7))):
        n = int(w / .74)
        for i in range(n):
            px = x - w / 2 + (i + .5) * w / n; q = rs.uniform(.85, 1.1)
            if kind == "bread": T.append((ball((px, yy + .20, z), (.30 * q, .21, .22), 9), ((206, 136, 66), (224, 166, 92), (176, 104, 48))[i % 3])); (T.append((ball((px, yy + .52, z), (.22, .16, .18), 8), (232, 180, 110))) if i % 3 == 0 else None)
            elif kind == "toys": c = ((226, 60, 58), (62, 130, 216), (250, 204, 66), (90, 178, 100), (240, 130, 180))[(i + lv) % 5]; T += [(box((.44, .44, .44), (px, yy + .22, z), .04, rot("y", 20 * i)), c)] if i % 2 else [(ball((px, yy + .26, z), .26, 10), c), (ball((px, yy + .64, z), .17, 9), c)] + [(ball((px + s * .13, yy + .78, z), .07, 6), c) for s in (-1, 1)]
            elif kind == "books": T += [(box((.13, .62 + .1 * ((i + k) % 3), .42), (px - .24 + k * .16, yy + .34, z), .015), Color[(i * 2 + k + lv) % 6]) for k in range(4)]
            elif kind == "flowers": T += [(lathe([(0, .36), (.20, .36), (.14, 0), (0, 0)], 10, (px, yy, z)), (186, 104, 70)), (ball((px, yy + .52, z), (.27, .22, .24), 8), (78, 146, 66))] + [(ball((px + .16 * np.sin(k * 2.1), yy + .66 + .05 * (k % 2), z - .10 - .05 * k), .09, 6), ((250, 120, 160), (255, 212, 90), (255, 255, 255), (176, 120, 230))[(i + k) % 4]) for k in range(4)]
            elif kind == "hats": T += [(lathe([(0, .46), (.19, .44), (.21, .12), (.38, .08), (.38, .04), (0, .04)], 16, (px, yy, z)), ((60, 70, 110), (200, 70, 70), (240, 210, 140), (70, 130, 110))[(i + lv) % 4])]
            else: T += [(lathe([(0, .5), (.12, .5), (.13, .40), (.20, .34), (.20, 0), (0, 0)], 12, (px, yy, z)), ((214, 80, 60), (90, 150, 80), (240, 180, 70), (130, 80, 150))[(i + lv) % 4]), (lathe([(0, .56), (.14, .56), (.14, .48), (0, .48)], 12, (px, yy, z)), (240, 230, 210))]
Color = [(186, 50, 52), (48, 92, 150), (228, 178, 70), (72, 130, 84), (110, 70, 130), (226, 214, 190)]
def door(T, x, w, h, c, z=.18, glass=True, y=.30):
    frame(T, x, y, w, h, CREAM, sill=False); T.append((box((w, h, .16), (x, y + h / 2, z), .03), var(c, .08, 2.6)))
    if glass: pane(T, x, y + h * .46, w * .66, h * .42, z - .10, (120, 150, 170)); T += [(box((.09, h * .42, .08), (x, y + h * .67, z - .12), .02), CREAM), (box((w * .70, .10, .08), (x, y + h * .46, z - .12), .02), CREAM), (box((w * .70, .10, .08), (x, y + h * .88, z - .12), .02), CREAM)]
    for k in (0,) if glass else (0, 1, 2): T.append((box((w * .66, h * (.30 if glass else .25), .07), (x, y + h * (.22 + k * .31), z - .10), .04), dk(c, .14)))
    T += [(ball((x + w * .37, y + h * .46, z - .20), .10, 8), (232, 190, 90)), (box((w + 1.1, .30, 1.3), (x, .15, -.42), .05), (178, 172, 164))]
def shop(nm, w, c, trim, roof, kind, aw, floors=1, style="s", d=9., side=1, shut=None, timber=False, sd=0, lit=False):
    T = []; G0 = 9.0; FH = 6.6; H = G0 + FH * floors; wx, ww, wy, wh = -side * w * .17, w * .50, 1.9, 4.5; dx, dw, dh = side * w * .32, 2.7, 6.2; holes = [(wx - ww / 2, wx + ww / 2, wy, wy + wh), (dx - dw / 2, dx + dw / 2, 0, .3 + dh)]; up = []; nx = 3 if w > 13 else 2
    for f in range(floors):
        for i in range(nx): up.append((-w / 2 + w * (i + .5) / nx, G0 + 1.5 + f * FH, 2.1, 3.4))
    holes += [(x - a / 2, x + a / 2, y, y + b) for x, y, a, b in up]; T.append((wall(w, H, holes), var(c, .07, .9, sd, .80, 5.)))
    T.append((boxes([(.5, H, d - .5), (.5, H, d - .5), (w - 1, H, .4)], [(-w / 2 + .25, H / 2, .5 + (d - .5) / 2), (w / 2 - .25, H / 2, .5 + (d - .5) / 2), (0, H / 2, d - .2)]), dk(c, .10)))
    # room behind the shop window: floor, back wall, sides, ceiling, warm lamp
    T += [(boxes([(ww + 1, .2, 2.6), (ww + 1, wh + 1.2, .2), (.2, wh + 1.2, 2.6), (.2, wh + 1.2, 2.6), (ww + 1, .2, 2.6)], [(wx, wy - .12, 1.82), (wx, wy + wh / 2, 3.1), (wx - ww / 2 - .45, wy + wh / 2, 1.8), (wx + ww / 2 + .45, wy + wh / 2, 1.8), (wx, wy + wh + .45, 1.8)]), (214, 184, 140) if lit else (150, 122, 92))]; goods(T, kind, wx, wy + .02, ww, sd)
    frame(T, wx, wy, ww, wh, trim, z=-.12, t=.30, d=.44); [T.append((box((.12, wh, .14), (wx - ww / 2 + ww * k / 3, wy + wh / 2, .24), .02), trim)) for k in (1, 2)]; T.append((box((ww, .12, .14), (wx, wy + wh * .74, .24), .02), trim)); n = int(ww / 1.1)
    T.append((box((ww + .5, 1.2, .18), (wx, .92, -.10), .03), trim)); [T.append((box((ww / n - .3, .8, .10), (wx - ww / 2 + ww * (i + .5) / n, .92, -.20), .04), dk(trim, .12))) for i in range(n)]
    door(T, dx, dw, dh, trim if sum(trim) < 620 else (130, 60, 50)); T.append((box((w + .1, .5, .30), (0, .25, -.02), .04), (150, 146, 140)))
    T += [(box((w * .94, 1.25, .26), (0, 8.12, -.16), .05), trim), (box((w * .98, .22, .54), (0, 8.86, -.24), .05), lt(trim, .15)), (box((w * .98, .16, .44), (0, 7.42, -.20), .04), lt(trim, .15))]
    if aw: awning(T, wx, 7.3, ww + 1.0, aw[0], aw[1])
    for i, (x, y, a, b) in enumerate(up): window(T, x, y, a, b, CREAM, shut, i % 2 == sd % 2, warm=lit and i % 3 == 0, sd=sd + i)
    if timber: # dark beams on the upper floor
        B = [(box((w + .06, .34, .26), (0, G0 + .22, -.06), .04), DARK), (box((w + .06, .34, .26), (0, H - .2, -.06), .04), DARK)]
        for k in range(nx + 1): B.append((box((.34, H - G0 - .4, .25), (-w / 2 + .2 + (w - .4) * k / nx, (G0 + H) / 2, -.055), .04), DARK))
        for k in range(nx): x = -w / 2 + w * (k + .5) / nx; B += [(box((.24, 1.5, .20), (x + s * (w / nx / 2 - .75), G0 + 1.0, -.03), .03, rot("z", s * 42)), DARK) for s in (-1, 1)]
        T += B
    else: T += [(box((w + .1, .24, .22), (0, G0 + .30, -.05), .04), lt(c, .4))]; S = [(.62 if k % 2 else .44, .42, .16) for k in range(int(H / .5))]; T += [(boxes(S, [(s * (w / 2 - S[k][0] / 2 + .04), .75 + k * .5, -.06) for k in range(len(S))]), lt(c, .35)) for s in (-1, 1)]
    rh = d * .50 if style == "s" else w * .42
    if style == "s":
        T += tiles(w + 1.1, -.95, H - .15, d / 2, H + rh, roof, sd) + tiles(w + 1.1, d + .95, H - .15, d / 2, H + rh, roof, sd + 1); T += [(pipe([[-w / 2 - .5, H - .22, -1.08], [w / 2 + .5, H - .22, -1.08]], .17, 9), GR), (box((w + 1.2, .30, .46), (0, H + rh + .10, d / 2), .1), dk(roof, .2))]
        for s in (-1, 1): m = Mesh(); m.add(np.array([[s * w / 2, H - .1, 0], [s * w / 2, H - .1, d], [s * w / 2, H + rh - .1, d / 2]]), np.tile(A3(s, 0, 0), (3, 1)), np.zeros((3, 2)), np.array([[0, 1, 2]])); T.append((m, dk(c, .10)))
        T.append((pipe([[side * (w / 2 - .32), H - .4, -.62], [side * (w / 2 - .32), H - 1.2, -.24], [side * (w / 2 - .32), .3, -.24]], .13, 8), GR)); T += [(box((1.2, 3.6, 1.2), (-side * w * .28, H + rh * .85, d * .55), .06), (156, 92, 74)), (box((1.5, .3, 1.5), (-side * w * .28, H + rh * .85 + 1.9, d * .55), .06), (176, 170, 160))]
    else:
        a = np.degrees(np.arctan2(rh, w / 2)); R90 = rot("y", 90)
        for s in (-1, 1):
            for m, col in tiles(d + 1.4, -w / 2 - .7, -.7 * rh / (w / 2), 0, rh, roof, sd + s):
                R = rot("y", 90 * s); T.append((move(m, (0, H, d / 2), R), col))
        n = 9; X = np.linspace(-1, 1, n); m = Mesh(); P = np.r_[np.c_[X * w / 2, np.zeros(n) + H - .02, np.zeros(n) + .02], np.c_[X * w / 2, H + rh * (1 - np.abs(X)), np.zeros(n) + .02]]; m.add(P, np.tile(A3(0, 0, -1), (2 * n, 1)), np.zeros((2 * n, 2)), grid(n, 2)); T.append((m, var(c, .07, .9, sd)))
        for s in (-1, 1): L = np.hypot(w / 2 + .7, rh * (1 + 1.4 / w)); T.append((box((L, .36, .26), (s * (w / 4 + .2), H + rh / 2 - .28, -.62), .05, rot("z", -s * a)), trim))
        T.append((lathe([(0, .02), (.95, .02), (1.05, .12), (1.05, .26), (.8, .30)], 26), CREAM)); T[-1] = (move(T[-1][0], (0, H + rh * .36, .02), rot("x", -90)), CREAM); q = lathe([(0, .16), (.86, .16)], 24); T.append((move(q, (0, H + rh * .36, .0), rot("x", -90)), (110, 146, 170))); T += [(box((.09, 1.7, .10), (0, H + rh * .36, -.22), .02), CREAM), (box((1.7, .09, .10), (0, H + rh * .36, -.22), .02), CREAM)]
    write(VER, nm, T); return dict(win=(wx, wy, ww, wh), door=(dx, dw, dh), H=H, w=w)
SH = dict(
    bakery=dict(w=13, c=(250, 214, 160), trim=(176, 66, 56), roof=(178, 92, 66), kind="bread", aw=((214, 62, 58), CREAM), timber=True, sd=1, shut=None),
    toys=dict(w=12, c=(150, 204, 214), trim=(240, 186, 64), roof=(96, 100, 128), kind="toys", aw=((62, 128, 210), (255, 220, 110)), style="g", sd=2, side=-1, shut=(226, 92, 80)),
    flowers=dict(w=11, c=(246, 196, 200), trim=(74, 132, 96), roof=(140, 84, 78), kind="flowers", aw=((90, 164, 110), CREAM), sd=3, shut=(74, 132, 96)),
    books=dict(w=12, c=(222, 208, 176), trim=(54, 78, 116), roof=(92, 96, 108), kind="books", aw=None, floors=2, timber=True, sd=4, side=-1),
    tailor=dict(w=11, c=(196, 178, 222), trim=(104, 62, 112), roof=(164, 84, 66), kind="hats", aw=((132, 88, 158), CREAM), style="g", sd=5, shut=(104, 62, 112)),
    grocer=dict(w=13, c=(236, 226, 190), trim=(66, 120, 74), roof=(186, 98, 62), kind="jars", aw=((232, 146, 56), CREAM), floors=2, sd=6, side=-1, shut=(66, 120, 74)))
INFO = {}
for n, o in SH.items():
    if ONLY is None or n in ONLY: INFO[n] = shop("h_" + n, **o)
# ------------------------------------------------ one wing of a shutter, 1 wide, 1 high, hinge at x 0; colour comes from the piece
if ONLY is None or "shutter" in ONLY:
    T = [(boxes([(.10, 1., .09), (.10, 1., .09), (.80, .07, .09), (.80, .07, .09), (.80, .06, .09)], [(.05, .5, 0), (.95, .5, 0), (.5, .035, 0), (.5, .965, 0), (.5, .5, 0)]), (250, 250, 250)), (boxes(np.tile([[.80, .045, .07]], (16, 1)), [(.5, .10 + .8 * i / 15, 0) for i in range(16)], np.tile(rot("x", 26), (16, 1, 1))), (222, 222, 222)), (boxes([(.80, .9, .02)], [(.5, .5, .03)]), (120, 120, 120))]; write(VER, "shutter", T)
# ------------------------------------------------ clock tower with the town hall under it
if ONLY is None or "clock" in ONLY:
    ST_, T = (214, 200, 176), []; w = 9.; H = 30.; holes = [(-1.7, 1.7, 0, 7.2)] + [(-.8, .8, y, y + 3.2) for y in (10.4, 16.2)]; T.append((wall(w, H, holes, 0, .6), var(ST_, .08, .7, 3, .8, 6))); T.append((boxes([(.6, H, 8.4), (.6, H, 8.4), (w - 1.2, H, .5)], [(-w / 2 + .3, H / 2, 4.8), (w / 2 - .3, H / 2, 4.8), (0, H / 2, 8.7)]), dk(ST_, .08))); door(T, 0, 3.4, 6.9, (112, 66, 48), z=.24, glass=False)
    for y in (10.4, 16.2): window(T, 0, y, 1.6, 3.2, CREAM, None, y < 11, sd=int(y))
    for y, o in ((8.6, .5), (22.2, .6), (30.2, 1.1)): T += [(box((w + o, .5, 9 + o), (0, y, 4.5), .10), lt(ST_, .25)), (box((w + o * .5, .3, 9 + o * .5), (0, y - .42, 4.5), .08), lt(ST_, .1))]
    S = [(.95 if k % 2 else .65, .62, .18) for k in range(42)]; T += [(boxes([q for k, q in enumerate(S) if abs(.8 + k * .72 - 22) > .5 and abs(.8 + k * .72 - 8.4) > .5], [(s * (w / 2 - S[k][0] / 2 + .05), .8 + k * .72, -.06) for k in range(42) if abs(.8 + k * .72 - 22) > .5 and abs(.8 + k * .72 - 8.4) > .5]), lt(ST_, .3)) for s in (-1, 1)]
    T.append((move(lathe([(0, .05), (3.1, .05), (3.25, .22), (3.5, .26), (3.5, 0)], 48), (0, 26.2, -.02), rot("x", -90)), (120, 88, 52))); T.append((move(lathe([(0, .10), (3.08, .10)], 48), (0, 26.2, -.02), rot("x", -90)), (252, 246, 228)))
    for k in range(12): a = k * pi / 6; T.append((box((.22 if k % 3 else .32, .7 if k % 3 else .95, .06), (2.52 * np.sin(a), 26.2 + 2.52 * np.cos(a), -.19), .02, rot("z", -np.degrees(a))), (44, 36, 40)))
    T += [(box((.34, 1.7, .07), (.36, 26.72, -.27), .03, rot("z", -36)), (44, 36, 40)), (box((.22, 2.5, .07), (-1.05, 26.46, -.36), .03, rot("z", 76)), (44, 36, 40)), (move(lathe([(0, .10), (.26, .08), (.26, 0)], 14), (0, 26.2, -.38), rot("x", -90)), (190, 150, 70))]
    rs = np.random.RandomState(3); S, P_, R_, C = [], [], [], []
    for q in range(4): # four-sided pointed roof of tiles
        for i in range(15):
            t = i / 15; hw = (w / 2 + .9) * (1 - t) + .12; n = max(1, int(2 * hw / .8)); y = 30.5 + 9.6 * t
            for j in range(n): S.append((2 * hw / n * .96, .15, .95)); p = A3(-hw + (j + .5) * 2 * hw / n, y + .30, -hw); r_ = rot("y", 90 * q); P_.append(r_ @ p + A3(0, 0, 4.5)); R_.append(r_ @ rot("x", -62)); C.append(A3(86, 124, 122) * rs.uniform(.78, 1.16))
    m = boxes(S, P_, np.array(R_)); T += [(m, percol(m, C)), (move(lathe([(.06, 10.4), (w / 2 * 1.36 + .9, 0)], 4), (0, 30.4, 4.5), rot("y", 45)), (50, 74, 74)), (lathe([(0, 43.2), (.08, 43.0), (.10, 41.4), (.42, 41.0), (.42, 40.6), (.14, 40.2), (.22, 39.4)], 14, (0, 0, 4.5)), (226, 184, 90))]; write(VER, "h_clock", T)
# ------------------------------------------------ homes for the back rows (two kinds, coloured walls are painted white, the piece gives the colour... so four copies)
if ONLY is None or "homes" in ONLY:
    for i, (w, H, c, roof, sh) in enumerate((((12, 10, (244, 222, 178), (176, 84, 62), (92, 128, 96))), (10.5, 13, (206, 222, 226), (104, 108, 126), (64, 92, 134)), (13, 9, (240, 190, 170), (150, 84, 70), (120, 70, 60)), (11, 12, (226, 214, 236), (132, 92, 88), (98, 82, 130)))):
        T = []; d = 9; W_ = [(x, y, 1.9, 2.7) for y in ((2.6, 7.4) if H > 11 else (2.8,)) for x in (-w * .33, w * .33)] + ([(0, 7.4, 1.9, 2.7)] if H > 11 else []); T.append((wall(w, H, [(-1.2, 1.2, 0, 5.8)] + [(x - a / 2, x + a / 2, y, y + b) for x, y, a, b in W_]), var(c, .07, .9, i, .82, 4))); T.append((boxes([(.5, H, d - .5), (.5, H, d - .5), (w - 1, H, .4)], [(-w / 2 + .25, H / 2, .5 + (d - .5) / 2), (w / 2 - .25, H / 2, .5 + (d - .5) / 2), (0, H / 2, d - .2)]), dk(c, .1))); door(T, 0, 2.4, 5.5, dk(sh, .05), glass=False)
        for k, (x, y, a, b) in enumerate(W_): window(T, x, y, a, b, CREAM, sh, k % 2 == 0, sd=i * 5 + k)
        rh = 4.6; T += tiles(w + 1.1, -.95, H - .15, d / 2, H + rh, roof, i) + tiles(w + 1.1, d + .95, H - .15, d / 2, H + rh, roof, i + 9); T += [(box((w + 1.2, .3, .46), (0, H + rh + .1, d / 2), .1), dk(roof, .2)), (box((1.2, 3.4, 1.2), (w * .26, H + rh * .9, d * .6), .06), (156, 92, 74)), (box((w + .1, .5, .3), (0, .25, -.02), .04), (150, 146, 140))]
        for s in (-1, 1): m = Mesh(); m.add(np.array([[s * w / 2, H - .1, 0], [s * w / 2, H - .1, d], [s * w / 2, H + rh - .1, d / 2]]), np.tile(A3(s, 0, 0), (3, 1)), np.zeros((3, 2)), np.array([[0, 1, 2]])); T.append((m, dk(c, .1)))
        write(VER, "h_home%d" % i, T)
# ------------------------------------------------ school: red brick with single bricks, white windows, two green doors, bell gable
if ONLY is None or "school" in ONLY:
    T = []; w, H, d = 46., 13.5, 10.; wx = [-19.4, -15.2, -11., -6.8, 6.8, 11., 15.2, 19.4]; W_ = [(x, y, 2.7, 3.6) for x in wx for y in (2.2, 8.0)] + [(x, 8.4, 2.2, 3.4) for x in (-2.6, 0, 2.6)]; holes = [(-2.6, 2.6, 0, 7.2)] + [(x - a / 2, x + a / 2, y, y + b) for x, y, a, b in W_]; T.append((wall(w, H, holes, .12, .5, cell=3.), (176, 150, 136))); rs = np.random.RandomState(6); S, P_, C = [], [], []
    for row in range(int(H / .46)):
        y = .55 + row * .46; x = -w / 2 + (.5 if row % 2 else 0)
        while x < w / 2 - .3:
            l = 1.02; cx = x + l / 2; x += l + .06
            if y > H - .3 or any(q[0] - .5 < cx < q[1] + .5 and q[2] - .2 < y < q[3] + .2 for q in holes): continue
            S.append((l, .40, .16)); P_.append((cx, y, .06)); C.append(A3(176, 74, 58) * rs.uniform(.78, 1.16) * A3(1, rs.uniform(.92, 1.08), rs.uniform(.92, 1.1)))
    m = boxes(S, P_); T2 = [(m, percol(m, C))]; write(VER, "h_school2", T2)
    T.append((boxes([(.5, H, d), (.5, H, d), (w, H, .4)], [(-w / 2 + .25, H / 2, .6 + d / 2), (w / 2 - .25, H / 2, .6 + d / 2), (0, H / 2, d + .5)]), (160, 70, 56)))
    for k, (x, y, a, b) in enumerate(W_): frame(T, x, y, a, b, (252, 250, 244), z=-.08); pane(T, x, y, a, b, .34); T += [(box((.11, b, .12), (x, y + b / 2, .22), .02), (252, 250, 244)), (box((a - .1, .11, .10), (x, y + b * .5, .22), .02), (252, 250, 244)), (box((a * .8, .5, .03), (x, y + b * .74, .29), .01), ((255, 210, 90), (120, 190, 230), (244, 140, 170))[k % 3])]
    T += [(box((w + .5, .46, .5), (0, .24, -.02), .05), (186, 180, 170)), (box((w + .5, .36, .5), (0, 7.05, -.02), .05), (244, 238, 224))] if False else [(box((w + .5, .46, .5), (0, .24, -.06), .05), (186, 180, 170)), (box((w + .9, .5, .9), (0, H + .1, .2), .08), (248, 244, 232))]
    T += [(boxes([(9.4, .34, 3.2), (8.4, .34, 2.4)], [(0, .17, -1.4), (0, .51, -1.0)]), (196, 190, 180))] + [(lathe([(0, 7.5), (.52, 7.5), (.52, 7.2), (.36, 7.0), (.34, 1.1), (.52, .9), (.52, .6)], 18, (s * 3.6, 0, -1.4)), (250, 246, 236)) for s in (-1, 1)] + [(box((9.2, .9, 3.0), (0, 7.95, -1.0), .08), (250, 246, 236))]
    rh = 5.2; T0 = T; T = []; T += tiles(w + 1.2, -.9, H + .25, d / 2 + .3, H + rh, (112, 74, 70), 3) + tiles(w + 1.2, d + 1.4, H + .25, d / 2 + .3, H + rh, (112, 74, 70), 4); n = 9; X = np.linspace(-1, 1, n); m = Mesh(); P = np.r_[np.c_[X * 6, np.zeros(n) + H + .3, np.zeros(n) - .3], np.c_[X * 6, H + .4 + 5.4 * (1 - np.abs(X)), np.zeros(n) - .3]]; m.add(P, np.tile(A3(0, 0, -1), (2 * n, 1)), np.zeros((2 * n, 2)), grid(n, 2)); T.append((m, (250, 244, 230)))
    for s in (-1, 1): T.append((box((8.4, .5, .5), (s * 3.0, H + 3.15, -.5), .08, rot("z", -s * 42)), (112, 74, 70))); q = boxes([(8.2, .3, 6.)], [(s * 3.0, H + 3.0, 2.6)], rot("z", -s * 42)[None]); T.append((q, (100, 66, 62)))
    T += [(lathe([(0, 1.0), (.18, .98), (.42, .6), (.50, .1), (.72, -.1), (.70, -.2), (0, -.2)], 20, (0, H + 2.4, -.95)), (230, 180, 70)), (box((1.7, .16, .5), (0, H + 3.5, -.7), .04), (112, 74, 70))]
    write(VER, "h_school3", T); T = T0; door2 = []
    for x in (-1.3, 1.3): T += [(box((2.36, 6.2, .2), (x, 3.85, .46), .04), var((58, 122, 88), .07, 2.)), (box((1.7, 2.2, .08), (x, 5.2, .32), .03), (150, 184, 200)), (box((1.7, 1.9, .08), (x, 2.3, .32), .05), (44, 98, 70)), (box((.12, .9, .12), (x + (-.9 if x > 0 else .9), 3.7, .26), .03), (232, 190, 90))]
    frame(T, 0, .68, 5.0, 6.4, (250, 246, 236), z=.0, t=.3, sill=False); write(VER, "h_school", T)
# ------------------------------------------------ fence, 6 wide: white boards with points
if ONLY is None or "fence" in ONLY:
    T = [(boxes([(6., .22, .12), (6., .22, .12)], [(0, .9, .14), (0, 2.3, .14)]), (236, 232, 222))]
    for i in range(9): x = -3 + (i + .5) * 6 / 9; T.append((boxes([(.44, 2.9, .12)], [(x, 1.55, 0)]), (250 - 6 * (i % 3), 248 - 6 * (i % 3), 240 - 6 * (i % 3)))); m = Mesh(); q = np.array([[x - .22, 3.0, -.06], [x + .22, 3.0, -.06], [x, 3.34, -.06], [x - .22, 3.0, .06], [x + .22, 3.0, .06], [x, 3.34, .06]]); m.add(q, np.array([[0, .2, -1]] * 3 + [[0, .2, 1]] * 3, float), np.zeros((6, 2)), np.array([[0, 1, 2], [3, 4, 5]])); T.append((m, (250, 248, 240)))
    write(VER, "fence", T)
manifest("eh_houses.py"); print(INFO); print("done houses")
