"""All Locker Man pieces. python lm_mesh.py <version>. Bones hang down (-Y) from their joint. Front = -Z. Writes lm<version>_*.mesh and ../src/lm_manifest.luau"""
import sys, numpy as np
from lm_lib import *
VER = sys.argv[1]; pre = f"lm{VER}_"; rs = np.random.RandomState(5)
AX = lambda C: C * np.array([0, 1, 0])
def bundle(m, L, prof, n=9, turns=.6, sr=.13, seed=0, sides=7, rings=26, thin=6, ends=.10, crook=0.):
    """twisted cable strands round the bone; prof(t) = radius of the whole limb"""
    r = np.random.RandomState(seed); t = np.linspace(0, 1, rings); y = -(t * (L + 2 * ends) - ends); ox, oz = crook * (np.sin(2 * np.pi * t) + .35 * np.sin(5 * np.pi * t)), crook * .8 * np.sin(np.pi * t) * np.cos(3 * t); mid = lambda C: np.c_[ox, C[:, 1], oz]
    for k in range(n + thin):
        th = k >= n; a0 = k * 2 * np.pi / n + r.uniform(-.25, .25) if not th else r.rand() * 6.28; tw = (turns * r.uniform(.6, 1.35) * (1 if k % 4 else -1.0)) * 2 * np.pi if not th else r.uniform(-1.6, 1.6) * 2 * np.pi
        w = np.sin(t * np.pi * r.uniform(1.5, 3.5) + r.rand() * 6) * .16 + np.sin(t * np.pi * r.uniform(4, 7) + r.rand() * 6) * .07; R = prof(t) * ((.80 if not th else 1.02) + w * (1 if not th else .8)); a = a0 + tw * t + .3 * w
        rad = (sr * r.uniform(.75, 1.3) if not th else sr * r.uniform(.28, .45)) * (1 + .22 * np.sin(t * np.pi * r.uniform(2, 5) + r.rand() * 6)); tube(m, np.c_[np.cos(a) * R + ox, y, np.sin(a) * R + oz], rad, sides if not th else 5, mid, 1.5, r.rand())
    tube(m, np.c_[ox, y, oz + 1e-3], prof(t) * .62, 8, None, 1.5)     # dark core, so nobody looks through the limb
def knot(m, R, n=9, sr=.11, seed=0, c=(0, 0, 0), sq=1.):
    r = np.random.RandomState(seed); c = np.array(c, float); a = np.linspace(0, 2 * np.pi, 27)
    for k in range(n):
        q = np.linalg.qr(r.normal(size=(3, 3)))[0]; w = R * (r.uniform(.72, 1.0) + .10 * np.sin(a * r.randint(2, 4) + r.rand() * 6)); lift = r.uniform(-.35, .35) * R
        P = (np.cos(a) * w)[:, None] * q[0] + (np.sin(a) * w)[:, None] * q[1] + lift * q[2]; P[:, 1] *= sq; tube(m, P + c, sr * r.uniform(.7, 1.3), 7, c, 1.5, r.rand(), closed=True)
    th, ph = np.meshgrid(np.linspace(0, 2 * np.pi, 11), np.linspace(0, np.pi, 7)); N = np.c_[(np.sin(ph) * np.cos(th)).ravel(), np.cos(ph).ravel(), (np.sin(ph) * np.sin(th)).ravel()]; m.add(N * R * .66 * np.array([1, sq, 1]) + c, N, np.c_[np.full(77, .42), ph.ravel()], grid(11, 7))
def run(m, K, r0, r1, seed, spread=.12, n=4, sr=.11, ax=None):
    """loose group of strands along the points K"""
    r = np.random.RandomState(seed); S = spline(K, 22); t = np.linspace(0, 1, 22); T = nrm(np.gradient(S, axis=0)); A = nrm(np.cross(T, [.21, .3, .93])); B = np.cross(T, A)
    for k in range(n): a = k * 6.283 / n + r.uniform(1.5, 4) * t * r.choice([-1, 1]) + r.rand(); R = (r0 + (r1 - r0) * t) * r.uniform(.7, 1.15) + .05 * np.sin(t * r.uniform(5, 12)); P = S + (np.cos(a) * R)[:, None] * A + (np.sin(a) * R)[:, None] * B; j = np.arange(22); tube(m, P, sr * r.uniform(.7, 1.25) * (1 - .25 * t), 7, (lambda C, S=S: S), 1.5, r.rand())
# ------------------------------------------------ limbs
E = lambda a, b, c: (lambda t: a * (1 - t) ** 2 + 2 * b * t * (1 - t) + c * t * t)
for n, L, p, k in (("upper", 4.3, E(.33, .13, .27), 10), ("fore", 4.3, E(.29, .13, .31), 11), ("thigh", 3.7, E(.35, .17, .27), 10), ("shin", 3.7, E(.28, .12, .27), 10)):
    m = Mesh(); bundle(m, L, p, k, .75, .080, len(n) * 7 + k, rings=34, thin=9, crook=.12); knot(m, .40 if n in ("fore", "shin") else .42, 12, .080, k + 3); m.save(pre + n, "cable")
for i in range(3): m = Mesh(); bundle(m, .95, E(.35, .25, .33), 10, .26, .080, 60 + i, rings=12, thin=9, ends=.18, crook=.05); m.save(pre + f"neck{i}", "cable")
def ph(L, r0, r1, seed, claw=False, bump=.32):
    m = Mesh(); r = np.random.RandomState(seed); n = 30 if claw else 16; t = np.linspace(0, 1, n)
    if claw: C = np.c_[0 * t, -L * np.sin(t * 1.02) / np.sin(1.02), -L * .42 * (1 - np.cos(t * 1.5)) / (1 - np.cos(1.5))]; R = r0 * (1 - t) ** .72 * (1 + bump * np.exp(-((t - .03) / .06) ** 2)) + .008
    else: C = np.c_[0 * t, -L * t, .05 * np.sin(t * np.pi)]; R = (r0 + (r1 - r0) * t) * (.80 + bump * np.exp(-(t / .13) ** 2) + bump * np.exp(-((1 - t) / .13) ** 2)) * (1 + .05 * np.sin(t * 21 + seed))
    tube(m, C, R, 11, lambda P: P + np.array([0, 0, -1.]), v01=True, flat=.86);
    if not claw:   # dark plates over the knuckle, and a sinew under the bone
        th, p = np.meshgrid(np.linspace(0, 2 * np.pi, 11), np.linspace(0, np.pi, 8)); N = np.c_[(np.sin(p) * np.cos(th)).ravel(), np.cos(p).ravel(), (np.sin(p) * np.sin(th)).ravel()]; m.add(N * r0 * np.array([1.12, 1.05, 1.18]), N, np.c_[th.ravel() / 6.283, p.ravel() / 20], grid(11, 8))
        for s in (-1, 1): tube(m, np.c_[s * R * .55, -L * t, .05 * np.sin(t * np.pi) - R * .75], .045, 6, lambda P: P + np.array([0, 0, 1.]), v01=True)
    else:
        th, p = np.meshgrid(np.linspace(0, 2 * np.pi, 11), np.linspace(0, np.pi, 8)); N = np.c_[(np.sin(p) * np.cos(th)).ravel(), np.cos(p).ravel(), (np.sin(p) * np.sin(th)).ravel()]; m.add(N * r0 * 1.12, N, np.c_[th.ravel() / 6.283, p.ravel() / 20], grid(11, 8))
    return m
ph(1.05, .150, .105, 1).save(pre + "f1", "claw"); ph(.95, .135, .100, 2).save(pre + "f2", "claw"); ph(1.75, .125, 0, 3, True).save(pre + "f3", "claw")
# palm: strands fan out to the knuckles. Same numbers in LockerMan.luau (KN)
KN = [(-.60, -1.00, 0), (-.21, -1.12, 0), (.21, -1.12, 0), (.60, -1.00, 0), (.62, -.42, -.10)]
m = Mesh(); knot(m, .36, 11, .078, 31)
for i, k in enumerate(KN): run(m, [(k[0] * .25, .12, 0), (k[0] * .72, k[1] * .5, .05 * (-1) ** i), k], .11, .07, 40 + i, n=5, sr=.066); knot(m, .16, 5, .045, 70 + i, k)
run(m, [(-.5, -.5, .02), (0, -.62, .1), (.55, -.5, 0)], .1, .1, 50, n=3, sr=.07); m.save(pre + "palmR", "cable"); m.mirror().save(pre + "palmL", "cable")
# foot: knot, five short clawed toes, sole at y = -.62
m, c = Mesh(), Mesh(); knot(m, .36, 11, .080, 33)
for i, a in enumerate((-62, -30, 0, 30, 62, 180)):
    d = np.array([np.sin(np.radians(a)), 0, -np.cos(np.radians(a))]); q = 1 if a != 180 else .62; run(m, [d * .15, d * .55 * q + [0, -.16, 0], d * 1.0 * q + [0, -.40, 0]], .10, .07, 80 + i, n=5, sr=.066)
    t = np.linspace(0, 1, 16); P = d[None] * (.92 * q + .78 * q * t)[:, None]; P[:, 1] = -.40 + .10 * np.sin(t * np.pi) - .205 * t; tube(c, P, .135 * (1 - t) ** .7 + .012, 9, lambda C: C - np.array([0, 1., 0]), v01=True)
m.save(pre + "foot", "cable"); c.save(pre + "toes", "claw")
# ------------------------------------------------ chest locker: W 3.0, H 6.4, D 2.0, middle at 0
W, H, D = 3.0, 6.4, 2.0
def dents(L):
    def f(P):
        Q = P.copy()
        for c, d, s in L: Q = Q + np.exp(-((P - np.array(c)) ** 2).sum(1) / (2 * s * s))[:, None] * np.array(d)
        return Q
    return f
CD = dents([((1.5, 1.6, .2), (-.09, 0, 0), .5), ((1.5, -1.9, -.2), (-.09, .05, 0), .55), ((-1.5, .4, .3), (.09, 0, 0), .55), ((-1.5, -2.4, 0), (.08, 0, 0), .4), ((.6, 3.2, 0), (0, -.16, 0), .5), ((-1.5, 3.2, -1), (.16, -.14, .1), .5), ((0, .5, 1), (0, 0, .10), .8), ((1.5, -3.2, -1), (-.10, .12, .06), .45)])
body, edge, th = Mesh(), Mesh(), .12
rbox(body, (th, H, D), .03, .25, t=(W / 2 - th / 2, 0, 0), seed=1); rbox(body, (th, H, D), .03, .25, t=(-W / 2 + th / 2, 0, 0), seed=2); rbox(body, (W - .26, H - .26, th), .03, .3, t=(0, 0, D / 2 - th), seed=3); rbox(body, (W - .26, th, D - .1), .03, .3, t=(0, H / 2 - th / 2 - .02, 0), seed=4); rbox(body, (W - .26, th, D - .1), .03, .3, t=(0, -H / 2 + th / 2 + .02, 0), seed=5)
fz = -D / 2 - .03
for s in (-1, 1): rbox(edge, (.24, H + .08, .18), .035, .25, t=(s * (W / 2 - .09), 0, fz), seed=6 + s); rbox(edge, (W - .30, .30, .17), .035, .25, t=(0, s * (H / 2 - .12), fz), seed=9 + s); rbox(edge, (.17, H + .06, .17), .035, .25, t=(s * (W / 2 - .05), 0, D / 2 - .05), seed=12 + s); rbox(edge, (.15, .15, D - .2), .035, .25, t=(s * (W / 2 - .045), H / 2 - .045, 0), seed=15 + s); rbox(edge, (.15, .15, D - .2), .035, .25, t=(s * (W / 2 - .045), -H / 2 + .045, 0), seed=18 + s)
for s in (-1, 1):
    for y in np.linspace(-H / 2 + .2, H / 2 - .2, 13): rivet(edge, (s * (W / 2 - .09), y, fz - .085), (0, 0, -1), .05)
    for x in np.linspace(-1.1, 1.1, 7): rivet(edge, (x, s * (H / 2 - .12), fz - .08), (0, 0, -1), .05)
    for z in np.linspace(-.7, .7, 4): [rivet(edge, (s * (W / 2 + .028), q, z), (s, 0, 0), .045) for q in (H / 2 - .05, -H / 2 + .05)]
def louvre(m, cx, cy, w, n, z, step=.17):
    for i in range(n): rbox(m, (w, .115, .035), .012, .3, rot("x", 34), (cx, cy - i * step, z), seed=i)
body.warp(CD).save(pre + "body", "rust"); edge.warp(CD).save(pre + "edge", "edge")
m = Mesh(); liner(m, (-W / 2 + .24, -H / 2 + .20, -D / 2 + .10), (W / 2 - .24, H / 2 - .20, D / 2 - .34), ("-z",)); m.save(pre + "liner", "black")
# door: main leaf 1.72 wide, hinge on its -x... viewer's left = +X. Origin on the hinge line, leaf goes to -X
DW, DH = 1.66, H - .62
def door(w, h, seed, dial):
    a, b, k = Mesh(), Mesh(), Mesh(); rbox(a, (w - .1, h - .1, .07), .02, .2, t=(-w / 2, 0, .01), seed=seed)
    for g in a.U: pass
    P, N, U, F = a.all(); a.U = [np.c_[(-P[:, 0]) / w, .5 - P[:, 1] / h]]; a.P, a.N, a.F, a.n = [P], [N], [F], len(P)
    for s in (-1, 1): rbox(b, (w, .11, .13), .03, .25, t=(-w / 2, s * (h / 2 - .055), 0), seed=seed + s); rbox(b, (.11, h - .2, .13), .03, .25, t=(-w / 2 + s * (w / 2 - .055), 0, 0), seed=seed + 3 + s)
    if dial:
        for y in (h / 2 - .55, -h / 2 + 1.25): rbox(b, (.92, 1.02, .02), .008, .3, t=(-w / 2, y - .33, -.03), seed=4); louvre(b, -w / 2, y, .80, 5, -.055)
        rbox(b, (.34, .66, .05), .02, .3, t=(-w + .30, -.85, -.04), seed=8); rbox(k, (.20, .50, .03), .01, .3, t=(-w + .30, -.85, -.068), seed=8); rbox(b, (.09, .30, .10), .03, .3, t=(-w + .30, -.78, -.10), seed=9)
    for y in (h / 2 - .5, 0, -h / 2 + .5): tube(b, [(.02, y - .2, -.05), (.02, y, -.05), (.02, y + .2, -.05)], .06, 9, None)
    for y in np.linspace(-h / 2 + .06, h / 2 - .06, 11): rivet(b, (-w + .055, y, -.062), (0, 0, -1), .035)
    return a, b, k
f = dents([((-1.3, 1.6, 0), (0, .0, .12), .5), ((-.4, -.2, 0), (0, 0, .09), .5), ((-1.6, -2.7, 0), (0, .08, -.20), .45), ((-1.6, 2.8, 0), (.04, -.05, -.10), .4)]); a, b, k = door(DW, DH, 20, True); a.warp(f).save(pre + "door", "door"); b.warp(f).save(pre + "dooredge", "edge"); k.warp(f).save(pre + "slot", "black")
for lv, dz in ((1, -.10), (2, -.21), (3, -.34)):   # the same door, pushed out from inside
    g = dents([((-.80, -1.05, 0), (0, 0, dz), .52)]); a, b, k = door(DW, DH, 20, True); f2 = lambda P, f=f, g=g: g(f(P)); a.warp(f2).save(pre + f"door{lv}", "door"); b.warp(f2).save(pre + f"dooredge{lv}", "edge"); k.warp(f2).save(pre + f"slot{lv}", "black")
w2 = W - .47 - DW; f = dents([((-.4, 1.2, 0), (0, 0, -.22), .7), ((-.8, -1.4, 0), (0, .0, .22), .6), ((-.8, 2.7, 0), (.05, -.16, -.22), .5), ((-.7, -2.8, 0), (.04, .16, .2), .4)]); a, b, k = door(w2, DH, 30, False); a.warp(f).save(pre + "leaf", "door"); b.warp(f).save(pre + "leafedge", "edge")
# dial: knurled black knob, face picture is a separate disc
m = Mesh(); a = np.linspace(0, 2 * np.pi, 97); kn = 1 + .035 * np.sign(np.sin(a * 24))
Z = [(.44, 0), (.52, -.03), (.52, -.13), (.46, -.17)]
for (r0, z0), (r1, z1) in zip(Z, Z[1:]):
    P = np.vstack([np.c_[np.cos(a) * r0 * kn, np.sin(a) * r0 * kn, 0 * a + z0], np.c_[np.cos(a) * r1 * kn, np.sin(a) * r1 * kn, 0 * a + z1]]); s = np.array([z0 - z1, r1 - r0]); N = nrm(np.c_[np.cos(a) * s[0], np.sin(a) * s[0], 0 * a - (r0 - r1) * 1.0]); m.add(P, np.vstack([N, N]), P[:, :2] / 3, grid(97, 2))
m.save(pre + "dial", "chain"); m = Mesh(); P = np.vstack([[0, 0, -.172], np.c_[np.cos(a) * .462, np.sin(a) * .462, 0 * a - .172]]); m.add(P, np.tile([0, 0, -1.], (98, 1)), np.c_[.5 - P[:, 0] / .924, .5 - P[:, 1] / .924], [(0, i, i + 1) for i in range(1, 97)]); m.save(pre + "dialface", "dial")
# shoulders and hips: cables that hold the locker
m = Mesh(); s0 = np.array([0, H / 2 + .25, .15])
for s in (-1, 1):
    for i in range(5): run(m, [s0 + [s * .1, .10 * i - .1, .15 * (i - 2)], (s * 1.0, H / 2 + .30 - .05 * i, .28 * (i - 2)), (s * 1.62, H / 2 - .12 - .1 * i, .26 * (i - 2)), (s * 1.95, H / 2 - .62, .05 * (i - 2))], .17, .15, 100 + i * 3 + s, n=5, sr=.080)
    knot(m, .46, 13, .082, 120 + s, (s * 1.95, H / 2 - .62, 0))
    for i in range(3): run(m, [(s * 1.95, H / 2 - .75, .15 * i), (s * 1.82, 1.4, .25 * i - .1), (s * 1.72, .3 - i * .5, .3 * i - .3)], .10, .05, 130 + i + s, n=2, sr=.075)
knot(m, .50, 14, .085, 140, (0, H / 2 + .30, .15)); m.save(pre + "shoulders", "cable")
m = Mesh()
for s in (-1, 1):
    for i in range(4): run(m, [(s * .15, -H / 2 - .12, .2 * i - .3), (s * .6, -H / 2 - .34, .2 * i - .25), (s * .95, -H / 2 - .42, .1 * i - .1)], .12, .13, 150 + i * 3 + s, n=5, sr=.078)
    knot(m, .42, 12, .080, 160 + s, (s * .95, -H / 2 - .42, .05))
m.save(pre + "hips", "cable")
# thin arms that reach out of the gap, three kinds. They come out along -Z
for q in range(3):
    m = Mesh(); r = np.random.RandomState(200 + q); wr = np.array([r.uniform(-.1, .1), r.uniform(-.12, .12), -2.25]); S = spline([(0, 0, 0), (0, 0, -.8), (r.uniform(-.08, .08), r.uniform(.06, .15), -1.55), wr], 22); tube(m, S, np.linspace(.11, .062, 22) * (1 + .10 * np.sin(np.arange(22) * 1.1)) + .03 * np.exp(-((np.linspace(0, 1, 22) - .69) / .05) ** 2), 8, None, v01=True); m.U[0][:, 1] = .02 + m.U[0][:, 1] * .74
    tube(m, spline([wr, wr + [0, .02, -.15], wr + [0, .0, -.34]], 7), [.085, .13, .16, .175, .17, .15, .06], 9, None, flat=.55)
    for i in range(5):
        g = (i - 2) / 2; a = np.radians(g * 40 + r.uniform(-6, 6)) if i else np.radians(-72); L = (.60 if i else .42) * r.uniform(.9, 1.1); d = np.array([np.sin(a), .0, -np.cos(a)]); b0 = wr + np.array([g * .12 if i else -.12, 0, -.28 if i else -.12]); up = r.uniform(.03, .12)
        K = [b0, b0 + d * L * .5 + [0, up * .7, 0], b0 + d * L * .95 + [0, up * .45, 0], b0 + d * L * 1.3 + [0, -.02 - r.rand() * .08, 0]]; tube(m, spline(K, 14), np.linspace(.056, .014, 14) * (1 + .22 * np.cos(np.arange(14) * 1.45)), 7, None, v01=True)
    m.U = [m.U[0]] + [np.c_[u[:, 0], .78 + .18 * (u[:, 1] % 1.0001)] for u in m.U[1:]]; m.save(pre + f"arm{q}", "skin")
# ------------------------------------------------ head. Origin = jaw hinge (middle, back, bottom)
HW, HD = 2.7, 2.55; r = np.random.RandomState(77); jag = lambda n, a, s: np.interp(np.arange(n), np.arange(0, n + 2, 2), np.random.RandomState(s).uniform(-a, a, len(np.arange(0, n + 2, 2)))) + np.random.RandomState(s + 1).uniform(-a, a, n) * .5
sk, se, T = Mesh(), Mesh(), Mesh()
rbox(sk, (HW, .11, 1.62), .03, .22, t=(0, 1.78, -.78), seed=1); rbox(sk, (HW, 1.9, .11), .03, .25, t=(0, .86, .02), seed=2)
a0 = np.array([1.78, -1.56]); a1 = np.array([1.00, -2.50]); mid = (a0 + a1) / 2; ang = np.degrees(np.arctan2(a0[0] - a1[0], a0[1] - a1[1])); LS = np.linalg.norm(a0 - a1); RS = rot("x", -(90 - ang) + 90 - 90)
sl = lambda P: np.c_[P[:, 0], mid[0] + P[:, 1] * (a0[0] - a1[0]) / LS + P[:, 2] * -(a0[1] - a1[1]) / LS * -1 * -1, mid[1] + P[:, 1] * (a0[1] - a1[1]) / LS + P[:, 2] * (a0[0] - a1[0]) / LS]   # (x, along the slope, inward)
x = np.linspace(-HW / 2, HW / 2, 24); sheet(sk, x, 0 * x - LS / 2, 0 * x + LS / 2, .10, sl, 6, seed=3)
sheet(sk, np.linspace(-HW / 2, HW / 2, 30), .56 + jag(30, .13, 5) * np.clip(np.arange(30) / 8, .15, 1), np.full(30, 1.02), .09, lambda P: np.c_[P[:, 0], P[:, 1], P[:, 2] - 2.50], 4, seed=4, bend=lambda x, y: -.16 * np.clip(1 - (y - .5) / .4, 0, 1) ** 2)
z = np.linspace(-2.5, 0, 30); top = np.interp(z, [-2.5, -1.56, 0], [1.0, 1.78, 1.78])
for s in (-1, 1): sheet(sk, z, .30 + .24 * (-z / 2.5) + jag(30, .15 if s > 0 else .05, 8 + s), top, .10, lambda P, s=s: np.c_[s * (HW / 2 - .03) + P[:, 2], P[:, 1], P[:, 0]], 7, seed=5 + s, bend=lambda x, y, s=s: s * .10 * np.clip(1 - (y - .3) / .4, 0, 1) ** 2)
bar = lambda m, a, b, w=.13: (lambda d, L: rbox(m, (w, w, L + .05), .03, .25, np.c_[nrm(np.cross(d, [.0, 1, .01]) if abs(d[1]) < .9 else np.cross(d, [1, 0, 0])), nrm(np.cross(np.cross(d, [.0, 1, .01]) if abs(d[1]) < .9 else np.cross(d, [1, 0, 0]), d)) * -1, d], (np.array(a) + np.array(b)) / 2, seed=int(L * 9)))(nrm(np.array(b, float) - np.array(a, float)), np.linalg.norm(np.array(b, float) - np.array(a, float)))
zc = np.linspace(-1.45, -.03, 26)   # torn metal web between the jaws, near the hinge
for s in (-1, 1): sheet(sk, zc, -.70 + 1.05 * np.clip(-zc / 1.45, 0, 1) ** 1.3 + jag(26, .13, 90 + s), np.full(26, .62), .05, lambda P, s=s: np.c_[s * (HW / 2 - .150) + P[:, 2], P[:, 1], P[:, 0]], 7, seed=15 + s)
h = HW / 2 - .02
for s in (-1, 1):
    bar(se, (s * h, 1.79, 0), (s * h, 1.79, -1.56)); bar(se, (s * h, 1.79, -1.56), (s * h, 1.0, -2.52)); bar(se, (s * h, 1.0, -2.52), (s * h, .62, -2.54)); bar(se, (s * h, 0, .02), (s * h, 1.8, .02))
    for q in np.linspace(.08, .92, 6): rivet(se, (s * (h + .065), 1.79, -1.56 * q), (s, 0, 0), .045); rivet(se, (s * (h + .03), .75 + .8 * q, -.16), (s, 0, 0), .05)
    for q in np.linspace(.12, .88, 5): rivet(se, sl(np.array([[s * 1.17, (q - .5) * LS, -.055]]))[0], sl(np.array([[0, 0, -1.]]))[0] - sl(np.array([[0, 0, 0.]]))[0], .045)
for zz, yy in ((0, 1.79), (-1.56, 1.79), (-2.52, 1.0)): bar(se, (-h, yy, zz), (h, yy, zz))
for x0 in (-.58, .58):   # vents on the slope
    v = Mesh(); rbox(v, (.86, .80, .03), .01, .3, seed=2)
    for i in range(5): rbox(v, (.78, .11, .04), .012, .4, rot("x", 32), (0, .28 - i * .14, -.045))
    P, N, U, F = v.all(); se.add(sl(P + [x0, .0, -.06]), nrm(sl(N) - sl(np.zeros((1, 3)))), U, F)
for q in np.linspace(-1.15, 1.15, 9): rivet(se, (q, .94, -2.555), (0, 0, -1), .045)
def tooth(m, p, d, L, r0, out, seed):
    r = np.random.RandomState(seed); t = np.linspace(0, 1, 11); d = nrm(np.array(d, float)); o = np.array(out, float); C = np.array(p)[None] - d * .10 + d[None] * (t * (L + .1))[:, None] + o[None] * (.16 * L * (np.sin(t * 2.2) * .8 - t))[:, None]
    tube(m, C, r0 * (1 - t) ** .80 * (1 + .035 * np.sin(t * 7 + seed)) + .006, 9, lambda P: P - o, v01=True, flat=r.uniform(.72, 1.))
def rows(m, up, y, x1, z1, z0, seed, big=1.0):
    r = np.random.RandomState(seed); d = (0, 1 if up else -1, 0)
    for row in (0, 1):
        n = 9 - row; inset = .22 * row
        for i in range(n):
            x = (i - (n - 1) / 2) * (2 * (x1 - inset)) / (n - 1) + r.uniform(-.04, .04); L = (r.uniform(.62, 1.06) if row == 0 else r.uniform(.34, .60)) * big
            if row == 0 and i in (0, n - 1): L *= 1.12
            tooth(m, (x, y, z1 + inset), np.array(d) + [r.uniform(-.13, .13), 0, r.uniform(-.10, .04) - .05], L, .105 + .055 * L, (0, 0, -1), seed + i + row * 20)
        for s in (-1, 1):
            k = 6 - row
            for i in range(k): zz = z1 + inset + .27 + (z0 - z1 - .3) * i / (k - 1); L = (r.uniform(.45, .92) if row == 0 else r.uniform(.28, .48)) * big * (1 - .35 * i / k); tooth(m, (s * (x1 - inset), y - (0 if up else .22 * i / k), zz), np.array(d) + [s * r.uniform(-.02, .14), 0, r.uniform(-.1, .1)], L, .080 + .05 * L, (s, 0, 0), seed + 50 + i + row * 9 + s)
HF = dents([((1.3, 1.6, -1.4), (-.20, -.16, .1), .5), ((-1.3, .9, -.8), (.18, 0, 0), .45), ((.3, 1.8, -.6), (0, -.16, 0), .5), ((-1.2, 1.2, -2.4), (.05, -.1, .16), .4)])
rows(T, False, .62, 1.17, -2.28, -.60, 300); sk.warp(HF).save(pre + "skull", "rust"); se.warp(HF).save(pre + "skulledge", "edge"); T.save(pre + "teethU", "tooth")
m = Mesh(); liner(m, (-HW / 2 + .13, .42, -1.56), (HW / 2 - .13, 1.68, -.06), ("-y", "-z")); liner(m, (-HW / 2 + .22, -.62, -.30), (HW / 2 - .22, .46, -.08), ("-y", "-z", "+y")); [rbox(m, (.05, 1.30, .80), .01, .5, t=(s * (HW / 2 - .22), .06, -.47)) for s in (-1, 1)]; m.save(pre + "skullin", "black")   # the two plates keep the eyes out of sight from the side
# lower jaw
j, je, T = Mesh(), Mesh(), Mesh(); JY = -.80
rbox(j, (HW - .06, .11, 2.42), .03, .22, t=(0, JY, -1.24), seed=5); rbox(j, (HW - .1, .62, .10), .03, .25, t=(0, JY + .32, -.06), seed=6)
sheet(j, np.linspace(-1.28, 1.28, 30), np.full(30, JY), JY + .50 + jag(30, .11, 31), .09, lambda P: np.c_[P[:, 0], P[:, 1], P[:, 2] - 2.43], 4, seed=8, bend=lambda x, y: -.12 * np.clip((y - JY) / .5, 0, 1) ** 2)
z = np.linspace(-2.42, -.05, 48)
for s in (-1, 1): sheet(j, z, np.full(48, JY), JY + .54 + .10 * (z + 2.4) / 2.4 + jag(48, .15, 40 + s) - .46 * np.exp(-((z + 1.55 + .2 * s) / .10) ** 2) - .34 * np.exp(-((z + .72 - .16 * s) / .13) ** 2) - .24 * np.exp(-((z + 2.12) / .07) ** 2), .09, lambda P, s=s: np.c_[s * (HW / 2 - .07) + P[:, 2], P[:, 1], P[:, 0]], 6, seed=9 + s, bend=lambda x, y, s=s: s * (.10 + .16 * np.sin(x * 4.3 + s)) * np.clip((y - JY) / .5, 0, 1) ** 2)
h = HW / 2 - .05
for s in (-1, 1): bar(je, (s * h, JY - .02, -.03), (s * h, JY - .02, -2.44)); bar(je, (s * h, JY, -2.44), (s * h, JY + .42, -2.47), .11); [rivet(je, (s * (h + .062), JY, q), (s, 0, 0), .045) for q in np.linspace(-2.2, -.3, 7)]; tube(je, [(s * (h - .06), -.02, 0), (s * h, -.02, 0), (s * (h + .11), -.02, 0)], .15, 12, None); rivet(je, (s * (h + .10), -.02, 0), (s, 0, 0), .11)
bar(je, (-h, JY - .02, -2.44), (h, JY - .02, -2.44)); [rivet(je, (q, JY + .02, -2.512), (0, 0, -1), .045) for q in np.linspace(-1.1, 1.1, 9)]
JF = dents([((.7, -.8, -2.4), (0, .20, .20), .45), ((-1.3, -.75, -1.3), (.26, .22, 0), .42), ((1.3, -.75, -.9), (-.24, .20, 0), .40), ((-1.2, -.8, -2.4), (.10, -.20, .10), .45), ((1.3, -.8, -1.9), (.06, -.18, 0), .40), ((0, -.8, -1.2), (0, -.10, 0), .5)]); rows(T, True, JY + .42, 1.08, -2.17, -1.05, 400, .92)
j.warp(JF).save(pre + "jaw", "rust"); je.warp(JF).save(pre + "jawedge", "edge"); T.warp(JF).save(pre + "teethL", "tooth"); m = Mesh(); liner(m, (-HW / 2 + .32, JY + .26, -2.10), (HW / 2 - .32, JY + .42, -.14), ("+y",)); m.save(pre + "jawin", "black")
# door of the head, hanging from the side. Hinge line = Y axis at 0, sheet goes to -X, face = -Z
d, de = Mesh(), Mesh(); w = 1.55; x = np.linspace(-w, 0, 22); lo = -1.35 + jag(22, .16, 60) + .35 * np.exp(-((x + .55) / .12) ** 2); hi = np.full(22, .95); hi[:5] -= [.34, .22, .13, .06, .02]
FB = lambda x, y: .34 * (x / w) ** 2 - .16 * np.exp(-((x + .75) / .22) ** 2) * (y + .6) + .20 * np.clip(-(y + .5), 0, 2) ** 2; sheet(d, x, lo, hi, .15, lambda P: P, 14, seed=60, bend=FB); bar(de, (-.02, -1.0, 0), (-.02, .95, 0), .13)
P = lambda x, y: (x, y, float(FB(x, y))); [bar(de, P(a, .92 - (.12 if a < -1.1 else 0)), P(b, .92 - (.30 if b < -1.4 else .12 if b < -1.1 else 0)), .20) for a, b in ((-.05, -.6), (-.6, -1.12), (-1.12, -1.5))]; [bar(de, P(-1.5, a), P(-1.5, b), .20) for a, b in ((.6, .1), (.1, -.45), (-.45, -1.05))]
[rivet(de, np.array(P(q, .93)) + [0, 0, -.11], (0, 0, -1), .04) for q in np.linspace(-1.05, -.15, 6)]; [rivet(de, (-.02, q, -.068), (0, 0, -1), .04) for q in np.linspace(-.9, .85, 7)]
for i in range(4): rbox(de, (.62, .10, .035), .012, .3, rot("x", 32), np.array(P(-.75, .55 - i * .15)) + [0, 0, -.10])
for y in (-.6, 0, .6): tube(de, [(.05, y - .15, 0), (.05, y, 0), (.05, y + .15, 0)], .075, 9, None)
d.save(pre + "flap", "rust"); de.save(pre + "flapedge", "edge")
# ------------------------------------------------ chain link and padlocks
m = Mesh(); a = np.linspace(0, 2 * np.pi, 21); q = .085; tube(m, np.c_[np.cos(a) * q, np.sin(a) * q + np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .5 * .065, 0 * a], .034, 7, (0, 0, 0), .6, closed=True); m.save(pre + "link", "chain")
m, k, s = Mesh(), Mesh(), Mesh(); rbox(m, (.56, .50, .24), .05, .3, t=(0, -.55, 0), uv=1.2, seed=3)
for y in (-.36, -.74): rbox(m, (.60, .045, .28), .015, .3, t=(0, y, 0), uv=1.2)
for z in (-1, 1): a = np.linspace(0, 2 * np.pi, 21); P = np.vstack([[0, -.52, z * .1285], np.c_[np.cos(a) * .062, np.sin(a) * .062 - .52, 0 * a + z * .1285]]); k.add(P, np.tile([0, 0, z], (22, 1)), P[:, :2], [(0, i, i + 1) for i in range(1, 21)]); P = np.array([(-.028, -.53, z * .1285), (.028, -.53, z * .1285), (.05, -.67, z * .1285), (-.05, -.67, z * .1285)]); k.add(P, np.tile([0, 0, z], (4, 1)), P[:, :2], [(0, 1, 2), (0, 2, 3)])
a = np.linspace(0, np.pi, 13); tube(s, np.vstack([[(.17, -.34, 0)], np.c_[np.cos(a) * .17, np.sin(a) * .17 - .17, 0 * a], [(-.17, -.34, 0)]]), .042, 9, None, .6); m.save(pre + "lock", "brass"); k.save(pre + "lockhole", "black"); s.save(pre + "shackle", "chain")
v3 = lambda q: "V(%s)" % ",".join("%g" % x for x in q)
open("../src/lm_manifest.luau", "w").write("-- written by tools/lm_mesh.py: size, middle and surface of every piece\nlocal V = Vector3.new\nreturn {ver = \"%s\", tex = \"%s\",\n%s\n}\n" % (VER, sys.argv[2], "\n".join("\t%s = {%s, %s, \"%s\"}," % (n[len(pre):], v3(q["size"]), v3(q["c"]), q["mat"]) for n, q in MAN.items())))
print(len(MAN), "pieces", sum(q["tris"] for q in MAN.values()), "tris"); print({n[len(pre):]: q["tris"] for n, q in MAN.items()})
