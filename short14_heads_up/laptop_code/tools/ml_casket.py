"""The haunted music box: carved black walnut casket and its tarnished brass. blender -b --factory-startup -P ml_casket.py -- <version> wood|metal
Same places as the first box: origin = middle of the underside, front = -Z, lid origin = hinge line and runs to -Z, inner face looks down when shut. Drum, comb and pegs of ml_box.py stay."""
import sys, time; sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from ml_sdf import *
AR = sys.argv[sys.argv.index("--") + 1:]; VER, PART = AR[0], AR[1]; pre = f"ml{VER}_"; T0 = time.time(); pi = np.pi
# ------------------------------------------------ carved pictures: height 0..1 on a plane, 420 dots per stud
class Rel:
    def __init__(s, x0, y0, x1, y1, d=420): s.x0, s.y0, s.d = x0, y0, d; s.Y, s.X = np.meshgrid(np.arange(int((y1 - y0) * d)) / d + y0, np.arange(int((x1 - x0) * d)) / d + x0, indexing="ij"); s.h = np.zeros_like(s.X)
    def up(s, h): s.h = np.maximum(s.h, h)
    def face(s, cx, cy, R, a=0., cap=True):   # a sleeping child with a night cap
        c, n = np.cos(a), np.sin(a); x, y = ((s.X - cx) * c + (s.Y - cy) * n) / R, (-(s.X - cx) * n + (s.Y - cy) * c) / R; r = np.hypot(x, y * .92); h = .30 * sm(r, 1.04, .98) + .62 * np.sqrt(np.clip(1 - r ** 2, 0, 1))
        for q in (-1, 1): ex = x - q * .38; arc = np.abs(y - (-.02 + .9 * ex ** 2)) + 9 * np.maximum(np.abs(ex) - .24, 0); h = h + .12 * np.exp(-(ex ** 2 + (y - .06) ** 2) / .035) - .62 * sm(arc, .10, .03); h = h + .16 * np.exp(-(ex ** 2 * .8 + (y + .36) ** 2) / .04); [h.__isub__(.25 * sm(np.hypot(ex - k * .12, y + .13), .045, .01)) for k in (-1, 0, 1)]
        h = h + .26 * np.exp(-(x ** 2 / .010 + (y + .14) ** 2 / .05)) - .40 * sm(np.hypot(x / 1.25, (y + .55)), .13, .05); s.up(np.where(r < 1.06, h, 0))
        if cap: t = np.clip((y - .38) / 1.05, 0, 1); mid = .75 * t ** 2; w = 1.0 * (1 - t) ** .8 + .06; s.up(np.where((y > .38) & (y < 1.44), (.55 + .45 * np.sqrt(np.clip(1 - ((x - mid) / w) ** 2, 0, 1)) - .12 * (np.sin(x * 9 + y * 5) > .55)) * sm(np.abs(x - mid) - w, .03, -.03), 0)); s.up(.95 * sm(np.abs(y - .42) + .3 * np.maximum(np.abs(x) - .95, 0) * 4, .17, .09)); s.up(sm(np.hypot(x - .82, y - 1.42), .20, .10))
    def star(s, cx, cy, R, a=.3): x, y = s.X - cx, s.Y - cy; r, q = np.hypot(x, y) / R, (np.arctan2(y, x) + a) % (2 * pi / 5) - pi / 5; e = r * (np.cos(q) * .55 + np.abs(np.sin(q)) * 1.35) ; s.up(.85 * sm(e, .60, .06) ** .7)
    def moon(s, cx, cy, R, m=1): d, e = np.hypot(s.X - cx, s.Y - cy) / R, np.hypot(s.X - cx - m * R * .48, s.Y - cy - R * .1) / R; s.up(.85 * sm(d, 1., .86) * sm(e, .76, .92))
    def thorn(s, K, r=.015, gap=.075, seed=0):
        K = np.array(K, float); C = spline(K, len(K) * 12); rs = np.random.RandomState(seed); D = np.full_like(s.X, 9.)
        for a, b in zip(C, C[1:]): v = b - a; t = np.clip(((s.X - a[0]) * v[0] + (s.Y - a[1]) * v[1]) / max(v @ v, 1e-9), 0, 1); D = np.minimum(D, np.hypot(s.X - a[0] - t * v[0], s.Y - a[1] - t * v[1]))
        s.up(.85 * np.sqrt(np.clip(1 - (D / r) ** 2, 0, 1))); L = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]
        for i, q in enumerate(np.arange(gap / 2, L[-1], gap)): p = np.array([np.interp(q, L, C[:, k]) for k in (0, 1)]); t = np.array([np.interp(q + .01, L, C[:, k]) for k in (0, 1)]) - p; t = t / max(np.hypot(*t), 1e-9); n = np.array([-t[1], t[0]]) * (1 if i % 2 else -1) + t * .55; n /= np.hypot(*n); l = r * rs.uniform(2.6, 3.8); u = (s.X - p[0]) * n[0] + (s.Y - p[1]) * n[1]; w = np.abs(-(s.X - p[0]) * n[1] + (s.Y - p[1]) * n[0]); s.up(np.where((u > 0) & (u < l), .8 * np.clip(1 - w / (r * .85 * (1 - u / l) + 1e-4), 0, 1) ** .6, 0))
    def line(s, f, w=.010): s.up(.6 * sm(np.abs(f), w, w * .3))
    def cave(s):   # how deep a spot lies beside its neighbours: dark paint for the carving
        o = s.h * 0.
        for n in (6, 16):
            b = sum(np.roll(s.h, k, 0) for k in range(-n, n + 1, 2)) / (n + 1); b = sum(np.roll(b, k, 1) for k in range(-n, n + 1, 2)) / (n + 1); o = o + b - s.h
        c = Rel.__new__(Rel); c.x0, c.y0, c.d, c.h = s.x0, s.y0, s.d, o; return c
    def at(s, x, y):
        i, j = np.clip((y - s.y0) * s.d, 0, s.h.shape[0] - 1.01), np.clip((x - s.x0) * s.d, 0, s.h.shape[1] - 1.01); a, b = i.astype(int), j.astype(int); t, u = i - a, j - b; h = s.h; return (h[a, b] * (1 - u) + h[a, b + 1] * u) * (1 - t) + (h[a + 1, b] * (1 - u) + h[a + 1, b + 1] * u) * t
def frame(R, x0, x1, y0, y1): d = np.maximum(np.maximum(x0 - R.X, R.X - x1), np.maximum(y0 - R.Y, R.Y - y1)); R.line(d, .012)
def flat_front():
    R = Rel(-1.1, .1, 1.1, .85); frame(R, -.78, .78, .235, .715)
    for q in (-1, 1): R.face(q * .555, .425, .135, q * .16); R.thorn([(q * .76, .27), (q * .60, .275), (q * .47, .295), (q * .385, .40), (q * .40, .54), (q * .345, .66)], seed=3 + q); R.moon(q * .705, .62, .055, -q); R.star(q * .70, .40, .038); R.star(q * .335, .30, .036, .8); R.star(q * .46, .665, .030, .1)
    R.thorn([(-.33, .275), (-.15, .255), (0, .285), (.15, .255), (.33, .275)], seed=9); return R
def flat_side():
    R = Rel(-1.0, .1, 1.0, .85); frame(R, -.66, .66, .235, .715); R.face(0, .425, .140, -.1)
    for q in (-1, 1): R.face(q * .44, .40, .085, q * .2); R.moon(q * .245, .60, .058, q); R.star(q * .60, .64, .040); R.star(q * .24, .37, .034, .6); R.thorn([(q * .64, .27), (q * .42, .262), (q * .20, .285), (0, .265)], seed=20 + q); R.thorn([(q * .62, .50), (q * .56, .60), (q * .42, .665), (q * .32, .67)], .012, seed=22 + q)
    return R
def flat_top():   # y of the picture = z of the lid, -1.75 is the front
    R = Rel(-1.05, -1.80, 1.05, .05); cy = -.875; R.face(0, cy - .03, .24); R.moon(-.02, cy + .02, .42, .9); r = np.hypot(R.X, R.Y - cy); R.line(r - .50, .012)
    R.thorn([(np.sin(a) * (.56 + .025 * np.sin(5 * a)), cy + np.cos(a) * (.56 + .025 * np.sin(5 * a))) for a in np.linspace(0, 2 * pi, 40)], .019, .085, 31); frame(R, -.86, .86, cy - .735, cy + .735)
    for q in (-1, 1):
        for z in (-1, 1): R.face(q * .665, cy + z * .53, .115, -q * z * .5); R.star(q * .80, cy + z * .33, .042); R.star(q * .43, cy + z * .655, .046, .7); R.star(q * .70, cy + z * .26, .026, .2)
        R.moon(q * .745, cy, .070, -q); R.star(0, cy + q * .665, .040)
    for a in np.arange(9) * .7 + .3: R.star(np.sin(a) * .40, cy + np.cos(a) * .40, .026, a)
    return R
# ------------------------------------------------ the plain shapes
cl = np.clip
def rr(X, Z, a, b, r): qx, qz = np.abs(X) - a + r, np.abs(Z) - b + r; return np.sqrt(np.maximum(qx, 0) ** 2 + np.maximum(qz, 0) ** 2) + np.minimum(np.maximum(qx, qz), 0) - r
def half(Y): return .950 + .075 * np.maximum(np.sin(pi * cl((Y - .15) / .62, 0, 1)), 0) ** .9
def dbody(X, Y, Z): a = half(Y); return np.maximum(rr(X, Z, a, a - .125, .13), np.maximum(.17 - Y, Y - .795))
def dome(X, Z): u, v = X / 1.0, (Z + .875) / .875; return .115 + .20 * (cl(1 - np.abs(u) ** 2.6, 0, 1) * cl(1 - np.abs(v) ** 2.6, 0, 1)) ** .62
def dlid(X, Y, Z): return np.maximum(np.maximum(rr(X, Z + .875, 1.0, .875, .13), -Y), (Y - dome(X, Z)) * .72)
WAX = [((.62, .27, -1.33), (.66, .20, -1.62), .040), ((.66, .20, -1.62), (.665, .10, -1.755), .034), ((.665, .10, -1.758), (.665, .035, -1.762), .026), ((.55, .26, -1.40), (.53, .19, -1.64), .030), ((.53, .19, -1.64), (.53, .12, -1.755), .024), ((.62, .29, -1.28), (.54, .29, -1.34), .060), ((-.80, .17, -.60), (-.985, .11, -.60), .030), ((-1.0, .11, -.60), (-1.005, .04, -.60), .022)]
def seg(P, a, b, r): a, b = np.array(a), np.array(b); v = b - a; t = cl(((P - a) @ v) / (v @ v), 0, 1); return np.linalg.norm(P - a - t[..., None] * v, axis=-1) - r
convex = lambda F, P, N, e=.022: sm((F.at(P - N * e) + e) / e, .10, .55)
if PART == "wood":
    RF, RS, RT = flat_front(), flat_side(), flat_top(); CF, CS, CT = RF.cave(), RS.cave(), RT.cave()
    def cav(P, lid): x, y, z = P[..., 0], P[..., 1], P[..., 2]; return CT.at(x, z) * (y > .11) if lid else np.where(np.abs(z) - np.abs(x) + .125 > 0, CF.at(x, y), CS.at(z, y)) * (dbody(x, y, z) > -.045) * (y > .22) * (y < .74)
    def relief(P, lid):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        if lid: return RT.at(x, z) * sm(y, .10, .125)
        fr = np.abs(z) - np.abs(x) + .125 > 0; return np.where(fr, RF.at(x, y), RS.at(z, y)) * sm(dbody(x, y, z), -.035, -.02)
    def walnut(lid):
        def look(P, N, F, bump=False):
            x, y, z = P[..., 0], P[..., 1], P[..., 2]; S = P[..., [1, 0, 2]] if lid else P; q = np.stack([x * 2.2, y * 16, z * 16], -1) if True else S; gr = noise(q + .5 * fbm(P, 2.4, 2, 5)[..., None], 1, 51); fi = noise(P, (9, 95, 95), 52); a = fbm(P, 2.6, 4, 53); b = fbm(P, 9, 3, 54); cr = sm(ridge(P, (1.1, 4.4, 4.4), 2, 55), .80, .97) * sm(a, -.1, .5); rel = relief(P, lid)
            wax = np.min([seg(P, *w) for w in WAX], 0) < .010 if lid else np.zeros(x.shape, bool)
            inner = (np.abs(x) < .905) & (np.abs(z) < .785) & (y > .335) & (N[..., 1] < .5) if not lid else np.zeros(x.shape, bool); torn = sm(b + .7 * a, .32, .42); nap = noise(P, 70, 56)
            under = lid & (y < .012); sc = np.zeros(x.shape)
            if lid:   # small fingernails
                for cx, cz, an, s in ((.80, -.30, .25, 1), (-.82, -.42, -.2, 1), (.78, -1.42, -.5, 1), (-.80, -1.36, .4, 1), (.10, -1.68, 1.45, 1), (-.45, -1.66, 1.7, 1)):
                    c, n = np.cos(an), np.sin(an); u, v = (x - cx) * c + (z - cz) * n, -(x - cx) * n + (z - cz) * c
                    for k in range(4): sc = np.maximum(sc, sm(np.abs(u - (k - 1.5) * .030 - .012 * np.sin(v * 9 + k)), .0075, .002) * sm(np.abs(v + .01 * k), .13, .08))
                sc = sc * under
            H = np.where(wax, .0, .016 * rel + .0010 * gr * (1 - .7 * rel) + .0008 * fi - .006 * cr - .005 * sc); H = np.where(inner, .0022 * nap + .004 * b * (1 - torn), H)
            if bump: return H
            ao = F.ao(P, N, (.02, .05, .12)); wear = convex(F, P, N) * sm(a + .5 * b, -.55, .35); g = (1 + .34 * gr + .22 * fi + .12 * b)[..., None]
            c = np.array((44, 28, 21), float) * g; c = mix(c, np.array((92, 60, 39), float) * g, sm(rel, .45, .95) * .62); c = mix(c, np.array((168, 124, 80), float) * g, cl(wear, 0, 1) * .80); c = c * (.10 + .90 * cl(ao, 0, 1) ** 1.5)[..., None]; dust = sm(ao, .80, .45) * cl(N[..., 1] * .7 + .45, 0, 1) * sm(b, -.4, .6); cv = cav(P, lid) * (~inner) * (~wax); c = c * (1 - .86 * sm(cv, .03, .42))[..., None]; c = mix(c, np.array((186, 142, 96), float) * g, sm(-cv, .10, .60) * .60); c = mix(c, (118, 108, 94), dust * .30); c = mix(c, (9, 6, 5), cr * .85); c = mix(c, (176, 134, 92), sc * .85)
            red = np.array((104, 12, 20), float) * (1 + .22 * nap + .35 * b)[..., None] * (.25 + .75 * ao)[..., None]; red = mix(red, c * .8, torn); c = np.where(inner[..., None], red, c); c = np.where(wax[..., None], np.array((168, 150, 114), float) * (.40 + .45 * ao + .06 * b)[..., None], c); r = .50 - .20 * wear + .10 * a + .20 * dust; return c, H, np.where(inner, .92, np.where(wax, .34, r))
        return look
    G = Group("walnut", pre, 1440, 1440); h = .0125
    B = Field((-1.14, .10, -1.02), (1.14, .86, 1.02), h); X, Y, Z = B.ax[0][:, None, None], B.ax[1][None, :, None], B.ax[2][None, None, :]; d = dbody(X, Y, Z)
    P = np.stack(np.broadcast_arrays(X, Y, Z), -1); d = d - .030 * relief(P, False); a = half(Y); m1 = np.maximum(rr(X, Z, half(.78) + .035, half(.78) - .09, .14), np.abs(Y - .765) - .030); m2 = np.maximum(rr(X, Z, half(.17) + .055, half(.17) - .07, .15), np.abs(Y - .195) - .035); B.d = np.minimum(np.minimum(d, m1), m2).astype(np.float32); B.rbox((0, .65, 0), (.900, .315, .780), .02, .004, op="cut"); G.add("casket", B, 15000, walnut(False), 1.)
    L = Field((-1.10, -.06, -1.85), (1.10, .44, .10), h); X, Y, Z = L.ax[0][:, None, None], L.ax[1][None, :, None], L.ax[2][None, None, :]; P = np.stack(np.broadcast_arrays(X, Y, Z), -1); m1 = np.maximum(rr(X, Z + .875, 1.030, .905, .15), np.abs(Y - .085) - .022); L.d = np.minimum(dlid(X, Y, Z) - .030 * relief(P, True), m1).astype(np.float32); [L.cap(a, b, r, r, .012) for a, b, r in WAX]
    L.fn(lambda X, Y, Z: np.maximum(np.sqrt(X ** 2 + (Z + .875) ** 2) - .835, Y - .028), .004); G.add("clid", L, 15000, walnut(True), 1.); G.finish(rough_k=8)
else:
    def relic(eng=1.):
        def look(P, N, F, bump=False):
            x, y, z = P[..., 0], P[..., 1], P[..., 2]; a = fbm(P, 2.6, 4, 61); b = fbm(P, 9, 3, 62); f = noise(P, 75, 63); w = fbm(P, 5, 2, 64); sw = np.sin(34 * (x + .16 * w) + 9 * np.sin(17 * (y - z) + 2 * w)); en = sm(np.abs(sw), .20, .05) * sm(noise(P, 5, 65), -.5, .2) * eng; pit = sm(noise(P, 38, 66), .55, .85); H = .0010 * f - .0035 * en - .003 * pit + .002 * b
            if bump: return H
            ao = F.ao(P, N, (.015, .04, .10)); wear = convex(F, P, N, .016); c = np.array((158, 116, 58), float) * (1 + .14 * b + .08 * f)[..., None]; c = mix(c, (62, 44, 26), sm(a + .5 * b, -.25, .55) * .78); c = mix(c, (66, 104, 84), sm(b - .6 * a + .4 * sm(ao, .8, .4), .22, .75) * .62); c = mix(c, (20, 16, 13), cl(en * .8 + pit * .6, 0, 1)); c = mix(c, (226, 182, 104), wear * sm(a, .5, -.4) * .75); return c * (.12 + .88 * cl(ao, 0, 1) ** 1.5)[..., None], H, .34 + .30 * sm(a, -.2, .6) + .15 * pit - .10 * wear
        return look
    G = Group("relic", pre, 1024, 1024); h = .0115; zf = -.90
    B = Field((-1.22, -.03, -1.08), (1.22, .88, 1.08), h); X, Y, Z = B.ax[0][:, None, None], B.ax[1][None, :, None], B.ax[2][None, None, :]; d0 = dbody(X, Y, Z); a = half(Y); s = np.maximum(a - np.abs(X), a - .125 - np.abs(Z)); wid = .115 + .055 * np.cos(2 * pi * (Y - .23) / .25) + .02 * np.cos(2 * pi * (Y - .23) / .083); B.d = np.maximum(np.maximum(np.abs(d0 - .010) - .017, s - wid), np.maximum(.235 - Y, Y - .735)).astype(np.float32); del d0, s
    for sx in (-1, 1):
        for sz in (-1, 1):   # a bony foot: three toes with knuckles and long nails, and the heel
            o = np.array((sx * .83, 0, sz * .70)); B.cap(o + (0, .21, 0), o + (sx * .02, .10, sz * .02), .085, .060, .03); B.ell(o + (-sx * .05, .045, -sz * .05), (.045, .045, .045), .03)
            for an in (-.62, 0, .62): t = np.arctan2(sz, sx) + an; u = np.array((np.cos(t), 0, np.sin(t))); K = [o + (0, .13, 0), o + u * .10 + (0, .135, 0), o + u * .175 + (0, .085, 0), o + u * .22 + (0, .040, 0)]; B.path(K, [.040, .026, .022, .020], .014); [B.ell(q, (.031,) * 3, .014) for q in K[1:3]]; B.path([K[3], o + u * .262 + (0, .034, 0), o + u * .285 + (0, .008, 0)], [.019, .013, .004], .008)
    # the lock: his smile with thin teeth, and a keyhole over it
    q = lambda X: X / .27; mid = lambda X: .445 + .105 * q(X) ** 2; slope = lambda X: np.sqrt(1 + (2 * .105 * X / .27 ** 2) ** 2)
    B.fn(lambda X, Y, Z: np.maximum(np.maximum(np.abs(Y - mid(X)) / slope(X) - .092 * (1.12 - .62 * cl(q(X) ** 2, 0, 1.2)), np.abs(X) - .285), np.abs(Z - zf - .005) - .038), .010, "add"); B.fn(lambda X, Y, Z: np.maximum(np.maximum(np.abs(Y - mid(X)) / slope(X) - .058 * (1.05 - .85 * cl(q(X) ** 2, 0, 1.2)), np.abs(X) - .255), Z - zf + .012), .006)
    for i in range(-6, 7): x = i * .037; l = .060 * (1.02 - .80 * (x / .27) ** 2); [B.cap((x, mid(x) + v * l, zf - .012), (x + .004 * v, mid(x) + v * .006, zf - .018), .0125, .0095, .003) for v in (-1, 1)]
    for e in (-1, 1): B.ell((e * .285, mid(.285), zf - .01), (.040, .040, .040), .01)
    B.fn(lambda X, Y, Z: np.maximum(np.sqrt(X ** 2 + (Y - .640) ** 2) - .072, np.abs(Z - zf - .02) - .045), .01, "add"); B.cap((0, .650, -1.02), (0, .650, zf + .01), .022, .022, 0, "cut"); B.rbox((0, .615, zf - .05), (.010, .030, .07), .004, 0, op="cut")
    B.rbox((0, .360, 0), (.895, .014, .772), .006, 0); [B.rbox((v * .845, .47, -.42), (.022, .115, .11), .012, .006) for v in (-1, 1)]; [B.cap((v * .55 - .15, .812, .905), (v * .55 + .15, .812, .905), .034, .034, .004) for v in (-1, 1)]; G.add("cbrass", B, 15000, relic(), 1.)
    L = Field((-1.12, -.05, -1.90), (1.12, .20, .14), h); X, Y, Z = L.ax[0][:, None, None], L.ax[1][None, :, None], L.ax[2][None, None, :]; d0 = rr(X, Z + .875, 1.030, .905, .15); s = np.maximum(1.03 - np.abs(X), .905 - np.abs(Z + .875)); L.d = np.maximum(np.maximum(np.abs(d0 - .008) - .016, s - .20 - .035 * np.cos(Y * 60)), np.abs(Y - .068) - .050).astype(np.float32); L.rbox((0, .030, -1.795), (.050, .085, .022), .012, .0)
    L.fn(lambda X, Y, Z: np.maximum(np.abs(np.sqrt(X ** 2 + (Z + .875) ** 2) - .838) - .016, np.abs(Y + .002) - .014), .0, "add"); G.add("clidbrass", L, 6000, relic(), .9)
    def plate(P, N, F, bump=False):   # the turning table: twelve moons that wax and wane, stars, rays
        x, z = P[..., 0], P[..., 2]; r, t = np.hypot(x, z), np.arctan2(x, -z); a, b, f = fbm(P, 3, 4, 71), fbm(P, 11, 3, 72), noise(P, 75, 73); k = np.round((t - pi / 12) / (pi / 6)); q = t - pi / 12 - k * pi / 6; mx, my = np.sin(q) * r, np.cos(q) * r - .545; ph = np.cos(k * pi / 6) * .032; e = sm(np.hypot(mx, my), .032, .027) * sm(np.hypot(mx - ph, my), .024, .030)
        e = np.maximum(e, sm(np.abs(np.hypot(mx, my) - .036), .005, .002)); e = np.maximum(e, np.max([sm(np.abs(r - v), .006, .002) for v in (.605, .485, .425, .325, .13)], 0)); e = np.maximum(e, sm(np.abs(np.sin(t * 18)) * r, .012, .004) * sm(np.abs(r - .375), .046, .040)); e = np.maximum(e, sm(np.abs(np.sin(t * 6 + 9 * r)) * r, .016, .006) * (r < .31) * (r > .14)); H = -.004 * e + .0008 * f + .0015 * b
        if bump: return H
        ao = F.ao(P, N, (.01, .03, .06)); c = np.array((176, 130, 66), float) * (1 + .14 * b + .06 * f)[..., None]; c = mix(c, (70, 50, 30), sm(a + .4 * b, -.1, .7) * .7); c = mix(c, (64, 100, 80), sm(b - .5 * a, .35, .9) * .5); c = mix(c, (18, 14, 11), e * .9); return c * (.3 + .7 * cl(ao, 0, 1))[..., None], H, .30 + .28 * sm(a, 0, .7)
    D = Field((-.70, -.09, -.70), (.70, .05, .70), .0115); D.fn(lambda X, Y, Z: np.maximum(np.sqrt(X ** 2 + Z ** 2) - .620, np.abs(Y + .022) - .023), 0, "add"); G.add("cdisc", D, 3500, plate, 1.5); G.finish(rough_k=4, metal=.72)
import os
lock = os.path.join(os.path.dirname(os.path.abspath(__file__)), "manifest.lock")
while True:
    try: os.close(os.open(lock, os.O_CREAT | os.O_EXCL)); break
    except FileExistsError: time.sleep(.3)
try: save_manifest("casket_" + PART)
finally: os.remove(lock)
print("seconds", round(time.time() - T0))
