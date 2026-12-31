"""The locked classroom "Old wood" of Short 14. python eh_build.py hw_room.py <version letter> tex,body
Whole walls are built in place (studs, floor plan of Room14: X = -x*H, Z = z*H), so one mesh per wall and material. Writes src/HWRoom.luau (names R_<piece>)."""
import sys, os, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WHAT = a[1]; pre = f"hw_{V}_"; I3 = np.eye(3); HERE = os.path.dirname(os.path.abspath(__file__)); SAFE = os.path.join(R0, "assets", "bubbleboy")
_s = open(os.path.join(HERE, "s12_crook.py"), encoding="utf-8").read(); exec(_s[_s.index("def save_set("):_s.index('if "tex" in WHAT')]); exec(_s[_s.index("def surf("):_s.index("def limb(")])
H = 5.6; XW, ZB, YC, PH = 22.4, 56.0, 28.0, 6.16
RL = np.array([[0, 0, 1.], [0, 1, 0], [-1, 0, 0]]); RR = np.array([[0, 0, -1.], [0, 1, 0], [1, 0, 0]]); RF = np.diag([-1., 1, -1])   # room side -z -> left wall, right wall, board wall
def mir(c): c = np.concatenate([c, c[:, ::-1]], 1); return np.concatenate([c, c[::-1]], 0)
m1 = lambda c: mir(c[..., None])[..., 0]
PAL = "wine navy ochre moss tan slate brick cream bottle rust olive sky peach sand coffee grey leaf leaf2 leaf3 soil clay pot bone bone2 brass gold paper paper2 ink black white wood1 g1 g2 g3 g4 mint rose denim leather enamel glow glaze chalk".split()
COL = dict(wine=(96, 40, 40), navy=(44, 58, 84), ochre=(186, 136, 62), moss=(88, 104, 66), tan=(178, 142, 100), slate=(94, 108, 118), brick=(146, 82, 58), cream=(220, 206, 172), bottle=(50, 70, 54), rust=(166, 96, 52), olive=(118, 112, 62), sky=(122, 150, 168), peach=(212, 160, 122), sand=(200, 178, 138), coffee=(84, 60, 44), grey=(128, 126, 120), leaf=(70, 108, 52), leaf2=(96, 134, 62), leaf3=(50, 84, 46), soil=(58, 42, 32), clay=(168, 98, 66), pot=(196, 188, 170), bone=(226, 214, 186), bone2=(190, 172, 138), brass=(176, 134, 62), gold=(206, 166, 84), paper=(240, 232, 212), paper2=(224, 212, 184), ink=(40, 42, 54), black=(30, 29, 30), white=(238, 236, 228), wood1=(150, 104, 66), g1=(186, 120, 88), g2=(206, 184, 130), g3=(104, 132, 110), g4=(150, 150, 140), mint=(150, 184, 164), rose=(206, 150, 140), denim=(84, 108, 142), leather=(120, 78, 50), enamel=(40, 62, 48), glow=(255, 240, 206), glaze=(214, 216, 210), chalk=(240, 240, 234))
def scratches(c, h, n, col, rs, k=.6, L=(20, 120), w=(.7, 1.6), ang=1.5, N=1024):
    y, x = np.mgrid[0:N, 0:N]; W3 = lambda q: (q + N / 2) % N - N / 2
    for _ in range(n):
        an, l = rs.uniform(-ang, ang), rs.uniform(*L); u0, v0 = W3(x - rs.uniform(0, N)), W3(y - rs.uniform(0, N)); u, v = u0 * np.cos(an) + v0 * np.sin(an), -u0 * np.sin(an) + v0 * np.cos(an) + 3 * np.sin(u0 / 40); m = np.exp(-(u / l) ** 4 - (v / rs.uniform(*w)) ** 2) * rs.uniform(.3, 1) * k; c = mix(c, col, m); h = h - m * 1.5
    return c, h
if WHAT == "tex":
    rs = np.random.RandomState(3)
    # herringbone oak, 45 degrees, one picture = 10.5 studs; plank 1 : 4
    N = 1024; y, x = np.mgrid[0:N, 0:N]; m = 6; s = 8 * m / N * 1.0; p, q = (x + y) * s / 2 + 1e-4, (x - y) * s / 2 + 1e-4; i, j = np.floor(p).astype(int), np.floor(q).astype(int); k = (i - j) % 8; ho = k < 4
    ai = np.where(ho, i - k, i); aj = np.where(ho, j, j - (7 - k)); fl = np.where(ho, p - ai, q - aj); fw = np.where(ho, q - aj, p - ai); idp = ((ai + aj) % (8 * m)) * 97 + ((ai - aj) % (8 * m)) * 7 + ho * 3; ran = lambda z: np.modf(np.abs(np.sin(idp * 12.9898 + z * 78.233) * 43758.5453))[0]
    g = np.zeros((N, N)); tb = rs.uniform(-1, 1, 4096)
    for f, kk in ((5, .5), (14, .35), (31, .25)): z = (fw + .10 * np.sin(fl * 1.3 + ran(f) * 6)) * f + ran(f + 1) * 900 + fl * .22 * f / 5; b = np.floor(z).astype(int); t = z - b; t = t * t * (3 - 2 * t); g += (tb[b % 4096] * (1 - t) + tb[(b + 1) % 4096] * t) * kk
    c = mix(A3(136, 94, 60), A3(196, 146, 96), np.clip(.46 + g * .16 + (ran(1) - .5) * .20, 0, 1)); c = mix(c, A3(150, 88, 54), (ran(2) > .82) * .10); e = np.minimum(np.minimum(fw, 1 - fw), np.minimum(fl, 4 - fl)); jo = np.exp(-(e / .050) ** 2); big = m1(fbm(512, 512, 3, 4, 7)); c = c * (1 + .10 * big)[..., None]; h = g * .5 - jo * 2.2
    c, h = scratches(c, h, 40, A3(206, 154, 104), rs, .18); c = c * (1 - .34 * jo)[..., None]; save_set("parq", c, h, np.clip(.30 + .10 * big + .25 * jo + .05 * g, 0, 1), 1.1)
    # worn oak of the desks: grain sideways, dark in the pores, ink, scratches, pale worn middle
    g1, g2, g3 = noise(512, 512, 3, 21, 80), noise(512, 512, 7, 22, 190), fbm(512, 512, 3, 5, 23); G = g1 * .6 + g2 * .45; c = mix(A3(112, 76, 50), A3(196, 144, 94), np.clip(.5 + G * .5 + g3 * .35, 0, 1)); c = mix(c, A3(206, 156, 104), sm(g3 + g1 * .2, .35, .9) * .5); c = mix(c, A3(58, 36, 26), sm(-g3 + g2 * .5, .55, 1.0) * .6); c, h = mir(c), m1(G - sm(-g3 + g2 * .5, .55, 1.) * 1.2)
    c, h = scratches(c, h, 110, A3(212, 168, 120), rs, .6, (10, 70)); c, h = scratches(c, h, 40, A3(52, 34, 28), rs, .7, (10, 60)); y, x = np.mgrid[0:N, 0:N]
    for _ in range(16): X, Y, r_ = rs.uniform(60, N - 60), rs.uniform(60, N - 60), rs.uniform(4, 15); d = np.hypot(x - X, y - Y) / r_ + .25 * m1(fbm(512, 512, 40, 2, 5)); c = mix(c, A3(38, 42, 66), (1 - sm(d, .8, 1.1)) * .75)
    save_set("oak", c, h, np.clip(.58 + .08 * m1(g3), 0, 1), 1.3)
    # dark brown wood: door, frames, bookcases, teacher's desk
    g1, g2, g3 = noise(512, 512, 3, 31, 60), noise(512, 512, 6, 32, 170), fbm(512, 512, 3, 5, 33); G = g1 * .6 + g2 * .45; c = mix(A3(58, 34, 24), A3(122, 76, 48), np.clip(.5 + G * .5 + g3 * .3, 0, 1)); c, h = scratches(mir(c), m1(G), 70, A3(168, 116, 78), rs, .45, (10, 60)); save_set("dwood", c, h, np.clip(.46 + .1 * m1(g3), 0, 1), 1.1)
    # bottle green paint, chipped down to the wood
    def green(n, wear, st):
        n1, n2, n3 = fbm(512, 512, 4, 6, 41), fbm(512, 512, 12, 5, 42), noise(512, 512, 90, 43, 8); c = mix(A3(48, 62, 46), A3(82, 98, 72), np.clip(.5 + n1 * .5 + n3 * .10, 0, 1)); w = m1(n1 * .5 + n2 * .75) + wear; pe = sm(w, .56, .60); ed = sm(w, .50, .56) * (1 - pe); c = mir(c); wd = mir(mix(A3(104, 72, 48), A3(170, 126, 84), np.clip(.5 + n3 * .5 + n2 * .3, 0, 1))); c = mix(c, A3(104, 128, 104), ed * .5); c = mix(c, wd, pe * .92); h = m1(n3 * .4) - pe * 1.8; c, h = scratches(c, h, 60, A3(120, 140, 116), rs, .4, (10, 70)); return c, h, np.clip(.50 + .30 * pe + .06 * m1(n1), 0, 1), st
    c, h, r, st = green("green", 0, 1); save_set("green", c, h, r, 1.3)
    # wall panels: 8 boards side by side, top to bottom one picture; wear at the edges, at the top and at the skirting
    ub = (x / N * 8) % 1; eb = np.minimum(ub, 1 - ub); vy = y / N; wear = .34 * np.exp(-(eb / .05) ** 2) + .22 * np.exp(-(vy / .10) ** 2) + .34 * np.exp(-((1 - vy) / .13) ** 2) - .16; c, h, r, st = green("pan", wear, 1); jd = np.exp(-(eb / .012) ** 2); c = c * (1 - .6 * jd)[..., None]; tone = np.floor(x / N * 8).astype(int); c = c * (1 + .07 * np.sin(tone * 2.4))[..., None]; c = c * (1 - .28 * sm(vy, .82, 1.))[..., None]; save_set("pan", c, h - 2.5 * jd, r, 1.3)
    # cream lime plaster with fine cracks and stains
    n1, n2, n3 = fbm(512, 512, 3, 6, 51), fbm(512, 512, 10, 5, 52), noise(512, 512, 120, 53); c = A3(232, 218, 186) * (1 + .030 * n1 + .020 * n2 + .018 * n3)[..., None]; c = mix(c, A3(196, 168, 120), sm(n1 + n2 * .4, .5, 1.3) * .16); c = mix(c, A3(242, 232, 208), sm(-n1 + n2 * .5, .5, 1.2) * .22); cr = np.exp(-((n2 * .8 + n1 * .6 + n3 * .02) / .010) ** 2) * sm(fbm(512, 512, 4, 3, 54), .15, .5); png(mir(c), pre + "plaster")
    # white painted boards of the ceiling
    n1, n3 = fbm(512, 512, 4, 5, 61), noise(512, 512, 5, 62, 120); c = A3(232, 226, 210) * (1 + .05 * n1 + .035 * n3)[..., None]; c = mix(c, A3(176, 150, 112), sm(n1 + n3 * .4, .7, 1.) * .4); c = mir(c); yb = (y / N * 8) % 1; eb = np.minimum(yb, 1 - yb); jd = np.exp(-(eb / .035) ** 2); c = c * (1 - .45 * jd)[..., None]; save_set("ceil", c, -2.5 * jd + m1(n3) * .3, np.full((N, N), .7), 1.)
    # small colours: books, leaves, pots, bones, brass, paper
    im = np.zeros((N, N, 3)); rr = np.full((N, N), .62); hh = np.zeros((N, N)); f1, f2 = fbm(128, 128, 5, 4, 71), noise(128, 128, 60, 72); vv, uu = np.mgrid[0:128, 0:128] / 127.
    for n_, k_ in enumerate(PAL):
        r0, c0 = n_ // 8 * 128, n_ % 8 * 128; C = A3(*COL[k_]); q = C * (1 + .13 * f1 + .06 * f2)[..., None]; ed = np.maximum(np.abs(uu * 2 - 1), np.abs(vv * 2 - 1))
        if "leaf" in k_: q = q * (1 + .20 * np.exp(-((uu - .5) / .05) ** 2) - .10 * np.abs(np.sin((vv + np.abs(uu - .5)) * 26)))[..., None]
        elif k_ in ("paper", "paper2"): q = q * (1 - .12 * (np.sin(vv * 90) > .5))[..., None]
        elif k_ in ("brass", "gold"): rr[r0:r0 + 128, c0:c0 + 128] = .28
        elif n_ < 16: q = mix(q, C * 1.45 + 20, sm(ed + f1 * .2, .86, 1.) * .5)
        im[r0:r0 + 128, c0:c0 + 128] = q; hh[r0:r0 + 128, c0:c0 + 128] = f2 * .5
    save_set("pal", np.clip(im, 0, 255), hh, rr, .7)
if WHAT == "body":
    RS = np.random.RandomState(9)
    def sv(m, name, mat): assert len(m.all()[0]) < 65000, name; m.save(pre + name, mat)
    def bx(m, s, t, b=.05, uv=7., R=I3, T=(0, 0, 0)):
        """box with soft edges, grain along the longest side"""
        o = Mesh(); rbox(o, s, min(b, min(s) * .45), 9., I3, (0, 0, 0), uv, 1); P, N, U, F = o.all(); l = int(np.argmax(s)); q = [i for i in range(3) if i != l]; n = np.abs(N).argmax(1); u = P[:, l] / uv; w = np.where(n == q[0], P[:, q[1]], P[:, q[0]] + np.sign(N[:, q[1]]) * s[q[1]] * .5) / uv; o = Mesh(); o.add(P, N, np.c_[u, w] + RS.uniform(0, 1, 2), F); m.join(o, R, A3(*t) if R is I3 else A3(*t))
    def cel(o, k):
        P, N, U, F = o.all(); n = PAL.index(k); lo, hi = U.min(0), U.max(0); U = (U - lo) / np.maximum(hi - lo, 1e-6); q = Mesh(); q.add(P, N, (np.c_[n % 8, n // 8] + .06 + .88 * U) / 8, F); return q
    def pb(m, k, s, t, R=I3, b=.02):
        o = Mesh()
        if min(s) < .13 or b <= .01:      # thin things: plain box, 24 points
            for ax in range(3):
                for g in (1, -1): i, j = [q for q in range(3) if q != ax]; P = np.zeros((4, 3)); P[:, ax] = g * s[ax] / 2; P[:, i] = np.array([-1, 1, 1, -1]) * s[i] / 2; P[:, j] = np.array([-1, -1, 1, 1]) * s[j] / 2; n = np.zeros(3); n[ax] = g; F = np.array([[0, 1, 2], [0, 2, 3]]); F = F if np.dot(np.cross(P[1] - P[0], P[2] - P[0]), n) > 0 else F[:, ::-1]; o.add(P @ R.T + A3(*t), np.tile(R @ n, (4, 1)), np.array([[0, 0], [1, 0], [1, 1], [0, 1.]]), F)
        else: rbox(o, s, min(b, min(s) * .45), 9., R, t, 3., 1)
        m.join(cel(o, k))
    def pt(m, k, L, r, n=8, sp=0): o = Mesh(); tube(o, spline(np.asarray(L, float), sp) if sp else np.asarray(L, float), r, n); m.join(cel(o, k))
    def lathe(m, k, at, y, r, n=20): o = Mesh(); y = np.asarray(y, float); tube(o, np.c_[0 * y, y, 0 * y] + A3(*at), np.asarray(r, float), n); m.join(cel(o, k) if k else o)
    def pbl(m, k, at, r, sq=(1, 1, 1), nu=14): o = surf(lambda u, v: A3(*at) + np.stack([np.sin(v * np.pi) * np.sin(u * 2 * np.pi) * sq[0], np.cos(v * np.pi) * sq[1], -np.sin(v * np.pi) * np.cos(u * 2 * np.pi) * sq[2]], -1) * r, nu, nu * 2 // 3); m.join(cel(o, k))
    def at(R, t): return lambda m, o: m.join(o, R, A3(*t))
    def leaf(m, k, p, d, up, L, w):
        d = nrm(A3(*d)); s = nrm(np.cross(d, A3(*up))); n = np.cross(s, d); u, v = np.meshgrid(np.linspace(-1, 1, 3), np.linspace(0, 1, 6)); q = A3(*p) + d * (v * L)[..., None] + s * (u * w * np.sin(np.clip(v * .94 + .05, 0, 1) * np.pi) ** .8)[..., None] + n * ((-.35 * v ** 2 * L) + .22 * w * np.abs(u))[..., None]; o = Mesh(); o.add(q.reshape(-1, 3), np.tile(n, (18, 1)), np.c_[(u.ravel() + 1) / 2, v.ravel()], grid(3, 6)); m.join(cel(o, k))
    def plant(m, at_, kind, k=1., pot="clay"):
        p = A3(*at_); lathe(m, pot, p, np.array([0, .02, .62, .64, .78, .80, .70]) * k, np.array([.02, .27, .38, .44, .45, .40, .38]) * k, 16); lathe(m, "soil", p, np.array([.70, .72]) * k, np.array([.39, .01]) * k, 12); c = p + [0, .72 * k, 0]
        if kind == 0:
            for i in range(15): q = i * 2.4; e = RS.uniform(.15, 1.1); d = A3(np.cos(q) * e, 1.0, np.sin(q) * e); L = RS.uniform(.6, 1.25) * k; s = c + nrm(d) * L * .55; pt(m, "leaf3", [c, s], .025 * k, 5); leaf(m, ("leaf", "leaf2", "leaf3")[i % 3], s, d + [0, -.1, 0], (0, 1, .01), L * .75, .20 * k)
        elif kind == 1:
            for i in range(20): q = i * 2.4; e = RS.uniform(.5, 1.5); d = A3(np.cos(q) * e, 1.1, np.sin(q) * e); leaf(m, ("leaf2", "leaf")[i % 2], c, d, (0, 1, .01), RS.uniform(.9, 1.5) * k, .10 * k)
        elif kind == 2:
            for i in range(9): q = i * .7 - 2.8; e = nrm(A3(np.sin(q), 0, -abs(np.cos(q)) - .25)); L = RS.uniform(1.0, 3.2) * k; tr = [c, c + e * .45 * k + [0, .15 * k, 0], c + e * .62 * k + [0, -L * .4, 0], c + e * .66 * k + A3(RS.uniform(-.2, .2), -L, 0)]; pt(m, "leaf3", tr, .02 * k, 5, 14); T = spline(np.asarray(tr, float), 14)
            for i in range(9):
                q = i * .7 - 2.8; e = nrm(A3(np.sin(q), 0, -abs(np.cos(q)) - .25)); L = (1.2 + (i * 37 % 10) / 5) * k
                for j in range(9): f = j / 9; w = c + e * (.45 + .2 * f) * k + [0, .1 * k - L * f, 0]; leaf(m, ("leaf", "leaf2", "leaf3")[(i + j) % 3], w, e * .7 + A3(RS.uniform(-.8, .8), -.5, 0), (0, 1, .01), .36 * k, .15 * k)
        else:
            lathe(m, "leaf3", c, np.array([-.05, .3, .8, 1.1, 1.2]) * k, np.array([.12, .24, .24, .16, .02]) * k, 10); [lathe(m, "leaf3", c + A3(s * .30 * k, .35 * k, 0), np.array([0, .25, .45, .5]) * k, np.array([.07, .10, .08, .01]) * k, 8) for s in (1, -1)]
    def book(m, x, y, z, th, hh, dp, k, R=I3, T=None):
        """standing book, spine to -z"""
        o = Mesh(); pb(o, k, (th, hh, dp), (x + th / 2, y + hh / 2, z + dp / 2), b=.03); pb(o, "paper", (th * .72, .03, dp * .9), (x + th / 2, y + hh + .004, z + dp / 2 + .02), b=.005)
        for f in ((.18, .80) if RS.rand() < .6 else (.5,)): pb(o, "gold" if RS.rand() < .5 else "cream", (th * .9, .05 if len(o.all()[0]) else .05, .02), (x + th / 2, y + hh * f, z - .004), b=.006)
        m.join(o)
    BK = PAL[:16]
    def books(m, x0, x1, y, z, hmax, dp=1.2):
        x = x0
        while x < x1 - .1:
            if RS.rand() < .10 and x < x1 - 1.3:
                yy = y
                for _ in range(RS.randint(2, 5)): t = RS.uniform(.16, .28); pb(m, BK[RS.randint(16)], (1.15, t, dp * .9), (x + .62, yy + t / 2, z + dp / 2)); pb(m, "paper", (1.06, t * .7, .02), (x + .62, yy + t / 2, z + .04), b=.004); yy += t + .004
                x += 1.3; continue
            if RS.rand() < .06: x += RS.uniform(.2, .5); continue
            t = min(RS.uniform(.15, .38), x1 - x); book(m, x, y, z + RS.uniform(0, .12), t, hmax * RS.uniform(.68, .97), dp, BK[RS.randint(16)]); x += t + .012
    def frame(m, w, h, t, R=I3, b=.22): [bx(m, (b, h + 2 * b, .16), A3(*t) + R @ A3(s * (w / 2 + b / 2), 0, -.08), .05, 7, R) if False else None for s in ()]; o = Mesh(); [bx(o, (b, h + 2 * b, .16), (s * (w / 2 + b / 2), 0, -.08), .05) for s in (1, -1)]; [bx(o, (w, b, .16), (0, s * (h / 2 + b / 2), -.08), .05) for s in (1, -1)]; m.join(o, R, A3(*t))
    def panel(m, L, h, R, t, y0=0.):
        """vertical boards .85 wide, own picture: u = place, v = height"""
        o = Mesh(); n = int(round(L / .85)); w = L / n; q0 = RS.randint(8)
        for i in range(n):
            b = Mesh(); rbox(b, (w - .012, h, .16), .035, 9., I3, (0, 0, 0), 5., 1); P, N, U, F = b.all(); u = (P[:, 0] / w + .5 + i + q0) / 8; v = .02 + .96 * (.5 - P[:, 1] / h); b = Mesh(); b.add(P + [-L / 2 + (i + .5) * w, h / 2 + y0, -.08], N, np.c_[u, v], F); o.join(b)
        m.join(o, R, A3(*t))
    def trim(m, L, h, R, t, base=True): o = Mesh(); bx(o, (L, .30, .34), (0, h + .02, -.17), .07); bx(o, (L, .14, .22), (0, h - .24, -.13), .05); base and (bx(o, (L, .62, .26), (0, .31, -.15), .06), bx(o, (L, .12, .32), (0, .66, -.16), .04)); m.join(o, R, A3(*t))
    # ---- floor and ceiling
    m = Mesh(); x, z = np.meshgrid(np.linspace(-XW - 1, XW + 12, 9), np.linspace(-1, ZB + 1, 9)); m.add(np.c_[x.ravel(), 0 * x.ravel(), z.ravel()], np.tile([0, 1., 0], (81, 1)), np.c_[x.ravel(), z.ravel()] / 10.5, grid(9, 9)[:, ::-1]); sv(m, "floor", "parq")
    m = Mesh(); m.add(np.c_[np.minimum(x.ravel(), XW + 1), 0 * x.ravel() + YC - .02, z.ravel()], np.tile([0, -1., 0], (81, 1)), np.c_[np.minimum(x.ravel(), XW + 1), z.ravel()] / 9, grid(9, 9))
    for z_ in np.arange(0, ZB + 1, 9.33): bx(m, (2 * XW, 1.5, 1.0), (0, YC - .75, z_), .10, 9); bx(m, (2 * XW, .22, 1.35), (0, YC - 1.45, z_), .06, 9)
    for x_ in (-XW + .5, -11.2, 0, 11.2, XW - .5): bx(m, (.8, 1.1, ZB), (x_, YC - .56, ZB / 2), .10, 9); bx(m, (1.1, .18, ZB), (x_, YC - 1.05, ZB / 2), .05, 9)
    sv(m, "ceil", "ceil")
    # ---- pendant lamp: zero = ceiling end of the rod; shade at -6
    m = Mesh(); lathe(m, None, (0, -6.6, 0), [0, .10, .35, .62, .85, 1.0, 1.02], [1.62, 1.60, 1.46, 1.05, .55, .30, .02], 32); sv(m, "shade", "green"); m = Mesh(); lathe(m, None, (0, -6.6, 0), [.93, .80, .58, .32, .08, .012], [.02, .50, .98, 1.38, 1.53, 1.57], 32); pb_ = Mesh(); sv(m, "shadeI", "plain")
    m = Mesh(); lathe(m, None, (0, 0, 0), [-5.62, -5.6, -5.45, -5.2, -5.15, -.3, -.28, -.02, 0], [.02, .34, .30, .12, .07, .07, .40, .46, .02], 14); o = Mesh(); an = np.linspace(0, 2 * np.pi, 41); tube(o, np.c_[1.62 * np.cos(an), 0 * an - 6.6, 1.62 * np.sin(an)], .045, 8, closed=False); m.join(o); sv(m, "rod", "metal"); m = Mesh(); pt(m, "glow", [(0, -5.9, 0), (0, -6.0, 0)], .1); o = surf(lambda u, v: A3(0, -6.25, 0) + np.stack([np.sin(v * np.pi) * np.sin(u * 2 * np.pi), np.cos(v * np.pi), np.sin(v * np.pi) * np.cos(u * 2 * np.pi)], -1) * .34, 20, 14); sv(o, "bulb", "plain")
    # ---- BACK wall (z = 56)
    P_, G_, W_, M_, K_ = Mesh(), Mesh(), Mesh(), Mesh(), Mesh(); panel(P_, 44.8, PH, I3, (0, 0, ZB)); sv(P_, "backP", "pan"); trim(G_, 44.8, PH, I3, (0, 0, ZB))
    for i in range(3):
        x = 7.9 - i * 6.55; y0 = .18; bx(G_, (6.5, 4.2, 2.5), (x, 2.28, ZB - 1.45), .06); bx(W_, (6.6, .24, 2.8), (x, 4.52, ZB - 1.5), .09)
        for s in (1, -1):
            bx(G_, (2.95, 3.6, .14), (x + s * 1.58, 2.3, ZB - 2.76), .05); [bx(G_, (.34, 3.6, .10), (x + s * 1.58 + q * 1.28, 2.3, ZB - 2.87), .04) for q in (1, -1)]; [bx(G_, (2.3, .34, .10), (x + s * 1.58, 2.3 + q * 1.6, ZB - 2.87), .04) for q in (1, -1)]; pt(M_, "brass", [(x + s * .42, 2.5, ZB - 2.90), (x + s * .42, 2.5, ZB - 3.05)], .09, 10)
            pb(M_, "paper2", (.8, .34, .03), (x + s * 1.58, 3.1, ZB - 2.845)); pb(M_, "brass", (.92, .06, .04), (x + s * 1.58, 2.91, ZB - 2.85))
    y = 4.65; z = ZB - 2.1; books(K_, 3.4, 6.4, y, z, 1.5); books(K_, .2, 2.6, y, z, 1.35); x_ = -5.2
    for k in range(5): t = .22 + .04 * (k % 3); pb(K_, BK[(k * 5 + 3) % 16], (1.9 - .1 * k, t, 1.4), (-7.0 + .06 * (k % 2), y + .12 + k * .27, z + .7), rot("y", 6 * (k % 3) - 5)); pb(K_, "paper", (1.75 - .1 * k, t * .7, 1.42), (-7.0 + .06 * (k % 2), y + .12 + k * .27, z + .69), rot("y", 6 * (k % 3) - 5), .004)
    plant(K_, (8.4, y, z + .5), 0, 1.35); plant(K_, (10.0, y, z + .4), 1, 1.15, "pot"); plant(K_, (-9.4, y, z + .6), 3, 1.1); pbl(K_, "bone", (-4.7, y + .42, z + .6), .42, (1, 1.05, 1.2)); pb(K_, "bone2", (.46, .20, .4), (-4.7, y + .10, z + .30))
    # skeleton on a stand, left of the cabinets
    sk = Mesh(); X, Z = 12.9, ZB - 1.9; B = "bone"; lathe(sk, "black", (X, 0, Z), [0, .02, .14, .2], [.02, .9, .8, .05], 20); pt(sk, "brass", [(X, .1, Z + .35), (X, 7.6, Z + .35), (X, 7.8, Z + .1), (X, 7.5, Z)], .05, 8, 14)
    pbl(sk, B, (X, 7.02, Z), .46, (.86, 1.05, 1.0), 20); pb(sk, B, (.46, .26, .36), (X, 6.58, Z - .16), b=.1); [pbl(sk, "black", (X + s * .17, 7.0, Z - .40), .115, (1, 1.1, .5)) for s in (1, -1)]; pbl(sk, "black", (X, 6.82, Z - .43), .06, (.8, 1.3, .5)); [pb(sk, "black", (.012, .10, .02), (X + q * .07, 6.63, Z - .345)) for q in range(-2, 3)]
    pt(sk, B, [(X, 6.5, Z), (X, 5.6, Z + .10), (X, 4.6, Z + .02), (X, 4.0, Z)], .085, 8, 12)
    for k in range(7): r_ = .52 + .13 * np.sin((k + .8) / 7 * np.pi); yy = 6.0 - k * .20; t = np.linspace(.35, 2 * np.pi - .35, 22); pt(sk, B, np.c_[X + np.sin(t + np.pi) * r_ * 1.0, yy - .16 * (1 + np.cos(t)) * .8 + .1, Z + .02 + np.cos(t + np.pi) * r_ * -.72], .038, 6)
    pb(sk, B, (.16, 1.0, .07), (X, 5.55, Z - .44)); [pt(sk, B, [(X, 6.2, Z - .3), (X + s * .72, 6.24, Z)], .05) for s in (1, -1)]; pbl(sk, B, (X, 3.95, Z), .5, (1.1, .55, .6)); pbl(sk, "black", (X, 3.95, Z - .27), .16, (1, .8, .5))
    for s in (1, -1): pt(sk, B, [(X + s * .74, 6.2, Z), (X + s * .84, 5.1, Z), (X + s * .86, 4.05, Z - .1)], .065, 7); [pbl(sk, B, (X + s * a_, b_, Z), .11, nu=10) for a_, b_ in ((.74, 6.2), (.84, 5.1), (.34, 3.8), (.36, 2.1))]; [pt(sk, B, [(X + s * .86, 4.05, Z - .1), (X + s * (.78 + .05 * q), 3.62, Z - .14)], .025, 5) for q in range(4)]; pt(sk, B, [(X + s * .34, 3.8, Z), (X + s * .36, 2.1, Z - .04), (X + s * .34, .45, Z)], .08, 7); pb(sk, B, (.24, .14, .62), (X + s * .34, .32, Z - .18), b=.06)
    K_.join(sk)
    # frames, map rods, cork frame, garland, book shelves of the corner
    for x, yy, w, h in ((13.4, 16.7, 5.6, 4.0), (13.7, 11.4, 4.4, 3.2), (-16.4, 15.9, 2.2, 3.0), (-16.6, 11.2, 2.2, 3.0)): frame(W_, w, h, (x, yy, ZB)); pb(K_, "sand", (w, h, .04), (x, yy, ZB - .03))
    for s in (1, -1): bx(W_, (11.9, .34, .34), (4.0, 12.0 + s * 3.45, ZB - .22), .14)
    frame(W_, 9.0, 6.6, (-7.3, 12.0, ZB), b=.30); pt(K_, "ink", [(4.0, 15.6, ZB - .2), (4.0, 16.5, ZB - .06)], .03, 5)
    t = np.linspace(0, 1, 40); L = np.c_[10.4 - 20.4 * t, 18.3 - 1.9 * np.abs(np.sin(t * np.pi * 2)) ** .9, 0 * t + ZB - .16]; pt(K_, "coffee", L, .03, 5)
    for k in range(17): c = L[1 + int(k * 2.3)]; o = Mesh(); o.add(np.array([[-.46, 0, 0], [.46, 0, 0], [0, -1.15, -.10], [0, -.4, -.05]]) + c, np.tile([0, 0, -1.], (4, 1)), np.array([[0, 0], [1, 0], [.5, 1], [.5, .4]]), np.array([[0, 1, 3], [1, 2, 3], [2, 0, 3]])); K_.join(cel(o, ("g1", "g2", "g3", "g4")[k % 4]))
    # high shelf with old school things, over the pictures
    bx(W_, (33, .26, 1.7), (0, 20.6, ZB - .85), .07); bx(W_, (33, .5, .16), (0, 20.2, ZB - .1), .05); [bx(W_, (.2, .9, 1.2), (x, 20.05, ZB - .62), .05) for x in (-15, -7.5, 0, 7.5, 15)]
    y = 20.74; z = ZB - 1.5; books(K_, 9.0, 12.2, y, z, 1.7); books(K_, -9.8, -7.4, y, z, 1.6)
    for x, s, k in ((14.4, (2.6, 1.5, 1.3), "leather"), (14.2, (1.9, .9, 1.1), "coffee"), (-12.6, (2.4, 1.7, 1.3), "wood1"), (4.4, (2.0, 1.2, 1.2), "bottle")): yy = y + s[1] / 2 + (1.5 if k == "coffee" else 0); pb(K_, k, s, (x, yy, ZB - .85), b=.08); pb(K_, "brass", (.4, .22, .05), (x, yy, ZB - .85 - s[2] / 2 - .02)); pb(K_, "paper2", (.8, .30, .03), (x, yy + .30, ZB - .85 - s[2] / 2 - .015))
    for x, h in ((1.2, 1.7), (-.4, 1.3), (-2.0, 2.0)): lathe(K_, "gold", (x, y, ZB - .9), np.array([0, .02, .1, .16, .45, .52, .6, .95, 1.0, .9]) * h, np.array([.02, .28, .26, .08, .06, .14, .30, .40, .38, .30]) * h, 18); [pt(K_, "gold", [(x + q * .36 * h, y + .92 * h, ZB - .9), (x + q * .56 * h, y + .82 * h, ZB - .9), (x + q * .32 * h, y + .62 * h, ZB - .9)], .035 * h, 7, 8) for q in (1, -1)]
    plant(K_, (6.9, y, ZB - .9), 2, 1.3); plant(K_, (-5.0, y, ZB - .9), 2, 1.2, "pot"); plant(K_, (-15.4, y, ZB - .9), 0, 1.1)
    sv(G_, "backG", "green"); sv(W_, "backW", "dwood"); K_.join(M_); sv(K_, "backK", "pal")
    # ---- LEFT wall (x = 22.4): door z 3.62..9.82 ; bookcases z 24.5, 34.6 and one at the back wall corner
    P_, G_, W_, K_ = Mesh(), Mesh(), Mesh(), Mesh(); d0, d1 = 6.72 - 3.95, 6.72 + 3.95
    for q0, q1 in ((0, d0), (d1, ZB)): panel(P_, q1 - q0, PH, RL, (XW, 0, (q0 + q1) / 2)); trim(G_, q1 - q0, PH, RL, (XW, 0, (q0 + q1) / 2))
    o = Mesh(); [bx(o, (.86, 9.6, .55), (s * 3.53, 4.8, -.10), .08) for s in (1, -1)]; bx(o, (8.0, 1.0, .60), (0, 10.0, -.12), .08); bx(o, (8.7, .30, 1.35), (0, 10.65, -.48), .10); [bx(o, (.3, .8, .9), (s * 3.4, 10.15, -.4), .08) for s in (1, -1)]; [bx(o, (.18, 9.4, 1.3), (s * 3.06, 4.7, .35), .04) for s in (1, -1)]; bx(o, (6.2, .18, 1.3), (0, 9.42, .35), .04); G_.join(o, RL, A3(XW, 0, 6.72))
    o = Mesh(); plant(o, (-2.6, 10.8, -.55), 2, 1.25, "pot"); plant(o, (.2, 10.8, -.5), 0, 1.0); books(o, 1.3, 3.2, 10.8, -.95, 1.0, .8); K_.join(o, RL, A3(XW, 0, 6.72))
    # brass switch plate with a black lever (z 2.1 H)
    o = Mesh(); pb(o, "brass", (.95, 1.35, .08), (0, 7.4, -.06), b=.03); [pbl(o, "gold", (sx * .34, 7.4 + sy * .54, -.105), .045, (1, 1, .5), 8) for sx in (1, -1) for sy in (1, -1)]; K_.join(o, RL, A3(XW, 0, 11.76))
    def case(W, K, R, t, full=True):
        o = Mesh(); bx(o, (8.6, .24, 1.9), (0, 10.4, -.95), .08); bx(o, (8.4, .5, 1.8), (0, .25, -.92), .06); bx(o, (8.3, 10.2, .10), (0, 5.2, -.08), .03); [bx(o, (.22, 10.3, 1.84), (s * 4.1, 5.2, -.94), .05) for s in (1, 0, -1)]; [bx(o, (8.2, .18, 1.75), (0, y, -.92), .05) for y in (2.5, 4.5, 6.5, 8.5)]; W.join(o, R, A3(*t)); o = Mesh()
        for y in (.5, 2.6, 4.6, 6.6, 8.6):
            for s in (0, 1): books(o, -3.95 + s * 4.12, -.15 + s * 4.12, y, -1.62, 1.72, 1.3)
        plant(o, (-2.6, 10.52, -1.0), 2, 1.1); plant(o, (.6, 10.52, -1.0), 1, 1.2, "pot"); pb(o, "leather", (2.2, .9, 1.3), (2.7, 10.98, -.95), b=.08); pb(o, "coffee", (2.3, .22, 1.4), (2.7, 11.48, -.95), b=.06); K.join(o, R, A3(*t))
    KL2 = Mesh(); case(W_, KL2, RL, (XW, 0, 37.6)); print("books", len(KL2.all()[0])); sv(KL2, "leftB1", "pal"); KL2 = Mesh(); case(W_, KL2, RL, (XW, 0, 47.0)); sv(KL2, "leftB2", "pal")
    o = Mesh(); bx(o, (15, .8, .16), (0, 6.8, -.10), .05); W_.join(o, RL, A3(XW, 0, 21.5))
    for k in range(9): x = -6.8 + k * 1.7; o = Mesh(); pb(o, "brass", (.26, .5, .05), (x, 6.8, -.20)); pt(o, "brass", [(x, 6.9, -.2), (x, 6.75, -.62), (x, 6.62, -.72), (x, 6.72, -.90), (x, 6.95, -.92)], .05, 7, 10); K_.join(o, RL, A3(XW, 0, 21.5))
    LF = ((16.0, 12.4, 3.4, 4.2), (20.4, 14.6, 3.0, 2.4), (20.6, 11.0, 2.6, 3.2), (25.2, 13.0, 4.2, 3.2), (30.4, 14.2, 2.6, 3.4), (37.6, 16.6, 4.6, 3.4), (46.4, 17.0, 3.0, 3.8), (6.7, 16.6, 4.4, 3.4))
    for z, y, w, h in LF: frame(W_, w, h, (XW, y, z), RL); o = Mesh(); pb(o, "sand", (w, h, .04), (0, 0, -.03)); K_.join(o, RL, A3(XW, y, z))
    sv(P_, "leftP", "pan"); sv(G_, "leftG", "green"); sv(W_, "leftW", "dwood"); sv(K_, "leftK", "pal")
    # ---- RIGHT wall (x = -22.4): windows z 10.2, 27.4, 44.0, opening 13 wide, y 5.8 .. 18.2
    P_, G_, W_, K_ = Mesh(), Mesh(), Mesh(), Mesh(); panel(P_, ZB, 5.5, RR, (-XW, 0, ZB / 2)); o = Mesh(); bx(o, (ZB, .62, .26), (0, .31, -.15), .06); G_.join(o, RR, A3(-XW, 0, ZB / 2))
    for n, z in enumerate((10.2, 27.4, 44.0)):
        o = Mesh(); [bx(o, (.95, 13.6, .50), (s * 6.95, 12.1, -.20), .10) for s in (1, -1)]; bx(o, (15.2, 1.05, .56), (0, 18.75, -.22), .10); bx(o, (15.8, .30, .95), (0, 19.35, -.40), .10); bx(o, (15.4, .34, 2.2), (0, 5.62, -.75), .12); bx(o, (14.4, .5, .4), (0, 5.2, -.2), .08)
        [bx(o, (.34 if x else .62, 12.2, .55), (x, 12, .45), .07) for x in (-6.3, 0, 6.3)]; [bx(o, (12.6, .34 if y != 12.3 else .44, .5), (0, y, .45), .07) for y in (6.0, 12.3, 18.0)]; [bx(o, (.16, 12, .3), (x, 12, .45), .04) for x in (-3.15, 3.15)]; G_.join(o, RR, A3(-XW, 0, z)); o = Mesh(); [pt(o, "brass", [(s * .5, 11.3, .15), (s * .5, 11.3, -.05), (s * .5, 10.6, -.08)], .07, 8) for s in (1, -1)]; [pb(o, "brass", (.24, .7, .05), (s * .5, 11.2, .16)) for s in (1, -1)]
        for k, (x, kd, pk, sz) in enumerate([((-5.2, 0, "clay", 1.05), (-2.6, 3, "pot", .8), (3.6, 1, "clay", .95)), ((-4.6, 3, "clay", .95), (1.2, 0, "pot", 1.0), (4.9, 1, "clay", .85)), ((-3.8, 1, "pot", 1.), (2.4, 0, "clay", 1.05), (4.8, 3, "clay", .75))][n]): plant(o, (x, 5.79, -1.15), kd, sz, pk)
        K_.join(o, RR, A3(-XW, 0, z))
    for z, y, w, h in ((18.8, 13.2, 1.9, 2.6), (35.7, 13.6, 1.9, 2.6), (35.7, 9.6, 1.9, 2.6), (53.6, 14.6, 2.4, 3.2)): frame(W_, w, h, (-XW, y, z), RR, .18); o = Mesh(); pb(o, "sand", (w, h, .04), (0, 0, -.03)); K_.join(o, RR, A3(-XW, y, z))
    sv(P_, "rightP", "pan"); sv(G_, "rightG", "green"); sv(W_, "rightW", "dwood"); sv(K_, "rightK", "pal")
    # ---- BOARD wall (z = 0)
    P_, G_, W_, K_ = Mesh(), Mesh(), Mesh(), Mesh(); panel(P_, 44.8, 5.4, RF, (0, 0, 0)); trim(G_, 44.8, 5.4, RF, (0, 0, 0)); o = Mesh()
    [bx(o, (.62, 11.2, .55), (s * 10.9, 11.0, -.28), .09) for s in (1, -1)]; bx(o, (22.6, .55, .60), (0, 16.6, -.30), .09); bx(o, (22.6, .50, .5), (0, 6.35, -.26), .09); bx(o, (21, .16, 1.05), (0, 6.12, -.72), .05); bx(o, (21, .22, .12), (0, 6.25, -1.22), .04); [bx(o, (.20, 10.0, .12), (s * 10.45, 11.4, -.62), .04) for s in (1, -1)]; W_.join(o, RF)
    o = Mesh(); [pb(o, k, (.55, .13, .13), (-6.4 + i * .95, 6.27, -.75 - .1 * (i % 2)), rot("y", i * 31), .05) for i, k in enumerate(("chalk", "chalk", "g2", "chalk", "sky", "peach"))]; pb(o, "sand", (1.35, .42, .62), (4.6, 6.42, -.75), rot("y", 9), .12); pb(o, "wood1", (1.5, .20, .60), (7.2, 6.31, -.75), rot("y", -7), .06); pb(o, "grey", (1.44, .22, .54), (7.2, 6.5, -.75), rot("y", -7), .04)
    [lathe(o, "brass", (s * 10.9, 16.95, -.28), [0, .02, .3, .55, .6], [.02, .26, .30, .16, .02], 12) for s in (1, -1)]; pt(o, "wood1", [(-9.4, 6.25, -.95), (-12.2, 12.6, -.35)], .07, 7); pt(o, "white", [(-12.1, 12.35, -.37), (-12.2, 12.6, -.35)], .085, 7)
    pt(o, "sand", [(13.2, .25, -.55), (13.6, 6.6, -.4)], .26, 14); pt(o, "cream", [(14.0, .25, -.6), (14.2, 5.6, -.4)], .22, 14); [pt(o, "wood1", [(13.2 + .4 * f, .25 + 6.35 * f - .1, -.55 + .15 * f), (13.2 + .4 * f, .25 + 6.35 * f + .1, -.55 + .15 * f)], .30, 14) for f in (0, 1)]; K_.join(o, RF)
    # rolled map on its hooks over the notice board, with cord and ring
    o = Mesh(); pt(o, "paper2", [(-18.8, 17.6, -.45), (-12.9, 17.6, -.45)], .30, 16); [pt(o, "coffee", [(x, 17.6, -.45), (x - .22, 17.6, -.45)], .36, 14) for x in (-18.75, -12.72)]; [pt(o, "brass", [(x, 18.15, -.02), (x, 18.1, -.5), (x, 17.62, -.5)], .05, 6, 8) for x in (-17.6, -14.0)]; pt(o, "coffee", [(-15.8, 17.3, -.5), (-15.8, 16.2, -.3)], .03, 5); pt(o, "slate", [(-15.5, 17.6, -.45), (-15.2, 17.6, -.45)], .315, 16); pt(o, "slate", [(-16.4, 17.6, -.45), (-16.1, 17.6, -.45)], .315, 16)
    K_.join(o, RF)
    for x, y, w, h in ((-15.4, 13.2, 3.2, 4.2), (-19.4, 11.6, 2.6, 3.2), (15.9, 12.2, 6.2, 4.4), (20.6, 12.0, 1.9, 2.5)): frame(W_, w, h, (x, y, 0), RF); o = Mesh(); pb(o, "sand", (w, h, .04), (0, 0, -.03)); K_.join(o, RF, A3(x, y, 0))
    sv(P_, "frontP", "pan"); sv(G_, "frontG", "green"); sv(W_, "frontW", "dwood"); sv(K_, "frontK", "pal"); m = Mesh(); bx(m, (.30, 7.6, .2), (-10.1, 0, 0), .06); bx(m, (.30, 7.6, .2), (10.1, 0, 0), .06); bx(m, (20.5, .30, .2), (0, 3.65, 0), .06); bx(m, (20.5, .30, .2), (0, -3.65, 0), .06); sv(m, "bslide", "dwood")
    # ---- desks, four different ones: worn oak, shelf under the lid with things
    for n in range(4):
        w = Mesh(); bx(w, (4.3, .20, 2.7), (0, 2.85, 0), .07, 6.5); bx(w, (3.9, .12, 1.3), (0, 2.02, -.52), .04, 6.5); [bx(w, (.12, .74, 1.3), (s * 1.9, 2.42, -.52), .04, 6.5) for s in (1, -1)]; bx(w, (3.9, .74, .12), (0, 2.42, -1.12), .04, 6.5); sv(w, f"desk{n}", "oak"); k = Mesh(); x = -1.7
        for i in range(3 + n % 2): t = RS.uniform(.10, .20); pb(k, BK[RS.randint(16)], (1.2, t, 1.05), (-.9 + 1.8 * (n % 2), 2.08 + t / 2 + i * .21, -.50), rot("y", RS.uniform(-8, 8)))
        [pb(k, ("paper", "paper2")[i % 2], (1.0, .02, 1.05), (.9 - 1.8 * (n % 2), 2.10 + i * .03, -.48), rot("y", i * 7 - 9), .004) for i in range(4)]; sx = 1 if n % 2 else -1; pt(k, "brass", [(sx * 2.0, 2.5, -.3), (sx * 2.12, 2.45, -.3), (sx * 2.16, 2.3, -.3), (sx * 2.26, 2.38, -.3)], .045, 7, 8); sv(k, f"deskK{n}", "pal")
    # chair: seat top 1.72, low back (3.3) so that heads and thumbs behind it stay free. Zero = floor under the child
    w = Mesh(); bx(w, (2.2, .16, 1.9), (0, 1.64, -.12), .06, 6.5); o = Mesh(); u, v = np.meshgrid(np.linspace(-1.1, 1.1, 9), [0]); bx(o, (2.24, .80, .14), (0, 0, 0), .06, 6.5); P, N, U, F = o.all(); P = P + [0, 2.92, .92]; w.add(P, N, U, F); sv(w, "chairW", "oak"); m = Mesh(); tb_ = lambda L, r, k=0: tube(m, spline(np.asarray(L, float), k) if k else np.asarray(L, float), r, 10)
    for s in (1, -1): tb_([(s * .92, 3.24, 1.02), (s * .92, 2.6, 1.02), (s * .92, 1.9, .90), (s * .93, 1.0, .92), (s * .95, .06, 1.04)], .078, 14); tb_([(s * .90, 1.55, -.92), (s * .95, .06, -1.02)], .078); tb_([(s * .92, 1.52, -.9), (s * .92, 1.52, .90)], .06)
    tb_([(-.92, .55, .95), (.92, .55, .95)], .05); sv(m, "chairM", "steel")
    # things for the lids: zero = lid. open book, pencil case, eraser and pencils, sticker heap
    for n, (c1, c2) in enumerate((("navy", "gold"), ("rust", "cream"), ("moss", "sand"))):
        k = Mesh(); pb(k, c1, (1.95, .04, 1.32), (0, .02, 0), b=.015)
        for s in (1, -1): u, v = np.meshgrid(np.linspace(0, 1, 8), np.linspace(0, 1, 3)); q = np.stack([s * u * .92, .05 + .13 * np.sin(np.clip(u * 1.25, 0, 1) * np.pi * .75) + .01, (v - .5) * 1.2], -1).reshape(-1, 3); o = Mesh(); o.add(q, np.tile([0, 1., 0], (24, 1)), np.c_[v.ravel(), u.ravel()], grid(8, 3)); k.join(cel(o, "paper")); pb(k, "paper2", (.9, .07, 1.2), (s * .47, .07, 0), b=.02)
        pt(k, "ochre", [(-.35, .27, -.45), (.75, .26, .35)], .045, 6); pt(k, "peach", [(.75, .26, .35), (.84, .255, .415)], [.045, .012], 6); sv(k, f"open{n}", "pal")
        k = Mesh(); pb(k, c1, (1.5, .42, .52), (0, .21, 0), b=.17); pb(k, c2, (1.2, .03, .05), (0, .425, 0)); pt(k, "brass", [(.6, .43, 0), (.7, .40, .08)], .03, 6); [pt(k, BK[(n * 5 + i * 3) % 16], [(-.6 + .3 * i, .05, .42 + .05 * i), (.4 + .25 * i, .05, .55 + .03 * i)], .042, 6) for i in range(2)]; pb(k, "white", (.36, .16, .22), (-1.0, .08, .2), rot("y", 25), .04); sv(k, f"case{n}", "pal")
    k = Mesh(); y = np.array([0, .03, .10, 1.05, 1.16, 1.20, 1.22, 1.42, 1.46]); lathe(k, "slate", (0, 0, 0), y, [.02, .22, .25, .25, .19, .17, .19, .19, .02], 18); lathe(k, "cream", (0, 0, 0), [.45, .46, .80, .81], [.20, .256, .256, .20], 18); sv(k, "flask0", "pal"); k = Mesh(); lathe(k, "ochre", (0, 0, 0), y, [.02, .22, .25, .25, .19, .17, .19, .19, .02], 18); lathe(k, "ink", (0, 0, 0), [1.2, 1.21, 1.43, 1.47], [.15, .20, .20, .02], 18); sv(k, "flask1", "pal")
    # ---- teacher's desk: desk itself, and everything that stands on it (zero = floor / lid)
    w = Mesh(); bx(w, (8.4, .26, 3.8), (0, 3.57, 0), .10, 8); [bx(w, (1.9, 3.36, 3.3), (s * 2.95, 1.78, 0), .07, 8) for s in (1, -1)]; bx(w, (4.1, 2.6, .16), (0, 2.1, 1.35), .05, 8); [bx(w, (1.7, 2.7, .10), (s * 2.95, 1.9, 1.68), .05, 8) for s in (1, -1)]; [bx(w, (1.8, 2.0, .08), (s * 1.0, 2.1, 1.46), .04, 8) for s in (1, -1)]; [bx(w, (1.62, .88, .10), (s * 2.95, y, -1.68), .045, 8) for s in (1, -1) for y in (.75, 1.78, 2.81)]; sv(w, "tdesk", "dwood")
    k = Mesh(); y = 0
    for i, (c, t) in enumerate((("bottle", .34), ("moss", .30), ("wine", .32), ("bottle", .40))): R = rot("y", (6, -5, 3, -9)[i]); C = A3(2.9, y + t / 2, .3); [pb(k, c, (2.0, .05, 1.45), C + [0, s * (t / 2 - .025), 0], R, .02) for s in (1, -1)]; pb(k, c, (2.0, t, .07), C + R @ A3(0, 0, -.71), R, .03); pb(k, "paper2", (1.9, t - .1, 1.34), C, R, .01); [pb(k, "gold", (.05, t + .012, .04), C + R @ A3(q, 0, -.735), R, .01) for q in (-.6, .6)]; y += t + .004
    pb(k, "bottle", (3.2, .05, 2.2), (.3, .03, -.2), b=.02); [pb(k, "leather", (.5, .06, 2.22), (.3 + s * 1.4, .034, -.2), b=.02) for s in (1, -1)]; [pb(k, ("paper", "paper2")[i % 2], (1.5, .012, 1.9), (.3 + .12 * i, .066 + .014 * i, -.2 + .05 * i), rot("y", 5 * i - 6), .003) for i in range(4)]; pt(k, "ink", [(1.1, .16, -.7), (.5, .16, .3)], .05, 7); pt(k, "gold", [(.5, .16, .3), (.45, .15, .4)], [.04, .01], 7)
    lathe(k, "brass", (-1.75, 0, -.5), [0, .02, .10, .14, .40, .52, .56, .62, .68, .74, .95, 1.10, 1.16], [.02, .46, .44, .36, .26, .12, .07, .10, .06, .08, .11, .08, .01], 24); lathe(k, "glaze", (-2.55, 0, .35), [0, .02, .10, .74, .78, .74, .10], [.02, .30, .36, .38, .36, .33, .30], 24); an = np.linspace(-1.5, 1.5, 12); pt(k, "glaze", np.c_[-2.55 - .36 - .22 * np.cos(an), .40 + .22 * np.sin(an), .35 + 0 * an], .05, 8)
    for i in range(6): q = i * 1.05; e = A3(np.cos(q) * .16, 0, np.sin(q) * .16); p0 = A3(-2.55, .10, .35) + e * .6; p1 = A3(-2.55, 1.25 + .12 * (i % 3), .35) + e * 1.7; pt(k, ("ochre", "navy", "rust", "wood1", "moss", "ochre")[i], [p0, p1], .05, 6); pt(k, "peach", [p1, p1 + nrm(p1 - p0) * .14], [.05, .010], 6)
    pb(k, "leather", (1.5, .08, 1.9), (-3.35, .05, -.75), b=.02); [pb(k, "leather", (.08, .5, 1.9), (-3.35 + s * .74, .26, -.75), b=.02) for s in (1, -1)]; pb(k, "leather", (1.5, .5, .08), (-3.35, .26, .18), b=.02); [pb(k, ("paper", "paper2")[i % 2], (1.25, .02, 1.7), (-3.35, .10 + .03 * i, -.80), rot("y", i * 2 - 4), .004) for i in range(5)]; plant(k, (-3.4, 0, 1.0), 0, 1.0, "glaze"); sv(k, "tdeskK", "pal")
    # ---- bags: hanging on the desk hook (zero = hook), two shapes
    for n, (c1, c2) in enumerate((("denim", "leather"), ("olive", "coffee"), ("slate", "ochre"), ("leather", "sand"), ("coffee", "rust"))):
        k = Mesh(); pb(k, c1, (.95, 1.75, 1.35), (.42, -1.35, 0), b=.28); pb(k, c1, (.42, .95, 1.0), (.98, -1.62, 0), b=.17); pb(k, c1, (.98, .55, 1.42), (.44, -.72, 0), b=.22); pb(k, c2, (.06, .7, .14), (1.0, -.95, .3), b=.02); pb(k, c2, (.06, .7, .14), (1.0, -.95, -.3), b=.02); pb(k, "brass", (.05, .14, .18), (1.03, -1.05, .3)); pb(k, "brass", (.05, .14, .18), (1.03, -1.05, -.3)); pt(k, c2, [(.25, -.5, .25), (.12, .02, .12), (.12, .02, -.12), (.25, -.5, -.25)], .05, 7, 14); [pt(k, c2, [(.02, -.55, s * .4), (-.05, -1.2, s * .5), (.05, -2.1, s * .42)], .07, 7, 12) for s in (1, -1)]; sv(k, f"hbag{n}", "pal")
    # clock ring, art sheets with curled corners (plain), pile floor
    m = Mesh(); an = np.linspace(0, 2 * np.pi, 49); tube(m, np.c_[1.5 * np.cos(an), 1.5 * np.sin(an), 0 * an], .19, 12, closed=False); sv(m, "ring", "dwood")
    for n in range(2):
        u, v = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 1, 9)); cu = np.maximum(0, (u * (1 if n else -1) + v + (0 if n else 1)) - 1.55) ** 2; q = np.stack([(.5 - u), (.5 - v), -.02 - .55 * cu - .03 * np.sin(u * np.pi)], -1).reshape(-1, 3); o = Mesh(); o.add(q, np.tile([0, 0, -1.], (81, 1)), np.c_[u.ravel(), v.ravel()], grid(9, 9)); sv(o, f"sheet{n}", "own")
    v = lambda q: "V(%s)" % ",".join("%g" % x for x in q); open(os.path.join(R0, "src", "HWRoom.luau"), "w").write("-- written by tools/hw_room.py\nlocal V = Vector3.new\nreturn {_pre = \"%s\",\n%s\n}\n" % (pre, "\n".join('\tR_%s = {%s, %s, "%s", "%s"},' % (k.split("_", 2)[2], v(q["size"]), v(q["c"]), "none", k) for k, q in MAN.items()))); print({k.split("_", 2)[2]: q["tris"] for k, q in MAN.items()}, sum(q["tris"] for q in MAN.values()))
for n in os.listdir(OUT):
    if n.startswith(pre): shutil.copy2(os.path.join(OUT, n), os.path.join(SAFE, n))
print("done", WHAT)
