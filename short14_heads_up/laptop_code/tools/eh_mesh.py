"""Small mesh kit for the props and houses of Egg Hunt. Needs only numpy: run with Blender's own python.exe (light, Studio can stay open).
x = picture left, y = up, front looks to -z. Colours sit at every point. write() makes eh_<version>_<name>.mesh and a line for src/EHProps.luau"""
import os, sys, struct, shutil, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lm_lib import Mesh, nrm, tube, grid, rbox, spline, rot, OUT
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SAFE = os.path.join(ROOT, "assets", "bubbleboy"); I3 = np.eye(3); LINES = {}; A3 = lambda *v: np.array(v, float); pi = np.pi
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def wv(P, f, s=0.): return (np.sin(P[:, 0] * f + s) * np.sin(P[:, 1] * f * 1.3 + 2 * s) + np.sin(P[:, 2] * f * .9 + 3 * s) * np.sin(P[:, 0] * f * 2.1 + s)) * .5 + .4 * np.sin(P[:, 0] * f * 3.1 + P[:, 2] * f * 2.7 + P[:, 1] * f * 2.2 + s)
def surf(fn, nu, nv, inside=False):
    u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); P = fn(u, v); e = 1e-3; du = fn(u + e, v) - fn(u - e, v); dv = fn(u, np.clip(v + e, 0, 1)) - fn(u, np.clip(v - e, 0, 1)); N = nrm(np.cross(du, dv)); c = P.reshape(-1, 3).mean(0); N = N * (np.sign((N * (P - c)).sum()) or 1); bad = np.linalg.norm(np.cross(du, dv), axis=-1) < 1e-10; N[bad] = nrm(P - c)[bad]; m = Mesh(); m.add(P.reshape(-1, 3), (-N if inside else N).reshape(-1, 3), np.c_[u.ravel(), v.ravel()], grid(nu + 1, nv + 1)); return m
def ball(c, r, n=14): c, r = A3(*c), np.broadcast_to(np.asarray(r, float), (3,)); return surf(lambda u, v: c + r * np.stack([np.sin(v * pi) * np.sin(u * 2 * pi), np.cos(v * pi), -np.sin(v * pi) * np.cos(u * 2 * pi)], -1), n, max(4, n * 2 // 3))
def lathe(R, n=36, at=(0, 0, 0)):
    """round thing: rows (radius, y) from the top outside down; normals come from the line itself, so hollow shapes are right too"""
    R = np.asarray(R, float); d = np.gradient(R, axis=0); a = np.linspace(0, 2 * pi, n + 1); s, c = np.sin(a), np.cos(a); P, N, F, k = [], [], [], 0; m = Mesh()
    for i in range(len(R) - 1):   # every ring with its own flat normal, edges stay sharp
        t = R[i + 1] - R[i]; q = nrm(A3(-t[1], t[0])); p = np.concatenate([np.stack([s * R[i + j, 0], np.full(n + 1, R[i + j, 1]), -c * R[i + j, 0]], -1) for j in (0, 1)]); nn = np.tile(np.stack([s * q[0], np.full(n + 1, q[1]), -c * q[0]], -1), (2, 1)); m.add(p + A3(*at), nn, np.zeros((len(p), 2)), grid(n + 1, 2))
    return m
def box(s, t=(0, 0, 0), r=.05, R=None, cell=9.): q = Mesh(); rbox(q, s, r, cell, uv=2.); o = Mesh(); o.join(q, I3 if R is None else R, A3(*t)); return o
_C = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float) / 2
def boxes(S, T, R=None):
    """many plain small boxes at once (tiles, stones, bricks). S, T = n x 3, R = n x 3 x 3"""
    S, T = np.atleast_2d(np.asarray(S, float)), np.atleast_2d(np.asarray(T, float)); n = len(T); S = np.broadcast_to(S, (n, 3)); m = Mesh(); P, N, F = [], [], []
    for k in range(3):
        for s in (-1, 1):
            f = _C[_C[:, k] == s / 2]; f = f[[0, 1, 3, 2]]; p = f[None] * S[:, None]; q = np.zeros((n, 4, 3)); q[..., k] = s
            if R is not None: p = np.einsum("nij,nkj->nki", R, p); q = np.einsum("nij,nkj->nki", R, q)
            P.append(p + T[:, None]); N.append(q)
    P = np.concatenate(P).reshape(-1, 3); N = np.concatenate(N).reshape(-1, 3); i = np.arange(len(P) // 4)[:, None] * 4; F = np.concatenate([i + [0, 1, 2], i + [0, 2, 3]]); m.add(P, N, np.zeros((len(P), 2)), F); m.per = n; return m
def percol(m, C):
    """one colour for each of the boxes of boxes()"""
    C = np.asarray(C, float); c = np.concatenate([np.repeat(C, 4, 0)] * 6); return lambda P, N: c
def pipe(L, r, n=10): o = Mesh(); L = np.asarray(L, float); tube(o, L, np.broadcast_to(r, (len(L),)), n, v01=True); return o
def move(m, t=(0, 0, 0), R=None): o = Mesh(); o.join(m, I3 if R is None else R, A3(*t)); return o
def rough(m, k, f, sd=0.): P, N, U, F = m.all(); o = Mesh(); o.add(P + N * (wv(P, f, sd) * k)[:, None], nrm(N + .5 * np.c_[wv(P, f * 1.7, sd), wv(P, f * 1.7, sd + 1), wv(P, f * 1.7, sd + 2)] * k * f), U, F); return o
def var(c, k=.06, f=1.3, sd=0., low=None, h=1.6):
    """colour with soft spots; low = darker towards the ground"""
    c = A3(*c); return lambda P, N: c * ((1 + k * wv(P, f, sd)) * (1 if low is None else low + (1 - low) * np.clip(P[:, 1] / h, 0, 1)))[:, None]
def dk(c, k=.3): return tuple(np.asarray(c, float) * (1 - k))
def lt(c, k=.3): return tuple(np.asarray(c, float) * (1 - k) + 255 * k)
def leafball(n, R, c1, c2, size, sd, full=False):
    r = np.random.RandomState(sd); d = nrm(r.normal(0, 1, (n, 3))); d[:, 1] = d[:, 1] if full else np.abs(d[:, 1]) - .15; d = nrm(d); p = d * A3(*R) * (1 + .10 * np.sin(d[:, :1] * 6 + sd) * np.sin(d[:, 2:] * 5)) * r.uniform(.86, 1.05, (n, 1)); s1 = nrm(np.cross(d, r.normal(0, 1, (n, 3)))); s2 = nrm(np.cross(d, s1) + d * .5); a = size * r.uniform(.7, 1.3, (n, 1)); X = np.stack([p - s2 * a, p + s1 * a * .5, p + s2 * a, p - s1 * a * .5], 1).reshape(-1, 3); nn = np.repeat(nrm(d + r.normal(0, .25, (n, 3))), 4, 0); f = ((np.arange(n) * 4)[:, None, None] + np.array([[0, 1, 2], [0, 2, 3]])).reshape(-1, 3); o = Mesh(); o.add(np.r_[X, X], np.r_[nn, nn], np.zeros((8 * n, 2)), np.r_[f, f[:, ::-1] + 4 * n]); k = np.repeat(r.uniform(0, 1, n), 4); k = np.r_[k, k][:, None]; h = np.clip(X[:, 1] / R[1] * (.5 if full else 1) + (.5 if full else 0), 0, 1); h = np.r_[h, h]; return o, (lambda P, N: (A3(*c1) * (1 - k) + A3(*c2) * k) * (.62 + .43 * h)[:, None])
def write(ver, name, parts):
    PP, NN, CC, FF, n = [], [], [], [], 0
    for m, c in parts:
        P, N, U, F = m.all(); c = c(P, N) if callable(c) else np.tile(np.asarray(c, float), (len(P), 1)); fa = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); ok = np.linalg.norm(fa, axis=1) > 1e-10; F, fa = F[ok], fa[ok]; bad = np.einsum("ij,ij->i", fa, N[F].sum(1)) < 0; F[bad] = F[bad][:, ::-1]; PP.append(P); NN.append(N); CC.append(np.clip(c, 0, 255)); FF.append(F + n); n += len(P)
    P, N, C, F = np.concatenate(PP), nrm(np.concatenate(NN)), np.concatenate(CC), np.concatenate(FF).astype("<u4"); assert len(P) < 65000, (name, len(P)); lo, hi = P.min(0), P.max(0); ce = (lo + hi) / 2
    v = np.zeros(len(P), np.dtype([("p", "<f4", 3), ("n", "<f4", 3), ("u", "<f4", 2), ("t", "i1", 4), ("c", "u1", 4)])); v["p"] = P - ce; v["n"] = N; v["t"] = (127, 0, 0, 127); v["c"] = np.c_[C, np.full(len(P), 255)].astype(np.uint8); f = f"eh_{ver}_{name}.mesh"
    open(os.path.join(OUT, f), "wb").write(b"version 2.00\n" + struct.pack("<HBBII", 12, 40, 12, len(v), len(F)) + v.tobytes() + F.tobytes()); shutil.copy2(os.path.join(OUT, f), os.path.join(SAFE, f))
    LINES[name] = '\tE_%s = {V(%g,%g,%g), V(%g,%g,%g), "none", "eh_%s_%s"},' % (name, *(hi - lo), *ce, ver, name); print(name, len(P), len(F), np.round(lo, 2), np.round(hi, 2), flush=True)
def manifest(fn):
    """keeps the lines of the other scripts"""
    import json; j = os.path.join(ROOT, "src", "eh_props.json"); d = json.load(open(j)) if os.path.exists(j) else {}; d.update(LINES); json.dump(d, open(j, "w"), indent=0); open(os.path.join(ROOT, "src", "EHProps.luau"), "w").write("-- written by tools/" + fn + "\nlocal V = Vector3.new\nreturn {\n" + "\n".join(d.values()) + "\n}\n")
