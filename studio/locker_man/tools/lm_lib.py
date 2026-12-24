"""Small mesh kit (numpy only) for the Locker Man. Saves Roblox .mesh version 2.00 with tangents.
Run the lm_*.py files with Blender's own python: it has numpy."""
import os, struct, json, zlib, numpy as np
OUT = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy")
MAN = {}   # name -> size, centre, tris, material
nrm = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
def rot(ax, d):
    a = np.radians(d); c, s = np.cos(a), np.sin(a)
    return np.array({"x": [[1, 0, 0], [0, c, -s], [0, s, c]], "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]], "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[ax])
class Mesh:
    def __init__(s): s.P, s.N, s.U, s.F, s.n = [], [], [], [], 0
    def add(s, P, N, U, F):
        s.P.append(np.asarray(P, float)); s.N.append(np.asarray(N, float)); s.U.append(np.asarray(U, float)); s.F.append(np.asarray(F, int) + s.n); s.n += len(P)
    def join(s, o, R=np.eye(3), t=(0, 0, 0), flip=False):
        P, N, U, F = o.all(); s.add(P @ R.T + np.array(t), N @ R.T, U, F[:, ::-1] if flip else F)
    def all(s): return np.vstack(s.P), np.vstack(s.N), np.vstack(s.U), np.vstack(s.F)
    def mirror(s):
        m = Mesh(); P, N, U, F = s.all(); k = np.array([-1, 1, 1]); m.add(P * k, N * k, U, F[:, ::-1]); return m
    def warp(s, fn):
        P, N, U, F = s.all(); e = 1e-3; Q = fn(P); J = np.stack([(fn(P + e * np.eye(3)[i]) - Q) / e for i in range(3)], -1)
        s.P, s.N, s.U, s.F, s.n = [Q], [nrm(np.einsum("nij,ni->nj", np.linalg.inv(J), N))], [U], [F], len(Q); return s
    def save(s, name, mat):
        P, N, U, F = s.all(); fa = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); ok = np.linalg.norm(fa, axis=1) > 1e-9; F, fa = F[ok], fa[ok]
        bad = np.einsum("ij,ij->i", fa, N[F].sum(1)) < 0; F[bad] = F[bad][:, ::-1]   # every face looks the way its normals do
        a, b, c = F.T; d1, d2 = P[b] - P[a], P[c] - P[a]; u1, u2 = U[b] - U[a], U[c] - U[a]; det = u1[:, 0] * u2[:, 1] - u2[:, 0] * u1[:, 1]; r = np.sign(det) / np.maximum(abs(det), 1e-9)
        t = (d1 * u2[:, 1:] - d2 * u1[:, 1:]) * r[:, None]; bt = (d2 * u1[:, :1] - d1 * u2[:, :1]) * r[:, None]; T, B = np.zeros_like(P), np.zeros_like(P)
        for k in (a, b, c): np.add.at(T, k, t); np.add.at(B, k, bt)
        T = nrm(T - N * (T * N).sum(1, keepdims=True)); h = np.where((np.cross(N, T) * B).sum(1) < 0, -1, 1)
        lo, hi = P.min(0), P.max(0); C = (lo + hi) / 2
        v = np.zeros(len(P), dtype=[("p", "<f4", 3), ("n", "<f4", 3), ("u", "<f4", 2), ("t", "i1", 4), ("c", "u1", 4)])
        v["p"], v["n"], v["u"], v["c"] = P - C, N, U, 255; v["t"] = np.c_[T * 127, h * 127].round().clip(-127, 127)
        open(os.path.join(OUT, name + ".mesh"), "wb").write(b"version 2.00\n" + struct.pack("<HBBII", 12, 40, 12, len(P), len(F)) + v.tobytes() + F.astype("<u4").tobytes())
        MAN[name] = dict(size=(hi - lo).round(4).tolist(), c=C.round(4).tolist(), tris=len(F), mat=mat)
def grid(nu, nv, off=0):
    i, j = np.meshgrid(np.arange(nu - 1), np.arange(nv - 1)); a = (j * nu + i).ravel() + off
    return np.r_[np.c_[a, a + 1, a + nu + 1], np.c_[a, a + nu + 1, a + nu]]
def spline(K, n):
    """smooth curve through the points K"""
    K = np.asarray(K, float); k = len(K); t = np.linspace(0, k - 1, n); i = np.minimum(t.astype(int), k - 2); f = (t - i)[:, None]; E = np.vstack([2 * K[0] - K[1], K, 2 * K[-1] - K[-2]])
    a, b, c, d = E[i], E[i + 1], E[i + 2], E[i + 3]; return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
def tube(m, C, r, sides=8, axis=None, vlen=1.5, v0=0., v01=False, closed=False, flat=1.0):
    """tube along points C. u = round the tube (0 = the side away from the axis point/line, so the texture can darken the inside), v = along it"""
    C = np.asarray(C, float); n = len(C); r = np.broadcast_to(r, (n,)); t = np.gradient(C, axis=0)
    if closed: t = np.roll(C, -1, 0) - np.roll(C, 1, 0)
    t = nrm(t)
    if axis is None:
        o = np.cross(t[0], [.31, .2, .93]); O = []
        for k in range(n): o = o - t[k] * (o @ t[k]); o = o / np.linalg.norm(o); O.append(o)
        O = np.array(O)
    else: O = C - (axis(C) if callable(axis) else np.asarray(axis)); O = O - t * (O * t).sum(1, keepdims=True); O = nrm(O + 1e-6 * np.array([.3, .5, .8]))
    B = np.cross(t, O); a = np.linspace(0, 2 * np.pi, sides + 1); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
    ca, sa = np.cos(a)[None, :, None], np.sin(a)[None, :, None]; D = O[:, None] * ca + B[:, None] * sa * flat; N = nrm(O[:, None] * ca + B[:, None] * sa / flat)
    dr = np.gradient(r, np.maximum(L, np.arange(n) * 1e-6)) if n > 2 else np.zeros(n); N = nrm(N - t[:, None] * dr[:, None, None].clip(-3, 3))
    V = (L / L[-1] if v01 else L / vlen + v0)[:, None]; U = np.stack([np.broadcast_to(a / (2 * np.pi), (n, sides + 1)), np.broadcast_to(V, (n, sides + 1))], -1)
    m.add((C[:, None] + D * r[:, None, None]).reshape(-1, 3), N.reshape(-1, 3), U.reshape(-1, 2), grid(sides + 1, n))
def rbox(m, size, b=.04, cell=.35, R=np.eye(3), t=(0, 0, 0), uv=3., seed=0):
    """box with round edges, cut into cells so it can be dented"""
    h = np.asarray(size, float) / 2; b = min(b, h.min() * .98); I = h - b; rs = np.random.RandomState(seed); t = np.asarray(t, float)
    def ax(k): q = np.linspace(-I[k], I[k], max(2, int(np.ceil(2 * I[k] / cell)) + 1)); e = b * np.array([1, .55]); return np.r_[-I[k] - e, q, I[k] + e[::-1]]
    for k in range(3):
        i, j = (k + 1) % 3, (k + 2) % 3; A, B = ax(i), ax(j); a, c = np.meshgrid(A, B); a, c = a.ravel(), c.ravel()
        for s in (-1, 1):
            P = np.zeros((len(a), 3)); P[:, i], P[:, j], P[:, k] = a, c, s * h[k]; Q = P.clip(-I, I); N = nrm(P - Q); X = Q + N * b
            q = (a, c) if k == 2 else (c, a) if k == 0 else (c, a); q = {0: (P[:, 2], P[:, 1]), 1: (P[:, 0], P[:, 2]), 2: (P[:, 0], P[:, 1])}[k]
            U = np.c_[q[0], -q[1]] / uv + rs.rand(2); m.add(X @ R.T + t, N @ R.T, U, grid(len(A), len(B)))
def sheet(m, X, lo, hi, th, frame, nv=5, uv=3., seed=0, bend=None):
    """torn metal sheet: columns at X between the curves lo(X) and hi(X). frame(x, y, z) puts it in the model (z = thickness)"""
    X = np.asarray(X, float); lo, hi = np.asarray(lo, float), np.asarray(hi, float); k = np.linspace(0, 1, nv); x = np.repeat(X[None], nv, 0); y = lo[None] + (hi - lo)[None] * k[:, None]; z = np.zeros_like(y) if bend is None else bend(x, y)
    rs = np.random.RandomState(seed).rand(2); S = [np.dstack([x, y, z + th / 2]), np.dstack([x, y, z - th / 2])]; n = len(X)
    def put(G, flipn):
        g = frame(G.reshape(-1, 3)).reshape(G.shape); du, dv = np.gradient(g, axis=1), np.gradient(g, axis=0); N = nrm(np.cross(du, dv)) * (1 if flipn else -1)
        U = np.dstack([G[..., 0], -G[..., 1]]) / uv + rs; m.add(g.reshape(-1, 3), N.reshape(-1, 3), U.reshape(-1, 2), grid(G.shape[1], G.shape[0]))
    c0 = S[0].reshape(-1, 3).mean(0); hand = np.linalg.det(np.stack([frame(np.array([c0 + e]))[0] - frame(np.array([c0]))[0] for e in np.eye(3)])) > 0
    put(S[0], hand); put(S[1], not hand)
    for a, b in ((S[0][0], S[1][0]), (S[0][-1], S[1][-1]), (S[0][:, 0], S[1][:, 0]), (S[0][:, -1], S[1][:, -1])):
        G = np.stack([a, b]); g = frame(G.reshape(-1, 3)).reshape(G.shape); mid = frame(np.array([[X.mean(), (lo.mean() + hi.mean()) / 2, 0]]))[0]; N = nrm(np.cross(np.gradient(g, axis=1), g[1] - g[0])); s = np.sign((N * (g[0] - mid)).sum()) or 1
        m.add(g.reshape(-1, 3), (N * s).reshape(-1, 3), np.dstack([G[..., 0] + G[..., 1], G[..., 2]]).reshape(-1, 2) / uv + rs, grid(G.shape[1], 2))
def rivet(m, p, n, r=.055):
    n = nrm(np.asarray(n, float)); a = nrm(np.cross(n, [.3, .9, .1])); b = np.cross(n, a); th = np.linspace(0, 2 * np.pi, 9); P, N = [], []
    for q in (0, .5, 1.0, 1.5):
        d = (np.cos(th)[:, None] * a + np.sin(th)[:, None] * b) * np.cos(q) + n * np.sin(q); P.append(np.asarray(p) + d * r * np.array(1.)); N.append(d)
    P, N = np.vstack(P), np.vstack(N); m.add(P, N, np.c_[P @ a, P @ b] / 3 + .37, grid(9, 4))
def liner(m, lo, hi, skip=()):
    """the dark inside of a box: faces that look inward. skip e.g. ('-z',)"""
    lo, hi = np.array(lo, float), np.array(hi, float)
    for k in range(3):
        for s, w in (("-", lo), ("+", hi)):
            if s + "xyz"[k] in skip: continue
            i, j = (k + 1) % 3, (k + 2) % 3; P = np.zeros((4, 3)); P[:, k] = w[k]; P[:, i] = [lo[i], hi[i], lo[i], hi[i]]; P[:, j] = [lo[j], lo[j], hi[j], hi[j]]; N = np.zeros((4, 3)); N[:, k] = 1 if s == "-" else -1
            m.add(P, N, [[0, 0], [1, 0], [0, 1], [1, 1]], [[0, 1, 3], [0, 3, 2]])
def png(a, n):
    a = np.ascontiguousarray(a.clip(0, 255).astype(np.uint8)); h, w = a.shape[:2]; raw = np.concatenate([np.zeros((h, 1), np.uint8), a.reshape(h, -1)], 1).tobytes(); ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    open(os.path.join(OUT, n + ".png"), "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2 if a.shape[2] == 3 else 6, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 4)) + ch(b"IEND", b""))
