"""Shapes and wood/stone paint of the round library. blender -b --factory-startup -P s10_hall.py -- <version> [tex,mesh]
Hall: inside radius 46 to the shelf fronts, 20 bays of 18 degrees, 13 studs a storey. Every bay mesh stands with its foot at y 0, front looks to -z, x = along the wall."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WHAT = a[1].split(",") if len(a) > 1 else ["tex", "mesh"]; pre = f"s10_{V}_"
if "tex" in WHAT:
    W = H = 1024; y, x = np.mgrid[0:H, 0:W] / H; n1, n2, n3 = fbm(W, H, 5, 5, 201), noise(W, H, 210, 203, 5) + .6 * noise(W, H, 420, 205, 9), fbm(W, H, 40, 3, 207); ring = np.sin((x * 9 + n1 * 1.3 + .25 * np.sin(y * 7 + 3 * n1)) * 6.283); b = (x * 4) % 1; seam = np.exp(-((np.minimum(b, 1 - b)) / .010) ** 2); tone = np.array([.92, 1.08, .98, 1.12])[(x * 4).astype(int) % 4]
    c = mix(A3(66, 36, 22), A3(112, 64, 36), np.clip(.5 + ring * .18 + n2 * .22 + n1 * .35, 0, 1)) * tone[..., None]; c = c * (1 - seam * .7)[..., None] * (1 + n3 * .10)[..., None]; pics(pre, "dwood", c, n2 * .35 - seam * 1.6 + ring * .1, np.clip(.46 + n2 * .06 + n1 * .1, 0, 1), 0, 1.6)
    n1, n2, n3 = fbm(W, H, 5, 6, 211), fbm(W, H, 60, 4, 213), fbm(W, H, 18, 4, 215); cr = np.clip(1 - np.abs(n3) * 26, 0, 1) * (n1 > .05); c = mix(A3(118, 112, 106), A3(166, 156, 142), np.clip(.5 + n1 * .8 + n2 * .25, 0, 1)); c = mix(c, A3(84, 78, 74), np.clip(-n1 - .18 + n2 * .3, 0, .6)); c *= (1 - cr * .5 + n2 * .10)[..., None]; pics(pre, "stone", c, n2 * .8 - cr * 1.5 + n1 * .5, np.clip(.62 + n2 * .15 - np.clip(-n1, 0, .4) * .5, .2, 1), 0, 2.)
def box(fm, lo, hi, sc=8., R=None, t=(0, 0, 0), uv=None, off=0.):
    lo, hi = np.array(lo, float), np.array(hi, float); R = np.eye(3) if R is None else R; L = (hi - lo).argmax()
    for k in range(3):
        i, j = (k + 1) % 3, (k + 2) % 3
        if i == L or (k == L and False): i, j = j, i      # v runs along the long side = the grain of the wood
        for s in (0, 1):
            P = np.zeros((4, 3)); P[:, k] = (lo, hi)[s][k]; P[:, i] = [lo[i], hi[i], hi[i], lo[i]]; P[:, j] = [lo[j], lo[j], hi[j], hi[j]]; o = np.zeros(3); o[k] = s * 2 - 1; U = uv(P, k) if uv else np.c_[P[:, i] / sc + off, P[:, j] / sc + off * 1.7]; fm.quad(*(P @ R.T + np.array(t)), U, R @ o)
def book(fm, w, h, d, cell, R=np.eye(3), t=(0, 0, 0), k=5):
    """one standing book: foot at y 0, rounded back looks to -z at z 0. cell = 0..63 in the picture s10 books (16 x 4 spines)"""
    u0, v0 = (cell % 16) / 16, (cell // 16) * 240 / 1024; X = np.linspace(-w / 2, w / 2, k + 1); Z = lambda x: -.34 * w * (1 - (2 * x / w) ** 2); u = lambda x: u0 + (.03 + .94 * (x / w + .5)) / 16; G = lambda *p: R @ A3(*p) + np.array(t); v1, v2 = v0 + .003, v0 + 236 / 1024
    for i in range(k):
        x0, x1 = X[i], X[i + 1]; n = A3((x0 + x1) / w, 0, -1.); fm.quad(G(x0, 0, Z(x0)), G(x1, 0, Z(x1)), G(x1, h, Z(x1)), G(x0, h, Z(x0)), [[u(x0), v2], [u(x1), v2], [u(x1), v1], [u(x0), v1]], R @ n)
    c = u0 + .5 / 16; pv = .965
    for s in (-1, 1): x = s * w / 2; fm.quad(G(x, 0, 0), G(x, 0, d), G(x, h, d), G(x, h, 0), [[u0 + .05 / 16, v2], [u0 + .3 / 16, v2], [u0 + .3 / 16, v1], [u0 + .05 / 16, v1]], R @ A3(s, 0, 0))
    e = .045; fm.quad(G(-w / 2 + e, h - .05, .04), G(w / 2 - e, h - .05, .04), G(w / 2 - e, h - .05, d), G(-w / 2 + e, h - .05, d), [[.02, pv], [.3, pv], [.3, pv + .02], [.02, pv + .02]], R @ A3(0, 1, 0))
    for s in (-1, 1): x0, x1 = sorted((s * w / 2, s * (w / 2 - e))); fm.quad(G(x0, h, 0), G(x1, h, 0), G(x1, h, d), G(x0, h, d), [[c, v2 - .01]] * 4, R @ A3(0, 1, 0))
    fm.quad(G(-w / 2 + e, .04, d), G(w / 2 - e, .04, d), G(w / 2 - e, h - .05, d), G(-w / 2 + e, h - .05, d), [[.02, pv], [.3, pv], [.3, pv + .02], [.02, pv + .02]], R @ A3(0, 0, 1))
def lathe(fm, prof, n, uv=lambda i, j: (0, 0), t=(0, 0, 0)):
    for (r0, y0), (r1, y1) in zip(prof[:-1], prof[1:]):
        for i in range(n):
            a0, a1 = [2 * np.pi * q / n for q in (i, i + 1)]; f = lambda r, y, q: A3(np.sin(q) * r, y, np.cos(q) * r) + np.array(t); am = (a0 + a1) / 2; no = A3(np.sin(am) * (y1 - y0), -(r1 - r0), np.cos(am) * (y1 - y0)); no = no if (y1 != y0) else A3(0, np.sign(r0 - r1), 0); no = no * (1 if y1 >= y0 else -1); g = lambda r, y, q: (q * max(prof, key=lambda z: z[0])[0] / 8, (y + r) / 8); fm.quad(f(r0, y0, a0), f(r0, y0, a1), f(r1, y1, a1), f(r1, y1, a0), [g(r0, y0, a0), g(r0, y0, a1), g(r1, y1, a1), g(r1, y1, a0)], no)
if "mesh" in WHAT:
    BW = 14.57; OP = 12.5; ROWS = [.75 + i * 1.92 for i in range(6)]
    for v in range(4):      # one bay full of books: 6 shelves, no two alike
        B = FM(); rs = np.random.RandomState(300 + v)
        for r, y0 in enumerate(ROWS):
            x = -OP / 2 + .08; pal = rs.randint(0, 64); lean = 0
            while x < OP / 2 - .35:
                z = rs.rand()
                if z < .035: x += rs.uniform(.3, .8); lean = 2; continue          # a gap where a book was taken out
                if z < .075 and x < OP / 2 - 1.9:                                    # a lying pile
                    y = y0
                    for _ in range(rs.randint(2, 5)): w = rs.uniform(.22, .36); L = rs.uniform(1.25, 1.55); book(B, w, L, 1.05, rs.randint(64), rot("z", 90) , (x + 1.55, y + w / 2, .28 + rs.uniform(-.1, .1)), 3); y += w
                    x += 1.65; continue
                w = rs.choice([.20, .26, .32, .38, .46], p=[.22, .28, .25, .15, .10]) * rs.uniform(.92, 1.08); h = rs.uniform(1.18, 1.68); n = rs.randint(1, 5) if rs.rand() < .16 else 1; cell = rs.randint(64)
                for q in range(n):
                    if x + w > OP / 2 - .1: break
                    an = 0
                    if lean and x < OP / 2 - 1.2: an = 9 if lean == 2 else 6; lean -= 1
                    dx = np.sin(np.radians(an)) * h; book(B, w, h, 1.15, cell, rot("z", an), (x + w / 2 + dx, y0 + np.sin(np.radians(an)) * w / 2, .30 + rs.uniform(-.13, .10)), 4); x += w / np.cos(np.radians(an)) + .012 + (dx if an else 0)
        B.save(pre + f"books{v}", "books"); print("books", v, B.n())
    S = FM(); o = .13          # the wooden case: back, boards with a front lip, side posts, pillar on the left border, cornice, foot
    box(S, (-BW / 2, 0, 1.62), (BW / 2, 13, 1.8), 9, off=.3)
    for i, y in enumerate(ROWS + [ROWS[-1] + 1.92]): box(S, (-OP / 2, y - .16, .10), (OP / 2, y, 1.62), 9, off=i * o); box(S, (-OP / 2, y - .22, .02), (OP / 2, y + .03, .12), 9, off=.5 + i * o)
    box(S, (-BW / 2, 0, -.16), (BW / 2, .56, .14), 9, off=.7); box(S, (-BW / 2, 0, -.26), (BW / 2, .20, .14), 9, off=.2)
    for s in (-1, 1): x0, x1 = sorted((s * OP / 2, s * BW / 2)); box(S, (x0, 0, -.05), (x1, 13, 1.62), 9, off=.4 + s * .1)
    for h, d in ((12.42, .20), (12.62, .36), (12.82, .52)): box(S, (-BW / 2, h, -d), (BW / 2, h + .21, 1.0), 9, off=h)
    for k in range(18): x = -BW / 2 + .4 + k * .81; box(S, (x, 12.2, -.16), (x + .40, 12.46, .1), 9, off=k * .07)
    for q in (-1,):          # round pillar with rings on the border between two bays
        P = [(.0, 0), (.95, 0), (.95, .5), (.80, .62), (.80, .9), (.62, 1.05), (.56, 6.0), (.52, 11.0), (.66, 11.15), (.66, 11.35), (.56, 11.45), (.80, 12.0), (.95, 12.2), (.95, 13)]; lathe(S, P, 14, t=(q * BW / 2, 0, -.10))
    S.save(pre + "case", "dwood"); print("case", S.n())
    # the arch of a tall window: stone frame 11.2 wide, 46 high, foot y 0; pointed top, thin stone bars
    F = FM(); WW, HH = 10.4, 37.5; sp = HH - 9.0; arc = []
    for s in (-1, 1):
        cx = -s * WW * .22; r = WW / 2 + WW * .22; a1 = np.arccos(-cx * s / r * -1 if False else (WW * .22) / r); q = np.linspace(0, a1, 12); L = [(s * WW / 2, 0), (s * WW / 2, sp)] + [(cx + s * r * np.cos(k), sp + r * np.sin(k)) for k in q[1:]]; arc.append(L)
        for (x0, y0), (x1, y1) in zip(L[:-1], L[1:]):
            d = nrm(A3(x1 - x0, y1 - y0, 0)); n = A3(d[1], -d[0], 0) * s
            for w0, w1, z0, z1 in ((0, .55, -.45, .9), (.55, 1.15, -.10, .9)): a_, b_ = A3(x0, y0, 0) + n * w0, A3(x1, y1, 0) + n * w0; c_, e_ = A3(x1, y1, 0) + n * w1, A3(x0, y0, 0) + n * w1; Z = A3(0, 0, 1); uu = [[a_[0] / 6, a_[1] / 6], [b_[0] / 6, b_[1] / 6], [c_[0] / 6, c_[1] / 6], [e_[0] / 6, e_[1] / 6]]; F.quad(a_ + Z * z0, b_ + Z * z0, c_ + Z * z0, e_ + Z * z0, uu, (0, 0, -1)); F.quad(a_ + Z * z0, b_ + Z * z0, b_ + Z * z1, a_ + Z * z1, [[z0 / 6, y0 / 6], [z0 / 6, y1 / 6], [z1 / 6, y1 / 6], [z1 / 6, y0 / 6]], -n)
    top = max(p[1] for p in arc[0]); box(F, (-.16, 0, .1), (.16, top - .1, .5), 6); box(F, (-WW / 2, -.6, -.7), (WW / 2, .0, .9), 6)
    for x in (-WW / 4, WW / 4): box(F, (x - .09, 0, .15), (x + .09, sp + 6.2, .42), 6)
    for y in np.arange(4.6, sp + 3, 4.6): box(F, (-WW / 2, y - .10, .15), (WW / 2, y + .10, .42), 6)
    F.save(pre + "arch", "stone"); print("arch", F.n(), "top", top)
    # wall above and beside the arch (so that the bay is closed): stone with the opening left free
    M = FM(); y1 = 39.; L0, L1 = arc
    for L, s in ((L0, -1), (L1, 1)):
        for (x0, ya), (xb, yb) in zip(L[:-1], L[1:]): M.quad(A3(x0, ya, 0), A3(xb, yb, 0), A3(s * BW / 2, yb, 0), A3(s * BW / 2, ya, 0), [[x0 / 6, ya / 6], [xb / 6, yb / 6], [s * BW / 12, yb / 6], [s * BW / 12, ya / 6]], (0, 0, -1))
    M.quad(A3(-BW / 2, top, 0), A3(BW / 2, top, 0), A3(BW / 2, y1, 0), A3(-BW / 2, y1, 0), [[-BW / 12, top / 6], [BW / 12, top / 6], [BW / 12, y1 / 6], [-BW / 12, y1 / 6]], (0, 0, -1)); M.save(pre + "archwall", "stone")
    # balcony: deck (wood) and iron rail with rings, brackets below. Inner edge is nearer to the middle, so it is shorter
    D = FM(); wi, wo = 2 * 41.2 * np.tan(np.pi / 20), 2 * 46.3 * np.tan(np.pi / 20); z0, z1 = -4.8, .3
    for y, s in ((0, 1), (-.42, -1)): D.quad(A3(-wi / 2, y, z0), A3(wi / 2, y, z0), A3(wo / 2, y, z1), A3(-wo / 2, y, z1), [[0, -wi / 14], [0, wi / 14], [.6, wo / 14], [.6, -wo / 14]], (0, s, 0))
    box(D, (-wi / 2, -.62, z0 - .12), (wi / 2, .10, z0 + .10), 9)
    for x in np.linspace(-.38, .38, 4): box(D, (x * wi - .12, -.72, z0 + .1), (x * wi + .12, -.42, 0), 9, off=x)
    D.save(pre + "deck", "dwood"); I = FM(); U = lambda P, k: np.full((4, 2), .5)
    for y, h in ((2.9, .16), (2.45, .08), (.28, .10)): box(I, (-wi / 2, y - h, z0 - .08), (wi / 2, y + h * .4, z0 + .10), uv=U)
    for k in range(22): x = -wi / 2 + (k + .5) * wi / 22; box(I, (x - .035, .28, z0 - .03), (x + .035, 2.45, z0 + .04), uv=U)
    for k in range(11):      # rings between the bars
        x = -wi / 2 + (k + .5) * wi / 11; q = np.linspace(0, 2 * np.pi, 13)
        for i in range(12): p0, p1 = [A3(x + .20 * np.sin(w), 2.67 + .20 * np.cos(w), z0) for w in (q[i], q[i + 1])]; e = nrm(p0 + p1 - 2 * A3(x, 2.67, z0)) * .04; [I.quad(p0 - e, p1 - e, p1 + e, p0 + e, U(0, 0), (0, 0, s)) for s in (-1, 1)]
    for s in (-1, 1):
        box(I, (s * wi / 2 - .13, 0, z0 - .14), (s * wi / 2 + .13, 3.25, z0 + .14), uv=U); hull(I, [(s * wi / 2 + .20 * np.sin(q) * np.cos(w), 3.42 + .20 * np.sin(w), z0 + .20 * np.cos(q) * np.cos(w)) for q in np.linspace(0, 6.28, 8) for w in (-1.4, -.6, 0, .6, 1.4)], lambda T, n: np.full((len(T), 3, 2), .5)); g = np.linspace(0, np.pi / 2, 9); x = s * wi / 2 * 1.04; B0 = [A3(x, -.45 - 3.4 * (1 - np.sin(w)), z0 * .92 * np.cos(np.pi / 2 - w)) for w in g]
        for p0, p1 in zip(B0[:-1], B0[1:]): [I.quad(p0 + A3(-.10, 0, 0) + e, p1 + A3(-.10, 0, 0) + e, p1 + A3(.10, 0, 0) + e, p0 + A3(.10, 0, 0) + e, U(0, 0), o) for e, o in ((A3(0, -.12, -.06), (0, -1, -1)), (A3(0, .1, .06), (0, 1, 1)))]; [I.quad(p0 + A3(w, -.12, -.06), p1 + A3(w, -.12, -.06), p1 + A3(w, .1, .06), p0 + A3(w, .1, .06), U(0, 0), (np.sign(w), 0, 0)) for w in (-.1, .1)]
    I.save(pre + "rail", "iron"); print("rail", I.n(), "deck", D.n())
    # dome: 20 wooden ribs and coffers, closes the hall at the top. y 0 = top of the walls, radius 47
    C = FM(); lv = [(47.5 * np.cos(t), 19 * np.sin(t)) for t in np.linspace(0, 1.44, 8)]
    for i in range(20):
        A0, A1 = [np.radians((i + q) * 18 - 9) for q in (0, 1)]; f = lambda q, r, y: A3(np.sin(q) * r, y, np.cos(q) * r)
        for j in range(7):
            (r0, y0), (r1, y1) = lv[j], lv[j + 1]; am = (A0 + A1) / 2; no = -A3(np.sin(am) * (r0 + r1) / 2, (y0 + y1) / 2 + 6, np.cos(am) * (r0 + r1) / 2); c0, c1, c2, c3 = f(A0, r0, y0), f(A1, r0, y0), f(A1, r1, y1), f(A0, r1, y1); m = (c0 + c1 + c2 + c3) / 4; q = [m + (p - m) * .82 for p in (c0, c1, c2, c3)]; nn = nrm(no); dp = [p - nn * .9 for p in q]; Ou = [c0, c1, c2, c3]; uu = [[0, 0], [1.4, 0], [1.4, .8], [0, .8]]
            for k in range(4): w = (k + 1) % 4; C.quad(Ou[k], Ou[w], q[w], q[k], [[.1, 0], [.1, 1.2], [.2, 1.1], [.2, .1]], no); e = nn * 0 + (m - (q[k] + q[w]) / 2); C.quad(q[k], q[w], dp[w], dp[k], [[.3, 0], [.3, 1], [.4, 1], [.4, 0]], e)
            C.quad(*dp, uu, no)
    lathe(C, [(0, 18.4), (3.2, 18.4), (3.4, 18.0), (6.4, 18.0), (6.9, 18.9)], 20); C.save(pre + "dome", "dwood"); print("dome", C.n())
    # the floor: rings of worn slabs with open joints round one big stone disc with a carved rim
    G = FM(); rs = np.random.RandomState(9); R_ = [0, 7.6]; rr = 9.0; box
    def slab(r0, r1, a0, a1, h, off, tone):
        g = .07; m = max(1, int((a1 - a0) / np.radians(5))); q = np.linspace(a0, a1, m + 1); ang = rs.uniform(0, 6.28); ca, sa = np.cos(ang), np.sin(ang); uv = lambda p: [(p[0] * ca + p[2] * sa) / 11 + off, (p[2] * ca - p[0] * sa) / 11 + off * .7]; f = lambda r, w, y, e: A3(np.sin(w) * r, y, np.cos(w) * r)
        T0 = [(max(0, r0 + g + (.10 if s else 0)), r1 - g - (.10 if s else 0), (0 if s else -.10)) for s in (0, 1)]; w = lambda r, i, s: q[i] + ((g + .10 * s) / max(r, 1) if i == 0 else -(g + .10 * s) / max(r, 1) if i == m else 0)
        for i in range(m):
            (i0, i1, yb), (j0, j1, yt) = T0; P = lambda r, k, s, y: f(r, w(r, k, s), y + h, 0); top = [P(j0, i, 1, yt), P(j0, i + 1, 1, yt), P(j1, i + 1, 1, yt), P(j1, i, 1, yt)]; bo = [P(i0, i, 0, yb), P(i0, i + 1, 0, yb), P(i1, i + 1, 0, yb), P(i1, i, 0, yb)]; G.quad(*top, [uv(p) for p in top], (0, 1, 0)); am = (q[i] + q[i + 1]) / 2
            for k, o in ((0, A3(-np.sin(am), .7, -np.cos(am))), (2, A3(np.sin(am), .7, np.cos(am)))): z = (k + 1) % 4; G.quad(top[k], top[z], bo[z], bo[k], [uv(top[k]), uv(top[z]), uv(bo[z]), uv(bo[k])], o)
            if i == 0: G.quad(top[0], top[3], bo[3], bo[0], [uv(top[0]), uv(top[3]), uv(bo[3]), uv(bo[0])], A3(-np.cos(am), .7, np.sin(am)))
            if i == m - 1: G.quad(top[1], top[2], bo[2], bo[1], [uv(top[1]), uv(top[2]), uv(bo[2]), uv(bo[1])], A3(np.cos(am), .7, -np.sin(am)))
    slab(0, 7.4, 0, 2 * np.pi * .9999, 0, .1, 1)
    for k in range(12): slab(7.5, 9.0, k * np.pi / 6, (k + 1) * np.pi / 6, 0, k * .13, 1)
    r = 9.1; n = 14
    while r < 48:
        dr = rs.uniform(2.6, 3.5); n = max(12, int(2 * np.pi * r / rs.uniform(4.2, 5.4))); ph = rs.uniform(0, 1)
        E = np.arange(n) + ph + rs.uniform(-.14, .14, n); E = np.r_[E, E[0] + n] * 2 * np.pi / n
        for k in range(n): slab(r, r + dr, E[k], E[k + 1], rs.uniform(-.035, 0), rs.uniform(0, 5), 1)
        r += dr
    G.save(pre + "floor", "stone"); print("floor", G.n())
    # piles of books (3), stone stand for the big book, ladder, a run of ink, the lamp shade
    for v in range(3):
        P = FM(); rs = np.random.RandomState(500 + v); y = 0
        for _ in range((9, 14, 6)[v]): w = rs.uniform(.26, .55); L = rs.uniform(1.7, 2.5); an = rs.uniform(-30, 30) + (90 if rs.rand() < .5 else 0); d = L * .72; R = rot("y", an) @ rot("z", 90); c = R @ A3(0, L / 2, d / 2); book(P, w, L, d, rs.randint(64), R, (-c[0] + rs.uniform(-.12, .12), y + w / 2, -c[2] + rs.uniform(-.12, .12)), 5); y += w
        P.save(pre + f"pile{v}", "books")
    T = FM(); lathe(T, [(0, 0), (4.2, 0), (4.2, .7), (3.6, .9), (3.6, 1.5), (3.0, 1.7), (2.1, 2.1), (1.9, 3.6), (2.3, 4.0), (3.2, 4.4), (3.4, 5.0), (0, 5.0)][1:], 8); T.save(pre + "stand", "stone")
    T = FM(); [box(T, (s * .95 - .10, 0, -.14), (s * .95 + .10, 14, .14), 9, off=s * .2) for s in (-1, 1)]; [box(T, (-.95, .9 + k * 1.02, -.12), (.95, 1.06 + k * 1.02, .12), 9, off=k * .1) for k in range(13)]; T.save(pre + "ladder", "dwood")
    for v in range(3):       # ink that runs UP: thick wavy body, small side runs, a round drop at the top. height 1, foot y 0
        K = FM(); rs = np.random.RandomState(600 + v); ys = np.linspace(0, .97, 40)
        for x0, w0, top_ in ((0, .055, .97), (-.07, .026, .62), (.075, .030, .78), (.03, .018, .90)):
            y_ = ys[ys <= top_]; cx = x0 + .018 * np.sin(y_ * 9 + v * 2 + x0 * 40) + .008 * np.sin(y_ * 31 + v); w = w0 * (1.25 - .75 * y_ / top_) * (1 + .22 * np.sin(y_ * 23 + x0 * 90 + v)); w[-1] = w0 * .8
            for i in range(len(y_) - 1):
                for s in (-1, 1): p = [A3(cx[i], y_[i], -.03), A3(cx[i + 1], y_[i + 1], -.03), A3(cx[i + 1] + s * w[i + 1], y_[i + 1], 0), A3(cx[i] + s * w[i], y_[i], 0)]; K.quad(*p, [[.5, .5]] * 4, (s * .5, 0, -1))
            hull(K, [(cx[-1] + np.sin(q) * np.cos(e) * w0 * 1.05, y_[-1] + np.sin(e) * .016, -.012 - np.cos(q) * np.cos(e) * .03) for q in np.linspace(0, 6.28, 11) for e in (-1.2, -.4, .4, 1.2)], lambda T, n: np.full((len(T), 3, 2), .5))
        K.save(pre + f"inkrun{v}", "iron")
    manifest("hall")
