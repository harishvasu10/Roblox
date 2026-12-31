"""The night gown: stiff overlapping panels of old baby blankets. blender -b --factory-startup -P ml_gown.py -- <version>
Origin = the hips (same as the trunk). th = angle round the body, 0 = front, + = his right (+X), pi = back. Writes the panel hinges to src/ml_gown.luau"""
import sys, time; sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from ml_sdf import *
VER = sys.argv[sys.argv.index("--") + 1]; pre = f"ml{VER}_"; T0 = time.time(); pi = np.pi; rs = np.random.RandomState(12)
TOP, WAIST, HEM = 3.82, .95, -3.10; NP = 8; DTH = 2 * pi / NP; EDGE = [-pi + DTH * j for j in range(NP + 1)]
n1 = lambda x, f, s: noise(np.stack([np.asarray(x, float) * f, 0 * np.asarray(x, float) + s * 3.3, 0 * np.asarray(x, float)], -1), 1, 60 + s)
def fold(th, y):   # the hanging folds, the same for body and skirt so they run through
    w = th + .06 * np.sin(1.3 * y + 2 * th); f = .50 * np.cos(9 * w + 1.2) + .30 * np.cos(14 * w + .5 * y + 2) + .30 * np.cos(5 * w + 2.1); return f - .18 * np.cos(2 * (9 * w + 1.2))
RG = np.array([(3.82, .58, .47, -.12), (3.68, .86, .54, -.06), (3.48, 1.10, .60, .0), (3.12, 1.13, .69, .02), (2.2, 1.03, .73, .03), (.75, 1.02, .76, .02)]); sR = np.r_[0, np.cumsum(np.hypot(np.diff(RG[:, 0]), np.diff(RG[:, 1])))]; sR /= sR[-1]; RS = spline(RG, 60); sS = np.linspace(0, len(RG) - 1, 60); sS = np.interp(sS, np.arange(len(RG)), sR)
def ring(s): return [np.interp(s, sS, RS[:, k]) for k in range(4)]
def bodice(th, s, o=0.):
    y, a, b, z0 = ring(s); k = sm(3.5 - y, 0, 1.2); r = .012 + .050 * k; o = o + .05 * sm(1.6 - y, 0, .8); f = fold(th, y) * r + .035 * k * np.sin(7 * y + 3 * th) * .4 + o; dip = -.42 * np.clip(np.cos(th), 0, 1) ** 6 * sm(y, 3.35, 3.85); return np.stack([(a + f) * np.sin(th), y + dip, z0 - (b + f) * np.cos(th)], -1)
def skirt(th, y, o=0.):
    t = np.clip((WAIST + .15 - y) / (WAIST - HEM), 0, 1.2); q = .13 * sm(y, WAIST - .22, WAIST + .02); a = 1.0 + .82 * t ** .95 - q; b = .74 + .62 * t - q; f = fold(th, y) * (.045 + .135 * t) + o; return np.stack([(a + f) * np.sin(th), y, .02 - (b + f) * np.cos(th)], -1)
# ------------------------------------------------ holes and torn edges, in (th, y). > 0 = cloth
CUTS = [(rs.uniform(-pi, pi), rs.uniform(.035, .11), rs.uniform(.25, 1.15)) for _ in range(46)]; HOLES = [(rs.uniform(-pi, pi), HEM + rs.uniform(.45, 1.35), rs.uniform(.05, .14), rs.uniform(.7, 1.6)) for _ in range(15)]
def slit(y): return np.interp(y, [-3.2, -1.5, 0, .9, 1.4, 2.0, 2.7, 3.05, 3.22, 3.4], [.52, .36, .30, .40, .50, .60, .60, .46, .18, -.2])   # half width of the tear in his back
def tear(th, y, a): x = np.abs(np.sin(th)) * a; j = .10 * np.abs(n1(y, 4.2, 1)) + .05 * np.abs(n1(y, 13, 2)) + .015 * n1(y, 40, 3); return np.where(np.cos(th) < 0, x - slit(y) + j * 1.2, 1.)
def hemcut(th, y):
    c = y - (HEM + .16 * n1(th, 2.2, 4) + .10 * np.abs(n1(th, 9, 5)) + .05 * np.abs(n1(th, 31, 6)))
    for t0, w, h in CUTS: d = np.abs((th - t0 + pi + .03 * np.sin(y * 6 + t0 * 9)) % (2 * pi) - pi); c = np.minimum(c, (d - w * np.clip(1 - (y - HEM) / h, 0, 1)) * 1.6 + 9 * (y > HEM + h))
    for t0, y0, r, e in HOLES: d = np.hypot(((th - t0 + pi) % (2 * pi) - pi) * 1.6, (y - y0) / e); c = np.minimum(c, d - r * (1 + .5 * n1(np.arctan2(y - y0, th - t0), 2.4, 7)))
    return c
def clip(Q, F, c):
    """keep the part of the triangles where c > 0"""
    inn = c[F] > 0; k = inn.sum(1); out = [F[k == 3]]; V = [Q]; n = len(Q)
    for want in (1, 2):
        G = F[k == want]; g = inn[k == want]; one = (g if want == 1 else ~g).argmax(1); i = np.arange(len(G)); a, b, d = G[i, one], G[i, (one + 1) % 3], G[i, (one + 2) % 3]; ip = lambda p, q: Q[p] + (Q[q] - Q[p]) * (c[p] / (c[p] - c[q]))[:, None]
        V += [ip(a, b), ip(a, d)]; p, q = n + i, n + len(G) + i; n += 2 * len(G); out += [np.c_[a, p, q]] if want == 1 else [np.c_[p, b, d], np.c_[p, d, q]]
    Q = np.vstack(V); F = np.vstack(out); _, i, inv = np.unique(np.round(Q * 1e5).astype(np.int64), axis=0, return_index=True, return_inverse=True); F = inv.reshape(-1)[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]; u, G = np.unique(F, return_inverse=True); return Q[i][u], G.reshape(-1, 3)
def cloth_mesh(Q, F, surf, uv, th=.030, org=(0, 0, 0)):
    """two sides and a rim"""
    P = surf(Q[:, 0], Q[:, 1]); e = 1e-3; N = nrm(np.cross(surf(Q[:, 0] + e, Q[:, 1]) - P, surf(Q[:, 0], Q[:, 1] + e) - P)); c = P * [1, 0, 1]; s = np.sign((N * c).sum(1).mean()); N = N * s; U = uv(Q[:, 0], Q[:, 1]); m = Mesh(); o = np.array(org, float); m.add(P - o, N, U, F); m.add(P - N * th - o, -N, U, F)
    E = np.sort(np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); u, k = np.unique(E, axis=0, return_counts=True); u = u[k == 1]; a, b = u.T; T = P[b] - P[a]; W = nrm(np.cross(T, N[a])); n = len(u); m.add(np.vstack([P[a], P[b], P[a] - N[a] * th, P[b] - N[b] * th]) - o, np.vstack([W] * 4), np.vstack([U[a], U[b], U[a], U[b]]), np.r_[np.c_[np.arange(n), np.arange(n) + n, np.arange(n) + 3 * n], np.c_[np.arange(n), np.arange(n) + 3 * n, np.arange(n) + 2 * n]]); return m
def gridq(x, y): a, b = np.meshgrid(x, y); return np.c_[a.ravel(), b.ravel()], grid(len(x), len(y))
# ------------------------------------------------ paint. X = studs round, Y = height, id = which patch, ds = distance to the next seam
def motif(px, py, kind):
    cr = lambda x, y, r, sx=1., sy=1.: np.hypot((px - x) / sx, (py - y) / sy) - r; out = lambda d, w=.0085: sm(np.abs(d), w * 1.5, w * .6)
    if kind == 0: d = np.minimum.reduce([cr(0, .085, .070), cr(-.058, .145, .027), cr(.058, .145, .027), cr(0, -.045, .078, 1, 1.05), cr(-.085, -.02, .030, 1.2, .8), cr(.085, -.02, .030, 1.2, .8), cr(-.055, -.125, .034), cr(.055, -.125, .034)]); return np.maximum.reduce([out(d), sm(cr(-.026, .10, .009), .004, 0), sm(cr(.026, .10, .009), .004, 0), out(cr(0, .062, .024, 1.2, .85), .005), sm(d, .0, -.02) * .22])
    if kind == 1: d = np.minimum.reduce([cr(.065, .07, .055), cr(-.02, -.05, .085, 1.25, .75), cr(.135, .065, .022, 1.3, .6), cr(-.13, -.01, .03, 1.2, .8)]); return np.maximum.reduce([out(d), sm(cr(.080, .085, .009), .004, 0), sm(d, 0, -.02) * .28])
    a = np.arctan2(py, px); r = np.hypot(px, py); return np.maximum(out(r - .075 * (1 + .32 * np.cos(5 * a))), sm(np.hypot(px - .13, py + .12) - .022, .004, 0) * .8)
def paint(X, Y, pid, ds, along, shade, dirt, name, k=6.):
    P = np.stack([X, Y, 0 * X + .3], -1); a, b, f = fbm(P, 1.1, 4, 41), fbm(P, 3.6, 4, 45), noise(P, 48, 7); cr = ridge(P + .10 * noise(P, 3, 2)[..., None], (3.4, 1.6, 1), 3, 31); wx, wy = np.sin(X * 330), np.sin(Y * 330); H = .013 * cr + .0011 * (wx + wy) + .002 * f
    T = np.array([(214, 199, 163), (204, 178, 116), (212, 203, 182), (198, 184, 150), (208, 188, 134), (206, 200, 184)], float); r = np.random.RandomState(3); pid = pid.astype(int); c = T[(pid * 7 + pid // 3) % 6] * (1 + .06 * b + .045 * f + .025 * (wx + wy))[..., None]
    cell = .46; row = np.floor(Y / cell); gx, gy = (X / cell + .5 * (row % 2)) % 1, (Y / cell) % 1; jx, jy = r.rand(2, 64, 64); ci, ri = (np.floor(X / cell + .5 * (row % 2)).astype(int)) % 64, row.astype(int) % 64; mx, my = (gx - .5) * cell + (jx[ci, ri] - .5) * .05, (gy - .5) * cell + (jy[ci, ri] - .5) * .05
    M = np.zeros(X.shape); kind = (pid * 5 + 1) % 4;
    for q in range(3): M = np.where(kind == q, motif(mx, my, q), M)
    c = mix(c, (138, 98, 58), M * .85 * sm(b + .8 * a, 1.1, .1)); c = mix(c, (118, 134, 150), M * .5 * (kind == 2) * sm(b, .5, -.2))
    c = mix(c, (188, 152, 78), sm(a, .0, .55) * .50); c = mix(c, (122, 88, 46), sm(b + .35 * dirt, .28, .85) * .62); c = mix(c, (66, 50, 36), sm(fbm(P, 6.5, 3, 49) + .75 * dirt, .55, 1.25) * .62); c = mix(c, (100, 78, 52), sm(-cr, .2, 1.) * .35); wet = np.clip(dirt + .45 * fbm(P, 2.2, 3, 52) - .25, 0, 1); c = c * (1 - .50 * wet)[..., None] + np.array((34, 26, 18), float) * (.30 * wet)[..., None]
    ring_ = sm(np.abs(a - .20), .035, .0); c = mix(c, (120, 86, 44), ring_ * .30)   # edges of old water stains
    c = mix(c, (44, 34, 26), sm(ds, .030, .004) * .75); H = H - .022 * np.exp(-(ds / .028) ** 2) + .010 * np.sin(along * 48) * np.exp(-(ds / .10) ** 2); c = c * np.clip(shade, .12, 1.1)[..., None]
    dx, dy = np.abs(np.gradient(X, axis=1)).clip(1e-4), np.abs(np.gradient(Y, axis=0)).clip(1e-4); gx = np.gradient(H, axis=1) / dx * np.sign(np.gradient(X, axis=1)); gy = np.gradient(H, axis=0) / dy; N = nrm(np.dstack([-gx * np.sign(np.gradient(X, axis=1)), gy, np.ones_like(gx)]))
    png(c, f"{pre}{name}_c"); png((N * .5 + .5) * 255, f"{pre}{name}_n"); g = lambda v: np.repeat(np.full((32, 32, 1), v * 255.), 3, 2); png(g(.90), f"{pre}{name}_r"); png(g(0.), f"{pre}{name}_m")
W, HH = 2048, 1024; u = (np.arange(W) + .5) / W; v = (np.arange(HH) + .5) / HH; TH, Vv = np.meshgrid(u * 2 * pi - pi, v)
# skirt picture: eight strips, each cut once or twice across
STOP, SBOT = WAIST + .20, HEM - .25; Ys = STOP + (SBOT - STOP) * Vv; col = np.clip(np.floor((TH + pi) / DTH).astype(int), 0, NP - 1); ACR = [sorted(rs.uniform(-2.3, .35, 2 if j % 3 else 1), reverse=True) for j in range(NP)]; SLP = rs.uniform(-.42, .42, (NP, 2)); mid = lambda j: EDGE[j] + DTH / 2
across = lambda j, i, th: ACR[j][i] + SLP[j, i] * (th - mid(j)) * 1.3 + .03 * np.sin(th * 14 + j); pid = col * 3; ds = np.full(TH.shape, 9.); al = Ys.copy()
for j in range(NP):
    m = col == j
    for i in range(len(ACR[j])): q = Ys - across(j, i, TH); pid = pid + m * (q < 0); n = m & (np.abs(q) < ds); ds = np.where(n, np.abs(q), ds); al = np.where(n, TH * 1.3, al)
fo = fold(TH, Ys); paint(TH * 1.35, Ys, pid, ds, al, (.52 + .48 * sm(fo, -.75, .35)) * (1 - .5 * sm(Ys, WAIST - .22, WAIST - .02)), sm(HEM + 2.9 - Ys, 0, 2.7) * 1.55, "skirt")
# body picture
y_, _, _, _ = ring(Vv); BS = [(-1.05, 0), (0., 0), (1.05, 0), (-2.1, 0), (2.1, 0)]; col = np.digitize(TH, [-2.1, -1.05, 0, 1.05, 2.1]); BA = {1: 1.55, 2: 2.35, 3: 1.75, 4: 2.55}; bac = lambda j, th: BA[j] + (.18 if j % 2 else -.15) * (th - (j - 3) * 1.05) + .03 * np.sin(th * 9); wob = lambda y, j: .05 * np.sin(y * 2.4 + j * 2)
pid = col * 3 + 1; ds = np.full(TH.shape, 9.); al = y_.copy()
for j, t0 in enumerate([-2.1, -1.05, 0, 1.05, 2.1]): q = np.abs(TH - t0 - wob(y_, j)) * 1.05; ds = np.minimum(ds, np.where((y_ < 3.0) | (j != 2), q, 9))
for j in BA: m = col == j; q = y_ - bac(j, TH); pid = pid + m * (q < 0); n = m & (np.abs(q) < ds); ds = np.where(n, np.abs(q), ds); al = np.where(n, TH, al)
fo = fold(TH, y_); paint(TH * 1.05, y_, pid, ds, al, (.60 + .40 * sm(fo, -.75, .35)) * (1 - .35 * sm(y_, 3.45, 3.8)), .18 + .35 * sm(1.9 - y_, 0, 1.2), "bodice")
# sleeve picture: top half = upper piece, bottom half = lower ragged piece
W2 = 1024; THs, Vs = np.meshgrid((np.arange(W2) + .5) / W2 * 2 * pi - pi, (np.arange(W2) + .5) / W2); part = (Vs > .5); lv = (Vs * 2) % 1; yl = np.where(part, .40 - 1.95 * lv, .42 - 2.6 * lv); sf = lambda th, y, q: .5 * np.cos(6 * th + 1.5 * np.sin(2 * y + q)) + .5 * np.sin(5.2 * y + 2 * np.sin(th + q) + q)
paint(THs * .44, yl + part * 7., np.where(part, 8, 3) + (THs > 0) * 2, np.minimum(np.abs(THs) * .44, 9), yl, .62 + .38 * sm(sf(THs, yl, part * 2.), -.7, .3), np.where(part, .2 + sm(-yl - .3, 0, 1) * 1.1, .15), "sleeve")
# ------------------------------------------------ meshes
K = Mesh(); uvB = lambda th, s: np.c_[(th + pi) / (2 * pi), s]; Q, F = gridq(np.linspace(-pi, pi, 201), np.linspace(0, 1, 78)); yy, aa, _, _ = ring(Q[:, 1]); low = yy - (.80 + .10 * n1(Q[:, 0], 3, 8)); c = np.minimum(tear(Q[:, 0], yy, aa), low); Q, F = clip(Q, F, c); m = cloth_mesh(Q, F, bodice, uvB); m.save(pre + "bodice", "bodice")
sv = lambda y: np.interp(-y, -RS[:, 0], sS)
def st(L, surf, seed, gap=.125, l=.16, r=.0125, ok=None):   # stitches along (th, y) points
    L = np.array(L, float); g = np.ones(len(L), bool) if ok is None else ok(L); e = 1e-3; P = surf(L[:, 0], L[:, 1]); N = nrm(np.cross(surf(L[:, 0] + e, L[:, 1]) - P, surf(L[:, 0], L[:, 1] + e) - P)); N *= np.sign((N * P * [1, 0, 1]).sum(1).mean()); i = 0
    while i < len(L):
        if not g[i]: i += 1; continue
        j = i
        while j < len(L) and g[j]: j += 1
        if j - i > 4: stitch(K, P[i:j], N[i:j], gap, l, r, True, seed)
        i = j
inB = lambda L: tear(L[:, 0], ring(L[:, 1])[0], ring(L[:, 1])[1]) > .10
for j, t0 in enumerate([-2.1, -1.05, 0, 1.05, 2.1]): y = np.linspace(3.35 if j != 2 else 2.95, .86, 70); st(np.c_[t0 + wob(y, j), sv(y)], bodice, j, ok=inB)
for j in BA: t = np.linspace((j - 3) * 1.05 + .03, (j - 2) * 1.05 - .03, 40); st(np.c_[t, sv(bac(j, t))], bodice, 10 + j, ok=inB)
t = np.linspace(-pi, pi, 300); st(np.c_[t, sv(.93 + .10 * n1(t, 3, 8))], bodice, 20, .14, .17, ok=inB); K.save(pre + "bodicestitch", "thread")
hinge = []
for j in range(NP):
    o = .040 if j % 2 else 0.; ov = .075 if j % 2 else .02; a, b = EDGE[j] - ov, EDGE[j + 1] + ov; tc = mid(j); org = skirt(np.array(tc), np.array(WAIST)) * 1.; org = skirt(np.array([tc]), np.array([WAIST]))[0]; S = lambda th, y, o=o: skirt(th, y, o); uvS = lambda th, y: np.c_[(th + pi) / (2 * pi), (STOP - y) / (STOP - SBOT)]
    Q, F = gridq(np.linspace(a, b, 40), np.r_[np.linspace(WAIST + .14, -1.4, 44), np.linspace(-1.45, HEM - .2, 48)]); fr = .035 * np.abs(n1(Q[:, 1], 7, 10 + j)) + .02 * np.abs(n1(Q[:, 1], 23, 20 + j)); e = np.minimum(Q[:, 0] - a, b - Q[:, 0]) - fr * .5 * (j % 2) + .004; aa = 1.0 + .9 * np.clip((WAIST - Q[:, 1]) / 4, 0, 1); c = np.minimum(np.minimum(hemcut(Q[:, 0], Q[:, 1]), e), tear(Q[:, 0], Q[:, 1], aa)); Q, F = clip(Q, F, c); m = cloth_mesh(Q, F, S, uvS, .028, org); m.save(pre + f"panel{j}", "skirt")
    K = Mesh(); S2 = lambda th, y, o=o, org=org: skirt(th, y, o); ok = lambda L: np.minimum(hemcut(L[:, 0], L[:, 1]), tear(L[:, 0], L[:, 1], 1.0 + .9 * np.clip((WAIST - L[:, 1]) / 4, 0, 1))) > .06
    if j % 2: [st(np.c_[np.full(110, t), np.linspace(.80, HEM + .1, 110)], S2, 30 + j, .135, .17, ok=ok) for t in (a + .045, b - .045)]
    for i in range(len(ACR[j])): t = np.linspace(EDGE[j] + (.0 if j % 2 else .10), EDGE[j + 1] - (.0 if j % 2 else .10), 50); st(np.c_[t, across(j, i, t)], S2, 50 + j * 3 + i, .13, .165, ok=ok)
    P, N, U, F = K.all(); K2 = Mesh(); K2.add(P - org, N, U, F); K2.save(pre + f"pstitch{j}", "thread"); hinge.append((org, tc))
# sleeves: round top over the joint, then a wide tube
def sleeve(th, y, r0, r1, L, q, top): t = np.clip(-y / L, 0, 1.3); d = np.sqrt(np.clip(1 - (np.maximum(y, 0) / top) ** 2, 1e-4, 1)); r = (r0 + (r1 - r0) * t) * d + (.040 + .030 * t) * sf(th, y, q) * d; return np.stack([r * np.sin(th), y, -r * np.cos(th)], -1)
uvT = lambda lo: (lambda th, y: np.c_[(th + pi) / (2 * pi), lo + (np.clip((.42 - y) / 2.6, 0.004, .996) * .5 if lo == 0 else np.clip((.40 - y) / 1.95, .004, .996) * .5)])
S1 = lambda th, y: sleeve(th, y, .375, .385, 1.5, 0., .42); Q, F = gridq(np.linspace(-pi, pi, 61), np.r_[.419, np.linspace(.40, 0, 9), np.linspace(-.06, -1.62, 34)]); m = cloth_mesh(Q, F, S1, uvT(0)); m.save(pre + "sleeve1", "sleeve"); K = Mesh(); t = np.linspace(-pi, pi, 90); st(np.c_[t, -.06 + .05 * np.sin(2 * t)], S1, 70, .125, .16); st(np.c_[np.full(50, .0), np.linspace(-.2, -1.55, 50)], S1, 71); K.save(pre + "s1stitch", "thread")
S2 = lambda th, y: sleeve(th, y, .50, .60, 1.4, 2., .40) * [.90, 1.42, 1.62]; Q, F = gridq(np.linspace(-pi, pi, 121), np.r_[.399, np.linspace(.38, 0, 9), np.linspace(-.05, -1.50, 48)]); c = Q[:, 1] + 1.02 - .10 * n1(Q[:, 0], 2, 31) - .08 * np.abs(n1(Q[:, 0], 9, 32))
r = np.random.RandomState(8)
for _ in range(16): t0, w, h = r.uniform(-pi, pi), r.uniform(.05, .13), r.uniform(.15, .55); d = np.abs((Q[:, 0] - t0 + pi) % (2 * pi) - pi); c = np.minimum(c, (d - w * np.clip(1 - (Q[:, 1] + 1.12) / h, 0, 1)) * .5 + 9 * (Q[:, 1] > h - 1.12))
for _ in range(7): t0, w = r.uniform(-pi, pi), r.uniform(.10, .20); d = np.abs((Q[:, 0] - t0 + pi) % (2 * pi) - pi); c = np.maximum(c, np.minimum((w * np.clip((Q[:, 1] + 1.48) / .5, 0, 1) - d) * .5, .3))   # hanging rags
Q, F = clip(Q, F, c); m = cloth_mesh(Q, F, S2, uvT(.5)); m.save(pre + "sleeve2", "sleeve"); K = Mesh(); t = np.linspace(-pi, pi, 90); st(np.c_[t, .02 + .04 * np.sin(2 * t)], S2, 72, .125, .16); st(np.c_[np.zeros(40), np.linspace(-.1, -.75, 40)], S2, 73); K.save(pre + "s2stitch", "thread")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "ml_gown.luau"), "w").write("-- written by tools/ml_gown.py: hinge point and angle of every skirt panel (from the hips)\nlocal V = Vector3.new\nreturn {%s}\n" % ", ".join("{V(%.4f,%.4f,%.4f), %.4f}" % (*o, t) for o, t in hinge))
save_manifest("gown"); print("seconds", round(time.time() - T0))
