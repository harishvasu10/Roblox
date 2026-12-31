"""Crookfinger, the sea creature of "Winner Pays". blender -b --factory-startup -P s12_crook.py -- <version letter> [tex,body]
Writes s12_<version>_<piece>.mesh and the picture sets hair, flesh, eye. Studs at size 1: 12.3 high, looks to -z, his right = +x.
Zero points: head = middle of the head, jaw = its hinge, torso = hip, limbs = upper joint (they run to -y), hands = wrist, feet = ankle."""
import sys, os, json, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WHAT = a[1].split(",") if len(a) > 1 else ["tex", "body"]; pre = f"s12_{V}_"; I3 = np.eye(3)
Z = dict(skin=(0, 0, .5, .5), fin=(.5, 0, 1, .5), belly=(0, .5, .5, .75), gum=(.5, .5, .75, .75), ivory=(.75, .5, 1, .75), claw=(0, .75, .25, 1), dark=(.25, .75, .5, 1), weed=(.5, .75, .75, 1), barn=(.75, .75, 1, 1))
def save_set(name, c, h, r, bump):
    png(c, pre + name + "_c"); n = (bumps(h, bump) * .5 + .5) * 255; H, W = h.shape; png(n.reshape(H // 2, 2, W // 2, 2, 3).mean((1, 3)), pre + name + "_n2"); q = r.reshape(H // 4, 4, W // 4, 4).mean((1, 3)) * 255; png(np.repeat(q[..., None], 3, 2), pre + name + "_r"); print("picture", name, flush=True)
if "tex" in WHAT:
    W, H = 512, 1024; y, x = np.mgrid[0:H, 0:W]; v = y / H; s1, s2, s3 = noise(W, H, 90, 1, 5), noise(W, H, 200, 2, 9), noise(W, H, 14, 3, 3); st = s1 * .5 + s2 * .45
    c = mix(A3(12, 4, 22), A3(50, 17, 84), sm(v, .05, .55)); c = mix(c, A3(88, 36, 138), sm(v, .5, 1.) * .85); c = c * (1 + st * .42 + s3 * .16)[..., None]; c = mix(c, A3(132, 78, 186), sm(st, .55, .95) * sm(v, .3, .75) * .40); save_set("hair", c, st * 1.2, np.clip(.60 - st * .10, .3, 1), 2.2)
    W = H = 1024; c = np.zeros((H, W, 3)); h = np.zeros((H, W)); r = np.full((H, W), .5); y, x = np.mgrid[0:H, 0:W] / H
    def cell(z): u0, v0, u1, v1 = [int(q * 1024) for q in Z[z]]; return slice(v0, v1), slice(u0, u1), v1 - v0, u1 - u0
    A, B, hh, ww = cell("skin"); n1, n2, n3 = fbm(ww, hh, 5, 5, 11), fbm(ww, hh, 26, 4, 12), noise(ww, hh, 60, 13); q = mix(A3(62, 74, 54), A3(122, 130, 98), np.clip(.5 + n1 * .8, 0, 1)); q = mix(q, A3(70, 52, 38), sm(n2, .34, .56) * .75); q = mix(q, A3(150, 156, 124), sm(-n2, .42, .7) * .5); c[A, B] = q; h[A, B] = n2 * .8 + n3 * .5; r[A, B] = .30 + n1 * .06
    A, B, hh, ww = cell("fin"); yy, xx = np.mgrid[0:hh, 0:ww] / hh; n1, n2 = fbm(ww, hh, 7, 5, 21), noise(ww, hh, 70, 22, 6); q = mix(A3(40, 52, 42), A3(92, 98, 70), np.clip(.45 + n1 * .8 + n2 * .12, 0, 1)); q = mix(q, A3(98, 66, 34), sm(fbm(ww, hh, 18, 4, 23), .30, .55) * .6); q = mix(q, A3(58, 66, 46), sm(yy, .80, 1) * .7); c[A, B] = q; h[A, B] = n2 * .7 + n1; r[A, B] = .34
    A, B, hh, ww = cell("belly"); yy, xx = np.mgrid[0:hh, 0:ww]; xx = xx / ww; n1, n2 = fbm(ww, hh, 9, 5, 31), noise(ww, hh, 60, 32); gr = np.abs(np.sin(xx * np.pi * 7)); q = mix(A3(84, 64, 58), A3(172, 152, 136), sm(gr, .0, .5)); q = q * (1 + n1 * .20 + n2 * .06)[..., None]; c[A, B] = q; h[A, B] = gr * 3 + n2 * .5 + n1; r[A, B] = .42
    A, B, hh, ww = cell("gum"); n1 = fbm(ww, hh, 6, 4, 41); c[A, B] = mix(A3(72, 18, 38), A3(134, 48, 72), np.clip(.5 + n1 * .8, 0, 1)); h[A, B] = n1; r[A, B] = .20
    A, B, hh, ww = cell("ivory"); yy, xx = np.mgrid[0:hh, 0:ww] / hh; n1, n2 = fbm(ww, hh, 8, 4, 51), noise(ww, hh, 40, 52, 3); q = mix(A3(150, 112, 66), A3(238, 222, 178), sm(yy, .0, .42)); c[A, B] = q * (1 + n2 * .09 + n1 * .1)[..., None]; h[A, B] = n2 * .5; r[A, B] = .22
    A, B, hh, ww = cell("claw"); yy, xx = np.mgrid[0:hh, 0:ww] / hh; n2 = noise(ww, hh, 40, 62, 3); c[A, B] = mix(A3(104, 74, 58), A3(40, 22, 26), sm(yy, .0, .5)) * (1 + n2 * .22)[..., None]; h[A, B] = n2 * .4; r[A, B] = .16
    A, B, hh, ww = cell("dark"); n1 = fbm(ww, hh, 6, 4, 71); c[A, B] = mix(A3(46, 8, 18), A3(104, 22, 38), np.clip(.4 + n1 * .8, 0, 1)); h[A, B] = n1; r[A, B] = .35
    A, B, hh, ww = cell("weed"); n1, n2 = fbm(ww, hh, 6, 4, 81), noise(ww, hh, 30, 82); c[A, B] = mix(A3(62, 60, 18), A3(158, 142, 46), np.clip(.5 + n1 * .9 + n2 * .1, 0, 1)); h[A, B] = n1 + n2 * .4; r[A, B] = .30
    A, B, hh, ww = cell("barn"); yy, xx = np.mgrid[0:hh, 0:ww] / hh; n1 = fbm(ww, hh, 8, 4, 91); rib = np.abs(np.sin(xx * np.pi * 9)); c[A, B] = mix(A3(116, 98, 74), A3(214, 198, 164), np.clip(rib * .8 + n1 * .4, 0, 1)); h[A, B] = rib * 2 + n1; r[A, B] = .6
    save_set("flesh", c, h, np.clip(r, .05, 1), 2.)
    # eye: picture seen from the front, middle = pupil. Orange glass, dark ring, tall slit
    W = H = 512; y, x = np.mgrid[0:H, 0:W] / 256. - 1; d = np.hypot(x, y); an = np.arctan2(y, x); f = np.interp((an + np.pi) / (2 * np.pi) * 180, np.arange(181), np.random.RandomState(5).uniform(-1, 1, 181)); n1 = fbm(W, H, 8, 5, 6); q = mix(A3(255, 178, 44), A3(214, 84, 10), sm(d + f * .07 + n1 * .1, .18, .56)); q = mix(q, A3(255, 214, 110), sm(f + n1, .5, 1.) * (1 - sm(d, .3, .55)) * .5); q = mix(q, A3(96, 22, 6), sm(d, .56, .70)); q = mix(q, A3(24, 8, 8), sm(d, .70, .80)); sl = np.abs(x) / np.maximum(.155 * np.sqrt(np.clip(1 - (y / .56) ** 2, 0, 1)), 1e-3); q = mix(q, A3(6, 3, 4), 1 - sm(sl, .85, 1.1)); save_set("eye", q, d * 0, d * 0 + .06, 1.)
# ---------------------------------------------------------------- helpers
def zone(m, z, k=.92):
    """puts the picture coordinates (0..1) of a mesh into one field of the atlas"""
    u0, v0, u1, v1 = Z[z]; o = Mesh(); P, N, U, F = m.all(); U = np.c_[u0 + (u1 - u0) * (.04 + k * np.clip(U[:, 0], 0, 1)), v0 + (v1 - v0) * (.04 + k * np.clip(U[:, 1], 0, 1))]; o.add(P, N, U, F); return o
def surf(fn, nu, nv, keep=None, inside=False):
    u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); P = fn(u, v); e = 1e-3; du = fn(u + e, v) - fn(u - e, v); dv = fn(u, np.clip(v + e, 0, 1)) - fn(u, np.clip(v - e, 0, 1)); N = nrm(np.cross(du, dv)); c = P.reshape(-1, 3).mean(0); N = N * np.sign((N * (P - c)).sum()); bad = np.linalg.norm(np.cross(du, dv), axis=-1) < 1e-10; N[bad] = nrm(P - c)[bad]; F = grid(nu + 1, nv + 1); P, N = P.reshape(-1, 3), N.reshape(-1, 3)
    if keep is not None: F = F[keep(P[F].mean(1))]
    UV = np.c_[u.ravel(), v.ravel()]
    if keep is not None: k, F = np.unique(F, return_inverse=True); F = F.reshape(-1, 3); P, N, UV = P[k], N[k], UV[k]   # only the points in use, else Studio stretches the piece
    m = Mesh(); m.add(P, -N if inside else N, UV, F); return m
def limb(R):
    """round limb: rows (y, radius x, radius z, x, z)"""
    R = np.asarray(R, float); t = np.linspace(0, 1, len(R)); g = lambda v, k: np.interp(v, np.linspace(0, 1, 60), spline(np.c_[R[:, k], R[:, k], R[:, k]], 60)[:, 0])
    return lambda u, v: np.stack([g(v, 3) + np.sin(u * 2 * np.pi) * g(v, 1), g(v, 0), g(v, 4) - np.cos(u * 2 * np.pi) * g(v, 2)], -1)
def egg(c, r, n=14, z="skin", inside=False):
    c, r = A3(*c), A3(*r); return zone(surf(lambda u, v: c + r * np.stack([np.sin(v * np.pi) * np.sin(u * 2 * np.pi), np.cos(v * np.pi), -np.sin(v * np.pi) * np.cos(u * 2 * np.pi)], -1), n, n * 2 // 3, None, inside), z)
def base(m): P, N, U, F = m.all(); o = Mesh(); o.add(P, N, np.c_[(P[:, 0] * .3 + P[:, 2] * .2) % 1, np.full(len(P), .10)], F); return o
def fur(out, m, n, l, w, flow, rs, keep=None, lift=.22, curl=.0, spread=.24):
    """n locks of hair on mesh m. flow(P, N) = where they fall"""
    P, N, _, F = m.all(); T = P[F]; ar = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1); i = rs.choice(len(F), n, p=ar / ar.sum()); b = rs.dirichlet([1, 1, 1], n); p = (T[i] * b[..., None]).sum(1); q = nrm((N[F[i]] * b[..., None]).sum(1))
    if keep is not None: k = keep(p); p, q = p[k], q[k]
    n = len(p); d = np.asarray(flow(p, q), float) * np.ones((n, 1)); d = d + rs.normal(0, spread, (n, 3)); d = nrm(d - q * (d * q).sum(1, keepdims=True)); s = np.cross(q, d); L = (l(p) if callable(l) else l) * rs.uniform(.65, 1.3, n); w = w * .54 * rs.uniform(.7, 1.35, n); bend = rs.normal(0, .15, n); lift = lift * .62
    S = np.array([0, .34, .68, 1.]); Wd = np.array([.75, 1., .72, 0]); up = np.array([-.03, .75, 1.0, .85 - curl]) * lift * rs.uniform(.6, 1.4, n)[:, None]; C = p[:, None] + d[:, None] * (S * L[:, None])[..., None] + q[:, None] * (up * L[:, None])[..., None] + s[:, None] * (S ** 2 * L[:, None] * bend[:, None])[..., None]
    X, Nn, U = [], [], []; u0 = rs.uniform(.02, .86, n); du = np.minimum(.12, w * .5)
    for j in range(4):
        for k, o in ((0, -1), (1, 0), (2, 1)): X.append(C[:, j] + s * (o * Wd[j] * w / 2)[:, None] + q * ((.22 if o == 0 else 0) * w * Wd[j])[:, None]); Nn.append(nrm(q + s * o * .55 + d * .15)); U.append(np.c_[u0 + du * (o + 1) / 2, np.full(n, .03 + .95 * S[j])])
    X, Nn, U = [np.stack(q, 1).reshape(-1, q[0].shape[1]) for q in (X, Nn, U)]; f = []
    for j in range(3):
        for k in range(2): o = j * 3 + k; f += [(o, o + 1, o + 4), (o, o + 4, o + 3)] if j < 2 else [(o, o + 1, o + 4 if k == 0 else o + 3)]
    f = np.array(f); F = (f[None] + (np.arange(n) * 12)[:, None, None]).reshape(-1, 3); out.add(X, Nn, U, F); return out
def membrane(m, A, B, dip=.30, th=.02, nt=6):
    """web between the rays A and B (same number of points). dip = how far the free edge is cut in"""
    A, B = np.asarray(A, float), np.asarray(B, float); n = len(A); t = np.linspace(0, 1, nt + 1); s = np.linspace(0, 1, n); G = np.zeros((n, nt + 1, 3))
    for j, q in enumerate(t):
        k = s * (1 - dip * np.sin(np.pi * q) ** .8); pa, pb = [np.stack([np.interp(k, s, L[:, c]) for c in range(3)], -1) for L in (A, B)]; G[:, j] = pa * (1 - q) + pb * q
    Nn = nrm(np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0))); uv = np.stack(np.broadcast_arrays(t[None], s[:, None]), -1)
    for g in (1, -1): o = Mesh(); o.add((G + Nn * th * g).reshape(-1, 3), (Nn * g).reshape(-1, 3), uv.reshape(-1, 2), grid(nt + 1, n)); m.join(zone(o, "fin"))
def ray(m, L, r=.05, z="skin"): o = Mesh(); n = len(L); tube(o, L, np.linspace(1, .12, n) * r, 6, v01=True); m.join(zone(o, z))
def cone(m, p, d, l, r, z="ivory", bend=(0, 0, 0), sides=7, n=6): t = np.linspace(0, 1, n)[:, None]; o = Mesh(); C = A3(*p) + nrm(A3(*d)) * l * t + A3(*bend) * l * t ** 2; tube(o, C, r * np.array([1, .96, .82, .60, .32, .02]) if n == 6 else r * (1 - t[:, 0]), sides, v01=True); m.join(zone(o, z))
down = lambda P, N: A3(0, -1, 0)
def sv(m, name, mat): m.save(pre + name, mat)
def sidefin(m, base_, out, back, k, l, th=.02):
    """row of k rays along base_ (points), they point out and lean to back: arms and legs"""
    base_ = np.asarray(base_, float); q = np.linspace(0, 1, k); b = np.stack([np.interp(q, np.linspace(0, 1, len(base_)), base_[:, c]) for c in range(3)], -1); R = []
    for i in range(k): ll = l * (.62 + .38 * np.sin(np.pi * (.15 + .75 * q[i]))); s = np.linspace(0, 1, 7)[:, None]; R.append(b[i] + A3(*out) * ll * s + A3(*back) * ll * (.35 * s + .55 * s ** 2)); ray(m, R[-1], .055)
    for p, q_ in zip(R[:-1], R[1:]): membrane(m, p, q_, .42, th)
# ---------------------------------------------------------------- body
if "body" in WHAT:
    rs = np.random.RandomState(7); A_, UP, DN, C_ = 1.42, 1.12, 1.62, 1.18
    def headf(u, v):
        y = np.cos(v * np.pi); y = np.sign(y) * np.abs(y) ** .9; q = np.clip(1 - np.abs(y) ** 2.7, 0, 1) ** (1 / 2.2); t = u * 2 * np.pi; X, Zz = np.sin(t) * q * A_, -np.cos(t) * q * C_; Y = np.where(y > 0, y * UP, y * DN); X = X * (1 + .07 * np.exp(-((Y + .35) / .6) ** 2)); top = sm(Y, .15, 1.05)
        return np.stack([X, Y + top * (.40 * np.exp(-((np.abs(X) - .84) / .50) ** 2) * np.exp(-(Zz / .8) ** 2) - .30 * np.exp(-np.abs(X) / .26)), Zz], -1)
    XM = 1.20; yU = lambda x: -.12 - .50 * np.clip(1 - (x / XM) ** 2, 0, 1); yL = lambda x: -.12 - 1.18 * np.clip(1 - np.abs(x / XM) ** 2.3, 0, 1) ** .8
    dense = surf(headf, 160, 120).all()[0]; fr = dense[dense[:, 2] < .1]
    def zf(x, y): d = (fr[:, 0] - x) ** 2 + (fr[:, 1] - y) ** 2; i = np.argsort(d)[:6]; w = 1 / (d[i] + 1e-4); return (fr[i, 2] * w).sum() / w.sum()
    mouth = lambda P: (np.abs(P[:, 0]) < XM) & (P[:, 1] < yU(P[:, 0])) & (P[:, 1] > yL(P[:, 0])) & (P[:, 2] < 0); jaw = lambda P: (P[:, 2] < -.12) & (np.abs(P[:, 0]) < XM) & (P[:, 1] < yL(P[:, 0]))
    eyeat = [A3(s * .62, .14, zf(.62, .14)) for s in (1, -1)]; nearEye = lambda P, r: np.minimum(*[np.hypot(P[:, 0] - e[0], P[:, 1] - e[1]) + 9 * (P[:, 2] > 0) for e in eyeat]) < r
    HF = surf(headf, 88, 60, lambda P: ~mouth(P) & ~jaw(P) & ~nearEye(P, .30)); JF = surf(headf, 88, 60, lambda P: jaw(P) & ~mouth(P))
    def flowh(P, N): # the face hair runs away from the middle of the face, down at the cheeks, up at the tips
        o = np.c_[P[:, 0] * .9, (P[:, 1] - .05) * .9 - .45, P[:, 2] * 0 + .5]; b = P[:, 2] > .2; o[b] = [0, -1, .25]; t = P[:, 1] > .75; o[t] = np.c_[np.sign(P[t, 0]) * (np.abs(P[t, 0]) - .55) * .6, np.full(t.sum(), .9), np.full(t.sum(), .5)]; return o
    short = lambda P: np.where((P[:, 2] < -.3) & (P[:, 1] > -.6) & (np.abs(P[:, 0]) < 1.05), .30, .62) * np.where(P[:, 1] > .9, .75, 1)
    H = Mesh(); H.join(base(HF)); fur(H, HF, 3000, .17, .10, flowh, rs, lambda P: (P[:, 2] < .4) & ~nearEye(P, .39) & ~((np.abs(P[:, 0]) < XM + .02) & (P[:, 1] < yU(P[:, 0]) + .09) & (P[:, 1] > yL(P[:, 0]) - .06) & (P[:, 2] < 0)), .2); fur(H, HF, 4000, short, .110, flowh, rs, lambda P: ~nearEye(P, .42) & ~((np.abs(P[:, 0]) < XM + .05) & (P[:, 1] < yU(P[:, 0]) + .16) & (P[:, 1] > yL(P[:, 0]) - .1) & (P[:, 2] < 0))); fur(H, HF, 900, .26, .09, lambda P, N: np.c_[P[:, 0] * .7, P[:, 1] * 0 + 1, P[:, 2] * 0], rs, lambda P: nearEye(P, .62) & ~nearEye(P, .40) & (P[:, 1] > .26), .45); sv(H, "headH", "hair")
    J = Mesh(); J.join(base(JF)); fur(J, JF, 700, .36, .12, lambda P, N: np.c_[P[:, 0] * .5, P[:, 1] * 0 - 1, P[:, 2] * 0 + .35], rs, lambda P: P[:, 1] < yL(np.clip(P[:, 0], -XM, XM)) - .06); PIV = A3(0, -.15, .25); J2 = Mesh(); J2.join(J, I3, -PIV); sv(J2, "jawH", "hair")
    F_ = Mesh(); JL = Mesh(); xs = np.sin(np.linspace(-1, 1, 41) * np.pi / 2) * XM; U_ = np.array([[x, yU(x), zf(x, yU(x)) - .02] for x in xs]); L_ = np.array([[x, yL(x), zf(x, yL(x)) - .02] for x in xs])
    o = Mesh(); tube(o, U_, .030 + .045 * np.sqrt(np.clip(1 - (xs / XM) ** 2, 0, 1)), 8, v01=True); F_.join(zone(o, "gum")); o = Mesh(); tube(o, L_, .030 + .052 * np.sqrt(np.clip(1 - (xs / XM) ** 2, 0, 1)), 8, v01=True); JL.join(zone(o, "gum"))
    F_.join(egg((0, -.62, .02), (1.12, .84, .86), 20, "dark", True))
    for k, x in enumerate(np.linspace(-1.02, 1.02, 14)): y = yU(x); cone(F_, (x, y - .03, zf(x, y) - .03), (x * .06, -1, -.12), (.40 - .15 * abs(x)) * (1.12 if k % 2 else .86), .098 - .02 * abs(x), bend=(0, 0, .16))
    for k, x in enumerate(np.linspace(-.98, .98, 13)): y = yL(x); cone(JL, (x, y + .03, zf(x, y) - .04), (x * .05, 1, -.10), (.36 - .12 * abs(x)) * (1.15 if k % 2 == 0 else .86), .095 - .02 * abs(x), bend=(0, 0, .14))
    tg = surf(lambda u, v: np.stack([(u - .5) * 1.15 * np.sqrt(np.clip(1 - (1 - np.clip(v, 0, 1)) ** 4, 0, 1)), -1.02 + .16 * np.cos((u - .5) * 2.6) - .05 * np.exp(-((u - .5) / .05) ** 2) + .10 * v, -.86 + 1.1 * v], -1), 14, 10); P, N, U, F = tg.all(); N[N[:, 1] < 0] *= -1; o = Mesh(); o.add(P, N, U, F); JL.join(zone(o, "gum"))
    for s in (1, -1):    # fins on the tips of the M, rim of the eyes
        o = A3(s * .98, 1.08, .10); R = []
        for an, l in ((-18, .92), (14, 1.22), (44, 1.30), (76, 1.12), (112, .98)): q = np.radians(an); d = A3(s * np.sin(q), np.cos(q), .10); e = A3(s * np.cos(q), -np.sin(q), 0); t = np.linspace(0, 1, 9)[:, None]; L = o + A3(s * .10 * np.sin(q), -.34 * (an > 70) - .25 * (an > 100), 0) + d * l * t - e * l * .16 * np.sin(t * np.pi) * (1 if an < 60 else -1) * .8; R.append(L); ray(F_, L, .075)
        for p, q in zip(R[:-1], R[1:]): membrane(F_, p, q, .34, .025)
        c = eyeat[0 if s == 1 else 1]; t = np.linspace(0, 2 * np.pi, 29); L = np.array([[c[0] + np.cos(q) * .385, c[1] + np.sin(q) * .365, zf(c[0] + np.cos(q) * .385, c[1] + np.sin(q) * .365) - .03] for q in t]); o = Mesh(); tube(o, L, .026, 6, v01=True, closed=False); F_.join(zone(o, "dark"))
    sv(F_, "headF", "flesh"); o = Mesh(); o.join(JL, I3, -PIV); sv(o, "jawF", "flesh")
    E = surf(lambda u, v: .375 * np.stack([np.sin(v * np.pi) * np.sin(u * 2 * np.pi), np.cos(v * np.pi), -np.sin(v * np.pi) * np.cos(u * 2 * np.pi)], -1), 28, 18); P, N, U, F = E.all(); k = P[:, 2] < 0; q = P[:, :2] / .375; o = Mesh(); o.add(P, N, np.c_[.5 + np.where(k, q[:, 0], np.sign(q[:, 0]) * .97) * .49, .5 - np.where(k, q[:, 1], .97) * .49], F); sv(o, "eye", "eye")
    # torso from the hip (0) to the neck
    TR = [(-.45, .55, .50, 0, 0), (-.1, .98, .74, 0, 0), (.6, 1.02, .78, 0, 0), (1.5, 1.05, .82, 0, 0), (2.3, 1.22, .86, 0, .04), (2.85, 1.22, .82, 0, .06), (3.25, .98, .74, 0, .04), (3.7, .84, .72, 0, 0), (4.05, .55, .5, 0, .12), (4.3, .15, .15, 0, .2)]; tf = limb(TR); pw = lambda y: np.interp(y, [-.05, .25, 1.0, 1.9, 2.7, 3.3, 3.8, 4.3], [.02, .16, .40, .60, .50, .32, .30, .42]); panel = lambda P: (P[:, 2] < 0) & (np.abs(P[:, 0]) < pw(P[:, 1]) - .05) & (P[:, 1] > 0)
    TS = surf(tf, 48, 40); H = Mesh(); H.join(base(surf(tf, 48, 40, lambda P: ~((P[:, 2] < 0) & (np.abs(P[:, 0]) < pw(P[:, 1]) - .12) & (P[:, 1] > .1))))); gill = lambda P: (np.abs(P[:, 0]) > .42) & (P[:, 1] > 2.72) & (P[:, 1] < 3.95) & (P[:, 2] < .10); fur(H, TS, 2700, .80, .16, down, rs, lambda P: ~panel(P) & ~gill(P)); fur(H, TS, 900, .98, .15, down, rs, lambda P: ~panel(P) & ~gill(P), .32); sv(H, "torsoH", "hair")
    dn = TS.all()[0]; dn = surf(tf, 120, 120).all()[0]; dn = dn[dn[:, 2] < .1]
    def zt(x, y): d = (dn[:, 0] - x) ** 2 + (dn[:, 1] - y) ** 2; i = np.argsort(d)[:5]; w = 1 / (d[i] + 1e-4); return (dn[i, 2] * w).sum() / w.sum()
    ys, us = np.linspace(-.02, 3.78, 32), np.linspace(-1, 1, 29); G = np.array([[[u * pw(y), y, zt(u * pw(y), y) - .06 - .12 * (1 - u ** 4) - .035 * abs(np.sin((u + 1) / 2 * np.pi * 7))] for u in us] for y in ys]); Nn = nrm(np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0))); Nn = Nn * np.sign(-Nn[..., 2:]); o = Mesh(); o.add(G.reshape(-1, 3), Nn.reshape(-1, 3), np.stack(np.broadcast_arrays((us[None] + 1) / 2, 1 - (ys[:, None] + .02) / 3.8), -1).reshape(-1, 2), grid(29, 32)); BF = zone(o, "belly", .92)
    for s in (1, -1):
        for k in range(3): y = 3.46 - k * .31; x = .70 + .03 * k; t = np.linspace(0, 2 * np.pi, 21); L = np.array([[s * (x + np.cos(q) * .26), y + np.sin(q) * .11 - np.cos(q) * .10 + .05 * np.cos(q) ** 2, 0] for q in t]); L[:, 2] = [zt(*p[:2]) - .15 for p in L]; o = Mesh(); tube(o, L, .045, 6, v01=True); BF.join(zone(o, "gum")); q = L[:-1].mean(0); BF.join(egg(q + [0, 0, .02], (.27, .115, .10), 10, "dark"))
    for x, y, r in ((-.80, 2.42, .23), (-1.08, 2.30, .15), (-.90, 2.06, .19)): z0 = zt(x, y) - .34; o = Mesh(); L = np.array([[x, y, z0 + .16], [x, y, z0 + .04], [x, y, z0 - .08], [x, y, z0 - .16]]); tube(o, L, np.array([1.25, 1.12, .85, .55]) * r, 12, v01=True); BF.join(zone(o, "barn")); BF.join(egg((x, y, z0 - .13), (r * .48, r * .48, .03), 8, "dark"))
    sv(BF, "torsoF", "flesh")
    # limbs
    def furry(name, R, n, l, w=.15, lf=.24, fl=down): S = surf(limb(R), 28, 22); H = Mesh(); H.join(base(S)); fur(H, S, int(n * 2.3), l, w, fl, rs, None, lf); fur(H, S, int(n * .8), l * 1.45, w, fl, rs, None, lf * 1.5); sv(H, name, "hair")
    furry("armU", [(.42, .30, .30, 0, 0), (.2, .56, .54, 0, 0), (-.7, .56, .52, 0, 0), (-1.8, .48, .45, 0, 0), (-2.85, .42, .40, 0, 0)], 800, .74); furry("armL", [(.28, .28, .28, 0, 0), (0, .44, .42, 0, 0), (-1.0, .50, .47, 0, 0), (-2.1, .50, .47, 0, 0), (-2.72, .36, .34, 0, 0)], 820, .74, .15, .30)
    furry("legU", [(.5, .34, .36, 0, 0), (.2, .48, .54, 0, 0), (-.8, .44, .50, 0, 0), (-1.7, .37, .42, 0, 0), (-2.75, .33, .36, 0, 0)], 760, .70); furry("legL", [(.28, .24, .24, 0, 0), (0, .34, .37, 0, 0), (-1.0, .37, .40, 0, 0), (-1.9, .41, .43, 0, 0), (-2.42, .42, .44, 0, 0)], 760, .70, .15, .26); furry("lump", [(.9, .1, .1, 0, 0), (.6, .75, .7, 0, 0), (0, 1.05, .95, 0, 0), (-.6, .75, .7, 0, 0), (-.9, .1, .1, 0, 0)], 420, .7)
    for s, nm in ((1, "R"), (-1, "L")):
        m = Mesh(); sidefin(m, [(s * .40, -.25, .12), (s * .46, -1.2, .12), (s * .42, -2.45, .10)], (s, 0, .12), (0, .55, 0), 6, 1.75); sv(m, "finA" + nm, "flesh"); m = Mesh(); sidefin(m, [(s * .42, -.15, .10), (s * .42, -1.1, .10), (s * .44, -2.15, .10)], (s, 0, .10), (0, .55, 0), 6, 1.42); sv(m, "finL" + nm, "flesh"); m = Mesh(); sidefin(m, [(s * .48, -.5, .12), (s * .46, -1.3, .12), (s * .40, -2.5, .12)], (s, 0, .12), (0, .55, 0), 5, 1.55); sv(m, "finU" + nm, "flesh")
    # hands: wrist at 0, fingers to -y, palm to -z, thumb side = s * x
    def digit(m, p, an, l, r, curl, s, start=0., tilt=0.):
        n = 12; q = np.radians(an); f = A3(s * np.sin(q), -np.cos(q), 0); up = A3(0, 0, -1); C = [A3(*p)]; t0 = start
        for k in range(n - 1): t0 += curl / (n - 1); w = np.radians(t0); C.append(C[-1] + (f * np.cos(w) + up * np.sin(w)) * l / (n - 1))
        C = np.array(C); x = np.linspace(0, 1, n); o = Mesh(); tube(o, C, r * np.interp(x, [0, .25, .5, .8, .92, 1], [1.1, .90, .80, .98, 1.02, .70]), 9, v01=True); m.join(zone(o, "skin")); d = nrm(C[-1] - C[-3]); side = np.cross(f, up); b = np.cross(side, d); w = np.radians(curl / (n - 1)); cone(m, C[-1] - d * r * .35, d, r * 3.0, r * .74, "claw", nrm(f * -np.sin(np.radians(t0)) + up * np.cos(np.radians(t0))) * .42, 8); return C
    def hand(nm, s, curl, hook, spread=1., start=0., hcurl=None):
        m = Mesh(); m.join(egg((0, -.05, 0), (.36, .34, .30), 14)); m.join(egg((s * .02, -.56, 0), (.56, .62, .25), 16)); D = []
        for x, an, l in ((-.36, -30 * spread, 1.25), (-.08, -6 * spread, 1.42), (.26, 20 * spread, 1.35)): D.append(digit(m, (s * x, -.86, 0), an, l, .185, curl, s, start))
        if hook: D.append(digit(m, (s * .44, -.40, 0), 74, 2.05, .215, hcurl or -205, s, 28 if hcurl is None else 0))
        else: D.append(digit(m, (s * .44, -.42, 0), 66, 1.12, .185, curl * .7, s, start))
        for p, q in list(zip(D[:-1], D[1:]))[: 2 if hook else 3]: membrane(m, p[:10], q[:10], .28, .03)
        sv(m, nm, "flesh")
    # the hook bends inside the plane of the hand, like in the picture
    def hookhand(nm, curl, start=0., spread=1., hs=1.):
        m = Mesh(); s = 1; m.join(egg((0, -.05, 0), (.36, .34, .30), 14)); m.join(egg((s * .02, -.56, 0), (.56, .62, .25), 16)); D = [digit(m, (x, -.86, 0), an * spread, l, .185, curl, s, start) for x, an, l in ((-.36, -30, 1.25), (-.08, -6, 1.42), (.26, 20, 1.35))]
        n = 18; C = [A3(.40, -.42, 0)]; w = 82.
        for k in range(n - 1): w += (-1.5 if k < 6 else -13.4); q = np.radians(w); C.append(C[-1] + A3(np.sin(q), -np.cos(q), -.06 * (k > 8)) * 3.0 * hs / (n - 1))
        C = np.array(C); C[:, 1] = -.42 - (C[:, 1] + .42) * -1; x = np.linspace(0, 1, n); o = Mesh(); tube(o, C, .225 * np.interp(x, [0, .3, .6, .85, 1], [1.12, .92, .98, .86, .62]), 10, v01=True); m.join(zone(o, "skin")); d = nrm(C[-1] - C[-3]); cone(m, C[-1] - d * .08, d, .85 * hs, .150, "claw", nrm(np.cross(d, A3(0, 0, 1))) * -.30, 9)
        for p, q in zip(D[:-1], D[1:]): membrane(m, p[:10], q[:10], .28, .03)
        membrane(m, D[2][:7], C[:7], .5, .03); sv(m, nm, "flesh")
    hookhand("handR", 26); hookhand("fistR", 205, 20, .35); hookhand("flatR", 6, 0, 1.15); hand("handL", -1, 26, False); hand("fistL", -1, 205, False, .35, 20); hand("flatL", -1, 6, False, 1.15)
    # feet: ankle at 0, the floor is at -.75
    m = Mesh(); m.join(egg((0, -.16, .02), (.40, .42, .42), 14)); m.join(egg((0, -.48, .12), (.42, .25, .50), 14)); D = []
    for an, l in ((-38, 1.42), (0, 1.55), (38, 1.42)):
        q = np.radians(an); f = A3(np.sin(q), 0, -np.cos(q)); t = np.linspace(0, 1, 10)[:, None]; C = A3(0, 0, -.10) + f * (.12 + l * t) + A3(0, 1, 0) * (-.20 - .36 * np.sin(t * np.pi / 2) ** 1.2); o = Mesh(); tube(o, C, .19 * np.interp(t[:, 0], [0, .4, .8, .93, 1], [1.2, .85, 1.05, 1.05, .7]), 9, v01=True); m.join(zone(o, "skin")); cone(m, C[-1] - f * .05, f + A3(0, .10, 0), .52, .145, "claw", (0, -.42, 0), 8); D.append(C - [0, .04, 0])
    for p, q in zip(D[:-1], D[1:]): membrane(m, p, q, .30, .03)
    sv(m, "foot", "flesh")
    # seaweed over the right arm: hangs down from zero
    m = Mesh(); r2 = np.random.RandomState(3)
    for k in range(7):
        x0 = (k - 3) * .16; l = r2.uniform(.8, 2.1); t = np.linspace(0, 1, 12)[:, None]; C = A3(x0, 0, -.05) + A3(0, -1, 0) * l * t + np.c_[.07 * np.sin(t * 9 + k), 0 * t, .05 * np.cos(t * 7 + k)]; o = Mesh(); tube(o, C, .045 * (1.1 - .6 * t[:, 0]), 6, v01=True); m.join(zone(o, "weed"))
        for j in range(int(l * 9)): i = r2.randint(1, 11); p = C[i]; s = r2.choice([-1, 1]); cone(m, p, (s * r2.uniform(.5, 1), -r2.uniform(.4, 1), r2.uniform(-.4, .3)), r2.uniform(.12, .24), .045, "weed", (0, -.3, 0), 5)
    t = np.linspace(0, 2 * np.pi, 22)[:, None]; o = Mesh(); tube(o, np.c_[np.cos(t) * .62, .06 * np.sin(3 * t), np.sin(t) * .60 + .5], .05, 6, v01=True); m.join(zone(o, "weed")); sv(m, "weed", "flesh")
    f = os.path.join(R0, "src", "s12_pieces.json"); json.dump(MAN, open(f, "w"), indent=0); v = lambda q: "V(%s)" % ",".join("%g" % x for x in q)
    open(os.path.join(R0, "src", "S12Manifest.luau"), "w").write("-- written by tools/s12_crook.py\nlocal V = Vector3.new\nreturn {\n%s\n\t_pre = \"%s\", _eyes = {%s, %s}, _piv = %s,\n}\n" % ("\n".join('\t%s = {%s, %s, "%s", "%s"},' % (k.split("_", 2)[2], v(q["size"]), v(q["c"]), q["mat"], k) for k, q in MAN.items()), pre, v(eyeat[0] + [0, 0, .13]), v(eyeat[1] + [0, 0, .13]), v(PIV)))
    print({k.split("_", 2)[2]: q["tris"] for k, q in MAN.items()}, sum(q["tris"] for q in MAN.values()))
for n in os.listdir(OUT):
    if n.startswith(pre): os.makedirs(SAFE, exist_ok=True); shutil.copy2(os.path.join(OUT, n), os.path.join(SAFE, n))
