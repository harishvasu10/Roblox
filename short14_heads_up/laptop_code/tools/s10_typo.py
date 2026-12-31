"""Mr. Typo's pieces and paint. blender -b --factory-startup -P s10_typo.py -- <version letter> [tex,head,limbs,coat,hands]
Units: his body is 10 units tall (Typo.luau makes it 15 studs). He looks along -z, his own right hand is at +x."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WHAT = a[1].split(",") if len(a) > 1 else ["tex", "head", "limbs", "coat", "hands"]; pre = f"s10_{V}_"
# picture "paper": top 3/4 = broad old paper, below: strip 1 torn edge, strip 2 teeth (left root, right tip), strip 3 black hole
EDGE, TOOTH, HOLE = .78, .86, .95
if "tex" in WHAT or "paper" in WHAT:
    W = H = 2048; c, h = paper(W, H, 3, 60); r = np.full((H, W), .86); hh = int(H * .75); g = np.clip(fbm(W, H, 9, 5, 77) * 1.6 - .55, 0, .75); c = mix(c, BROWN * .62, g * .7); splat(c, r, 5, 170, W, hh, .010, .93)
    y = np.arange(H)[:, None] / H; e = (y > .75) & (y <= .82); n = fbm(W, H, 90, 3, 9)
    c = np.where(e[..., None], mix(BROWN * .8, CREAM, np.clip(.5 + n * .9, 0, 1)), c); t = (y > .82) & (y <= .90); x = np.broadcast_to(np.arange(W)[None] / W, (H, W)); q = mix(BROWN * .45, A3(236, 224, 196), sm(x + n * .1, .02, .42)); q = mix(q, INK, sm(x * 0 + n - .45, 0, .2) * .8); c = np.where(t[..., None], q, c); k = y > .90; c = np.where(k[..., None], INK * .35, c); r = np.where(k, 1., r); h = np.where(k, 0, h); pics(pre, "paper", c, h, r, 0, 1.5)
if "tex" in WHAT:
    # picture "fold": three rows of paper strips: cream, ink-stained, black. v: 0 = deep in the fold, 1 = on the sharp crease
    W, H = 1536, 1536; c, h = paper(W, H, 21, 30); r = np.full((H, W), .85); n1, n2 = fbm(W, H, 7, 6, 31), fbm(W, H, 40, 4, 33); y = np.arange(H)[:, None] / H * 3; row = y.astype(int); v = y - row
    black = mix(A3(26, 25, 27), A3(52, 48, 45), np.clip(.4 + n2, 0, 1)); worn = np.clip(sm(n1 + n2 * .35, .30, .44), 0, 1) * .9; blk = mix(black, OLD * .92, worn); mid = mix(c, black, np.clip(sm(n1 + n2 * .4 + (.5 - v) * .5, .02, .16), 0, 1)); sp = c.copy(); splat(sp, r.copy(), 8, 90, W, H, .008, .8)
    c = np.where((row == 0)[..., None], sp, np.where((row == 1)[..., None], mid, blk)); ao = (.20 + .80 * sm(v, .02, .62)); c = c * ao[..., None]; edge = sm(v + n2 * .05, .945, .975); c = mix(c, A3(214, 196, 158), edge * np.where(row == 2, .62, .8)); r = np.where(row == 2, .62, r); pics(pre, "fold", c, h, r, 0, 1.8)
    # picture "coat": u round the body, v from the shoulders (0) to the torn hem (1)
    W = H = 1024; c, h = paper(W, H, 41, 34); n1, n2 = fbm(W, H, 9, 6, 43), fbm(W, H, 60, 3, 45); y = np.arange(H)[:, None] / H; black = mix(A3(24, 23, 25), A3(50, 46, 43), np.clip(.35 + n2 * 1.1 + n1 * .4, 0, 1)); k = np.clip(sm(y + n1 * .42 + n2 * .10, .60, .72) + sm(n1 + n2 * .4, .5, .56) * .7, 0, 1); c = mix(black, c * .93, k); r = .62 + .24 * k; pics(pre, "coat", c, h, r, 0, 2.)
    # picture "nib": u round, v along: collar 0..0.2, nib with slit and hole
    W = H = 512; n1, n2 = fbm(W, H, 6, 5, 61), fbm(W, H, 50, 3, 63); y, x = np.mgrid[0:H, 0:W] / H; c = mix(A3(150, 112, 70), A3(92, 70, 50), np.clip(.5 + n1, 0, 1)); c = mix(c, A3(205, 172, 122), np.clip(n2 * 1.4 - .3, 0, .6)); slit = (np.abs(x - .5) < .010) & (y > .36); hole = np.hypot((x - .5) * 1.5, y - .36) < .05; k = (slit | hole).astype(float); wet = sm(y + n1 * .12, .80, .92); c = mix(c, INK * .5, np.maximum(k, wet)); r = np.where(wet > .5, .2, .38 + n2 * .1); pics(pre, "nib", c, n2 * .2 - k * 2, r, np.where(np.maximum(k, wet) > .5, .1, .85), 1.5)
rsg = np.random.RandomState(5)
def uvp(seed, sc=4.2):
    o = np.random.RandomState(seed).uniform(.14, .86, 2); o[1] = .16 + (o[1] - .14) * .55; f = np.random.RandomState(seed + 1).choice([-1, 1], 2)
    def g(P): u = o + P * f / sc; v = np.abs(((u + 0) % 2) - 0); v = np.where(v > 1, 2 - v, v); return np.c_[v[:, 0], np.clip(v[:, 1] * .74, 0, .74)]
    return g
def edge_uv(n): return np.c_[np.linspace(.02, .98, n), np.full(n, EDGE)]
void_uv = lambda P: np.c_[P[:, 0] * 0 + .5, P[:, 0] * 0 + HOLE]
if "head" in WHAT:
    TOP = [(0, 1.20), (.28, 1.36), (.58, 1.52), (.80, 1.38), (1.06, 1.34), (1.02, 1.02), (1.16, .74), (1.02, .50)]; LOW = [(1.10, .30), (.93, .02), (.86, -.42), (.70, -.72), (.66, -1.05), (.42, -1.22), (.20, -1.40), (.02, -1.62)]; EX, EY = .47, .86
    bend = lambda x, y: .17 * x * x + .05 * y * y - .16 * np.exp(-(x / .16) ** 2) * sm(y, .30, .70) * (1 - sm(y, 1.0, 1.4)) * 1.0
    def both(L): return [(-x, y) for x, y in L if x > .001][::1]
    def shield(top, low, jit, sd, k=1.):   # whole outline, anticlockwise from the right brow; every sheet is torn differently
        rs = np.random.RandomState(sd); R = list(top) + list(low); L = [(-x, y) for x, y in R[::-1] if x > .03]; P = np.array(R[::-1] + [(-x, y) for x, y in R if x > .03], float); P += rs.uniform(-jit, jit, P.shape); return P * k
    def mouth(k, n=40):
        w = [.75, .62, .505, .40, .30, .20][k]; yb = [-1.20, -.94, -.70, -.48, -.27, -.08][k]; yc = [.50, .45, .40, .355, .31, .26][k]; yt = [.34, .30, .265, .23, .20, .165][k]
        th = np.linspace(0, np.pi, n); x = w * np.cos(th) * (1 - .20 * np.sin(th) ** 2); y = yc - (yc - yb) * np.sin(th) ** .92; X = np.linspace(-w, w, n // 2)[1:-1]; up = np.c_[X, yc - (yc - yt) * (1 - (X / w) ** 2) ** .8]; return np.r_[np.c_[x, y], up], np.c_[x, y], np.r_[[[-w, yc]], up, [[w, yc]]]
    ZK = lambda k: .10 + .175 * k
    def crump(s, a=.018): return lambda x, y: bend(x, y) + a * wob(x, y, s)
    def teeth(fm, line, d, L, w, z, zf, sd, skip=1, inward=None):
        """paper teeth along a line: d = which way they point"""
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(line, axis=0), axis=1))]; rs = np.random.RandomState(sd); q = w * skip
        while q < s[-1] - w * skip:
            ww = w * rs.uniform(.85, 1.2); p = A3(np.interp(q, s, line[:, 0]), np.interp(q, s, line[:, 1])); p2 = A3(np.interp(q + .01, s, line[:, 0]), np.interp(q + .01, s, line[:, 1])); t = nrm(p2 - p); dd = nrm(np.asarray(d(p), float)); l = L * rs.uniform(.75, 1.2) * (.55 + .45 * np.sin(np.pi * q / s[-1])); a, b = p - t * ww * .52 - dd * .035, p + t * ww * .52 - dd * .035; tip = p + dd * l + t * rs.uniform(-.2, .2) * ww
            z0 = zf(np.array([p[0]]), np.array([p[1]]))[0] + z; A, B, C = A3(*a, z0), A3(*b, z0), A3(*tip, z0 - .05); M = A3(*(a + b) / 2, z0 - .055); D = A3(*(a + b) / 2, z0 + .035); u = lambda *k: [[.03 + .94 * j, TOOTH] for j in k]
            for T, o in (((A, M, C), (0, 0, -1)), ((M, B, C), (0, 0, -1)), ((A, D, C), (0, 0, 1)), ((D, B, C), (0, 0, 1))): fm.tris([T], [u(0, 0, 1)], [o])
            q += ww * 1.02
    circ = lambda x, r, sd, n=26: torn(np.c_[x + r * np.cos(np.linspace(0, 2 * np.pi, n, 0)), EY + r * np.sin(np.linspace(0, 2 * np.pi, n, 0))], .012, .07, sd)
    # upper face: layer after layer with eye holes, lip and teeth on the front one
    U = FM(); _, _, lip = mouth(0); up = TOP
    for j, z in enumerate([0, .05, .19, .24, .365, .415, .54, .715]):
        g = 1 + .018 * j - (.05 if j % 2 else 0); P = shield(up, [], .035 if j else .012, 100 + j, 1.); P[:, 0] *= g; P[:, 1] = .5 + (P[:, 1] - .5) * g
        if j < 1: low = np.r_[[[-1.0, .46]], lip * [1, 1] + [0, 0], [[1.0, .46]]]
        else: low = np.array([(-1.02, .52), (-.5, .505), (0, .50), (.5, .505), (1.02, .52)])
        P = torn(np.r_[P, low], .022, .075, 120 + j, notch=.03); r = .335 - .006 * j - .012 * (j % 2); sheet(U, P, [circ(-EX, r, 130 + j), circ(EX, r, 140 + j)], lambda x, y, z=z, j=j: z + crump(j * 1.7, .02 if j else .026)(x, y), .03, uvp(150 + j), edge_uv, 160 + j, .20)
    teeth(U, lip, lambda p: (p[0] * .10, -1), .22, .16, -.005, crump(0, .026), 171)
    for i, (zz, rr) in enumerate([(.10, .325), (.145, .305), (.30, .285), (.33, .265), (.47, .245), (.50, .225), (.61, .205), (.65, .185), (.76, .165)]):
        for sx in (-1, 1): sheet(U, circ(sx * EX, rr + .055, 180 + i), [circ(sx * EX + (i % 3 - 1) * .008, rr - .012, 190 + i * 2)], lambda x, y, zz=zz, i=i: zz + bend(np.full_like(x, .47), np.full_like(y, EY)) + .010 * wob(x, y, i), .018, (lambda P: np.c_[.3 + P[:, 0] * .1, .3 + P[:, 1] * .1]) if i < 2 else (lambda P: np.c_[.05 + .06 * np.abs(P[:, 0]), P[:, 0] * 0 + TOOTH]) if i < 6 else void_uv, edge_uv if i < 7 else None, 195 + i, .16)
    # nose: a small folded beak with two dark nostrils, lying on the front sheet
    zn = lambda x, y: crump(0, .026)(np.array([float(x)]), np.array([float(y)]))[0]; nq = [(0, .92), (-.10, .60), (.10, .60), (0, .52)]; hull(U, [(x, y, zn(x, y) + .01) for x, y in nq] + [(0, .60, zn(0, .6) - .10), (-.05, .57, zn(0, .57) - .05), (.05, .57, zn(0, .57) - .05)], lambda T, n: uvp(77)(T.reshape(-1, 3)[:, :2]).reshape(-1, 3, 2))
    for sx in (-1, 1): hull(U, [(sx * .025, .575, zn(0, .57) - .075), (sx * .085, .575, zn(.08, .57) - .035), (sx * .055, .535, zn(.05, .53) - .03), (sx * .05, .60, zn(.05, .6) - .02), (sx * .05, .56, zn(0, .56) - .0)], lambda T, n: np.full((len(T), 3, 2), [.5, HOLE]))
    U.save(pre + "face", "paper"); print("face", U.n())
    # the mouths: six layers, each one deeper, each with its own hole and teeth. They fold up from the bottom (Typo.luau squeezes them)
    for k in range(6):
        J = FM(); m, bot, top = mouth(k); zk = ZK(k); zf = crump(20 + k, .016)
        for d in (0, 1):
            g = 1 + .012 * k - .035 * d; low = [(x * g, y * g) for x, y in LOW]; O = shield([(1.04 * g, .49)], low, .03, 200 + k * 2 + d)
            if k == 0: # open on top: the lip of the front face closes it
                R = np.array(O); i = np.argmax(R[:, 0] + (R[:, 1] > .45) * 3); bb = bot[::-1] if d == 0 else bot[::-1] * [1.03, 1.02]; o1 = R[np.argsort(-np.arctan2(R[:, 0], -(R[:, 1] - .6)))]; P = np.r_[o1, bb]; P = torn(P, .014, .07, 210 + d); H_ = []
            else: P = torn(O, .022, .075, 210 + k * 2 + d, notch=.03); H_ = [torn(m if d == 0 else m * [1.04, 1.03], .010, .06, 230 + k * 2 + d)]
            sheet(J, P, H_, lambda x, y, d=d: zk + .05 * d + zf(x, y), .026, uvp(250 + k * 3 + d), edge_uv, 260 + k + d, .20)
        b = bot[::-1]; teeth(J, b, lambda p: (-p[0] * .8, .9), [.20, .15, .135, .12, .10, .08][k], [.17, .15, .135, .12, .10, .085][k], zk - .002, zf, 300 + k, 2.6)
        if k: teeth(J, top, lambda p: (p[0] * .15, -1), [.0, .11, .10, .09, .08, .06][k], [.0, .13, .115, .10, .085, .07][k], zk - .002, zf, 320 + k, 1.2)
        J.save(pre + f"jaw{k}", "paper"); print("jaw", k, J.n())
    # the back: black inside, paper outside, with a paper socket for the neck
    for n, sh in (("backU", shield(TOP, [(1.02, .47)], .03, 400)), ("backJ", shield([(1.0, .52)], LOW, .03, 401))):
        B = FM(); P = torn(sh * [.95, .985], .015, .08, 402); sheet(B, P, [], lambda x, y: 1.06 + bend(x, y) * .6, .02, void_uv, None, 403, .3)
        for i in range(3): sheet(B, torn(sh * [.97 - .10 * i, 1 - .05 * i], .02, .08, 410 + i), [], lambda x, y, i=i: 1.10 + .06 * i + bend(x, y) * (.6 - .5 * i) + .02 * wob(x, y, i), .03, uvp(420 + i), edge_uv, 430 + i, .22)
        B.save(pre + n, "paper")
    B = FM(); an = np.linspace(0, 2 * np.pi, 9)[:-1]; [hull(B, [(r * np.cos(q) , .62 + r * np.sin(q), z) for q in an for r, z in ((.50 - .08 * i, 1.16 + .10 * i), (.40 - .07 * i, 1.30 + .10 * i))], lambda T, n: uvp(440)(T.reshape(-1, 3)[:, :2]).reshape(-1, 3, 2)) for i in range(2)]; B.save(pre + "socket", "paper")
def foldmesh(row, sd, n=6):
    """one accordion fold: radius 1, height 1. narrow at both ends, a sharp crease in the middle, points up and down in turn"""
    F = FM(); rs = np.random.RandomState(sd); an = np.arange(n) / n * 2 * np.pi; off = np.where(np.arange(n) % 2 == 0, .13, -.13); rv = .66; ridge = np.where(np.arange(n) % 2 == 0, 1., .90) * rs.uniform(.94, 1.05, n); P = lambda r, y: np.c_[np.sin(an) * r, y, -np.cos(an) * r]
    lo, hi, mi = P(rv, -.5 + off), P(rv, .5 + off), P(ridge, off * 1.9 + rs.uniform(-.04, .04, n)); j = np.roll(np.arange(n), -1); u0 = np.arange(n) / n; v = lambda q: (row + .015 + .97 * q) / 3
    for i in range(n):
        k = j[i]; o = A3(np.sin(an[i] + np.pi / n), 0, -np.cos(an[i] + np.pi / n)); a, b = u0[i] + .004, u0[i] + 1 / n - .004
        for e in (lo, hi):
            f = 1 if e is hi else 0; c, d = (a, b) if f else (b, a)
            F.tris([[e[i], e[k], mi[i]], [e[k], mi[k], mi[i]]], [[[c, v(0)], [d, v(0)], [c, v(1)]], [[d, v(0)], [d, v(1)], [c, v(1)]]], np.tile(o, (2, 1)))
    q = np.linspace(0, 2 * np.pi, 9); C = [(np.sin(t) * .60, np.cos(t) * .60) for t in q]
    for i in range(8): A, B = C[i], C[i + 1]; F.quad(A3(A[0], -.68, A[1]), A3(B[0], -.68, B[1]), A3(B[0], .68, B[1]), A3(A[0], .68, A[1]), [[.5, v(0)]] * 4, A3(A[0] + B[0], 0, A[1] + B[1]))
    return F
if "limbs" in WHAT:
    for r, nm in enumerate(("foldC", "foldM", "foldK")):
        for s in range(3): foldmesh(r, r * 10 + s).save(pre + f"{nm}{s}", "fold")
fuv = lambda row, sd: (lambda T, n: (lambda q: np.dstack([(q[..., 0] * .31 + q[..., 2] * .23 + sd * .137) % 1 * .9 + .05, (row + .60 + .28 * np.sin(q[..., 1] * 2.1 + q[..., 0] * 1.3 + sd)) / 3]))(T))
if "coat" in WHAT:
    C = FM(); ROWS = [(2.42, .34, .30), (2.30, .66, .36), (2.05, .78, .42), (1.55, .70, .42), (1.0, .58, .38), (.55, .55, .36), (.15, .64, .42)]; NA = 20; GAP = [44, 42, 36, 27, 16, 9, 8]; rs = np.random.RandomState(9); G = []
    for (y, rx, rz), g in zip(ROWS, GAP): t = np.radians(np.linspace(g, 360 - g, NA)); G.append(np.c_[np.sin(t) * rx * rs.uniform(.95, 1.05, NA), y + rs.uniform(-.05, .05, NA), -np.cos(t) * rz * rs.uniform(.95, 1.05, NA)])
    G = np.array(G); n = len(G); uv = lambda i, j: [j / (NA - 1) * .96 + .02, .02 + i / (n - 1) * .56]
    for i in range(n - 1):
        for j in range(NA - 1):
            a, b, c, d = G[i, j], G[i, j + 1], G[i + 1, j + 1], G[i + 1, j]; m = (a + b + c + d) / 4; o = A3(m[0], 0, m[2]); u = [uv(i, j), uv(i, j + 1), uv(i + 1, j + 1), uv(i + 1, j)]
            if (i + j) % 2: a, b, c, d = b, c, d, a; u = u[1:] + u[:1]
            C.quad(a, b, c, d, u, o); s = lambda p: p * A3(.93, 1, .91); C.quad(s(a), s(b), s(c), s(d), u, -o)
    for j in (0, NA - 1):   # front edges
        for i in range(n - 1): a, d = G[i, j], G[i + 1, j]; s = A3(.93, 1, .91); C.quad(a, d, d * s, a * s, [uv(i, j)] * 4, (-1 if j == 0 else 1, 0, 0))
    for sx in (-1, 1):   # lapels: two folded sheets, and a collar behind the neck
        for q, z0 in (([(.33, 2.44), (.72, 2.28), (.64, 1.80), (.50, 1.74), (.40, 1.25), (.13, .62), (.20, 1.4)], .0), ([(.24, 2.30), (.50, 2.10), (.46, 1.55), (.12, .55), (.13, 1.3)], .05)):
            P = torn(np.array(q) * [sx, 1], .010, .09, 500 + int(z0 * 100)); sheet(C, P, [], lambda x, y, z0=z0: -.47 + z0 + .30 * np.abs(x) ** 2 * .9 + .07 * np.abs(y - 1.4) ** 2 + .012 * wob(x, y), .03, lambda P: np.c_[.3 + P[:, 0] * .25, .10 + (2.5 - P[:, 1]) * .17], lambda n: np.c_[np.linspace(0, 1, n), np.full(n, .72)], 510, .2)
        hull(C, [(sx * .10, 2.42, .30), (sx * .46, 2.62, .10), (sx * .52, 2.36, .06), (sx * .06, 2.66, .40), (sx * .10, 2.36, .36), (sx * .42, 2.36, .22)], lambda T, n: np.dstack([.3 + T[..., 0] * .2, .1 + (2.7 - T[..., 1]) * .2]))
    for i in range(3): hull(C, [(.075 * np.cos(t) + .02, .92 - i * .30 + .055 * np.sin(t), z) for t in np.linspace(0, 6.28, 7) for z in (-.44, -.39)], lambda T, n: np.full((len(T), 3, 2), [.4, .3]))
    C.save(pre + "coat", "coat"); print("coat", C.n())
    # shoulder flaps, two on top of each other; they hang from the shoulder joint
    S = FM()
    for i, (w, l) in enumerate(((.34, .62), (.30, .40))):
        t = np.radians(np.linspace(-100, 100, 11)); rs = np.random.RandomState(30 + i); top = np.c_[np.sin(t) * (w - .06), t * 0 + .20 - .10 * np.abs(np.sin(t)) + i * .03, -np.cos(t) * (w - .02)]; bo = np.c_[np.sin(t) * (w + .10), -l * (.75 + .5 * rs.rand(11)) + .16, -np.cos(t) * (w + .10)]
        for j in range(10):
            o = A3(top[j, 0] + top[j + 1, 0], .3, top[j, 2] + top[j + 1, 2]); u = [[j / 10, .05], [(j + 1) / 10, .05], [(j + 1) / 10, .5], [j / 10, .5]]; C2 = [top[j], top[j + 1], bo[j + 1], bo[j]]; S.quad(*C2, u, o); S.quad(*[p * .94 for p in C2], u, -o)
    hull(S, [(x, y, z) for x in (-.30, .30) for z in (-.30, .30) for y in (.10,)] + [(-.16, .30, -.16), (.16, .30, .16), (-.16, .30, .16), (.16, .30, -.16)], lambda T, n: np.dstack([.5 + T[..., 0] * .3, .2 + T[..., 2] * .2])); S.save(pre + "flap", "coat")
    # tails: long torn points, fixed at the waist, each one can swing
    for i, (w, l, pts) in enumerate(((.62, 2.25, 3), (.66, 1.95, 3), (.62, 2.45, 2))):
        P = [(-w * .42, .10), (w * .42, .10)][::-1]; rs = np.random.RandomState(60 + i); L = [(w * .42, .10), (w * .56, -l * .45), (w * .72, -l * .84)]; xs = np.linspace(w * .72, -w * .72, pts * 2 + 1)[1:-1]; L += [(x, -l * (1.0 if k % 2 == 0 else .80) * rs.uniform(.92, 1.06)) for k, x in enumerate(xs)]; L += [(-w * .72, -l * .84), (-w * .56, -l * .45), (-w * .42, .10)]
        T_ = FM()
        for d in (0, 1): sheet(T_, torn(np.array(L[::-1]) * (1 - .06 * d), .022, .07, 70 + i * 2 + d, notch=.04), [], lambda x, y, d=d: .04 * d + .10 * np.cos(x / w * 7.5) * sm(-y, 0, l) + .02 * wob(x, y, i) - .10 * sm(-y, .4, l), .024, lambda P, i=i: np.c_[.5 + P[:, 0] * .3 + i * .1, np.clip(.50 + (-P[:, 1]) * .20, .02, .98)], lambda n: np.c_[np.linspace(0, 1, n), np.full(n, .9)], 80 + i, .2)
        T_.save(pre + f"tail{i}", "coat")
if "hands" in WHAT:
    def knuckle(L, r0, r1, sd):
        F = FM(); rs = np.random.RandomState(sd); an = np.linspace(0, 2 * np.pi, 7)[:-1]; [hull(F, [(np.cos(t) * r * rs.uniform(.93, 1.07), y, np.sin(t) * r) for t in an for y, r in q], fuv(2, sd)) for q in (((.02, r0), (-L * .80, r1 * .92)), ((-L * .72, r1 * .9), (-L * .80, r1 * 1.24), (-L * .93, r1 * 1.28), (-L * 1.0, r1 * 1.0)), ((.06, r0 * .7), (0, r0 * 1.12), (-L * .10, r0 * 1.12), (-L * .16, r0 * .95)))]; return F
    knuckle(.56, .115, .095, 1).save(pre + "f1", "fold"); knuckle(.50, .098, .082, 2).save(pre + "f2", "fold")
    N = FM(); K = 14; pr = [(0, .058, .055), (-.10, .066, .062), (-.105, .088, .084), (-.17, .088, .084), (-.18, .070, .066), (-.24, .080, .066), (-.36, .125, .062), (-.46, .122, .056), (-.62, .078, .044), (-.80, .040, .028), (-.98, .010, .010), (-1.04, .001, .001)]
    for i in range(len(pr) - 1):
        for j in range(K):
            f = lambda q, t: A3(np.sin(t) * q[1], q[0], -np.cos(t) * q[2] - .10 * max(0, -q[0] - .3) ** 2); t0, t1 = [(-np.pi + 2 * np.pi * x / K) for x in (j, j + 1)]; u = lambda q, x: [x / K, -q[0] / 1.05]; a, b = pr[i], pr[i + 1]; N.quad(f(a, t0), f(a, t1), f(b, t1), f(b, t0), [u(a, j), u(a, j + 1), u(b, j + 1), u(b, j)], A3(np.sin((t0 + t1) / 2), 0, -np.cos((t0 + t1) / 2)))
    N.save(pre + "nib", "nib")
    P = FM(); rs = np.random.RandomState(3)   # palm: folded black paper with a cream cuff. fingers leave at y -.62
    hull(P, [(x * .8, y, z) for x, y, z in ((-.20, .10, -.16), (.20, .10, -.16), (.20, .10, .16), (-.20, .10, .16), (-.46, -.40, -.10), (.46, -.42, -.10), (.44, -.45, .10), (-.44, -.42, .10), (0, -.25, -.22), (0, -.30, .20))], fuv(2, 3)); hull(P, [(-.42, -.36, -.12), (.42, -.36, -.12), (.40, -.36, .11), (-.40, -.36, .11), (-.34, -.68, -.08), (.34, -.70, -.08), (.0, -.74, -.10), (.32, -.68, .08), (-.32, -.66, .08)], fuv(2, 5))
    for t in np.linspace(0, 2 * np.pi, 7)[:-1]: c, s = np.cos(t), np.sin(t); hull(P, [(c * .25 - s * .13, .16, s * .25 + c * .13), (c * .25 + s * .13, .16, s * .25 - c * .13), (c * .30 - s * .12, -.10, s * .27 + c * .12), (c * .30 + s * .12, -.08, s * .27 - c * .12), (c * .33, -.10 - .26 * rs.uniform(.5, 1.2), s * .27), (c * .22, 0, s * .2)], fuv(1, 7 + t))
    P.save(pre + "palm", "fold")
    F = FM(); rs = np.random.RandomState(11)   # foot: a crumpled black boot that splits into three pointed toes. origin = sole, under the ankle
    def ring(y, r, cx, cz, n=7, tw=0., sq=1.): t = np.arange(n) / n * 2 * np.pi + tw; return [(cx + np.cos(q) * r * rs.uniform(.88, 1.1), y + rs.uniform(-.05, .05), cz + np.sin(q) * r * sq * rs.uniform(.9, 1.08)) for q in t]
    lv = [(1.62, .25, 0, 0), (1.34, .33, .0, .0), (1.06, .30, 0, 0), (.80, .38, 0, -.02), (.52, .37, 0, -.06), (.26, .46, 0, -.12)]
    for i in range(len(lv) - 1): hull(F, ring(lv[i][0], lv[i][1], *lv[i][2:], tw=i * .45) + ring(lv[i + 1][0] - .03, lv[i + 1][1], *lv[i + 1][2:], tw=i * .45 + .45), fuv(1 if i == 0 else 2, 20 + i))
    hull(F, [(-.36, .0, .30), (.36, .0, .30), (-.44, 0, -.35), (.44, 0, -.35), (-.30, .34, .22), (.30, .34, .22), (-.34, .42, -.28), (.34, .42, -.28), (0, .52, -.12), (0, .0, .42)], fuv(2, 31))
    for x0, x1, xt, l, hh, row in ((-.46, -.12, -.50, 1.35, .36, 2), (-.17, .19, .04, 1.62, .42, 2), (.13, .46, .48, 1.28, .34, 2)): hull(F, [(x0, 0, -.25), (x1, 0, -.25), (x0 * .9, hh * .8, -.22), (x1 * .9, hh * .8, -.22), ((x0 + x1) / 2, hh, -.35), (x0 * .5 + xt * .5, .0, -.85), (x1 * .5 + xt * .5, 0, -.85), ((x0 + x1) / 4 + xt / 2, hh * .62, -.80), (xt, .015, -l), (xt, .05, -l + .06)], fuv(row, 40 + x0))
    F.save(pre + "foot", "fold"); print("foot", F.n())
    for i in range(4):   # loose bits of paper for the end
        S = FM(); L = [np.array([(-.5, -.35), (.45, -.42), (.52, .30), (-.1, .46), (-.48, .28)]), np.array([(-.4, -.5), (.5, -.2), (.1, .5)]), np.array([(-.5, -.2), (.5, -.26), (.42, .2), (-.5, .24)]), np.array([(-.35, -.4), (.4, -.35), (.36, .45), (-.42, .3)])][i]; sheet(S, torn(L, .03, .12, 90 + i), [], lambda x, y: .10 * np.sin(x * 4 + i) * (1 + y), .012, uvp(95 + i, 1.6), edge_uv, 96 + i, .3); S.save(pre + f"scrap{i}", "paper")
manifest("typo_" + "_".join(sorted(w for w in WHAT if w != "tex")) if WHAT != ["tex"] else "tex") if MAN else None
if MAN: # quick picture
    I = np.eye(3)
    if "head" in WHAT: look(os.path.join(R0, "peek", "head.png"), [(n, I, (0, 0, 0), 1) for n in ["face", "backU", "backJ", "socket"] + [f"jaw{k}" for k in range(6)]], (0, 35, 90, 180), 760)
    if "limbs" in WHAT: look(os.path.join(R0, "peek", "parts.png"), [(f"fold{c}{(i + j) % 3}", I, (j * .8 - 2, i * .27, 0), (.36, .27, .36)) for j, c in enumerate("CMK") for i in range(8)] + ([("palm", I, (1, 1.6, 0), 1), ("f1", I, (1.8, 1.6, 0), 1), ("f2", I, (2.2, 1.6, 0), 1), ("nib", I, (2.6, 1.6, 0), 1), ("foot", I, (1.6, -1.2, 0), 1), ("scrap0", I, (3.2, 1, 0), 1)] if "hands" in WHAT else []), (0, 40), 900)
    if "coat" in WHAT: look(os.path.join(R0, "peek", "coat.png"), [("coat", I, (0, 0, 0), 1), ("tail0", I, (.42, 0, -.36), 1), ("tail0", I, (-.42, 0, -.36), 1), ("tail2", I, (0, 0, .4), 1), ("flap", I, (.72, 2.1, 0), 1)], (0, 60, 180), 800)
