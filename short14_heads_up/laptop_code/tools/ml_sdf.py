"""Sculpting kit for Mr. Lullaby. A shape is a solid volume on a grid; from it come a light mesh, colour, bumps and roughness.
Runs inside Blender (blender -b --factory-startup -P file.py -- args): needs numpy, openvdb, bpy."""
import os, sys, numpy as np, bpy, openvdb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lm_lib
from lm_lib import Mesh, nrm, png, MAN, spline, tube, grid, rot, rbox, rivet
A3 = lambda *v: np.array(v, float)
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
mix = lambda a, b, k: a + (np.asarray(b, float) - a) * np.asarray(k)[..., None]
_lat = {}
def noise(P, f, seed=0):
    """smooth value noise, about -1..1. f = bumps per stud (number or one per axis)"""
    if seed not in _lat: _lat[seed] = np.random.RandomState(seed).uniform(-1, 1, (64, 64, 64)).astype(np.float32)
    L = _lat[seed]; Q = np.asarray(P, np.float32) * np.asarray(f, np.float32) + 31.7 + seed * 1.37; i = np.floor(Q).astype(np.int32); t = Q - i; t = t * t * (3 - 2 * t); i &= 63; j = (i + 1) & 63
    x, y, z = t[..., 0], t[..., 1], t[..., 2]; g = lambda a, b, c: L[a[..., 0], b[..., 1], c[..., 2]]
    return ((g(i, i, i) * (1 - x) + g(j, i, i) * x) * (1 - y) + (g(i, j, i) * (1 - x) + g(j, j, i) * x) * y) * (1 - z) + ((g(i, i, j) * (1 - x) + g(j, i, j) * x) * (1 - y) + (g(i, j, j) * (1 - x) + g(j, j, j) * x) * y) * z
def fbm(P, f, n=4, seed=0): return sum(noise(P, np.asarray(f, float) * 2 ** k, seed + k) * .5 ** k for k in range(n)) / 1.4
def ridge(P, f, n=3, seed=0): return sum((1 - np.abs(noise(P, np.asarray(f, float) * 2 ** k, seed + k)) * 2.2).clip(-1, 1) * .55 ** k for k in range(n)) / 1.6
class Field:
    """solid shape. add(d, box) joins softly, cut(d, box) carves"""
    def __init__(s, lo, hi, h):
        s.lo, s.h = np.array(lo, float), h; s.n = np.ceil((np.array(hi, float) - s.lo) / h).astype(int) + 1; s.d = np.full(s.n, 9., np.float32); s.ax = [(s.lo[k] + h * np.arange(s.n[k])).astype(np.float32) for k in range(3)]
    def box(s, lo, hi):
        a = np.clip(np.floor((np.array(lo) - s.lo) / s.h).astype(int), 0, s.n); b = np.clip(np.ceil((np.array(hi) - s.lo) / s.h).astype(int) + 1, 0, s.n)
        q = tuple(slice(x, max(x, y)) for x, y in zip(a, b)); return q, [s.ax[0][q[0]][:, None, None], s.ax[1][q[1]][None, :, None], s.ax[2][q[2]][None, None, :]]
    def _put(s, q, b, k, op):
        a = s.d[q]
        if op == "cut":
            h = np.clip(.5 - .5 * (a + b) / k, 0, 1) if k > 0 else None; s.d[q] = np.maximum(a, -b) if k <= 0 else a + (-b - a) * h + k * h * (1 - h)
        else:
            h = np.clip(.5 + .5 * (a - b) / k, 0, 1) if k > 0 else None; s.d[q] = np.minimum(a, b) if k <= 0 else a + (b - a) * h - k * h * (1 - h)
    def cap(s, a, b, r0, r1=None, k=.06, op="add"):
        a, b = np.array(a, float), np.array(b, float); r1 = r0 if r1 is None else r1; m = max(r0, r1) + max(k, 0) + .12; q, X = s.box(np.minimum(a, b) - m, np.maximum(a, b) + m); v = b - a; L = max(v @ v, 1e-9)
        t = np.clip(sum((X[i] - a[i]) * v[i] for i in range(3)) / L, 0, 1); d = np.sqrt(sum((X[i] - a[i] - t * v[i]) ** 2 for i in range(3))) - (r0 + (r1 - r0) * t); s._put(q, d.astype(np.float32), k, op); return s
    def path(s, K, r, k=.06, n=None, op="add"):
        K = np.asarray(K, float); n = n or max(6, len(K) * 5); C = spline(K, n) if len(K) > 2 else np.linspace(K[0], K[-1], n); r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, np.size(r)), np.atleast_1d(r).astype(float))
        # one distance for the whole path, so soft joints do not swell
        m = r.max() + max(k, 0) + .12; q, X = s.box(C.min(0) - m, C.max(0) + m); D = None
        for i in range(n - 1):
            v = C[i + 1] - C[i]; L = max(v @ v, 1e-9); t = np.clip(sum((X[j] - C[i, j]) * v[j] for j in range(3)) / L, 0, 1); d = np.sqrt(sum((X[j] - C[i, j] - t * v[j]) ** 2 for j in range(3))) - (r[i] + (r[i + 1] - r[i]) * t); D = d if D is None else np.minimum(D, d)
        s._put(q, D.astype(np.float32), k, op); return s
    def ell(s, c, r, k=.08, R=None, op="add"):
        c, r = np.array(c, float), np.array(r, float); m = r.max() + max(k, 0) + .12; q, X = s.box(c - m, c + m); Y = [X[i] - c[i] for i in range(3)]
        if R is not None: Y = [sum(R[j, i] * Y[j] for j in range(3)) for i in range(3)]
        k0 = np.sqrt(sum((Y[i] / r[i]) ** 2 for i in range(3))); k1 = np.sqrt(sum((Y[i] / r[i] ** 2) ** 2 for i in range(3))); s._put(q, (k0 * (k0 - 1) / np.maximum(k1, 1e-6)).astype(np.float32), k, op); return s
    def rbox(s, c, half, rad, k=.03, R=None, op="add"):
        c, b = np.array(c, float), np.array(half, float); m = np.linalg.norm(b) + max(k, 0) + .1; q, X = s.box(c - m, c + m); Y = [X[i] - c[i] for i in range(3)]
        if R is not None: Y = [sum(R[j, i] * Y[j] for j in range(3)) for i in range(3)]
        Q = [np.abs(Y[i]) - (b[i] - rad) for i in range(3)]; d = np.sqrt(sum(np.maximum(v, 0) ** 2 for v in Q)) + np.minimum(np.maximum(np.maximum(Q[0], Q[1]), Q[2]), 0) - rad; s._put(q, d.astype(np.float32), k, op); return s
    def fn(s, f, k=0., op="cut"):   # f(X, Y, Z) on the whole grid
        d = np.broadcast_to(f(s.ax[0][:, None, None], s.ax[1][None, :, None], s.ax[2][None, None, :]), tuple(s.n)).astype(np.float32); s._put((slice(None),) * 3, d, k, op); return s
    def copy(s): o = Field.__new__(Field); o.lo, o.h, o.n, o.ax, o.d = s.lo, s.h, s.n, s.ax, s.d.copy(); return o
    def at(s, P):
        Q = (np.asarray(P) - s.lo) / s.h; Q = np.clip(Q, 0, s.n - 1.001); i = Q.astype(int); t = Q - i; o = 0
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1): o = o + s.d[i[..., 0] + a, i[..., 1] + b, i[..., 2] + c] * (t[..., 0] if a else 1 - t[..., 0]) * (t[..., 1] if b else 1 - t[..., 1]) * (t[..., 2] if c else 1 - t[..., 2])
        return o
    def grad(s, P, e=None): e = e or s.h * 1.2; return nrm(np.stack([s.at(P + e * np.eye(3)[k]) - s.at(P - e * np.eye(3)[k]) for k in range(3)], -1))
    def snap(s, P, n=5):
        P = np.array(P, float)
        for _ in range(n): P = P - s.grad(P) * np.clip(s.at(P), -.08, .08)[..., None]
        return P
    def ao(s, P, N, D=(.05, .12, .26)): return np.prod([np.clip(s.at(P + N * d) / d * .5 + .5, 0, 1) ** w for d, w in zip(D, (.9, .8, .7))], 0)
    def low(s, tris):
        g = openvdb.FloatGrid(9.); g.copyFromArray(np.clip(s.d, -1, 1).astype(np.float32)); p, q = g.convertToQuads(isovalue=0.); p = p * s.h + s.lo
        me = bpy.data.meshes.new("t"); me.from_pydata(p.tolist(), [], q.tolist()); me.validate(); ob = bpy.data.objects.new("t", me); bpy.context.collection.objects.link(ob); m = ob.modifiers.new("t", "TRIANGULATE"); nt = 2 * len(q); m = ob.modifiers.new("d", "DECIMATE"); m.ratio = min(1, tris / nt)
        ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); ev.calc_loop_triangles(); P = np.empty(len(ev.vertices) * 3); ev.vertices.foreach_get("co", P); F = np.empty(len(ev.loop_triangles) * 3, int); ev.loop_triangles.foreach_get("vertices", F); bpy.data.objects.remove(ob)
        return P.reshape(-1, 3), F.reshape(-1, 3)
def unwrap(L, angle=60, margin=.002):
    """L = list of (P, F, weight). One picture for all of them -> list of uv per corner"""
    P = np.vstack([p * w for p, f, w in L]); o = np.cumsum([0] + [len(p) for p, _, _ in L]); F = np.vstack([f + o[i] for i, (_, f, _) in enumerate(L)]); P = P * 20 / np.ptp(P, 0).max()
    me = bpy.data.meshes.new("u"); me.from_pydata(P.tolist(), [], F.tolist()); ob = bpy.data.objects.new("u", me); bpy.context.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; ob.select_set(True); me.uv_layers.new(); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=np.radians(angle), island_margin=margin, area_weight=.3, scale_to_bounds=False); bpy.ops.object.mode_set(mode="OBJECT"); U = np.empty(len(me.loops) * 2); me.uv_layers.active.data.foreach_get("uv", U); U = U.reshape(-1, 3, 2); bpy.data.objects.remove(ob); U[..., 1] = 1 - U[..., 1]
    c = np.cumsum([0] + [len(f) for _, f, _ in L]); return [U[c[i]:c[i + 1]] for i in range(len(L))]
def weld(P, N, F, U):   # corner uvs -> vertices
    v = F.ravel(); u = U.reshape(-1, 2); key = np.c_[v, np.round(u * 16384)].astype(np.int64); _, i, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); return P[v[i]], N[v[i]], u[i], inv.reshape(-1, 3)
def tangents(P, N, U, F):
    a, b, c = F.T; d1, d2 = P[b] - P[a], P[c] - P[a]; u1, u2 = U[b] - U[a], U[c] - U[a]; det = u1[:, 0] * u2[:, 1] - u2[:, 0] * u1[:, 1]; r = np.sign(det) / np.maximum(abs(det), 1e-9); t = (d1 * u2[:, 1:] - d2 * u1[:, 1:]) * r[:, None]; bt = (d2 * u1[:, :1] - d1 * u2[:, :1]) * r[:, None]; T, B = np.zeros_like(P), np.zeros_like(P)
    for k in (a, b, c): np.add.at(T, k, t); np.add.at(B, k, bt)
    T = nrm(T - N * (T * N).sum(1, keepdims=True)); h = np.where((np.cross(N, T) * B).sum(1) < 0, -1., 1.); return T, h
FLIP = 1.   # which way the green channel points
def raster(U, F, W, H):
    """texel -> triangle and weights"""
    T = np.full((H, W), -1, np.int32); B = np.zeros((H, W, 3), np.float32); Q = U[F] * [W, H] - .5; lo = np.maximum(np.floor(Q.min(1)).astype(int) - 1, 0); hi = np.minimum(np.ceil(Q.max(1)).astype(int) + 2, [W, H])
    a, b, c = Q[:, 0], Q[:, 1], Q[:, 2]; D = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (c[:, 0] - a[:, 0]) * (b[:, 1] - a[:, 1])
    for i in range(len(F)):
        if abs(D[i]) < 1e-9: continue
        x = np.arange(lo[i, 0], hi[i, 0])[None]; y = np.arange(lo[i, 1], hi[i, 1])[:, None]
        w1 = ((x - a[i, 0]) * (c[i, 1] - a[i, 1]) - (c[i, 0] - a[i, 0]) * (y - a[i, 1])) / D[i]; w2 = ((b[i, 0] - a[i, 0]) * (y - a[i, 1]) - (x - a[i, 0]) * (b[i, 1] - a[i, 1])) / D[i]; w0 = 1 - w1 - w2
        s = slice(lo[i, 1], hi[i, 1]), slice(lo[i, 0], hi[i, 0]); m = (np.minimum(np.minimum(w0, w1), w2) >= -.02); T[s][m] = i; B[s][m] = np.dstack(np.broadcast_arrays(w0, w1, w2))[m]
    return T, B
def spread(I, M, n=6):
    """paint runs over the edges of its patch, so no seams show"""
    I = I.copy(); M = M.copy()
    for _ in range(n):
        S = np.zeros_like(I); C = np.zeros(M.shape)
        for d, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1)): m = np.roll(M, d, ax); S += np.roll(I, d, ax) * m[..., None]; C += m
        n1 = (~M) & (C > 0); I[n1] = S[n1] / C[n1][:, None]; M |= n1
    return I
class Group:
    """pieces that share one set of pictures"""
    def __init__(s, name, pre, W=1024, H=1024): s.name, s.pre, s.W, s.H, s.L = name, pre, W, H, []
    def add(s, n, fld, tris, look, w=1., mirror=None): P, F = fld.low(tris); P = fld.snap(P, 2); s.L.append((n, fld, P, F, look, w, mirror)); print("  ", n, len(F), "tris", flush=True)
    def finish(s, rough_k=4, metal=0.):
        UV = unwrap([(P, F, w) for _, _, P, F, _, w, _ in s.L]); W, H = s.W, s.H; C, N3, R = np.full((H, W, 3), 60.), np.tile([0, 0, 1.], (H, W, 1)), np.full((H, W, 1), .7); M = np.zeros((H, W), bool)
        for (n, fld, P0, F0, look, w, mir), U0 in zip(s.L, UV):
            N0 = fld.grad(P0); fa = np.cross(P0[F0[:, 1]] - P0[F0[:, 0]], P0[F0[:, 2]] - P0[F0[:, 0]]); bad = (fa * N0[F0].sum(1)).sum(1) < 0; F0 = F0.copy(); U0 = U0.copy(); F0[bad] = F0[bad][:, ::-1]; U0[bad] = U0[bad][:, ::-1]
            P, N, U, F = weld(P0, N0, F0, U0); T, h = tangents(P, N, U, F); I, B = raster(U, F, W, H); y, x = np.nonzero(I >= 0); f = F[I[y, x]]; b = B[y, x][..., None]; ip = lambda V: (V[f] * b).sum(1)
            p = ip(P); nn, tt = nrm(ip(N)), ip(T); tt = nrm(tt - nn * (tt * nn).sum(1, keepdims=True)); bb = np.cross(nn, tt) * h[f[:, 0]][:, None]
            q = fld.snap(p, 3); n2 = fld.grad(q); col, bump, ro = look(q, n2, fld); e = .004; g = np.stack([(look(q + e * np.eye(3)[k], n2, fld, True) - bump) / e for k in range(3)], -1); g -= n2 * (g * n2).sum(1, keepdims=True); n3 = nrm(n2 - g)
            C[y, x] = col; R[y, x, 0] = ro; N3[y, x] = nrm(np.stack([(n3 * tt).sum(1), -FLIP * (n3 * bb).sum(1), np.maximum((n3 * nn).sum(1), .15)], -1)); M[y, x] = True
            m = Mesh(); m.add(P, N, U, F); m.save(s.pre + n, s.name)
            if mir: m.mirror().save(s.pre + mir, s.name)
        C, N3, R = spread(C, M), spread(N3, M), spread(R, M); k = rough_k; r = R[:H // k * k, :W // k * k].reshape(H // k, k, W // k, k, 1).mean((1, 3)); g = lambda a: np.repeat(a * 255, 3, 2)
        png(C, f"{s.pre}{s.name}_c"); png((nrm(N3) * .5 + .5) * 255, f"{s.pre}{s.name}_n"); png(g(r), f"{s.pre}{s.name}_r"); png(g(np.full((32, 32, 1), metal)), f"{s.pre}{s.name}_m"); print(s.name, "used", round(M.mean() * 100), "% of the picture", flush=True)
def stitch(m, P, N, gap=.11, L=.13, r=.013, thread=True, seed=0, lift=.012):
    """black thread along the line P with normals N: short bars across it and a thin line in it"""
    P, N = np.asarray(P, float), nrm(np.asarray(N, float)); rs = np.random.RandomState(seed); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; ip = lambda V, q: np.stack([np.interp(q, s, V[:, k]) for k in range(3)], -1)
    if thread: tube(m, P + N * lift * .4, r * .75, 5, None, 1.)
    for q in np.arange(gap * .5, s[-1], gap):
        q = q + rs.uniform(-.15, .15) * gap; p, n = ip(P, q), nrm(ip(N, q)); t = nrm(ip(P, q + .02) - ip(P, q - .02)); c = np.cross(t, n); c = nrm(c + t * rs.uniform(-.25, .25)); l = L * rs.uniform(.8, 1.2) / 2; tube(m, [p - c * l - n * r, p - c * l * .85 + n * lift, p + n * (lift + r * .8), p + c * l * .85 + n * lift, p + c * l - n * r], [r * .5, r, r * 1.15, r, r * .5], 6, None, 1.)
def save_manifest(part):   # every script adds its own pieces
    import json; f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "ml_pieces.json"); d = json.load(open(f)) if os.path.exists(f) else {}; d[part] = MAN; json.dump(d, open(f, "w"), indent=0); v = lambda q: "V(%s)" % ",".join("%g" % x for x in q)
    al = {k: q for g in d.values() for k, q in g.items()}; open(os.path.join(os.path.dirname(f), "ml_manifest.luau"), "w").write("-- written by tools/ml_*.py: file, size, middle and surface of every piece\nlocal V = Vector3.new\nreturn {\n%s\n}\n" % "\n".join('\t%s = {%s, %s, "%s", "%s"},' % (k.split("_", 1)[1], v(q["size"]), v(q["c"]), q["mat"], k) for k, q in al.items())); print(part, {k.split("_", 1)[1]: q["tris"] for k, q in MAN.items()})
