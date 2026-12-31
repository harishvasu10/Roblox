"""Paper-folding kit for Short 10: flat facets, torn sheets with holes, painted textures. Runs inside Blender (numpy, bpy, mathutils).
Every file it writes is called s10_<version>_<piece>, so nothing of the other Shorts is ever touched. A changed piece needs a new version letter."""
import os, sys, json, shutil, numpy as np, bpy, bmesh
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lm_lib
from lm_lib import Mesh, nrm, png, MAN, spline, tube, grid, rot, rbox, rivet, OUT
R0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); SAFE = os.path.join(R0, "assets", "bubbleboy")
A3 = lambda *v: np.array(v, float)
def sm(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, k): return np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * np.asarray(k)[..., None]
def wob(x, y, s=0.): return (np.sin(7.3 * x + 3.1 * y + s) + np.sin(-4.1 * x + 8.7 * y + 2.1 * s) + .6 * np.sin(13.7 * x - 11.2 * y + 3.3 * s)) / 2.6
class FM:
    """soup of flat triangles, each with its own picture coordinates"""
    def __init__(s): s.T, s.U, s.N = [], [], []
    def tris(s, T, U, out=None):
        T = np.asarray(T, float).reshape(-1, 3, 3); U = np.asarray(U, float).reshape(-1, 3, 2); n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); ok = np.linalg.norm(n, axis=1) > 1e-9; T, U, n = T[ok], U[ok], n[ok]
        if out is not None: o = np.asarray(out, float); o = np.broadcast_to(o, (len(ok), 3))[ok]; f = (n * o).sum(1) < 0; n[f] *= -1
        s.T.append(T); s.U.append(U); s.N.append(nrm(n)); return s
    def quad(s, a, b, c, d, U, out=None): return s.tris([[a, b, c], [a, c, d]], [[U[0], U[1], U[2]], [U[0], U[2], U[3]]], None if out is None else np.tile(out, (2, 1)))
    def join(s, o, R=np.eye(3), t=(0, 0, 0)):
        for T, U, N in zip(o.T, o.U, o.N): s.T.append(T @ R.T + np.array(t)); s.U.append(U); s.N.append(N @ R.T)
        return s
    def mirror(s): o = FM(); k = A3(-1, 1, 1); o.T = [t * k for t in s.T]; o.U = list(s.U); o.N = [n * k for n in s.N]; return o
    def n(s): return sum(len(t) for t in s.T)
    def save(s, name, mat):
        T, U, N = np.vstack(s.T), np.vstack(s.U), np.vstack(s.N); m = Mesh(); m.add(T.reshape(-1, 3), np.repeat(N, 3, 0), U.reshape(-1, 2), np.arange(len(T) * 3).reshape(-1, 3)); m.save(name, mat)
def hull(fm, P, uv):
    """tightest folded skin round the points. uv(corners, normals) -> picture coordinates"""
    b = bmesh.new(); [b.verts.new(p) for p in np.asarray(P, float).tolist()]; r = bmesh.ops.convex_hull(b, input=b.verts); T = np.array([[v.co[:] for v in f.verts][:3] for f in b.faces]); b.free(); c = np.asarray(P, float).mean(0); n = nrm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])); o = T.mean(1) - c; fm.tris(T, uv(T, n), o)
def torn(L, amp=.02, step=.07, seed=0, closed=True, notch=.0):
    """line of points cut into small steps, pushed in and out like torn paper"""
    L = np.asarray(L, float); Q = np.vstack([L, L[:1]]) if closed else L; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; n = max(4, int(s[-1] / step)); q = np.linspace(0, s[-1], n + 1)[:-1] if closed else np.linspace(0, s[-1], n + 1)
    P = np.stack([np.interp(q, s, Q[:, k]) for k in (0, 1)], -1); rs = np.random.RandomState(seed); t = np.roll(P, -1, 0) - np.roll(P, 1, 0)
    if not closed: t[0], t[-1] = P[1] - P[0], P[-1] - P[-2]
    N = nrm(np.c_[t[:, 1], -t[:, 0]]); m = len(P); d = rs.uniform(-1, 1, m) * .5 + np.interp(np.arange(m), np.arange(0, m + 4, 4), rs.uniform(-1, 1, len(np.arange(0, m + 4, 4))))
    if notch: k = rs.rand(m) < notch; d[k] -= 2.2
    return P + N * d[:, None] * amp * (1 if closed else np.minimum(1, np.minimum(np.arange(m), m - 1 - np.arange(m)) / 2)[:, None])
def inside(P, L):
    x, y = P[:, 0], P[:, 1]; r = np.zeros(len(P), bool); a, b = L, np.roll(L, -1, 0)
    for (x0, y0), (x1, y1) in zip(a, b):
        if y0 == y1: continue
        c = (y0 > y) != (y1 > y); r ^= c & (x < (x1 - x0) * (y - y0) / (y1 - y0) + x0)
    return r
def dist(P, L):
    a, b = L, np.roll(L, -1, 0); d = np.full(len(P), 9.)
    for p, q in zip(a, b): v = q - p; t = np.clip(((P - p) @ v) / max(v @ v, 1e-12), 0, 1); d = np.minimum(d, np.linalg.norm(P - p - t[:, None] * v, axis=1))
    return d
def flat(outline, holes=(), cell=.24, seed=0):
    """triangles that fill the outline and leave the holes free"""
    rs = np.random.RandomState(seed); L = [np.asarray(outline)] + [np.asarray(h) for h in holes]; lo, hi = L[0].min(0), L[0].max(0); x, y = np.meshgrid(np.arange(lo[0], hi[0], cell), np.arange(lo[1], hi[1], cell)); G = np.c_[x.ravel(), y.ravel()] + rs.uniform(-.32, .32, (x.size, 2)) * cell
    k = inside(G, L[0]) & (dist(G, L[0]) > cell * .35)
    for h in L[1:]: k &= ~inside(G, h) & (dist(G, h) > cell * .35)
    V, E = [], []
    for l in L: o = len(V); V += l.tolist(); n = len(l); E += [(o + i, o + (i + 1) % n) for i in range(n)]
    V += G[k].tolist(); P, _, F, *_ = delaunay_2d_cdt([Vector(v) for v in V], E, [], 0, 1e-6); P = np.array([p[:] for p in P]); F = np.array([f for f in F if len(f) == 3]); c = P[F].mean(1); k = inside(c, L[0])
    for h in L[1:]: k &= ~inside(c, h)
    return P, F[k], L
def sheet(fm, outline, holes=(), z=lambda x, y: x * 0, th=.04, uv=None, rim=None, seed=0, cell=.24, back=True):
    """one sheet of paper standing in the x-y plane, front looks to -z"""
    P, F, L = flat(outline, holes, cell, seed); zz = z(P[:, 0], P[:, 1]); V = np.c_[P, zz]; U = uv(P); fm.tris(V[F], U[F], (0, 0, -1))
    if back: W = V + [0, 0, th]; fm.tris(W[F], U[F], (0, 0, 1))
    for l in L:
        a = np.c_[l, z(l[:, 0], l[:, 1])]; b = np.roll(a, -1, 0); t = b - a; o = np.c_[t[:, 1], -t[:, 0], t[:, 0] * 0]; m = l.mean(0); i = L.index if False else None
        s = 1 if ((l * np.roll(l, -1, 0)[:, ::-1] * [1, -1]).sum()) > 0 else -1; s = s if l is L[0] else -s; r = rim or (lambda n: np.c_[np.linspace(.02, .98, n), np.full(n, .5)]); R = r(len(l)); q = np.roll(R, -1, 0); q[-1] = R[-1]; e = [0, .004]
        fm.tris(np.stack([a, b, b + [0, 0, th]], 1), np.stack([R, q, q + e], 1), o * s); fm.tris(np.stack([a, b + [0, 0, th], a + [0, 0, th]], 1), np.stack([R, q + e, R + e], 1), o * s)
# ---------------------------------------------------------------- paint
def noise(W, H, f, seed=0, fy=None):
    """soft noise picture, about -1..1; f bumps across the width"""
    fy = fy or max(1, int(f * H / W)); g = np.random.RandomState(seed).uniform(-1, 1, (fy + 2, int(f) + 2)); x, y = np.arange(W) / W * f, np.arange(H) / H * fy; i, j = x.astype(int), y.astype(int); u, v = x - i, y - j; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); a = g[j][:, i] * (1 - u) + g[j][:, i + 1] * u; b = g[j + 1][:, i] * (1 - u) + g[j + 1][:, i + 1] * u; return a * (1 - v)[:, None] + b * v[:, None]
def fbm(W, H, f, n=5, seed=0): return sum(noise(W, H, min(int(f * 2 ** k), W // 2), seed + k * 7) * .55 ** k for k in range(n)) / 1.6
def bumps(h, k=2.): gx, gy = np.gradient(h, axis=1), np.gradient(h, axis=0); return nrm(np.dstack([-gx * k, gy * k, np.ones_like(h)]))
CREAM, OLD, BROWN, INK = A3(222, 208, 178), A3(190, 168, 128), A3(112, 84, 52), A3(17, 16, 18)
def paper(W, H, seed=0, crease=26):
    """old thick paper: colour and height"""
    a, b = fbm(W, H, 5, 6, seed), fbm(W, H, 40, 4, seed + 50); c = mix(CREAM, OLD, np.clip(.32 + a * .75, 0, 1)); c = mix(c, BROWN, np.clip(a * 1.5 - .62, 0, .6)); c *= (1 + b * .07)[..., None]; h = b * .35 + fbm(W, H, 120, 2, seed + 90) * .25; rs = np.random.RandomState(seed); y, x = np.mgrid[0:H, 0:W]
    for _ in range(crease):   # only the pixels near each crease are touched, so this is quick
        t = rs.uniform(0, np.pi); p = rs.uniform(0, 1, 2) * [W, H]; l = rs.uniform(.08, .4) * W; q, d = np.meshgrid(np.arange(-l, l, .6), np.arange(-4, 4.1, .6)); X = np.round(p[0] + q * np.cos(t) + d * np.sin(t)).astype(int); Y = np.round(p[1] + q * np.sin(t) - d * np.cos(t)).astype(int); k = (X >= 0) & (X < W) & (Y >= 0) & (Y < H); m = np.zeros(0); X, Y, m = X[k], Y[k], np.exp(-(d[k] / 1.6) ** 2); h[Y, X] += m * rs.choice([-1, 1]) * 1.2; c[Y, X] *= (1 - m * .24)[:, None]
    return c, h
def splat(c, r, seed, n, W, H, big=.02, k=.95):
    """drops and runs of ink over a picture. r = roughness picture, gets wet and shiny"""
    rs = np.random.RandomState(seed); m = np.zeros((H, W))
    for _ in range(n):
        x, y = rs.uniform(0, W), rs.uniform(0, H); q = big * W * rs.uniform(.08, 1) ** 2; x0, x1, y0, y1 = [int(v) for v in (max(0, x - 3 * q - 2), min(W, x + 3 * q + 3), max(0, y - 3 * q - 2), min(H, y + 3 * q + 3))]; Y, X = np.mgrid[y0:y1, x0:x1]; a = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y) / (q * (1 + .16 * np.sin(a * 2 + x) + .10 * np.sin(a * 3 + y) + .06 * np.sin(a * 7 + x * y)) + .5); m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], 1 - sm(d, .8, 1.15))
    c[:H, :W] = mix(c[:H, :W], INK, m * k); r[:H, :W] = r[:H, :W] * (1 - m * .6)
def pics(pre, name, c, h, r, metal=0., bump=2., half=True):
    H, W = h.shape; png(c, f"{pre}{name}_c"); png((bumps(h, bump) * .5 + .5) * 255, f"{pre}{name}_n"); q = r.reshape(H // 4, 4, W // 4, 4).mean((1, 3)) * 255; png(np.repeat(q[..., None], 3, 2), f"{pre}{name}_r"); m = np.broadcast_to(np.asarray(metal, float), (H, W)).reshape(H // 4, 4, W // 4, 4).mean((1, 3)) * 255 if np.ndim(metal) else np.full((32, 32), metal * 255.); png(np.repeat(m[..., None], 3, 2), f"{pre}{name}_m"); print("  picture", pre + name, flush=True)
def newest():
    """picture set -> newest file name. _sets in the manifest"""
    d = {}
    for n in sorted(os.listdir(OUT)):
        if n.startswith("s10_") and n.endswith("_c.png"): p = n[:-6]; d[p.split("_", 2)[2]] = p
    return d
def manifest(part):
    """adds the pieces of this run to src/s10_manifest.luau and keeps a safety copy of every file"""
    f = os.path.join(R0, "src", "s10_pieces.json"); d = json.load(open(f)) if os.path.exists(f) else {}; d[part] = MAN; json.dump(d, open(f, "w"), indent=0); v = lambda q: "V(%s)" % ",".join("%g" % x for x in q); al = {k: q for g in d.values() for k, q in g.items()}
    open(os.path.join(R0, "src", "s10_manifest.luau"), "w").write("-- written by tools/s10_*.py: size, middle, picture set and file of every piece\nlocal V = Vector3.new\nlocal P = {\n%s\n}\n%s\n%s\nreturn P\n" % ("\n".join('\t%s = {%s, %s, "%s", "%s"},' % (k.split("_", 2)[2], v(q["size"]), v(q["c"]), q["mat"], k) for k, q in al.items()), "P._sets = {" + ", ".join('%s = "%s"' % (m, p) for m, p in sorted(newest().items())) + "}", "P._views = {" + ", ".join('%s = "%s"' % (n[:-4].split("_view_")[1], n) for n in sorted(os.listdir(OUT)) if n.startswith("s10_") and "_view_" in n) + "}"))
    for n in os.listdir(OUT):
        if n.startswith("s10_"):
            a, b = os.path.join(OUT, n), os.path.join(SAFE, n)
            if not os.path.exists(b) or os.path.getmtime(a) > os.path.getmtime(b): shutil.copy2(a, b)
    print(part, {k.split("_", 2)[2]: q["tris"] for k, q in MAN.items()})
# ---------------------------------------------------------------- quick look without Studio
def look(png_out, items, yaws=(0,), size=900, pitch=.1, bg=.42):
    """items = [(piece file name, R 3x3, t 3, scale 3)]"""
    import struct; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; al = {k: q for g in json.load(open(os.path.join(R0, "src", "s10_pieces.json"))).values() for k, q in g.items()}; al.update(MAN); by = {k.split("_", 2)[2]: k for k in al}; PT = []; ME = {}
    for n, R, t, s in items:
        k = by[n]; q = al[k]
        if n not in ME:
            b = open(os.path.join(OUT, k + ".mesh"), "rb").read(); i = b.index(b"\n") + 1; _, _, _, nv, nf = struct.unpack("<HBBII", b[i:i + 12]); i += 12; v = np.frombuffer(b, np.dtype([("p", "<f4", 3), ("n", "<f4", 3), ("u", "<f4", 2), ("t", "i1", 4), ("c", "u1", 4)]), nv, i); f = np.frombuffer(b, "<u4", nf * 3, i + nv * 40).reshape(-1, 3); me = bpy.data.meshes.new(n); P = v["p"] + np.array(q["c"]); me.from_pydata(P.tolist(), [], f.tolist()); uv = me.uv_layers.new(); u = v["u"][f.ravel()]; uv.data.foreach_set("uv", np.c_[u[:, 0], 1 - u[:, 1]].astype(np.float32).ravel()); mt = bpy.data.materials.get(q["mat"])
            if not mt:
                mt = bpy.data.materials.new(q["mat"]); mt.use_nodes = True; bs = mt.node_tree.nodes["Principled BSDF"]; pf = os.path.join(OUT, "_".join(k.split("_")[:2]) + "_" + q["mat"] + "_c.png"); cand = [x for x in os.listdir(OUT) if x.startswith("s10_") and x.endswith("_" + q["mat"] + "_c.png")]; pf = pf if os.path.exists(pf) else os.path.join(OUT, sorted(cand)[-1]) if cand else None
                if pf: tx = mt.node_tree.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(pf); mt.node_tree.links.new(tx.outputs[0], bs.inputs["Base Color"])
                else: bs.inputs["Base Color"].default_value = (.01, .01, .012, 1)
                bs.inputs["Roughness"].default_value = .7; mt.use_backface_culling = True
            me.materials.append(mt); ME[n] = (me, P)
        me, P = ME[n]; M = np.asarray(R, float) * np.asarray(s, float); o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); C = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]]); M4 = np.eye(4); M4[:3, :3] = C @ M; M4[:3, 3] = C @ np.asarray(t, float); o.matrix_world = [list(map(float, r)) for r in M4.T] if False else __import__("mathutils").Matrix(M4.tolist()); PT.append((P @ (C @ M).T + C @ np.asarray(t, float))[:: max(1, len(P) // 400)])
    PT = np.vstack(PT); lo, hi = PT.min(0), PT.max(0); c = Vector((lo + hi) / 2); sc.render.engine = "CYCLES"; sc.cycles.samples = 10; sc.cycles.use_denoising = True; sc.cycles.device = "CPU"; sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (bg, bg, bg * 1.02, 1); sc.world.node_tree.nodes["Background"].inputs[1].default_value = .8; sc.view_settings.view_transform = "Standard"
    l = bpy.data.objects.new("l", bpy.data.lights.new("l", "SUN")); l.data.energy = 2.6; l.data.angle = .2; l.rotation_euler = (.9, .25, .55); sc.collection.objects.link(l); cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = "ORTHO"; w = max(hi[0] - lo[0], hi[1] - lo[1]); hh = hi[2] - lo[2]; asp = min(1.6, max(.5, w / hh)); sc.render.resolution_x, sc.render.resolution_y = int(size * asp), size; cam.data.ortho_scale = max(hh, w / asp) * 1.06 * max(1, asp); IM = []
    for y in yaws:   # we look at his face (from -z in the model = +y here)
        r = np.radians(y); d = Vector((-np.sin(r), np.cos(r), pitch)).normalized(); cam.location = c + d * 60; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = png_out + f".{int(y)}.png"; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(sc.render.filepath); a = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(a); IM.append(a.reshape(im.size[1], im.size[0], 4)); os.remove(sc.render.filepath)
    A = np.hstack(IM); o = bpy.data.images.new("o", A.shape[1], A.shape[0]); o.pixels.foreach_set(A.ravel()); o.filepath_raw = png_out; o.file_format = "PNG"; o.save(); print("look", png_out)
