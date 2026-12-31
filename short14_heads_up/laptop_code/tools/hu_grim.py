"""Grimthumb, the living pile of school desks. python eh_build.py hu_grim.py <version letter> tex,body
Writes hg_<v>_<piece>.mesh, picture sets red, wood, skin, eye and src/GrimManifest.luau. Studs at size 1, looks to -z, his right = +x (left in the picture).
Zero of the tower = middle under the jaw. Tower about 11.4 high. Digits and arms run from their joint to -y, the back of the finger (nail) looks to -z."""
import sys, os, json, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WHAT = a[1]; pre = f"hg_{V}_"; I3 = np.eye(3); HERE = os.path.dirname(os.path.abspath(__file__))
_s = open(os.path.join(HERE, "s12_crook.py"), encoding="utf-8").read(); exec(_s[_s.index("def save_set("):_s.index('if "tex" in WHAT')]); exec(_s[_s.index("def surf("):_s.index("def limb(")])
_e = open(os.path.join(HERE, "eh_clutch.py"), encoding="utf-8").read(); exec(_e[_e.index("def board("):_e.index("def strips(")])
# fields of the skin picture: left three quarters = skin (repeats sideways), right quarter = small fields
CELL = {k: (.75 + .125 * (i % 2), .25 * (i // 2), .125, .25) for i, k in enumerate(("nail", "gum", "dark", "lip", "yellow", "bare", "lead", "tongue"))}
SX = .87; XM = 2.80; yU = lambda x: -.50 - .92 * (np.abs(x) / XM) ** 2.2 + .05 * np.sin(x * 2.3 + .6); yL = lambda x: -1.42 - .20 * (np.abs(x) / XM) ** 1.8 + .05 * np.sin(x * 1.7 + 2)
EY = [(1.74, 1.14, .48), (.34, 1.52, .62), (-1.24, 1.26, .45), (1.02, .24, .43), (-.40, .36, .57), (-1.92, .28, .39)]
if WHAT == "tex":
    def mir(c): c = np.concatenate([c, c[:, ::-1]], 1); return np.concatenate([c, c[::-1]], 0)
    # worn dark red paint, scratched down to the wood
    c, h, r = board(512, 512, 41, A3(122, 24, 22), .62, (A3(92, 58, 38), A3(168, 116, 74)), 1); rs = np.random.RandomState(8); y, x = np.mgrid[0:512, 0:512]
    c, h, r = mir(c), mir(h[..., None])[..., 0], mir(r[..., None])[..., 0]; y, x = np.mgrid[0:1024, 0:1024]; W3 = lambda q: (q + 512) % 1024 - 512
    n5 = np.roll(mir(fbm(512, 512, 5, 6, 51)[..., None])[..., 0], (170, 300), (0, 1)); n6 = np.roll(mir(fbm(512, 512, 14, 5, 52)[..., None])[..., 0], (390, 90), (0, 1)); pe = sm(n5 * .6 + n6 * .7, .34, .42); ed = sm(n5 * .6 + n6 * .7, .28, .34) * (1 - pe)
    c = mix(c, mix(A3(112, 76, 54), A3(164, 122, 88), np.clip(.5 + n6, 0, 1)), pe * .85); c = c * (1 - .35 * ed)[..., None]; h = h - pe * 1.6
    for _ in range(120):
        an, l = rs.uniform(-1.3, 1.3), rs.uniform(10, 80); u0, v0 = W3(x - rs.uniform(0, 1024)), W3(y - rs.uniform(0, 1024)); u, v = u0 * np.cos(an) + v0 * np.sin(an), -u0 * np.sin(an) + v0 * np.cos(an); m = np.exp(-(u / l) ** 4 - (v / rs.uniform(.8, 1.7)) ** 2) * rs.uniform(.3, .8); c = mix(c, A3(158, 104, 78), m); h = h - m
    dirt = sm(np.roll(n5, 400, 1) + n6 * .3, .05, .8); c = c * (1 - .45 * dirt)[..., None]; save_set("red", c, h, np.clip(r + .14, 0, .95), 1.6)
    y, x = np.mgrid[0:512, 0:512]; g1, g2, g3 = noise(512, 512, 70, 61, 2), noise(512, 512, 22, 62, 2), fbm(512, 512, 4, 5, 63); g = g1 * .55 + g2 * .5 + g3 * .4; c = mix(A3(74, 48, 34), A3(152, 106, 70), np.clip(.5 + g * .55, 0, 1)); c = mix(c, A3(184, 142, 100), sm(g3 + g1 * .3, .5, .9) * .5); c = mix(c, A3(44, 28, 22), sm(-g1 - g3 * .5, .8, 1.5) * .8); save_set("wood", mir(c), mir((g1 + g2 * .6)[..., None])[..., 0], np.full((1024, 1024), .84), 1.3)
    # skin: thin violet leather. Mottled, small darker spots, fine lines across
    N, W = 1024, 768; y, x = np.mgrid[0:N, 0:W]; k_ = np.clip((x - W * .8) / (W * .2), 0, 1); per = lambda f, s, fy: (lambda n: n * (1 - k_) + n[:, :1] * k_)(noise(W, N, f, s, fy)); b1, b2, b3, b4 = per(4, 11, 6), per(11, 12, 16), per(34, 13, 46), per(90, 14, 120); wr = per(5, 15, 90) * .6 + per(9, 16, 170) * .5
    q = mix(A3(52, 32, 62), A3(118, 78, 122), np.clip(.5 + b1 * .45 + b2 * .42 + b3 * .22, 0, 1)); q = mix(q, A3(52, 46, 98), sm(b2 - b1 * .4, .30, .9) * .5); q = mix(q, A3(140, 84, 108), sm(b1 + b2 * .5, .6, 1.3) * .45); q = mix(q, A3(36, 20, 50), sm(b3 + b2 * .3, .72, 1.0) * .75); q = mix(q, A3(150, 96, 92), sm(-b3 + b1 * .3, .95, 1.2) * .45); fold = sm(wr, .55, 1.1); q = mix(q, A3(40, 24, 56), fold * .62); q = q * (1 + b4 * .05)[..., None]; q = mix(q, q.mean(-1, keepdims=True) * A3(.98, .92, 1.04), np.full(q.shape[:2], .22)) * .90
    c, h, r = np.zeros((N, N, 3)), np.zeros((N, N)), np.full((N, N), .5); c[:, :W], h[:, :W], r[:, :W] = q, b2 * .7 + b3 * .35 + b4 * .25 - fold * 2.6, .60 + .05 * b2
    def cel(k): u, v, w, hh = CELL[k]; return slice(int(v * N), int((v + hh) * N)), slice(int(u * N), int((u + w) * N))
    yy, xx = np.mgrid[0:256, 0:128]; vy, vx = yy / 255., xx / 127.; n1, n2 = fbm(128, 256, 4, 4, 21), noise(128, 256, 40, 22, 6)
    for k, col, hh, rr in (("nail", mix(mix(A3(150, 104, 84), A3(212, 164, 128), sm(vy + n1 * .1, .05, .35)), A3(200, 172, 132), sm(vy, .80, .95)) * (1 + n2 * .10)[..., None] * (1 - .55 * sm(np.maximum(np.abs(vx * 2 - 1), np.abs(vy * 2 - 1)) + n1 * .25, .74, 1.02))[..., None] * (1 - .6 * np.exp(-((vx - .38 - .10 * np.sin(vy * 5) - n1 * .06) / .012) ** 2) * sm(vy, .35, .5))[..., None] * (1 - .5 * np.exp(-((vx - .66 - .07 * np.sin(vy * 7 + 1)) / .010) ** 2) * sm(vy, .6, .7))[..., None], n2 * .6, .36), ("gum", mix(A3(58, 24, 44), A3(104, 48, 74), np.clip(.5 + n1, 0, 1)), n1, .36), ("dark", mix(A3(6, 3, 7), A3(20, 8, 16), np.clip(.4 + n1, 0, 1)), n1, .6), ("lip", mix(A3(40, 20, 44), A3(82, 46, 78), np.clip(.5 + n1 * .8 + .2 * np.sin(vx * 40), 0, 1)), n1 + np.sin(vx * 40) * .6, .58),
        ("yellow", mix(mix(A3(164, 108, 34), A3(208, 152, 54), np.clip(.5 + n2 * .4 + n1 * .4, 0, 1)), A3(150, 96, 52), sm(n1 + n2 * .3, .42, .62)) * (1 - .30 * np.exp(-((vx * 6 % 1 - .5) / .07) ** 2))[..., None], n2 * .5, .46), ("bare", mix(A3(176, 126, 80), A3(232, 190, 138), np.clip(.5 + n2 * .6, 0, 1)), n2, .7), ("lead", A3(44, 40, 46) * (1 + n2 * .2)[..., None], n2 * .4, .35), ("tongue", mix(A3(120, 44, 74), A3(176, 80, 108), np.clip(.5 + n1, 0, 1)), n2, .34)):
        s_ = cel(k); c[s_], h[s_], r[s_] = col, hh, rr
    save_set("skin", c, h, np.clip(r, .05, 1), 1.9)
    # eye: lime green glass, darker olive ring, narrow slit, wet light
    n = 512; y, x = np.mgrid[0:n, 0:n] / 256. - 1; d = np.hypot(x, y); an = np.arctan2(y, x); rs = np.random.RandomState(5); f = np.interp((an + np.pi) / (2 * np.pi) * 200, np.arange(201), np.r_[(q := rs.uniform(-1, 1, 200)), q[:1]]); n1 = fbm(n, n, 8, 5, 6); q = mix(A3(206, 220, 58), A3(122, 156, 22), sm(d + f * .07 + n1 * .1, .10, .46)); q = mix(q, A3(224, 232, 110), sm(f + n1, .5, 1.) * (1 - sm(d, .25, .42)) * .45); q = mix(q, A3(44, 56, 12), sm(d, .40, .58)); q = mix(q, mix(A3(92, 88, 44), A3(134, 122, 66), np.clip(.5 + n1, 0, 1)), sm(d, .66, .78)); sl = np.abs(x) / np.maximum(.085 * np.sqrt(np.clip(1 - (y / .50) ** 2, 0, 1)), 1e-3); pu = 1 - sm(sl, .85, 1.12); q = mix(q, A3(6, 6, 5), pu); hl = 1 - sm(np.hypot((x + .20) / .11, (y + .27) / .085), .7, 1.1); hl2 = 1 - sm(np.hypot((x - .20) / .05, (y - .20) / .04), .6, 1.1); q = mix(q, A3(250, 252, 240), np.clip(hl + hl2 * .7, 0, 1)); save_set("eye", q, d * 0, d * 0 + .06, 1.); png(np.repeat(((1 - sm(d, .36, .56)) * (1 - pu) * 255)[..., None], 3, 2), pre + "eye_e")
    # face picture seen from the front: x -3.3..3.3, y 2.7..-2.7. Dark hollows round the eyes, dark mouth corners, darker towards the lid
    N = 1024; vy, vx = np.mgrid[0:N, 0:N] / (N - 1.); X, Y = (vx - .5) * 6.6, (.5 - vy) * 5.4; m1, m2, m3, m4 = fbm(N, N, 5, 5, 71), fbm(N, N, 16, 4, 72), noise(N, N, 60, 73, 60), noise(N, N, 160, 74, 160); q = mix(A3(60, 38, 74), A3(112, 74, 118), np.clip(.5 + m1 * .6 + m2 * .4, 0, 1)); q = mix(q, A3(36, 20, 50), sm(m2 + m3 * .3, .42, .66) * .6); q = mix(q, A3(146, 92, 110), sm(m1 - m3 * .2, .45, .9) * .4); sh = np.zeros((N, N)); hh = m2 * .8 + m3 * .4 + m4 * .3
    for ex, ey, er in EY: d = np.hypot(X - ex, (Y - ey) * 1.05) / er; sh = np.maximum(sh, np.exp(-((np.clip(d, 1.0, 9) - 1.0) / .42) ** 2)); ring = np.sin(d * 13 + m1 * 3) * np.exp(-((d - 1.7) / .55) ** 2); hh = hh + ring * 1.1; q = q * (1 - .16 * np.clip(ring, 0, 1))[..., None]
    q = mix(q, A3(24, 10, 36), sh * .88); q = mix(q, A3(30, 14, 40), sm(Y, 1.5, 2.5) * .7); mo = np.exp(-((Y - np.where(Y > -1.1, yU(X), yL(X))) / .22) ** 2) * (np.abs(X) < XM + .2); q = mix(q, A3(34, 16, 40), mo * .7); wl = np.sin(np.hypot(X, (Y + 1.) * 1.4) * 15 + m1 * 4) * sm(np.hypot(X, Y + 1.), 1.6, 2.4); hh = hh + wl * .6; save_set("mug", q * (1 + m4 * .04)[..., None], hh, .44 + .05 * m2, 1.7)
def cell(m, k, kv=.92):
    P, N, U, F = m.all(); u, v, w, h = CELL[k]; o = Mesh(); o.add(P, N, np.c_[u + w * (.05 + .9 * np.clip(U[:, 0], 0, 1)), v + h * (.04 + kv * np.clip(U[:, 1], 0, 1))], F); return o
if WHAT == "body":
    RS = np.random.RandomState(12)
    class Set:
        """one part of the tower in its four materials"""
        def __init__(s): s.m = {k: Mesh() for k in "RWMB"}
        def join(s, o, R=I3, t=(0, 0, 0)): [s.m[k].join(o.m[k], R, t) for k in "RWMB" if o.m[k].n]; return s
        def save(s, name): [sv(s.m[k], name + k, {"R": "red", "W": "wood", "M": "steel", "B": "brass"}[k]) for k in "RWMB" if s.m[k].n]
    def nx(m): P, N, U, F = m.all(); o = Mesh(); o.add(P * A3(SX, 1, 1), nrm(N * A3(1 / SX, 1, 1)), U, F); return o
    def narrow(z): z.m = {k: nx(m) if m.n else m for k, m in z.m.items()}; return z
    def sv(m, name, mat): n = len(m.all()[0]); assert n < 65000, f"{name} {n}"; m.save(pre + name, mat)
    def bx(m, s, t, b=.05, uv=6.5, R=I3):
        """box with small round edges, the grain runs along its longest side"""
        o = Mesh(); rbox(o, s, min(b, .055), 1.6, I3, (0, 0, 0), uv, 1); P, N, U, F = o.all(); l = int(np.argmax(s)); q = [i for i in range(3) if i != l]; n = np.abs(N).argmax(1); u = np.where(n == q[0], P[:, q[1]], P[:, q[0]] + np.sign(N[:, q[1]]) * s[q[1]] * .5) / uv; v = P[:, l] / uv * .8; e = n == l; v = np.where(e, P[:, q[1]] / uv, v); o = Mesh(); o.add(P, N, np.c_[u, v] + RS.uniform(0, 1, 2), F); m.join(o, R, A3(*t))
    laid = bx
    def pipe(s, L, r=.13, cap=True):
        tube(s.m["M"], L, r, 10)
        if cap:
            for p, q in ((L[0], L[1]), (L[-1], L[-2])): d = nrm(A3(*p) - A3(*q)); tube(s.m["M"], [A3(*p) - d * .32, A3(*p) + d * .02, A3(*p) + d * .05], [r * 1.5, r * 1.5, .01], 10); tube(s.m["M"], [A3(*p) - d * .34, A3(*p) - d * .32], [.01, r * 1.5], 10)
    def screw(s, p, n): rivet(s.m["B"], p, n, .105)
    def desk(w=7.4, h=2.55, d=5.0, front=True, legs=True):
        """a desk without its long legs: thick lid with a worn wooden edge, painted panels held by brass screws. zero = middle of the bottom"""
        s = Set(); bw, bd = w * .90, d * .86; bx(s.m["W"], (bw, h, bd), (0, h / 2, 0), .10); laid(s.m["W"], (w, .36, d), (0, h + .18, 0), .15); laid(s.m["R"], (w - .34, .10, d - .34), (0, h + .37, 0), .045); laid(s.m["W"], (w * .97, .24, d * .95), (0, .10, 0), .10)
        if front:
            bx(s.m["R"], (bw - .55, h - .62, .16), (0, h / 2 + .06, -bd / 2 - .05), .06)
            for x in (1, -1):
                for y in (.62, h - .50): screw(s, (x * (bw / 2 - .52), y, -bd / 2 - .13), (0, 0, -1))
        for x in (1, -1):
            bx(s.m["R"], (.16, h - .62, bd - .55), (x * (bw / 2 + .05), h / 2 + .06, 0), .06)
            for z in (1, -1):
                screw(s, (x * (bw / 2 + .13), h - .50, z * (bd / 2 - .50)), (x, 0, 0))
                if legs: pipe(s, [(x * (w / 2 - .02), -.55 + .3 * (z > 0), z * (d / 2 - .30)), (x * (w / 2 + .02), h + .95 - .35 * (z > 0), z * (d / 2 - .22))], .125)
        bx(s.m["R"], (bw - .55, h - .62, .16), (0, h / 2 + .06, bd / 2 + .05), .06); return s
    def chair(tall=2.3):
        s = Set(); laid(s.m["W"], (2.9, .26, 2.6), (0, 0, 0), .11); laid(s.m["R"], (2.66, .10, 2.36), (0, .15, 0), .045); laid(s.m["W"], (2.9, 1.5, .22), (0, tall, 1.28), .10); laid(s.m["R"], (2.66, 1.28, .10), (0, tall, 1.14), .045); laid(s.m["R"], (2.66, 1.28, .10), (0, tall, 1.42), .045)
        for x in (1, -1): pipe(s, [(x * 1.12, -2.1, 1.35), (x * 1.12, 0, 1.30), (x * 1.12, tall + .5, 1.30)], .11); pipe(s, [(x * 1.18, -2.0, -1.25), (x * 1.12, -.1, -1.05)], .11); [screw(s, (x * .95, tall + q, 1.08), (0, 0, -1)) for q in (.38, -.38)]
        pipe(s, [(-1.12, -1.1, 1.33), (1.12, -1.1, 1.33)], .08, False); return s
    rz, rx, ry = (lambda q: rot("z", q)), (lambda q: rot("x", q)), (lambda q: rot("y", q))
    # front column: the open desk with the face (5.4 high inside), two desks on top
    F_ = Set()
    for x, q in ((3.42, -3), (-3.42, 4)): R = rz(q); o = Set(); bx(o.m["W"], (.34, 5.7, 4.5), (0, 0, 0), .13); bx(o.m["R"], (.12, 5.2, 4.0), (np.sign(x) * .20, 0, 0), .05); [screw(o, (np.sign(x) * .27, y, z), (np.sign(x), 0, 0)) for y in (2.2, -2.2) for z in (1.6, -1.6)]; F_.join(o, R, (x, 2.9, .35))
    o = Set(); bx(o.m["W"], (6.9, 5.6, .30), (0, 2.9, 2.45), .10); laid(o.m["W"], (7.0, .34, 4.6), (0, .16, .5), .13); laid(o.m["W"], (7.3, .34, 5.0), (0, 5.68, .2), .14); bx(o.m["R"], (6.2, 4.9, .12), (0, 2.9, 2.66), .05); F_.join(o)
    for x in (1, -1): pipe(F_, [(x * 3.75, -.9, -1.6), (x * 3.88, 6.9, -1.7)], .14); pipe(F_, [(x * 3.70, -.5, 2.2), (x * 3.80, 6.2, 2.2)], .14)
    F_.join(desk(7.4, 2.45, 5.2), rz(4.5) @ ry(6), (.10, 5.98, .15)); F_.join(desk(6.8, 2.45, 4.7), rz(-6.5) @ ry(-9) @ rx(1), (-.75, 9.18, .35)); narrow(F_).save("colF")
    # back column at his right: three smaller desks, crooked
    B_ = Set(); B_.join(desk(5.2, 2.9, 4.6), rz(6) @ ry(-8), (3.2, 1.7, 3.3)); B_.join(desk(5.6, 2.5, 4.8), rz(-6) @ ry(9), (3.3, 5.15, 3.2)); B_.join(desk(5.0, 1.55, 4.3, True, False), rz(8) @ ry(-8), (2.7, 8.15, 3.3)); B_.join(desk(4.6, 4.4, 3.4, True, False), rz(-2), (-2.0, 1.0, 4.6)); B_.join(desk(5.4, 2.4, 4.2), rz(3) @ ry(9), (-1.6, 5.9, 4.6)); B_.save("colB")
    # chairs: on the top, at his right side, at his left side behind. Own zero = middle of the seat
    chair(2.1).save("chair"); L = Set(); [pipe(L, [(x, -2.4, 0), (x + .10, 2.2, .12)], .13) for x in (-.4, .4)]; pipe(L, [(-.4, .4, 0), (.4, .4, 0)], .08, False); L.save("legs")
    # brow = lid of the front desk. zero = its hinge, hangs to -y, front looks to -z
    o = Set(); bx(o.m["W"], (7.7, 3.7, .36), (0, -1.75, 0), .16); bx(o.m["R"], (7.2, 3.15, .12), (0, -1.68, -.20), .05); [screw(o, (x * 3.2, y, -.27), (0, 0, -1)) for x in (1, -1) for y in (-.45, -2.85)]; narrow(o).save("brow")
    # ---- face: a fat violet mass in the box; mouth cut out. zero = middle of the face, front = -z
    A_, UPP, DN, C_ = 3.18, 2.45, 2.55, 2.1
    def head(u, v):
        y = np.cos(v * np.pi); y = np.sign(y) * np.abs(y) ** .85; q = np.clip(1 - np.abs(y) ** 2.6, 0, 1) ** (1 / 2.4); t = u * 2 * np.pi; X, Z = np.sin(t) * q * A_, -np.cos(t) * q * C_; Y = np.where(y > 0, y * UPP, y * DN)
        for ex, ey, er in EY: d = np.hypot(X - ex, Y - ey) / er; Z = Z + (Z < 0) * (.42 * er * np.exp(-(d / .9) ** 2) - .15 * np.exp(-((d - 1.36) / .26) ** 2))
        cr = np.where(Z < 0, 1, 0) * (.05 * np.sin(np.hypot(X, (Y + .6) * 1.3) * 11 + 1.5 * np.sin(X * 2.1)) * sm(np.hypot(X, Y + .6), 1.6, 2.6)); return np.stack([X, Y, Z + cr], -1)
    dn = surf(head, 200, 140).all()[0]; dn = dn[dn[:, 2] < .3]
    def zf(x, y): d = (dn[:, 0] - x) ** 2 + (dn[:, 1] - y) ** 2; i = np.argsort(d)[:6]; w = 1 / (d[i] + 1e-4); return (dn[i, 2] * w).sum() / w.sum()
    mouth = lambda P: (np.abs(P[:, 0]) < XM) & (P[:, 1] < yU(P[:, 0])) & (P[:, 1] > yL(P[:, 0])) & (P[:, 2] < 0); jaw = lambda P: (P[:, 2] < .6) & (P[:, 1] < yL(P[:, 0])) & (P[:, 1] < .1)
    def skin(m, su=.75, sv_=.9, v0=.03): P, N, U, F = m.all(); o = Mesh(); o.add(P, N, np.c_[.004 + U[:, 0] * su * .987, v0 + U[:, 1] * sv_], F); return o
    mug = lambda m: (lambda P, N, U, F: (lambda o: (o.add(P, N, np.c_[np.clip(P[:, 0] / 6.6 + .5, .01, .99), np.clip(.5 - P[:, 1] / 5.4, .01, .99)], F), o)[1])(Mesh()))(*m.all()); HS = mug(surf(head, 170, 130, lambda P: ~mouth(P) & ~jaw(P))); JS = mug(surf(head, 170, 130, lambda P: jaw(P) & ~mouth(P))); H, J = Mesh(), Mesh()
    ins = surf(lambda u, v: A3(0, -.9, .1) + A3(2.95, 1.75, 1.75) * np.stack([np.sin(v * np.pi) * np.sin(u * 2 * np.pi), np.cos(v * np.pi), -np.sin(v * np.pi) * np.cos(u * 2 * np.pi)], -1), 36, 24, lambda P: P[:, 2] > -1.35, True); H.join(cell(ins, "dark"))
    xs = np.sin(np.linspace(-1, 1, 49) * np.pi / 2) * XM
    for m, fy, s, g in ((H, yU, 1, .065), (J, yL, -1, .075)):
        L = np.array([[x, fy(x) + s * .05, zf(x, fy(x)) - .01] for x in xs]); rr = .055 + g * np.sqrt(np.clip(1 - (xs / XM) ** 2, 0, 1)); o = Mesh(); tube(o, L, rr, 12, v01=True); P, N, U, F = o.all(); o = Mesh(); o.add(P, N, np.c_[U[:, 1] * 6 % 1 * 0 + .5 + .5 * np.sin(U[:, 1] * 9), U[:, 0]], F); m.join(cell(o, "lip")); L2 = L + [0, -s * .16, .20]; o = Mesh(); tube(o, L2, rr * .82, 10, v01=True); m.join(cell(o, "gum"))
    def pencil(m, p, d, l, r, tip, broken=False):
        """old pencil: six-sided yellow part, sharpened wood, lead; or snapped off with splinters"""
        d = nrm(A3(*d)); p = A3(*p)
        def hexa(z0, z1, r0, r1, k):
            a_ = np.linspace(0, 2 * np.pi, 7) + .26; e1 = nrm(np.cross(d, A3(.2, .1, 1))); e2 = np.cross(d, e1); P, N, U, F = [], [], [], []
            for i in range(6):
                q = [e1 * np.cos(z) + e2 * np.sin(z) for z in (a_[i], a_[i + 1])]; nn = nrm(q[0] + q[1]); n0 = len(P); P += [p + d * z0 + q[0] * r0, p + d * z0 + q[1] * r0, p + d * z1 + q[1] * r1, p + d * z1 + q[0] * r1]; N += [nrm(nn + (q[0] - nn) * .3), nrm(nn + (q[1] - nn) * .3)] * 1 + [nrm(nn + (q[1] - nn) * .3), nrm(nn + (q[0] - nn) * .3)]; U += [(i / 6 + .01, 0), (i / 6 + .15, 0), (i / 6 + .15, 1), (i / 6 + .01, 1)]; F += [(n0, n0 + 1, n0 + 2), (n0, n0 + 2, n0 + 3)]
            o = Mesh(); o.add(P, N, U, F); m.join(cell(o, k))
        b = l * tip
        if broken:
            hexa(-.08, l * .86, r, r * .97, "yellow"); hexa(l * .855, l * .86, r * .97, .001, "bare"); e1 = nrm(np.cross(d, A3(.2, .1, 1))); e2 = np.cross(d, e1)
            for q in range(5): a_ = q * 1.257 + RS.uniform(-.3, .3); o = Mesh(); c0 = p + d * l * .82 + (e1 * np.cos(a_) + e2 * np.sin(a_)) * r * .55; z = RS.uniform(.12, .34); tube(o, np.array([c0, c0 + d * z * .6, c0 + d * z]), np.array([.40, .26, .02]) * r, 5, v01=True); m.join(cell(o, "bare"))
            return
        hexa(-.08, b, r, r * .97, "yellow"); hexa(b, b + (l - b) * .72, r * .97, r * .34, "bare"); hexa(b + (l - b) * .72, l, r * .34, r * RS.choice([.04, .20]), "lead"); hexa(l - .001, l, r * .2, .001, "lead")
    for k, x in enumerate(np.linspace(-2.42, 2.42, 15)): x = x + RS.uniform(-.09, .09); y = yU(x); r = RS.uniform(.105, .205); pencil(H, (x, y + .06, zf(x, y) + .20 + .12 * (k % 2)), (x * .04 + RS.uniform(-.24, .24), -1, RS.uniform(-.16, .02)), RS.uniform(.52, 1.22) * (1 - .30 * (abs(x) / 2.4) ** 2), r, RS.uniform(.40, .74), k in (3, 8, 12))
    for k, x in enumerate(np.linspace(-2.20, 2.20, 13)): x = x + RS.uniform(-.09, .09); y = yL(x); r = RS.uniform(.105, .20); pencil(J, (x, y - .06, zf(x, y) + .24 + .12 * (k % 2)), (x * .04 + RS.uniform(-.26, .26), 1, RS.uniform(-.10, .06)), RS.uniform(.55, 1.12) * (1 - .30 * (abs(x) / 2.2) ** 2), r, RS.uniform(.40, .72), k in (2, 6, 9))
    tg = surf(lambda u, v: np.stack([(u - .5) * 3.4 * np.sqrt(np.clip(1 - (1 - np.clip(v, 0, 1)) ** 4, 0, 1)), -1.98 + .22 * np.cos((u - .5) * 2.6) - .10 * np.exp(-((u - .5) / .05) ** 2) + .15 * v, -1.5 + 2.2 * v], -1), 18, 12); P, N, U, F = tg.all(); N[N[:, 1] < 0] *= -1; o = Mesh(); o.add(P, N, U, F); J.join(cell(o, "tongue"))
    PIV = A3(0, .35, 1.1); sv(nx(HS), "face", "mug"); sv(nx(H), "faceT", "skin"); o = Mesh(); o.join(JS, I3, -PIV); sv(nx(o), "jaw", "mug"); o = Mesh(); o.join(J, I3, -PIV); sv(nx(o), "jawT", "skin")
    # wooden drawer under the jaw: moves with it
    o = Set(); t = np.linspace(-1, 1, 9)
    for k in range(3): bx(o.m["R" if k != 1 else "W"], (6.5 - .7 * k, .72, .22), (0, -2.05 - .52 * k, -1.62 + .40 * k), .08, 5., rx(-24 - 14 * k))
    for x in (1, -1): bx(o.m["W"], (.22, 1.7, 2.5), (x * 3.02, -2.2, -.35), .09, 5., rz(-x * 14)); screw(o, (x * 2.8, -2.02, -1.80), (0, .3, -1)); pipe(o, [(x * 2.6, -3.7, -.6), (x * 2.7, -2.2, -.7)], .12)
    q = Set(); q.join(o, I3, -PIV); narrow(q).save("drawer")
    ER = 1.; E = surf(lambda u, v: ER * np.stack([np.sin(v * np.pi) * np.sin(u * 2 * np.pi), np.cos(v * np.pi), -np.sin(v * np.pi) * np.cos(u * 2 * np.pi)], -1), 32, 22); P, N, U, F = E.all(); k = P[:, 2] < 0; q = P[:, :2] / ER; o = Mesh(); o.add(P, N, np.c_[.5 + np.where(k, q[:, 0], np.sign(q[:, 0]) * .97) * .49, .5 - np.where(k, q[:, 1], .97) * .49], F); sv(o, "eye", "eye")
    # lids: half shells round the eye, thick rim. Upper lid covers +y, turned about x
    def lid(name, r, rim):
        fn = lambda u, v: r * (1 + .05 * np.sin(v * 24) * (1 - v)) [..., None] * np.stack([np.cos(v * np.pi / 2 * .98) * np.sin((u - .5) * np.pi * 2), np.sin(v * np.pi / 2 * .98), -np.cos(v * np.pi / 2 * .98) * np.cos((u - .5) * np.pi * 2)], -1); m = Mesh(); m.join(skin(surf(fn, 30, 10), .2, .1, .3)); an = np.linspace(0, 2 * np.pi, 31); o = Mesh(); tube(o, np.c_[r * .985 * np.sin(an), 0 * an, -r * .985 * np.cos(an)], rim, 8, v01=True); m.join(cell(o, "lip")); sv(m, name, "skin")
    lid("lid", 1.09, .10)
    # ---- arms and hands. rows = (y, radius x, radius z), wr = how deep the wrinkles are along the piece
    def flesh(name, rows, K, amp, nseg=48, nv=64, v0=0., su=1., end=None, fn=None, extra=None, lump_=1.):
        R = np.asarray(rows, float); g = lambda v, k: np.interp(v, np.linspace(0, 1, 80), spline(np.c_[R[:, k], R[:, k], R[:, k]], 80)[:, 0]); L = abs(R[-1, 0] - R[0, 0]); ph = RS.uniform(0, 6, 4)
        def f(u, v):
            v = np.clip(v, 0, 1); t = u * 2 * np.pi; w = v * K * 1.7 + .22 * np.sin(2 * t + ph[0]) + .15 * np.sin(3 * t + ph[1] + v * 7) + .12 * np.sin(v * 9 + ph[2]); q = np.abs(w - np.round(w)); am = amp(v) if callable(amp) else amp; cr = am * (np.sqrt(np.clip(1 - (1 - np.clip(q / .5, 0, 1)) ** 2, 0, 1)) - .62); lump = .030 * np.sin(2 * t + v * 7 + ph[3]) + .014 * np.sin(5 * t - v * 11); s = 1 + cr + lump * lump_
            P = np.stack([np.sin(t) * g(v, 1) * s, g(v, 0), -np.cos(t) * g(v, 2) * s], -1); return P if fn is None else fn(P)
        m = Mesh(); m.join(skin(surf(f, nseg, nv), .75 * su, min(.94, L / 13.), v0 + .02))
        if extra: extra(m)
        sv(m, name, "skin")
    joint = lambda a_, b_: (lambda v: .024 + .055 * (np.exp(-((v - .07) / .13) ** 2) + np.exp(-((.95 - v) / .13) ** 2)))
    flesh("armU", [(.70, .26, .26), (.45, .78, .78), (0, .92, .92), (-.8, .84, .84), (-2.2, .64, .64), (-3.8, .54, .56), (-4.7, .66, .72), (-5.2, .78, .90), (-5.7, .62, .74), (-5.95, .22, .24)], 15, joint(.12, .12), 60, 130)
    flesh("armL", [(.80, .22, .26), (.55, .60, .72), (.05, .80, .92), (-.8, .74, .78), (-1.9, .72, .72), (-3.5, .56, .54), (-4.6, .52, .50), (-5.3, .64, .58), (-5.85, .30, .28)], 16, joint(.12, .13), 60, 130, .04)
    flesh("palm", [(.55, .24, .24), (.30, .60, .54), (-.20, .84, .60), (-1.0, 1.12, .52), (-1.75, 1.24, .48), (-2.25, 1.10, .40), (-2.48, .46, .22)], 6, joint(0, 0), 52, 54, .1)
    def nail(w, l, y0, z0, bend=.45):
        def ex(m):
            f = lambda u, v: np.stack([w * np.sin((u - .5) * 2.1) / np.sin(1.05) * np.clip(1 - np.abs(np.clip(v, 0, 1) * 2 - 1) ** 3.2, .0016, 1) ** .42, y0 - l * v, z0 + bend * w * (1 - np.cos((u - .5) * 2.1)) * 1.25 - .05 * np.sin(np.clip(v, 0, 1) * np.pi) + .10 * v ** 2], -1); u, v = np.meshgrid(np.linspace(0, 1, 13), np.linspace(0, 1, 9)); P = f(u, v); N = nrm(np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))); N = np.where(np.isfinite(N), N, 0); N = nrm(N * np.sign(-N[..., 2:] + 1e-9) + A3(0, 0, -.02)); o = Mesh(); o.add(P.reshape(-1, 3), N.reshape(-1, 3), np.c_[u.ravel(), v.ravel()], grid(13, 9)); m.join(cell(o, "nail")); L = np.r_[P[:, 0], P[-1, 1:], P[::-1, -1][1:]]; o = Mesh(); tube(o, L + [0, 0, .03], .022 * (w / .30) ** .7, 6, v01=True); m.join(cell(o, "lip"))
        return ex
    flesh("ph1", [(.32, .12, .12), (.20, .27, .27), (0, .315, .315), (-.45, .255, .25), (-1.0, .245, .24), (-1.42, .26, .26), (-1.56, .10, .10)], 6, joint(.08, .10), 32, 34, .2)
    flesh("ph2", [(.29, .11, .11), (.18, .25, .25), (0, .295, .295), (-.40, .235, .23), (-.85, .225, .22), (-1.18, .235, .23), (-1.30, .09, .09)], 5, joint(.08, .10), 32, 30, .4)
    flesh("ph3", [(.30, .10, .10), (.18, .25, .25), (0, .265, .265), (-.4, .22, .205), (-.85, .245, .19), (-1.12, .20, .145), (-1.28, .05, .045)], 4, lambda v: .055 * np.exp(-(v / .2) ** 2) + .008, 32, 28, .6, extra=nail(.185, .60, -.50, -.225, .22), lump_=.25)
    flesh("th1", [(.55, .18, .18), (.36, .44, .44), (0, .53, .52), (-.7, .43, .42), (-1.4, .40, .39), (-1.95, .45, .45), (-2.25, .16, .16)], 8, joint(.09, .11), 44, 50, .1)
    flesh("th2", [(.44, .17, .17), (.28, .41, .41), (0, .50, .49), (-.55, .39, .36), (-1.3, .50, .35), (-2.05, .52, .31), (-2.58, .37, .21), (-2.86, .08, .06)], 7, lambda v: .055 * np.exp(-(v / .22) ** 2) + .012, 48, 54, .5, extra=nail(.39, 1.25, -1.22, -.405, .22), lump_=.25)
    v = lambda q: "V(%s)" % ",".join("%g" % x for x in q); open(os.path.join(R0, "src", "GrimManifest.luau"), "w").write("-- written by tools/hu_grim.py\nlocal V = Vector3.new\nreturn {\n%s\n\t_pre = \"%s\", _er = {%s}, _piv = %s, _eyes = {%s},\n}\n" % ("\n".join('\t%s = {%s, %s, "%s", "%s"},' % (k.split("_", 2)[2], v(q["size"]), v(q["c"]), q["mat"], k) for k, q in MAN.items()), pre, ", ".join("%g" % e[2] for e in EY), v(PIV), ", ".join(v((x * SX, y, zf(x, y) + .40 * e)) for x, y, e in EY))); print({k.split("_", 2)[2]: q["tris"] for k, q in MAN.items()}, sum(q["tris"] for q in MAN.values()))
for n in os.listdir(OUT):
    if n.startswith(pre): shutil.copy2(os.path.join(OUT, n), os.path.join(SAFE, n))
print("done", WHAT)
