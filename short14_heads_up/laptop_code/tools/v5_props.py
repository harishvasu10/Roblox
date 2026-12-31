"""New pieces of the fix round. python s12_build.py q5 v5_props.py  -> s12_q5_<piece>.mesh (with its own colours at every point) and src_v5new/S5Props2.luau"""
import sys, os, json, shutil, struct; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from s10_lib import *
pre = "s12_q5_"; I3 = np.eye(3); src = open(os.path.join(HERE, "s12_crook.py"), encoding="utf-8").read()
exec(src[src.index("def zone("):src.index("# ---------------------------------------------------------------- body")]); exec([l for l in src.splitlines() if l.startswith("Z = dict(")][0])
if 'body' in sys.argv: sys.exit(0) # WORK ONCE, s12_build starts two
LINES = []; ROOT = os.path.dirname(HERE)
def write(name, parts, uvk=None, key=None, mat="none"):
    """parts = [(mesh, colour or function(P, N) -> colours)]"""
    PP, NN, UU, CC, FF, n = [], [], [], [], [], 0
    for m, c in parts:
        P, N, U, F = m.all(); c = c(P, N) if callable(c) else np.tile(np.asarray(c, float), (len(P), 1)); PP.append(P); NN.append(N); CC.append(np.clip(c, 0, 255)); FF.append(np.asarray(F) + n); n += len(P)
        if uvk: a = np.abs(N); ax = a.argmax(1); U = np.where((ax == 0)[:, None], P[:, [2, 1]], np.where((ax == 1)[:, None], P[:, [0, 2]], P[:, [0, 1]])) / uvk
        UU.append(U)
    P, N, U, C, F = np.concatenate(PP), nrm(np.concatenate(NN)), np.concatenate(UU), np.concatenate(CC), np.concatenate(FF).astype("<u4"); lo, hi = P.min(0), P.max(0); ce = (lo + hi) / 2
    v = np.zeros(len(P), np.dtype([("p", "<f4", 3), ("n", "<f4", 3), ("u", "<f4", 2), ("t", "i1", 4), ("c", "u1", 4)])); v["p"] = P - ce; v["n"] = N; v["u"] = U; v["t"] = (127, 0, 0, 127); v["c"] = np.c_[C, np.full(len(P), 255)].astype(np.uint8)
    open(os.path.join(OUT, pre + name + ".mesh"), "wb").write(b"version 2.00\n" + struct.pack("<HBBII", 12, 40, 12, len(v), len(F)) + v.tobytes() + F.tobytes())
    LINES.append('\t%s = {V(%g,%g,%g), V(%g,%g,%g), "%s", "%s"},' % (key or "S5" + name, *(hi - lo), *ce, mat, pre + name)); print(name, len(P), len(F), np.round(lo, 2), np.round(hi, 2), flush=True)
def wv(P, f, s=0.): return (np.sin(P[:, 0] * f + s) * np.sin(P[:, 1] * f * 1.3 + 2 * s) + np.sin(P[:, 2] * f * .9 + 3 * s) * np.sin(P[:, 0] * f * 2.1 + s)) * .5 + .4 * np.sin(P[:, 0] * f * 3.1 + P[:, 2] * f * 2.7 + P[:, 1] * f * 2.2 + s)
def rough(m, k, f, sd): P, N, U, F = m.all(); o = Mesh(); o.add(P + N * (wv(P, f, sd) * k)[:, None], nrm(N + .5 * np.c_[wv(P, f * 1.7, sd), wv(P, f * 1.7, sd + 1), wv(P, f * 1.7, sd + 2)] * k * f), U, F); return o
def lathe(R, n=36, sq=1.): R = np.asarray(R, float); g = lambda t, k: np.interp(t, np.linspace(0, 1, len(R)), R[:, k]); return surf(lambda u, v: np.stack([np.sin(u * 2 * np.pi) * g(v, 0), g(v, 1), -np.cos(u * 2 * np.pi) * g(v, 0)], -1), n, max(8, len(R) * 2 - 2))
def var(c, k, f, sd=0.): c = np.asarray(c, float); return lambda P, N: c * (1 + k * wv(P, f, sd))[:, None]
def box(s, t=(0, 0, 0), r=.05, R=None, cell=.4): q = Mesh(); rbox(q, s, r, cell, t=(0, 0, 0), uv=2.); o = Mesh(); o.join(q, I3 if R is None else R, A3(*t)); return o
# ------------------------------------------------ the claw that holds a hand: three fingers round it, the long hook finger beside it
s = src; b = s.index("    def digit("); e = s.index("    # the hook bends inside"); f0 = s.index("    def hookhand("); f1 = s.index('    hookhand("handR", 26)'); GR = {}
def sv(m, nm, mat): GR[nm] = m
exec("\n".join(l[4:] for l in (s[b:e] + s[f0:f1]).splitlines()))
hookhand("gripR", 168, 6, .55); m = GR["gripR"]; P, N, U, F = m.all(); keep = Mesh(); keep.add(P, N, U, F); write("gripR", [(keep, (255, 255, 255))], key="gripR", mat="flesh")
# ------------------------------------------------ sand castle: heaped foot, walls, five towers with teeth, gate, windows; 3.6 wide
SA = lambda P, N: A3(244, 214, 164) * (np.interp(P[:, 1], [0, .25, 1.2, 3], [.74, .90, 1.0, 1.03]) + .05 * wv(P, 5.))[:, None]; T = []
hill = lathe([(0, .30), (1.2, .30), (1.9, .24), (2.4, .12), (2.75, .02), (2.8, -.05)], 48); T.append((rough(hill, .06, 2.3, 1), SA))
for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    q = lathe([(0, 1.55), (.40, 1.55), (.42, 1.40), (.46, 1.34), (.47, 1.24), (.44, 1.2), (.47, .6), (.56, .1)], 26); o = Mesh(); o.join(rough(q, .022, 6., a + 2 * b), I3, A3(a * 1.3, .12, b * 1.15)); T.append((o, SA))
    for k in range(6): w = k * np.pi / 3; T.append((rough(box((.20, .20, .16), (a * 1.3 + .34 * np.sin(w), 1.74, .0 + b * 1.15 + .34 * np.cos(w)), .04, rot("y", 60 * k), .12), .012, 9, k), SA))
    cw = lathe([(0, .5), (.02, .5), (.30, 0), (0, 0)], 18); o = Mesh(); o.join(cw, I3, A3(a * 1.3, 1.66, b * 1.15)); (T.append((o, SA)) if a * b > 0 else None)
for sx, sz, x, z in ((2.3, .34, 0, 1.15), (2.3, .34, 0, -1.15), (.34, 2.0, 1.3, 0), (.34, 2.0, -1.3, 0)):
    T.append((rough(box((sx, .92, sz), (x, .56, z), .06, None, .16), .025, 5, x), SA))
    for k in range(-2, 3): T.append((rough(box((.24, .2, .30) if sx > 1 else (.30, .2, .24), (x + (k * .40 if sx > 1 else 0), 1.08, z + (0 if sx > 1 else k * .34)), .04, None, .12), .012, 9, k), SA))
q = lathe([(0, 2.5), (.62, 2.5), (.64, 2.32), (.72, 2.24), (.72, 2.1), (.64, 2.04), (.70, .8), (.86, .1)], 34); T.append((rough(q, .028, 5., 7), SA))
for k in range(8): w = k * np.pi / 4; T.append((rough(box((.24, .24, .18), (.56 * np.sin(w), 2.6, .56 * np.cos(w)), .045, rot("y", 45 * k), .12), .012, 9, k), SA))
DK = (146, 112, 74)
T.append((egg((0, .42, -1.33), (.26, .42, .05), 14), DK)); [T.append((egg((x, y, z), (.09, .16, .04), 10), DK)) for x, y, z in ((0, 1.6, -.67), (1.3, 1.0, -1.60), (-1.3, 1.0, -1.60))]
write("castle", T, uvk=1.6)
o = Mesh(); t = np.linspace(0, 1, 6)[:, None]; tube(o, np.c_[0 * t, 1.1 * t, 0 * t], np.full(6, .03), 8, v01=True); fl = surf(lambda u, v: np.stack([.03 + .62 * u, 1.05 - .19 * v * (1 - u * .0) - .19 * u * (v > .5) * 0 - .02 * np.sin(u * 5), .05 * np.sin(u * 6)], -1), 12, 4); P, N, U, F = fl.all(); fb = Mesh(); fb.add(np.r_[P, P], np.r_[N, -N], np.r_[U, U], np.r_[F, F[:, ::-1] + len(P)]); write("flag", [(o, (214, 176, 120)), (fb, (222, 52, 46))])
# ------------------------------------------------ fish (looks to +x, 7 long) : back dark, belly pale, scales, gill, fins with rays
def fishb(L, H, W, hump=.10):
    X = np.linspace(-.5, .5, 60); h = lambda x: np.interp(x, [-.5, -.42, -.30, -.1, .12, .30, .42, .48, .5], [.13, .15, .30, .82, 1., .86, .56, .30, .0]); w = lambda x: np.interp(x, [-.5, -.42, -.30, -.1, .12, .30, .42, .48, .5], [.05, .08, .26, .74, 1., .90, .62, .34, .0])
    return surf(lambda u, v: np.stack([(v - .5) * L, np.cos(u * 2 * np.pi) * h(v - .5) * H / 2 * (1 + hump * (np.cos(u * 2 * np.pi) > 0) * np.exp(-((v - .72) / .16) ** 2)) , np.sin(u * 2 * np.pi) * w(v - .5) * W / 2 * (1 - .12 * np.cos(u * 4 * np.pi))], -1), 56, 64)
def fcol(top, mid, bel, H, sc, stripes=None):
    def f(P, N):
        y = P[:, 1] / (H / 2); c = np.where((y > 0)[:, None], A3(*mid) + (A3(*top) - A3(*mid)) * np.clip(y * 1.5, 0, 1)[:, None], A3(*mid) + (A3(*bel) - A3(*mid)) * np.clip(-y * 1.7, 0, 1)[:, None]); r = np.floor(P[:, 1] * sc); s_ = ((P[:, 0] * sc + .5 * (r % 2)) % 1 - .5) ** 2 + ((P[:, 1] * sc) % 1 - .5) ** 2
        c = c * (1.06 - .5 * s_ + .06 * wv(P, 2.2))[:, None]
        if stripes: c = np.where((np.abs(((P[:, 0] * stripes[0]) % 1) - .5) < stripes[1])[:, None], c * .15 + A3(*stripes[2]) * .85, c)
        return c
    return f
def fin(A, B, th, c1, c2, rays=16): # sheet between two lines of points with rays
    A, B = spline(np.asarray(A, float), 40), spline(np.asarray(B, float), 40); g = lambda L, u: np.stack([np.interp(u, np.linspace(0, 1, 40), L[:, k]) for k in range(3)], -1); R = []
    for sd in (1, -1): R.append(surf(lambda u, v: g(A, u) * (1 - v)[..., None] + g(B, u) * v[..., None] + A3(0, 0, sd * th / 2) * (1 - .8 * v)[..., None] , 48, 10))
    P, N, U, F = R[0].all(); P2, N2, U2, F2 = R[1].all(); o = Mesh(); s0 = np.sign(N[:, 2:3].sum()) or 1; o.add(P, N * s0, U, F); o.add(P, -N * s0, U, F[:, ::-1]); o.add(P2, N2 * s0, U2, F2); o.add(P2, -N2 * s0, U2, F2[:, ::-1]); uu = np.r_[U, U, U2, U2]
    return o, (lambda P_, N_: (A3(*c1) * (1 - uu[:, 1:]) + A3(*c2) * uu[:, 1:]) * (.86 + .16 * np.cos(uu[:, :1] * rays * 2 * np.pi)))
G1, G2 = (88, 100, 118), (150, 158, 164); T = [(fishb(6.6, 4.7, 3.0), fcol(G1, (146, 156, 164), (222, 218, 204), 4.7, 3.2))]
T += [fin([(-1.9, 1.75, 0), (-.6, 2.3, 0), (.9, 2.3, 0)], [(-2.7, 2.6, 0), (-1.2, 3.5, 0), (.5, 2.9, 0)], .16, G1, G2, 20), fin([(-3.2, .34, 0), (-3.25, 0, 0), (-3.2, -.34, 0)], [(-4.6, 1.75, 0), (-4.1, 0, 0), (-4.6, -1.7, 0)], .16, G1, G2, 18), fin([(-1.9, -1.5, 0), (-1.3, -1.95, 0), (-.5, -2.2, 0)], [(-2.7, -2.2, 0), (-2.0, -2.9, 0), (-1.1, -2.9, 0)], .14, G1, G2, 12)]
for sd in (1, -1):
    T.append(fin([(.55, -.35, sd * 1.36), (.45, -.65, sd * 1.36), (.45, -.95, sd * 1.30)], [(-1.0, .15, sd * 1.95), (-1.2, -.8, sd * 2.05), (-.7, -1.6, sd * 1.85)], .10, G1, G2, 14)); o = Mesh(); a = np.linspace(-1.2, 1.2, 16); xx = 1.22 - .42 * np.cos(a); yy = 1.25 * np.sin(a) - .1; w = np.interp(xx / 6.6, [-.1, .12, .30], [.74, 1., .90]) * 1.5; h_ = np.interp(xx / 6.6, [-.1, .12, .30], [.82, 1., .86]) * 2.35; tube(o, np.c_[xx, yy, sd * (w * np.sqrt(np.clip(1 - (yy / h_) ** 2, .05, 1)) + .01)], np.full(16, .055), 8, v01=True); T.append((o, (70, 78, 92)))
write("fish", T)
for nm, c, st in (("fishA", ((236, 120, 40), (250, 150, 60), (255, 206, 150)), (1.35, .13, (255, 250, 240))), ("fishB", ((30, 70, 170), (60, 130, 230), (250, 214, 80)), (.9, .10, (20, 30, 70)))):
    k = [fishb(1.7, .92, .42), None]; T = [(k[0], fcol(*c, .92, 12., st)), fin([(-.4, .36, 0), (.0, .47, 0), (.35, .42, 0)], [(-.7, .60, 0), (-.2, .76, 0), (.2, .6, 0)], .04, c[0], c[1], 12), fin([(-.82, .08, 0), (-.84, 0, 0), (-.82, -.08, 0)], [(-1.25, .40, 0), (-1.1, 0, 0), (-1.25, -.40, 0)], .04, c[0], c[1], 12), fin([(-.4, -.36, 0), (-.1, -.45, 0), (.1, -.45, 0)], [(-.65, -.6, 0), (-.4, -.68, 0), (-.1, -.6, 0)], .04, c[0], c[1], 10)]
    for sd in (1, -1): T += [(egg((.53, .10, sd * .165), (.085, .085, .035), 10), (250, 248, 240)), (egg((.545, .10, sd * .19), (.05, .05, .025), 10), (16, 18, 24))]
    write(nm, T)
# ------------------------------------------------ coral, sea grass
rs = np.random.RandomState(5); T = []
def branch(p, d, l, r, dep):
    n = 6; C = [p]; dd = d
    for _ in range(n): dd = nrm(dd + rs.normal(0, .16, 3) + A3(0, .10, 0)); C.append(C[-1] + dd * l / n)
    o = Mesh(); C = np.array(C); tube(o, C, np.linspace(r, r * .72, n + 1), 9, v01=True); T.append((o, lambda P, N: A3(255, 255, 255) * (.72 + .28 * np.clip(P[:, 1] / 3.2, 0, 1) + .05 * wv(P, 9))[:, None])); T.append((egg(tuple(C[-1]), (r * .80,) * 3, 8), (255, 255, 255)))
    if dep: [branch(C[-1 - (k == 2) * 2], nrm(dd + rs.normal(0, .62, 3)), l * .74, r * .76, dep - 1) for k in range(3)]
branch(A3(0, 0, 0), A3(0, 1, 0), 1.0, .20, 3); write("coral", T)
T = []
for k in range(9):
    a = rs.uniform(0, 6.28); x0, z0, l = .5 * np.cos(a) * rs.uniform(.2, 1), .5 * np.sin(a) * rs.uniform(.2, 1), rs.uniform(2.6, 5.2); t = np.linspace(0, 1, 16); C = np.c_[x0 + .34 * np.sin(t * 5 + k) * t, l * t, z0 + .2 * np.cos(t * 4 + k) * t]; w = .17 * np.sin(np.pi * np.clip(t * .9 + .1, 0, 1)) ** .6; o = Mesh(); e = A3(np.cos(k), 0, np.sin(k)); q = np.concatenate([C - e * w[:, None], C, C + e * w[:, None]]); n = np.tile(nrm(np.cross(e, A3(0, 1, 0))), (48, 1)); f = [(a_ + 16 * j, a_ + 1 + 16 * j, a_ + 17 + 16 * j) for j in (0, 1) for a_ in range(15)] + [(a_ + 16 * j, a_ + 17 + 16 * j, a_ + 16 + 16 * j) for j in (0, 1) for a_ in range(15)]; f = np.array(f); o.add(np.r_[q, q], np.r_[n, -n], np.zeros((96, 2)), np.r_[f, f[:, ::-1] + 48]); T.append((o, lambda P, N: A3(56, 128, 70) * (.6 + .6 * P[:, 1:2] / 5)))
write("kelp", T)
# ------------------------------------------------ plug: moulded body with grip ridges, two metal pins with dark sleeves, bend protector; lies along x, pins to -x
W1 = (244, 242, 236); T = [(box((1.25, .78, 1.0), (0, 0, 0), .20, None, .10), var(W1, .015, 6)), (box((.16, .98, 1.24), (-.68, 0, 0), .07, None, .10), var(W1, .015, 6))]
for k in range(5): T += [(box((.07, .82, .82), (-.30 + .17 * k, 0, 0), .03, None, .12), (226, 224, 216))]
for sd in (1, -1):
    for a, c, r in (((-.76, -1.18), (38, 38, 42), .098), ((-1.16, -1.66), (206, 204, 198), .092)): o = Mesh(); t = np.linspace(0, 1, 8); tube(o, np.c_[a[0] + (a[1] - a[0]) * t, 0 * t, 0 * t + sd * .27], np.interp(t, [0, .8, 1], [r, r, r * (.6 if c[0] > 100 else 1)]), 16, v01=True); T.append((o, c))
    T.append((egg((-1.65, 0, sd * .27), (.04, .06, .06), 10), (214, 212, 206)))
for k in range(8): o = Mesh(); t = np.linspace(0, 1, 5); r = .21 - .012 * k; tube(o, np.c_[.62 + .115 * k + .075 * t, 0 * t, 0 * t], np.interp(t, [0, .5, 1], [r * .82, r, r * .82]), 18, v01=True); T.append((o, (232, 230, 222)))
write("plug", T)
o = Mesh(); C = spline(np.array([[1.45, 0, 0], [2.2, -.18, .05], [3.6, -.40, .9], [4.6, -.40, -.2], [3.4, -.40, -1.5], [.6, -.40, -1.7], [-2.2, -.40, -.4], [-3.2, -.40, 2.2], [-4.0, -.40, 4.6]], float), 150); tube(o, C, np.full(150, .115), 12, v01=True); write("cable", [(o, (232, 230, 222))])
T = [(box((2.0, 2.0, .16), (0, 0, 0), .07, None, .14), (248, 246, 240)), (lathe([(0, .0), (.60, .0), (.70, .03), (.74, .10), (.80, .12), (.82, .08)], 40), (238, 236, 228))]; P, N, U, F = T[1][0].all(); o = Mesh(); R = rot("x", -90); o.join(T[1][0], R, A3(0, 0, -.10)); T[1] = (o, T[1][1]); T += [(egg((x, 0, -.115), (.11, .11, .03), 12), (24, 24, 28)) for x in (-.27, .27)] + [(egg((0, y, -.12), (.05, .05, .02), 10), (170, 168, 162)) for y in (.84, -.84)]; write("socket", T)
# ------------------------------------------------ tea cup with thick wall, foot ring, gold line, handle; saucer with a well; both open upward
CR = (250, 247, 240); GO = (212, 168, 84); cup = [(0, .10), (.30, .10), (.34, .0), (.44, .0), (.46, .08), (.66, .22), (.86, .52), (.96, .92), (1.02, 1.30), (1.03, 1.335), (1.0, 1.35), (.97, 1.33), (.90, .94), (.80, .56), (.60, .30), (0, .22)]
def ccol(P, N): r = np.hypot(P[:, 0], P[:, 2]); c = np.tile(A3(*CR), (len(P), 1)); c[P[:, 1] > 1.29] = GO; b = (np.abs(P[:, 1] - 1.06) < .10) & (r > .95); a = np.arctan2(P[:, 0], P[:, 2]); c[b & (np.sin(a * 11) > .2)] = (206, 78, 96); return c
c0 = surf((lambda R: (lambda u, v: np.stack([np.sin(u * 2 * np.pi) * np.interp(v, np.linspace(0, 1, len(R)), R[:, 0]), np.interp(v, np.linspace(0, 1, len(R)), R[:, 1]), -np.cos(u * 2 * np.pi) * np.interp(v, np.linspace(0, 1, len(R)), R[:, 0])], -1)))(np.asarray(cup, float)), 72, 62); P, N, U, F = c0.all(); rr = nrm(P * A3(1, 0, 1)); v = U[:, 1]; out = v < .66; k5 = (v > .30) & (v < .50); g5 = np.sign((N * rr).sum(1)[k5].mean()); c0 = Mesh(); c0.add(P, N * g5, U, F if g5 > 0 else F[:, ::-1]); a5 = np.linspace(0, 2 * np.pi, 41)[:40]; tea = Mesh(); tea.add(np.r_[A3([0, 1.13, 0]), np.c_[.925 * np.sin(a5), 1.13 + 0 * a5, .925 * np.cos(a5)]], np.tile(A3(0, 1., 0), (41, 1)), np.zeros((41, 2)), np.array([(0, 1 + i, 1 + (i + 1) % 40) for i in range(40)]))
hd = Mesh(); a = np.linspace(-.5, 1, 20); HL = spline(A3([.92, 1.12, 0], [1.24, 1.20, 0], [1.50, .98, 0], [1.42, .66, 0], [1.10, .46, 0], [.80, .42, 0]) if False else np.array([[.92, 1.10, 0], [1.24, 1.20, 0], [1.50, .98, 0], [1.42, .66, 0], [1.10, .46, 0], [.78, .42, 0]], float), 28); tube(hd, HL, np.full(28, .085), 12, v01=True); write("cup", [(c0, ccol), (hd, CR), (tea, (134, 74, 36))])
sa = lathe([(0, .10), (.50, .10), (.56, .14), (.9, .17), (1.35, .30), (1.62, .40), (1.66, .41), (1.66, .37), (1.36, .24), (.9, .06), (.6, .0), (0, .0)], 64); P, N, U, F = sa.all(); g5 = np.sign(N[U[:, 1] < .35, 1].mean()); q = Mesh(); q.add(P, N * g5, U, F if g5 > 0 else F[:, ::-1]); write("saucer", [(q, lambda P, N: np.where((np.hypot(P[:, 0], P[:, 2]) > 1.55)[:, None], A3(*GO), A3(*CR)))])
# ------------------------------------------------ garden: hedge ball of small leaves, grass tuft, flower
def leafball(n, R, c1, c2, size, sd):
    r = np.random.RandomState(sd); d = nrm(r.normal(0, 1, (n, 3))); d[:, 1] = np.abs(d[:, 1]) * 1.0 - .15; d = nrm(d); p = d * A3(*R) * (1 + .10 * np.sin(d[:, :1] * 6 + sd) * np.sin(d[:, 2:] * 5)) * r.uniform(.86, 1.05, (n, 1)); s1 = nrm(np.cross(d, r.normal(0, 1, (n, 3)))); s2 = nrm(np.cross(d, s1) + d * .5); a = size * r.uniform(.7, 1.3, (n, 1)); X = np.stack([p - s2 * a, p + s1 * a * .5, p + s2 * a, p - s1 * a * .5], 1).reshape(-1, 3); nn = np.repeat(nrm(d + r.normal(0, .25, (n, 3))), 4, 0); f = (np.arange(n) * 4)[:, None, None] + np.array([[0, 1, 2], [0, 2, 3]]); f = f.reshape(-1, 3); o = Mesh(); o.add(np.r_[X, X], np.r_[nn, nn], np.zeros((8 * n, 2)), np.r_[f, f[:, ::-1] + 4 * n]); k = np.repeat(r.uniform(0, 1, n), 4); k = np.r_[k, k]; h = np.clip(X[:, 1] / R[1], 0, 1); h = np.r_[h, h]; return o, (lambda P, N: (A3(*c1) * (1 - k[:, None]) + A3(*c2) * k[:, None]) * (.55 + .5 * h)[:, None])
IN = egg((0, .1, 0), (1.7, 1.15, 1.45), 18); write("bush", [leafball(3400, (2.0, 1.45, 1.7), (54, 120, 48), (126, 184, 76), .17, 1), (IN, (30, 66, 30))])
IN = egg((0, 0, 0), (1.7, 1.7, 1.7), 18); r_ = leafball(4200, (2.0, 2.0, 2.0), (52, 116, 50), (120, 180, 78), .20, 2); write("crown", [r_, (IN, (30, 66, 30)), (lambda o: (o, (30, 70, 32)))(egg((0, -.6, 0), (1.5, 1.4, 1.5), 14))])
T = []; r = np.random.RandomState(8); X, NN, FF, CC = [], [], [], []
for k in range(46):
    a, q = r.uniform(0, 6.28), r.uniform(0, .42); p = A3(q * np.cos(a), 0, q * np.sin(a)); l = r.uniform(.35, .85); d = A3(np.cos(a) * .4 + r.normal(0, .2), 1, np.sin(a) * .4 + r.normal(0, .2)); e = nrm(np.cross(d, A3(np.cos(k), 0, np.sin(k)))) * .035; n0 = len(X); X += [p - e, p + e, p + d * l * .55 - e * .7, p + d * l * .55 + e * .7, p + d * l + A3(d[0], -.2, d[2]) * .18]; NN += [A3(0, 1, 0)] * 5; g = r.uniform(.8, 1.2); CC += [A3(60, 118, 44) * g * .8] * 2 + [A3(96, 164, 62) * g] * 2 + [A3(160, 208, 96) * g]; f = [(0, 1, 3), (0, 3, 2), (2, 3, 4)]; FF += [tuple(n0 + i for i in t_) for t_ in f] + [tuple(n0 + i for i in t_[::-1]) for t_ in f]
o = Mesh(); o.add(np.array(X), np.array(NN), np.zeros((len(X), 2)), np.array(FF)); CC = np.array(CC); write("tuft", [(o, lambda P, N: CC)])
T = []; o = Mesh(); t = np.linspace(0, 1, 8); tube(o, np.c_[.06 * np.sin(t * 3), .8 * t, 0 * t], np.full(8, .028), 7, v01=True); T.append((o, (74, 140, 56)))
for k in range(9): w = k * 2 * np.pi / 9; q = egg((0, 0, 0), (.075, .025, .15), 8); o = Mesh(); o.join(q, rot("y", 40 * k), A3(.02 + .15 * np.sin(np.radians(40 * k)), .82, .15 * np.cos(np.radians(40 * k)))); T.append((o, (255, 255, 255)))
T.append((egg((.02, .84, 0), (.085, .055, .085), 10), (250, 196, 50))); T.append((egg((.12, .36, 0), (.14, .02, .06), 8), (84, 150, 60))); write("flower", T)
# ------------------------------------------------ bird body and one wing (hinge at x 0, runs to +x)
T = [(surf(limb([(-.62, .02, .02, 0, 0), (-.5, .12, .10, 0, 0), (-.2, .20, .19, 0, 0), (.15, .20, .20, 0, 0), (.40, .13, .13, 0, 0), (.56, .13, .13, 0, 0), (.70, .02, .02, 0, 0)]), 20, 24), lambda P, N: np.where((N[:, 2:] < -.2), A3(250, 250, 250), A3(214, 220, 228)))]; cone(q := Mesh(), (0, .66, 0), (0, 1, -.1), .20, .05, "claw"); T.append((q, (242, 170, 60))); write("bird", T)
write("wing", [fin([(0, .22, 0), (.7, .30, .08), (1.5, .02, .02)], [(0, -.16, 0), (.6, -.14, .06), (1.5, -.04, .02)], .04, (226, 230, 236), (90, 96, 108), 14)])
open(os.path.join(ROOT, "src_v5new", "S5Props2.luau"), "w").write("-- written by tools/v5_props.py\nlocal V = Vector3.new\nreturn {\n" + "\n".join(LINES) + "\n}\n")
for n in os.listdir(OUT):
    if n.startswith(pre) and n.endswith(".mesh"): shutil.copy2(os.path.join(OUT, n), os.path.join(SAFE, n))
print("done", len(LINES))
