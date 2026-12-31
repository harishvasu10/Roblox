"""Props of Egg Hunt: painted eggs, shells, baskets, fountain, trees, lambs, bench, lamp, bird bath, mailbox, tubs, bridge, cobbles, playground.
"<blender python.exe>" eh_props.py <version letter + number> [name,name]"""
import sys, numpy as np
from eh_mesh import *
VER = sys.argv[1]; ONLY = sys.argv[2].split(",") if len(sys.argv) > 2 else None
def want(n): return ONLY is None or n in ONLY
def W(n, parts): write(VER, n, parts)
r = np.random.RandomState(5)
# ------------------------------------------------ painted eggs, 1 high, middle in the middle
def eggf(R=.37, top=1.0):
    def f(u, v): y = np.cos(v * pi) * .5; q = np.sin(v * pi) * R * (1 - .28 * np.cos(v * pi) * .5 - .04); return np.stack([np.sin(u * 2 * pi) * q, y, -np.cos(u * 2 * pi) * q], -1)
    return f
def tri(x): return np.abs((x % 1) - .5) * 2
def paint(kind, base, c1, c2):
    def f(P, N):
        a = np.arctan2(P[:, 0], -P[:, 2]) / (2 * pi); y = P[:, 1]; c = np.tile(A3(*base), (len(P), 1))
        def on(k, col): c[k] = col
        if kind == "dots":
            for j, yy in enumerate((-.30, -.10, .10, .29)): n = (6, 8, 7, 5)[j]; d = ((a * n + .5 * j) % 1 - .5) / n * 2 * pi * .34; on(np.hypot(d, y - yy) < .062, c1 if j % 2 else c2)
        elif kind == "stripes":
            for yy, w, q in ((-.33, .04, c1), (-.18, .055, c2), (-.02, .06, c1), (.15, .05, c2), (.31, .035, c1)): on(np.abs(y - yy) < w, q)
        elif kind == "zig": z = tri(a * 9) * .10; on(np.abs(y - .13 - z + .05) < .038, c1); on(np.abs(y + .02 - z + .05) < .030, c2); on(np.abs(y + .17 - z + .05) < .038, c1); on(np.abs(np.abs(y) - .36) < .03, c2)
        elif kind == "waves": on(np.abs(y - .05 * np.sin(a * 2 * pi * 6)) < .035, c1); on(np.abs(np.abs(y) - .20) < .03, c2); q = ((a * 8) % 1 - .5) / 8 * 2 * pi * .3; on(np.hypot(q, np.abs(y) - .31) < .04, c1)
        elif kind == "spiral": on(((y * 4.2 + a) % 1) < .28, c1); on(((y * 4.2 + a + .5) % 1) < .10, c2)
        elif kind == "checks": k = (np.floor(a * 14) + np.floor(y * 11)) % 2 == 0; on(k & (np.abs(y) < .27), c1); on(np.abs(np.abs(y) - .30) < .025, c2)
        elif kind == "flowers":
            for j, yy in enumerate((-.2, .06, .28)):
                n = (5, 6, 4)[j]; d = ((a * n + .5 * j) % 1 - .5) / n * 2 * pi * .35; q = np.hypot(d, y - yy); w = np.arctan2(d, y - yy); on(q < .062 + .03 * np.cos(w * 5), c1); on(q < .026, c2)
        elif kind == "speck": g = np.sin(P[:, 0] * 57 + 3) * np.sin(P[:, 1] * 49 + 1) * np.sin(P[:, 2] * 53 + 2); on(g > .42, c1)
        return c
    return f
WH = (252, 248, 238); EG = [("dots", (240, 84, 120), WH, (255, 214, 80)), ("stripes", (66, 150, 226), (255, 220, 92), WH), ("zig", (255, 206, 66), (222, 62, 78), WH), ("waves", (120, 196, 98), WH, (246, 120, 164)), ("spiral", (156, 96, 206), (255, 220, 110), WH), ("checks", WH, (240, 128, 52), (60, 140, 200)), ("flowers", (110, 206, 214), WH, (250, 190, 60)), ("stripes", (236, 116, 60), WH, (94, 60, 160)), ("dots", (250, 246, 232), (70, 160, 120), (224, 70, 90))]
if want("eggs"):
    for i, (k, b, c1, c2) in enumerate(EG): W("egg%d" % i, [(surf(eggf(), 76, 64), paint(k, b, c1, c2))])
    W("eggblue", [(surf(eggf(), 76, 64), paint("speck", (112, 178, 226), (58, 96, 150), WH))])
if want("shells") or want("blueshells"): # thin empty halves with a broken edge
    BL = ("speck", (112, 178, 226), (58, 96, 150), WH)
    for nm, side, (k, b, c1, c2) in (("shellA", 0, EG[0]), ("shellB", 1, EG[1]), ("shellC", 0, EG[4]), ("shellD", 1, EG[2])) * want("shells") + (("shellblueA", 0, BL), ("shellblueB", 1, BL)) * want("blueshells"):
        g = eggf(); rs = np.random.RandomState(9 + side); K = rs.uniform(-.05, .05, 25); K[-1] = K[0]
        def cut(u): return .5 + np.interp(u % 1, np.linspace(0, 1, 25), K)
        def f(u, v, sc=1.): w = v * cut(u) if side == 0 else cut(u) + (1 - cut(u)) * v; return g(u, w) * sc
        o = surf(f, 72, 26); q = surf(lambda u, v: f(u, v, .95), 72, 26, inside=True); P, N, U, F = o.all(); rim = surf(lambda u, v: f(u, np.full_like(u, 1. if side == 0 else 0.)) * (1 - .05 * v)[..., None], 72, 1); P2, N2, U2, F2 = rim.all(); m = Mesh(); m.add(P2, np.tile(A3(0, -1 if side == 0 else 1, 0), (len(P2), 1)), U2, F2); W(nm, [(o, paint(k, b, c1, c2)), (q, (250, 244, 228) if 'blue' not in nm else lambda P, N: A3(206, 200, 196) * (1 - .62 * np.clip(np.abs(P[:, 1] - np.median(P2[:, 1])) / (.45 * np.ptp(P[:, 1]) + 1e-6), 0, 1) ** .7)[:, None]), (m, (255, 252, 244) if 'blue' not in nm else (226, 222, 216))])
# ------------------------------------------------ baskets: rows of willow round upright sticks, plaited rim, handle. rim radius .62, .56 high
def basket(nm, c, R0=.44, R1=.62, H=.56, oval=1., handle=.95):
    T = []; rows = 9; ns = 20; rs = np.random.RandomState(len(nm))
    for j in range(rows):
        y = .05 + (H - .1) * j / (rows - 1); a = np.linspace(0, 2 * pi, 121); q = R0 + (R1 - R0) * (y / H) ** .8 + .024 * np.cos(a * ns / 2 + j * pi); T.append((pipe(np.c_[np.sin(a) * q * oval, y + 0 * a, np.cos(a) * q], .036, 7), var(np.asarray(c) * rs.uniform(.84, 1.1), .10, 9., j)))
    for i in range(ns): a = 2 * pi * (i + .5) / ns; t = np.linspace(0, 1, 5); q = R0 + (R1 - R0) * t ** .8; T.append((pipe(np.c_[np.sin(a) * q * oval, H * t, np.cos(a) * q], .022, 5), dk(c, .22)))
    a = np.linspace(0, 2 * pi, 141)
    for s in (0, pi): T.append((pipe(np.c_[np.sin(a) * (R1 + .035 * np.cos(a * 14 + s)) * oval, H + .035 * np.sin(a * 14 + s), np.cos(a) * (R1 + .035 * np.cos(a * 14 + s))], .036, 7), var(lt(c, .12), .08, 8.)))
    T.append((lathe([(0, .07), (R0 * .98, .07), (R0 * .98, .02), (0, .02)], 28), dk(c, .3)))
    if handle:
        t = np.linspace(0, pi, 41)
        for s in (0, pi): T.append((pipe(np.c_[np.cos(t) * R1 * oval + .025 * np.cos(t * 13 + s), H + np.sin(t) * handle, .03 * np.sin(t * 13 + s)], .034, 7), var(lt(c, .06), .1, 9.)))
    if oval != 1: T = [(m, k) for m, k in T]
    W(nm, T)
if want("baskets"): basket("basket", (206, 156, 92)); basket("basketB", (150, 96, 56), .42, .56, .62); basket("basketC", (236, 214, 170), .5, .66, .46, 1., 1.05)
# ------------------------------------------------ bench, lamp, bird bath, mailbox, flower tub, gutter, trash can
GR = (52, 62, 66); WD = (164, 110, 66)
if want("street"):
    T = []
    for i, z in enumerate((-.72, -.36, 0, .36)): T.append((box((4.6, .14, .30), (0, 1.36 + .02 * (i % 2), z), .05, None, .6), var(np.asarray(WD) * (1 - .05 * (i % 3)), .10, 3.2, i)))
    for i, y in enumerate((1.84, 2.22, 2.60)): T.append((box((4.6, .30, .12), (0, y, .58 + .10 * i), .05, rot("x", 14), .6), var(np.asarray(WD) * (1 - .06 * (i % 2)), .10, 3.2, 7 + i)))
    for s in (-1, 1):
        T += [(pipe(spline(np.array([[s * 1.8, .06, -.85], [s * 1.8, .7, -.62], [s * 1.8, 1.24, -.80]]), 14), .09), GR), (pipe(spline(np.array([[s * 1.8, .06, .8], [s * 1.8, .8, .45], [s * 1.8, 1.5, .52], [s * 1.8, 2.75, .92]]), 18), .09), GR), (pipe(spline(np.array([[s * 1.8, 1.26, -.84], [s * 1.8, 1.2, -.2], [s * 1.8, 1.26, .5]]), 10), .07), GR), (pipe(spline(np.array([[s * 2.1, 1.3, -.86], [s * 2.1, 1.98, -.8], [s * 2.1, 2.02, .1], [s * 2.1, 1.9, .62]]), 20), .075), GR)]
        for z in (-.85, .8): T.append((ball((s * 1.8, .07, z), (.16, .07, .18), 10), GR))
    W("bench", T)
    T = [(lathe([(.0, 9.95), (.10, 9.9), (.13, 9.6), (.42, 9.34), (.62, 9.12), (.62, 9.0), (.0, 9.0)], 8), GR), (lathe([(.0, 7.62), (.34, 7.62), (.36, 7.5), (.18, 7.3), (.16, 7.1), (.12, 6.9), (.11, 1.9), (.17, 1.8), (.17, 1.55), (.24, 1.4), (.26, .7), (.44, .5), (.48, .1), (.52, 0)], 18), var(GR, .08, 2.)), (lathe([(0, 9.0), (.50, 9.0), (.33, 7.62), (0, 7.62)], 8), (255, 236, 190))]
    for i in range(8): a = 2 * pi * i / 8; T.append((pipe([[.53 * np.sin(a), 9.02, .53 * np.cos(a)], [.35 * np.sin(a), 7.6, .35 * np.cos(a)]], .035, 6), GR))
    T += [(pipe([[-.9, 6.7, 0], [.9, 6.7, 0]], .05, 8), GR)] + [(ball((s * .92, 6.7, 0), .09, 8), GR) for s in (-1, 1)]; W("lamp", T)
    ST = (176, 172, 164); T = [(rough(lathe([(0, 2.62), (.75, 2.66), (1.12, 2.86), (1.20, 2.90), (1.28, 2.84), (1.22, 2.66), (.86, 2.42), (.36, 2.28), (.25, 2.1), (.22, 1.4), (.30, .8), (.42, .55), (.70, .4), (.74, .1), (.76, 0)], 36), .010, 7.), var(ST, .10, 3.1)), (lathe([(0, 2.80), (1.02, 2.80)], 36), (120, 176, 196))]; W("birdbath", T)
    MB = (196, 52, 48); T = [(box((.22, 2.9, .22), (0, 1.45, .2), .04), var(WD, .1, 3.)), (surf(lambda u, v: np.stack([-.46 * np.cos(u * pi) , 3.1 + .30 + .44 * np.sin(u * pi), -.8 + 1.7 * v], -1), 24, 6), MB), (box((.94, .46, 1.7), (0, 3.2, .05), .03), MB), (box((1.0, .08, 1.9), (0, 2.94, .05), .03), dk(WD, .2)), (box((.05, .62, .10), (.56, 3.6, .3), .02), (250, 206, 80)), (box((.05, .24, .34), (.56, 3.86, .16), .02), (250, 206, 80))]
    T += [(surf(lambda u, v: np.stack([-.40 * np.cos(u * pi) * v, 3.36 + .40 * np.sin(u * pi) * v, np.full_like(u, .84)], -1), 20, 3), dk(MB, .2)), (box((.80, .40, .04), (0, 3.2, -.80), .015), (44, 26, 26)), (surf(lambda u, v: np.stack([-.40 * np.cos(u * pi) * v, 3.38 + .38 * np.sin(u * pi) * v, np.full_like(u, -.815)], -1), 20, 3), (44, 26, 26)), (box((.84, .07, .80), (0, 2.98, -1.22), .03), lt(MB, .1))]; W("mailbox", T)
    TC = (184, 104, 70); T = [(rough(lathe([(0, 1.02), (.92, 1.02), (.96, 1.16), (1.10, 1.16), (1.12, .98), (1.0, .92), (.84, .16), (.90, .12), (.90, 0)], 30), .012, 5.), var(TC, .09, 2.6)), (lathe([(0, 1.05), (.93, 1.05)], 24), (74, 52, 38)), leafball(700, (.98, .62, .98), (52, 116, 50), (118, 178, 80), .13, 4)]; T[-1] = (move(T[-1][0], (0, 1.02, 0)), T[-1][1]); FL = [(250, 120, 160), (255, 214, 90), (255, 255, 255), (232, 70, 80), (170, 120, 230)]
    for i in range(34):
        a, b = i * 2.4, .10 + 1.35 * ((i + .5) / 34) ** .6; p = A3(np.sin(a) * np.sin(b) * 1.02, 1.05 + np.cos(b) * .68, np.cos(a) * np.sin(b) * 1.02)
        for k in range(5): w = k * 2 * pi / 5; T.append((ball(p + .075 * A3(np.sin(w), .2, np.cos(w)), (.062, .034, .062), 6), FL[i % 5]))
        T.append((ball(p + A3(0, .035, 0), .036, 5), (250, 190, 60)))
    W("tub", T)
if want("fountain"): # round stone fountain with two bowls and standing water; rings and drops are moved in the film
    S = (190, 180, 166); T = [(rough(lathe([(4.15, 1.05), (4.75, 1.10), (4.85, 1.02), (4.85, .86), (4.62, .78), (4.62, .30), (4.95, .22), (5.0, 0)], 64), .015, 3.), var(S, .10, 1.7)), (rough(lathe([(4.15, 1.05), (4.10, .95), (4.10, .3)], 64), .01, 3.), var(dk(S, .15), .1, 1.7)), (lathe([(0, .74), (4.12, .74)], 48), (70, 132, 158)), (rough(lathe([(0, 3.55), (1.75, 3.62), (2.15, 3.92), (2.28, 3.95), (2.36, 3.86), (2.2, 3.5), (1.3, 3.15), (.55, 2.95), (.42, 2.6), (.40, 1.9), (.62, 1.5), (.80, 1.2), (.95, .7)], 48), .012, 4.), var(S, .10, 2.)), (lathe([(0, 3.80), (2.02, 3.80)], 36), (96, 158, 180)), (rough(lathe([(0, 5.9), (.12, 5.86), (.22, 5.6), (.12, 5.45), (.30, 5.38), (.85, 5.42), (1.08, 5.62), (1.16, 5.60), (1.06, 5.3), (.5, 5.02), (.24, 4.9), (.20, 4.2), (.34, 3.9), (.42, 3.6)], 36), .008, 5.), var(S, .10, 2.)), (lathe([(.25, 5.52), (.98, 5.52)], 30), (120, 176, 196))]
    n = 26; a = np.arange(n) * 2 * pi / n; T.append((lathe([(5.0, .12), (5.7, .12), (5.75, .05), (5.75, 0)], 64), var(dk(S, .22), .12, 2.))); W("fountain", T)
# ------------------------------------------------ trees: trunk with roots and branches (6.4 high), blossom ball, leaf ball
if want("trees"):
    def trunk(nm, c, sd):
        rs = np.random.RandomState(sd); T = []; L = spline(np.array([[0, -.1, 0], [.06, 1.4, .04], [-.12, 3.0, .08], [.10, 4.6, -.04], [0, 6.2, 0]]), 26); rr = np.interp(np.linspace(0, 1, 26), [0, .06, .2, .7, 1], [.88, .66, .52, .40, .26])
        def bark(P, N): w = np.arctan2(P[:, 0], P[:, 2]); return A3(*c) * (.86 + .16 * np.sin(w * 11 + 1.2 * np.sin(P[:, 1] * 2.1)) * np.sin(P[:, 1] * 1.3 + w * 3) + .08 * wv(P, 3.))[:, None]
        T.append((rough(pipe(L, rr, 26), .035, 4., sd), bark))
        for k in range(6): a = k * 1.05 + .3; T.append((rough(pipe(spline(np.array([[.35 * np.sin(a), .8, .35 * np.cos(a)], [.8 * np.sin(a), .25, .8 * np.cos(a)], [1.35 * np.sin(a + .15), -.06, 1.35 * np.cos(a + .15)]]), 10), np.linspace(.26, .09, 10), 9), .02, 5., k), bark))
        for k in range(6): a = k * 1.13 + sd; y = 3.7 + .42 * k; l = 2.6 - .22 * k; T.append((pipe(spline(np.array([[0, y, 0], [.45 * l * np.sin(a), y + .7, .45 * l * np.cos(a)], [l * np.sin(a), y + 1.7, l * np.cos(a)]]), 10), np.linspace(.24, .07, 10), 9), bark))
        W(nm, T)
    trunk("trunk", (112, 82, 60), 1); trunk("trunkB", (92, 68, 60), 3)
    W("blossom", [leafball(4200, (2.0, 1.75, 2.0), (226, 120, 164), (255, 222, 234), .21, 3, True), (ball((0, .05, 0), (1.66, 1.4, 1.66), 16), (206, 110, 146))]); W("leaves", [leafball(4200, (2.0, 1.75, 2.0), (50, 112, 46), (136, 190, 80), .22, 6, True), (ball((0, .05, 0), (1.66, 1.4, 1.66), 16), (38, 80, 36))])
    W("hedge", [leafball(4200, (2.1, 1.5, 1.2), (46, 104, 44), (116, 172, 72), .18, 7, True), (ball((0, .1, 0), (1.8, 1.2, .95), 16), (34, 74, 34))])
if want("lamb"):
    WO = (250, 244, 232); T = []; rs = np.random.RandomState(2); d = nrm(rs.normal(0, 1, (120, 3))); T.append((ball((0, 1.5, 0), (.72, .68, 1.0), 16), WO)); [T.append((ball(A3(0, 1.5, 0) + q * A3(.70, .64, .98), rs.uniform(.17, .25), 7), np.asarray(WO) * rs.uniform(.93, 1.02))) for q in d]; W("lambbody", T)
    FC = (66, 58, 60); T = [(ball((0, 0, -.18), (.34, .40, .52), 14), FC), (ball((0, -.12, -.62), (.20, .15, .10), 8), (92, 78, 80))]
    for s in (-1, 1): T += [(ball((s * .50, .10, .06), (.30, .10, .15), 9), FC), (ball((s * .20, .10, -.56), .085, 8), (252, 252, 250)), (ball((s * .205, .10, -.625), .05, 7), (16, 14, 16))]
    for i in range(16): a, b = i * 2.4, .2 + .9 * ((i * .618) % 1); T.append((ball((.34 * np.sin(b) * np.sin(a), .30 + .22 * np.cos(b), .12 + .34 * np.sin(b) * np.cos(a)), .16, 7), WO))
    W("lambhead", T); W("lambleg", [(lathe([(0, 0), (.13, 0), (.12, -.6), (.13, -.78)], 10), FC), (lathe([(0, -.76), (.16, -.78), (.17, -.98), (0, -.98)], 10), (34, 30, 32))])
# ------------------------------------------------ cobbles: 12 x 12 studs of single round stones, no pattern can be seen because every piece is turned
if want("cobble"):
    for nm, base, sd in (("cobble", (150, 138, 130), 3), ("cobbleB", (134, 128, 128), 8)): # rows of stones of many lengths, each row bent a little
        rs = np.random.RandomState(sd); g = np.array([-1, -.72, .0, .72, 1]); gx, gy = np.meshgrid(g, g); m = Mesh(); C = []; z = -6.; rows = rs.uniform(.62, .98, 16); rows *= 12 / rows.sum(); ed = np.maximum(np.abs(gx), np.abs(gy)) > .9
        for q in rows:
            n = rs.randint(12, 17); L = rs.uniform(.65, 1.45, n); L *= 12 / L.sum(); x = -6.
            for l in L:
                h = rs.uniform(.04, .10); cr = (np.abs(gx) > .9) & (np.abs(gy) > .9); y = np.where(ed, -.12, h * (1 - .22 * (gx ** 2 + gy ** 2))); k = np.where(cr, .80, 1.); t = rs.uniform(-.03, .03); a, b = l / 2 * .97, q / 2 * .96; X = gx * a * k; Z = gy * b * k; cx, cz = x + l / 2, z + q / 2 + .05 * np.sin(x * .9 + sd); P = np.stack([X * np.cos(t) - Z * np.sin(t) + cx, y, X * np.sin(t) + Z * np.cos(t) + cz], -1).reshape(-1, 3); N = nrm(np.stack([gx ** 3 * .8, np.full_like(gx, 1.), gy ** 3 * .8], -1).reshape(-1, 3)); m.add(P, N, np.zeros((25, 2)), grid(5, 5)); c = np.asarray(base) * rs.uniform(.80, 1.14) * A3(1, rs.uniform(.97, 1.01), rs.uniform(.94, 1.03)); C.append(np.where(ed.ravel()[:, None], c * .5, c)); x += l
            z += q
        C = np.concatenate(C); W(nm, [(m, lambda P, N: C)])# ------------------------------------------------ stone bridge over the brook: goes along z (22 long), 9 wide, arch in the middle, walls with top stones
if want("bridge"):
    S = (166, 156, 148); rs = np.random.RandomState(4); T = []; top = lambda z: 1.55 * np.exp(-(z / 7.0) ** 2) + .02; SZ, TT, RR, CC = [], [], [], []
    for s in (-1, 1): # wall stones, both sides, with the arch left open
        for row in range(15):
            y = -2.6 + row * .46; z = -11 - (row % 2) * .5
            while z < 11:
                l = rs.uniform(.75, 1.35); c = z + l / 2; z += l + .05
                if y + .2 > top(c) + 1.15 or (c / 3.7) ** 2 + ((y + 2.6) / 3.05) ** 2 < 1.05: continue
                SZ.append((.62 + rs.uniform(0, .14), .42, l)); TT.append((s * 4.6, y, c)); RR.append(rot("x", rs.uniform(-1.5, 1.5))); CC.append(np.asarray(S) * rs.uniform(.76, 1.14) * A3(1, rs.uniform(.96, 1.02), rs.uniform(.92, 1.03)))
        for k in range(17): a = pi * (k + .5) / 17; SZ.append((.86, .70, .62)); TT.append((s * 4.6, -2.6 + 3.32 * np.sin(a), 3.98 * np.cos(a))); RR.append(rot("x", np.degrees(a) - 90) if True else I3); CC.append(np.asarray(S) * rs.uniform(.9, 1.2))
        z = -11.
        while z < 11: l = rs.uniform(1.2, 1.7); c = z + l / 2; sl = np.degrees(np.arctan2(top(c + .5) - top(c - .5), 1.)); SZ.append((1.0, .32, l)); TT.append((s * 4.6, top(c) + 1.36, c)); RR.append(rot("x", -sl)); CC.append(np.asarray(S) * rs.uniform(.98, 1.18)); z += l + .04
    m = boxes(SZ, TT, np.array(RR)); T.append((m, percol(m, CC)))
    dk_ = surf(lambda u, v: np.stack([-4.3 + 8.6 * u, top(-13 + 26 * v) - .02 - .10 * np.abs(u - .5) , -13 + 26 * v], -1), 30, 90); T.append((dk_, var((128, 116, 104), .10, 2.2)))
    for i in range(30): # paving stones on the bridge
        for j in range(9): pass
    SZ, TT, RR, CC = [], [], [], []
    for j in range(38):
        z = -12.6 + j * .68; sl = np.degrees(np.arctan2(top(z + .3) - top(z - .3), .6))
        for i in range(11): SZ.append((.70, .16, .60)); TT.append((-3.75 + i * .75 + (.18 if j % 2 else -.18) * (abs(i - 5) < 5), top(z) + rs.uniform(-.02, .025) - .055, z)); RR.append(rot("x", -sl)); CC.append(A3(158, 146, 134) * rs.uniform(.78, 1.12))
    m = boxes(SZ, TT, np.array(RR)); T.append((m, percol(m, CC))); T.append((surf(lambda u, v: np.stack([-4.35 + 8.7 * v, -2.6 + 3.0 * np.sin(u * pi), 3.62 * np.cos(u * pi)], -1), 40, 6, inside=True), var((104, 98, 96), .12, 1.6))); W("bridge", T)
# ------------------------------------------------ playground: slide (goes down to -z), climbing frame, swing
if want("play"):
    RD, YE, BU = (222, 58, 54), (250, 200, 62), (60, 130, 214); T = []; L = spline(np.array([[0, 6.0, 3.4], [0, 5.9, 2.4], [0, 4.6, .6], [0, 2.6, -2.0], [0, 1.0, -4.2], [0, .62, -5.6], [0, .60, -6.4]]), 46)
    sl = surf(lambda u, v: np.stack([1.05 * np.sin((u - .5) * 2.5), np.interp(v, np.linspace(0, 1, 46), L[:, 1]) + .62 * np.abs((u - .5) * 2) ** 3, np.interp(v, np.linspace(0, 1, 46), L[:, 2])], -1), 20, 60); P, N, U, F = sl.all(); N = N * np.sign(N[:, 1:2] + 1e-9); a = Mesh(); a.add(P, N, U, F); b = Mesh(); b.add(P - N * .08, -N, U, F); T += [(a, lambda P, N: A3(*YE) * (1 - .10 * np.clip(1 - np.abs(P[:, :1]) * 1.4, 0, 1))), (b, dk(YE, .25))]
    for s in (-1, 1): T.append((pipe(np.c_[np.full(46, s * 1.02), L[:, 1] + .66, L[:, 2]], .085, 9), RD)); T += [(pipe([[s * 1.0, 0, 5.6], [s * 1.0, 6.0, 3.5], [s * 1.0, 8.0, 3.5]], .10, 10), RD), (pipe([[s * 1.0, 0, 2.7], [s * 1.0, 8.0, 2.7]], .10, 10), RD), (pipe([[s * 1.0, 0, -3.4], [s * 1.0, 1.55, -3.4]], .09, 9), RD), (pipe([[s * 1.0, 8.0, 3.5], [s * 1.0, 8.0, 2.7]], .10, 9), RD)]
    for k in range(9): y = .55 + k * .64; T.append((box((2.0, .10, .34), (0, y, 5.6 - 2.1 * y / 6.0), .04), BU))
    T += [(box((2.1, .14, 1.0), (0, 5.96, 3.1), .05), BU), (surf(lambda u, v: np.stack([-1.35 + 2.7 * u, 8.1 + 1.1 * (1 - np.abs(u * 2 - 1)), 2.3 + 1.6 * v], -1), 2, 1), RD), (surf(lambda u, v: np.stack([-1.35 + 2.7 * u, 8.02 + 1.1 * (1 - np.abs(u * 2 - 1)), 2.3 + 1.6 * v], -1), 2, 1, inside=True), dk(RD, .3))]; W("slide", T)
    T = []; n = 5
    for i in range(n):
        for j in range(4): T.append((pipe([[(i - 2) * 1.6, 0, (j - 1.5) * 1.6], [(i - 2) * 1.6, 5.2, (j - 1.5) * 1.6]], .075, 8), (RD, BU, YE)[(i + j) % 3]))
    for k in range(1, 5):
        y = k * 1.28
        for i in range(n): T.append((pipe([[(i - 2) * 1.6, y, -2.4], [(i - 2) * 1.6, y, 2.4]], .065, 8), (BU, YE, RD)[(i + k) % 3]))
        for j in range(4): T.append((pipe([[-3.2, y + .0, (j - 1.5) * 1.6], [3.2, y + .0, (j - 1.5) * 1.6]], .06, 8), (YE, RD, BU)[(j + k) % 3]))
    W("climb", T)
if want("bunting"): # string of flags, 12 wide, hangs .9 deep
    T = []; L = np.linspace(-6, 6, 40); y = lambda x: -.9 * (1 - (x / 6) ** 2); T.append((pipe(np.c_[L, y(L), 0 * L], .035, 6), (240, 234, 220))); CO = [(224, 58, 62), (255, 210, 74), (64, 142, 214), (250, 246, 236), (96, 176, 104), (240, 130, 176)]
    for i in range(15):
        x = -5.6 + i * .8; a = surf(lambda u, v: np.stack([x + (u - .5) * .62 * (1 - v), y(x + (u - .5) * .62) - .03 - .82 * v, .05 * np.sin(v * 4 + i) * v], -1), 4, 5); P, N, U, F = a.all(); N = np.tile(A3(0, 0, -1), (len(P), 1)); m, b = Mesh(), Mesh(); m.add(P, N, U, F); b.add(P + A3(0, 0, .03), -N, U, F); T += [(m, CO[i % 6]), (b, tuple(np.array(CO[i % 6]) * .85))]
    W("bunting", T)
if want("rocks"): # stones for banks and beds
    for k in range(3):
        rs = np.random.RandomState(20 + k); T = []
        for i in range(5): p = A3((i - 2) * .75 + rs.uniform(-.2, .2), .12, rs.uniform(-.4, .4)); q = rs.uniform(.35, .62); T.append((rough(ball(p, (q, q * .62, q * .85), 14), .07, 3.4, i + k), var(np.array((150, 142, 134)) * rs.uniform(.8, 1.15), .10, 2.6, i)))
        W("rocks%d" % k, T)
# ------------------------------------------------ version p4: uneven slabs, puddles, cracks, school bag, leaves
def upN(m): P, N, U, F = m.all(); o = Mesh(); N = np.asarray(N).copy(); N[:] = (0, 1, 0); o.add(P, N, U, F); return o
def ring(k, nmin, nmax, sd):
    rs = np.random.RandomState(sd); a = np.sort((np.arange(k) + rs.uniform(-.28, .28, k)) / k); q = rs.uniform(nmin, nmax, k); X, Y = np.sin(a * 2 * pi) * q, np.cos(a * 2 * pi) * q
    def g(u): # straight edges between the corners
        u = np.asarray(u) % 1; j = np.searchsorted(a, u) % k; i = (j - 1) % k; x1, y1, x2, y2 = X[i], Y[i], X[j], Y[j]; sx, sy = np.sin(u * 2 * pi), np.cos(u * 2 * pi); return (x1 * y2 - y1 * x2) / (sx * (y2 - y1) - sy * (x2 - x1))
    return g
def disc(f, prof, nu=72):
    pr = A3(*[p[0] for p in prof]) if False else np.asarray(prof, float); t = np.linspace(0, 1, len(pr))
    def g(u, v): q = np.interp(v, t, pr[:, 0]) * f(u); return np.stack([np.sin(u * 2 * pi) * q, np.interp(v, t, pr[:, 1]), -np.cos(u * 2 * pi) * q], -1)
    return surf(g, nu, len(pr) - 1)
if want("flags"):
    for k in range(4): W("flag%d" % k, [(rough(disc(ring(5 + k % 3, .92, 1.2, 60 + k), [(0, .10), (.45, .10), (.86, .10), (.95, .085), (1, .04), (1, -.12)]), .018, 2.6, k), var((226, 216, 200), .10, 2.2, k))])
if want("puddles"):
    for k in range(3):
        rs = np.random.RandomState(80 + k); am = rs.uniform(.05, .15, 5); ph = rs.uniform(0, 6.28, 5); f = lambda u, am=am, ph=ph: 1 + sum(am[j] * np.sin((j + 2) * u * 2 * pi + ph[j]) for j in range(5)); W("puddle%d" % k, [(upN(disc(f, [(0, 0), (.5, 0), (.92, 0), (.985, -.004), (1, -.02)], 120)), (255, 255, 255))])
if want("cracks"):
    for k in range(3):
        rs = np.random.RandomState(90 + k); T = []
        def line(p, a, n, w):
            L = [p]
            for i in range(n): a += rs.uniform(-.55, .55); L.append((L[-1][0] + .34 * np.cos(a), 0, L[-1][2] + .34 * np.sin(a)))
            T.append((pipe(L, np.linspace(w, .006, len(L)), 6), (255, 255, 255))); return L
        M0 = line((0, 0, 0), rs.uniform(0, 6), 15, .026)
        for j in (4, 8, 11): line(M0[j], rs.uniform(0, 6), 5, .017)
        W("crack%d" % k, T)
if want("bag"): # school bag, 1.5 high, stands on its bottom
    c = (196, 58, 52); T = [(box((1.35, 1.45, .62), (0, .74, 0), .16), var(c, .06, 3.)), (box((1.40, .70, .70), (0, 1.17, -.02), .14), var(dk(c, .12), .06, 3.)), (box((.98, .56, .20), (0, .42, -.38), .08), var(lt(c, .10), .06, 3.)), (box((.20, .30, .06), (0, .84, -.40), .02), (238, 200, 96)), (pipe(np.c_[np.sin(np.linspace(-1.57, 1.57, 15)) * .22, 1.52 + np.cos(np.linspace(-1.57, 1.57, 15)) * .16, np.zeros(15)], .045, 8), dk(c, .4))]
    for s in (-.4, .4): t = np.linspace(0, 1, 15); T.append((pipe(np.c_[np.full(15, s), 1.38 - 1.15 * t, .30 + .30 * np.sin(t * pi)], .06, 8), dk(c, .4)))
    W("bag", T)
if want("leaf"):
    def lf(u, v): w = np.sin(v * pi) ** .8 * .24 * (1 - .25 * v); return np.stack([(u * 2 - 1) * w, .05 * np.abs(u * 2 - 1) + .05 * np.sin(v * pi), v - .5], -1)
    W("leaf", [(surf(lf, 6, 12), (255, 255, 255))])
manifest("eh_props.py"); print("done props")
