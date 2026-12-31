"""Ink things of "Backwards": letters, shark, wolf, rat, piranha, star, jaw, wave, splash. blender -b --factory-startup -P s10_ink.py -- <version> [tex,letters,animals]
Everything looks to -z. Letters: height 1, middle at 0. Picture "inky": v 0-.80 wet ink (u 0 = back, .5 = belly, paler), .82-.89 white, .91-.96 black."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WHAT = a[1].split(",") if len(a) > 1 else ["tex", "letters", "animals"]; pre = f"s10_{V}_"; I3 = np.eye(3)
WH, BK = [.5, .855], [.5, .935]
if "tex" in WHAT:
    W = H = 1024; y, x = np.mgrid[0:H, 0:W] / H; n1, n2, n3 = fbm(W, H, 6, 5, 401), noise(W, H, 150, 403, 7) + .6 * noise(W, H, 300, 405, 12), fbm(W, H, 30, 4, 407); d = np.abs(x - .5) + n1 * .06 + n2 * .02
    c = mix(A3(13, 13, 18), A3(50, 54, 72), np.clip(.24 + n2 * .42 + n1 * .5, 0, 1)); bel = 1 - sm(d, .13, .20); c = mix(c, mix(A3(120, 116, 112), A3(188, 178, 158), np.clip(.5 + n2 * .5, 0, 1)), bel * .92); st = sm(n2 + n1 * .5, .72, .82) * (1 - bel); c = mix(c, A3(150, 156, 176), st * .55); r = np.clip(.20 + n3 * .06 + st * .3 + bel * .3, .08, 1)
    w = (y > .82) & (y < .89); c = np.where(w[..., None], A3(244, 240, 226), c); k = y >= .90; c = np.where(k[..., None], A3(5, 5, 7), c); r = np.where(w, .35, np.where(k, .1, r)); pics(pre, "inky", c, n2 * .5 + n3 * .4 - (w | k) * 0, r, 0, 1.4)
def save_s(F, name, mat="inky", ang=50):
    """like FM.save, but round shapes get soft shading"""
    T, U, N = np.vstack(F.T), np.vstack(F.U), np.vstack(F.N); P = T.reshape(-1, 3); n = np.repeat(N, 3, 0); ar = np.repeat(np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1), 3); _, ix = np.unique(np.round(P * 500).astype(int), axis=0, return_inverse=True); ix = ix.ravel(); o = np.argsort(ix); s = np.r_[0, np.flatnonzero(np.diff(ix[o])) + 1, len(o)]; R = n.copy(); co = np.cos(np.radians(ang))
    for i, j in zip(s[:-1], s[1:]): q = o[i:j]; m = n[q] @ n[q].T > co; R[q] = nrm((m[..., None] * n[q][None] * ar[q][None, :, None]).sum(1) + 1e-9)
    m = Mesh(); m.add(P, R, U.reshape(-1, 2), np.arange(len(P)).reshape(-1, 3)); m.save(name, mat)
def loft(F, S, n=16, R=I3, t=(0, 0, 0), u=lambda q: q, v=(.02, .78), cap=True):
    """S = rows (z, y, rx, ry): an oval at every z"""
    S = np.asarray(S, float); A_ = np.linspace(0, 2 * np.pi, n + 1); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(S[:, :2], axis=0), axis=1))]; L = L / max(L[-1], 1e-6); G = np.array([[R @ A3(np.sin(q) * s[2], s[1] + np.cos(q) * s[3], s[0]) + np.array(t) for q in A_] for s in S]); C = np.array([R @ A3(0, s[1], s[0]) + np.array(t) for s in S])
    for i in range(len(S) - 1):
        for j in range(n):
            q = [G[i, j], G[i, j + 1], G[i + 1, j + 1], G[i + 1, j]]; vv = [v[0] + (v[1] - v[0]) * L[k] for k in (i, i + 1)]; o = np.mean(q, 0) - (C[i] + C[i + 1]) / 2; F.quad(*q, [[u(j / n), vv[0]], [u((j + 1) / n), vv[0]], [u((j + 1) / n), vv[1]], [u(j / n), vv[1]]], o)
    if cap:
        for i, k in ((0, 1), (len(S) - 1, len(S) - 2)):
            for j in range(n): F.tris([[C[i], G[i, j], G[i, j + 1]]], [[[u((j + .5) / n), v[0] if i == 0 else v[1]]] * 3], C[i] - C[k])
def cone(F, p, d, l, w, uv=WH, n=5, bend=(0, 0, 0)):
    p, d = np.asarray(p, float), nrm(np.asarray(d, float)); e = nrm(np.cross(d, A3(.3, .9, .2))); f = np.cross(d, e); m = p + d * l * .55 + np.array(bend) * l * .3; tip = p + d * l + np.array(bend) * l
    r0 = [p + (e * np.cos(q) + f * np.sin(q)) * w for q in np.linspace(0, 2 * np.pi, n + 1)]; r1 = [m + (e * np.cos(q) + f * np.sin(q)) * w * .55 for q in np.linspace(0, 2 * np.pi, n + 1)]; U = uv if np.ndim(uv[0]) else [uv] * 4
    for i in range(n): o = (r0[i] + r0[i + 1]) / 2 - p; F.quad(r0[i], r0[i + 1], r1[i + 1], r1[i], [U[0], U[1], U[2], U[3]], o + d * .01); F.tris([[r1[i], r1[i + 1], tip]], [[U[3], U[2], U[2]]], o + d * .01)
def ball(F, p, r, uv, n=8, sq=(1, 1, 1)): loft(F, [(p[2] + np.sin(q) * r * sq[2], p[1], max(1e-3, np.cos(q) * r * sq[0]), max(1e-3, np.cos(q) * r * sq[1])) for q in np.linspace(-np.pi / 2, np.pi / 2, 6)], n, t=(p[0], 0, 0), u=lambda q: uv[0], v=(uv[1], uv[1] + .001), cap=False)
def fin(F, L, th, axis, at=(0, 0, 0), R=I3, uu=.05):
    """flat fin with a thick middle: outline L in 2D; axis = which way it is thin"""
    L = np.asarray(L, float); c = L.mean(0); n = len(L); E = {"x": lambda q, h: A3(h, q[1], q[0]), "y": lambda q, h: A3(q[0], h, q[1])}[axis]
    for s in (-1, 1):
        for i in range(n): p, q = L[i], L[(i + 1) % n]; F.tris([[R @ E(c, s * th) + np.array(at), R @ E(p, s * .02) + np.array(at), R @ E(q, s * .02) + np.array(at)]], [[[uu, .3], [uu + .1, .6], [uu + .15, .7]]], R @ E((0, 0), s))
def fur(F, S, rs, n, l, w, t=(0, 0, 0), R=I3, back=A3(0, -.15, 1), up=.45, lo=0, hi=2 * np.pi):
    """tufts of wet fur over a loft"""
    S = np.asarray(S, float)
    for _ in range(n): k = rs.uniform(0, len(S) - 1.001); i = int(k); s = S[i] * (1 - k + i) + S[i + 1] * (k - i); q = rs.uniform(lo, hi); o = A3(np.sin(q), np.cos(q), 0); p = A3(o[0] * s[2] * .9, s[1] + o[1] * s[3] * .9, s[0]); z = rs.uniform(.7, 1.25); u0 = rs.uniform(.04, .30); v0 = rs.uniform(.05, .6); cone(F, R @ p + np.array(t), R @ nrm(back + o * up), l * z, w * z, [[u0, v0], [u0 + .03, v0], [u0 + .03, v0 + .1], [u0, v0 + .1]], 4, R @ (back * .25 - o * .12))
if "letters" in WHAT:
    fo = bpy.data.fonts.load(r"C:\Windows\Fonts\ROCKEB.TTF")
    for ch in "SHARKPINWOLFTDC":
        for nm, off, ex, bv in (("lt", 0, .13, .035), ("lo", .052, .035, .0)):
            cu = bpy.data.curves.new("t", "FONT"); cu.body = ch; cu.font = fo; cu.size = 1.42; cu.extrude = ex; cu.offset = off; cu.bevel_depth = bv; cu.bevel_resolution = 2; cu.resolution_u = 7; cu.align_x = "CENTER"; ob = bpy.data.objects.new("t", cu); bpy.context.scene.collection.objects.link(ob); dg = bpy.context.evaluated_depsgraph_get(); dg.update(); me = ob.evaluated_get(dg).to_mesh(); me.calc_loop_triangles(); P = np.array([v.co[:] for v in me.vertices]); F_ = np.array([t.vertices[:] for t in me.loop_triangles]); N = np.array([t.normal[:] for t in me.loop_triangles])
            if nm == "lt": lo, hi = P.min(0), P.max(0); mid = (lo + hi) / 2; sc = 1 / 1.0
            P = (P - mid) * [-1, 1, -1]; N = N * [-1, 1, -1]; F = FM(); T = P[F_]; F.tris(T, np.dstack([T[..., 0] * .2 + .25, T[..., 1] * .3 + .4]), N)
            if nm == "lt":      # ink runs down from the lower edges
                rs = np.random.RandomState(ord(ch)); b = P[P[:, 1] < P[:, 1].min() + .10]; low = P[:, 1].min()
                for x0 in rs.choice(np.linspace(b[:, 0].min() + .06, b[:, 0].max() - .06, 9), 4, False):
                    if np.abs(b[:, 0] - x0).min() > .05: continue
                    l, r_ = rs.uniform(.08, .30), rs.uniform(.022, .040); ring = lambda rr, yy: [(x0 + rr * np.cos(w), yy, rr * np.sin(w) - .02) for w in np.linspace(0, 6.28, 8)[:-1]]; uv = lambda T, n_: np.full((len(T), 3, 2), .3); hull(F, ring(r_ * 2, low + .05) + ring(r_ * .6, low - l), uv); hull(F, ring(r_ * .5, low - l + .02) + ring(r_ * 1.35, low - l - .05) + ring(r_ * 1.2, low - l - .08) + [(x0, low - l - .105, -.02)], uv)
            save_s(F, pre + nm + ch, "inky", 35); bpy.data.objects.remove(ob)
if "animals" in WHAT:
    rs = np.random.RandomState(11); up = lambda q: .5 - abs(q - .5) if False else q
    # shark, 13 long. Front half (its joint at z 0), jaw, tail half
    F = FM(); S = [(-6.3, .52, .05, .05), (-6.15, .50, .34, .26), (-5.6, .52, .78, .46), (-4.8, .50, 1.15, .70), (-3.9, .36, 1.42, 1.10), (-2.8, .10, 1.62, 1.55), (-1.4, .0, 1.62, 1.70), (0, .0, 1.42, 1.56), (.8, .02, 1.22, 1.36)]; loft(F, S, 20)
    fin(F, [(-1.7, 1.3), (-.5, 2.3), (.55, 3.55), (.75, 3.35), (.5, 2.2), (.75, 1.2)], .16, "x")
    for s in (-1, 1):
        fin(F, [(1.1 * s, -2.4), (2.7 * s, -1.2), (4.1 * s, .7), (3.6 * s, .75), (2.3 * s, .15), (1.1 * s, -.5)], .14, "y", (0, -.55, 0), rot("z", s * -.30)); ball(F, (s * 1.14, .78, -4.55), .30, WH); ball(F, (s * 1.30, .80, -4.74), .14, BK)
        cone(F, (s * .72, 1.30, -4.3), (s * .5, -.32, -.9), .85, .13, [.05, .3]) # angry brow
        for k in range(4): cone(F, (s * (1.52 - .02 * k), .55, -2.5 + k * .30), (s * .10, -1, .22), 1.15 - k * .1, .06, BK, 4)
    n = 22; an = np.linspace(-1.35, 1.35, n)
    for k, q in enumerate(an): p = A3(np.sin(q) * 1.10, -.08 - .10 * np.cos(q), -3.6 - np.cos(q) * 1.75); cone(F, p, (np.sin(q) * .12, -1, -.10), .62 + .22 * (k % 2), .15)
    M_ = FM(); loft(M_, [(-5.2, -.14, .92, .06), (-4.3, -.12, 1.14, .07), (-3.0, -.10, 1.20, .07)], 14, u=lambda q: .5, v=(.93, .94)); F.join(M_); save_s(F, pre + "sharkF")
    F = FM(); J = [(-2.35, .02, .05, .05), (-2.2, .0, .56, .20), (-1.6, -.05, .94, .32), (-.8, -.10, 1.16, .46), (.2, -.15, 1.20, .60), (.9, -.10, .9, .5)]; loft(F, J, 16, u=lambda q: .35 + .3 * q)
    for k, q in enumerate(np.linspace(-1.3, 1.3, 18)): cone(F, (np.sin(q) * .92, .14, -.35 - np.cos(q) * 1.72), (np.sin(q) * .18, 1, -.05), .56 + .2 * (k % 2), .13)
    save_s(F, pre + "sharkJ")
    F = FM(); loft(F, [(-.8, .02, 1.20, 1.34), (0, .0, 1.30, 1.46), (1.4, .05, .98, 1.14), (2.8, .10, .60, .76), (4.2, .12, .30, .42), (5.0, .14, .16, .36)], 18); fin(F, [(4.3, .15), (5.4, 1.2), (6.7, 3.0), (6.9, 2.7), (5.9, .9), (5.7, .2), (6.1, -.5), (6.6, -1.6), (6.3, -1.75), (5.2, -.8), (4.4, -.05)], .13, "x"); fin(F, [(1.9, .9), (2.6, 1.6), (2.95, 1.6), (2.9, .7)], .07, "x"); save_s(F, pre + "sharkT")
    # wolf, higher than Dad: 7.4 at the shoulder
    dk = lambda q: .02 + .30 * abs(2 * (q if q < .5 else 1 - q))
    F = FM(); S = [(-3.9, .30, .9, 1.0), (-3.2, .25, 1.55, 1.75), (-1.9, .20, 1.75, 2.0), (-.2, .25, 1.45, 1.62), (1.6, .30, 1.32, 1.42), (3.0, .22, 1.42, 1.55), (3.9, .05, .95, 1.1)]; loft(F, S, 16, u=dk); fur(F, S, rs, 230, 1.25, .23); fur(F, S[:4], rs, 60, 1.8, .30, up=.75, lo=-.8, hi=.8); save_s(F, pre + "wolfB")
    F = FM(); S = [(-2.7, 1.75, .86, .95), (-1.8, 1.35, 1.10, 1.22), (-.6, .55, 1.40, 1.55), (.6, .0, 1.5, 1.65)]; loft(F, S, 14, u=dk); fur(F, S, rs, 130, 1.45, .27, back=A3(0, -.55, .8), up=.7); save_s(F, pre + "wolfN")
    F = FM(); S = [(-3.6, -.18, .30, .26), (-3.45, -.14, .46, .42), (-2.7, -.05, .56, .52), (-1.9, .08, .66, .66), (-1.3, .36, 1.02, .92), (-.5, .42, 1.20, 1.06), (.5, .30, 1.08, 1.0), (1.0, .2, .7, .7)]; loft(F, S, 16, u=dk); ball(F, (0, .06, -3.58), .27, BK, sq=(1.2, .9, .8))
    for s in (-1, 1):
        cone(F, (s * .72, 1.05, -.1), (s * .30, 1, .22), 1.55, .48, [.1, .3], 6); cone(F, (s * .75, 1.10, -.30), (s * .30, 1, .15), 1.05, .24, [.62, .5], 5); ball(F, (s * .66, .62, -1.42), .25, WH, sq=(1.1, .72, .7)); ball(F, (s * .67, .60, -1.60), .10, BK); cone(F, (s * 1.02, 1.0, -1.35), (-s * .75, -.38, -.35), .85, .12, [.05, .3])
        for k in range(6): cone(F, (s * (.38 + .035 * k), -.42 + .02 * k, -3.3 + k * .34), (s * .05, -1, 0), .30 + (.52 if k == 1 else .10 * (k % 2)), .09)
    fur(F, S[4:], rs, 70, .95, .20, up=.5); save_s(F, pre + "wolfH")
    F = FM(); loft(F, [(-2.95, -.02, .25, .10), (-2.7, -.05, .40, .18), (-1.6, -.10, .50, .24), (-.3, -.12, .74, .34), (.4, -.05, .7, .4)], 12, u=dk)
    for s in (-1, 1):
        for k in range(5): cone(F, (s * (.30 + .04 * k), .08, -2.72 + k * .36), (s * .05, 1, 0), .28 + (.46 if k == 0 else .08 * (k % 2)), .085)
    fin(F, [(-.26, -2.5), (.26, -2.5), (.34, -.6), (-.34, -.6)], .06, "y", (0, .14, 0), uu=.40); save_s(F, pre + "wolfJ")
    D = rot("x", np.pi / 2) if False else np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)   # z of the loft runs down: (x, y, z) -> (x, -z, y)
    F = FM(); S = [(-.5, 0, .75, .95), (.4, 0, .85, 1.05), (1.6, .1, .60, .74), (2.9, .0, .42, .46), (3.3, 0, .38, .40)]; loft(F, S, 12, D, u=dk); fur(F, S[:4], rs, 60, .95, .19, R=D, back=A3(0, .35, 1)); save_s(F, pre + "wolfU")
    F = FM(); S = [(-.3, 0, .40, .44), (1.0, .0, .34, .36), (2.4, .0, .30, .32), (2.9, .0, .36, .40)]; loft(F, S, 12, D, u=dk); fur(F, S[:3], rs, 26, .6, .13, R=D, back=A3(0, .2, 1)); loft(F, [(-.95, -3.02, .42, .24), (-.75, -2.98, .56, .34), (.0, -2.9, .56, .42), (.4, -2.95, .4, .3)], 12, u=dk)
    for x in (-.36, -.12, .12, .36): cone(F, (x, -3.06, -.85), (0, -.35, -1), .42, .10, BK)
    save_s(F, pre + "wolfL"); F = FM(); S = [(0, 0, .35, .35), (1.3, .1, .62, .62), (2.8, .0, .60, .60), (4.2, -.2, .1, .1)]; loft(F, S, 12, u=dk); fur(F, S, rs, 80, 1.2, .24, up=.4); save_s(F, pre + "wolfT")
    # rat: one piece, 2.4 long with tail
    F = FM(); loft(F, [(-1.0, .22, .04, .04), (-.95, .23, .10, .09), (-.72, .30, .20, .19), (-.45, .36, .27, .28), (-.1, .38, .33, .36), (.35, .36, .36, .40), (.65, .28, .24, .28), (.8, .22, .06, .08)], 10, u=lambda q: dk(q))
    for s in (-1, 1): ball(F, (s * .19, .60, -.52), .15, [.1, .3], 6, (1, 1, .4)); ball(F, (s * .165, .40, -.76), .065, WH, 6); cone(F, (s * .06, .16, -.90), (0, -1, -.1), .16, .04, WH, 4); [cone(F, (s * .2, .16, z), (s * .3, -.4, -1), .32, .08, [.1, .2], 4) for z in (-.35, .45)]
    q = np.linspace(0, 1, 9); C = np.c_[.22 * np.sin(q * 5), .22 - .14 * q, .75 + q * 1.5]
    for i in range(8): r0, r1 = .07 * (1 - q[i]) + .012, .07 * (1 - q[i + 1]) + .012; [F.quad(C[i] + A3(np.cos(e0), np.sin(e0), 0) * r0, C[i] + A3(np.cos(e1), np.sin(e1), 0) * r0, C[i + 1] + A3(np.cos(e1), np.sin(e1), 0) * r1, C[i + 1] + A3(np.cos(e0), np.sin(e0), 0) * r1, [[.1, .2]] * 4, A3(np.cos((e0 + e1) / 2), np.sin((e0 + e1) / 2), 0)) for e0, e1 in zip(np.linspace(0, 6.283, 6)[:-1], np.linspace(0, 6.283, 6)[1:])]
    save_s(F, pre + "rat")
    # piranha, 1.9 long: big under jaw
    F = FM(); loft(F, [(-.82, .02, .05, .10), (-.70, .05, .20, .34), (-.35, .06, .30, .60), (.1, .04, .30, .68), (.5, .02, .20, .44), (.75, .0, .10, .20)], 12); loft(F, [(-1.0, -.30, .06, .04), (-.92, -.32, .20, .10), (-.55, -.36, .27, .20), (-.2, -.34, .2, .2)], 10, u=lambda q: .4); fin(F, [(.65, .0), (1.25, .55), (1.05, 0), (1.25, -.55)], .05, "x"); fin(F, [(-.1, .62), (.2, 1.0), (.5, .85), (.4, .45)], .04, "x"); fin(F, [(-.05, -.6), (.3, -.95), (.4, -.45)], .04, "x")
    for s in (-1, 1): ball(F, (s * .25, .24, -.52), .13, WH, 8); ball(F, (s * .32, .24, -.57), .06, BK, 6); [cone(F, (s * (.05 + .07 * k), -.26, -.95 + k * .12), (0, 1, 0), .24, .05, WH, 4) for k in range(4)]; [cone(F, (s * (.06 + .06 * k), -.10, -.80 + k * .11), (0, -1, -.1), .20, .045, WH, 4) for k in range(4)]
    save_s(F, pre + "fish")
    # star with five round points, radius 1
    F = FM(); O = [A3(np.sin(k * np.pi / 5), np.cos(k * np.pi / 5), 0) * (1 if k % 2 == 0 else .47) for k in range(10)]
    for z in (-.30, .30):
        for k in range(10): F.tris([[(0, 0, z), O[k] + [0, 0, z * .12], O[(k + 1) % 10] + [0, 0, z * .12]]], [[[.5, .85]] * 3], (0, 0, z))
    for k in range(10): p, q = O[k], O[(k + 1) % 10]; F.quad(p + [0, 0, -.036], q + [0, 0, -.036], q + [0, 0, .036], p + [0, 0, .036], [[.5, .85]] * 4, p + q)
    save_s(F, pre + "star", "inky", 10)
    # one jaw: half circle that stands up, opening to -x ... teeth look to -x. Foot at y 0, height 9.6
    F = FM(); R_, n = 4.8, 26; q = np.linspace(-1.42, 1.42, n)
    for i in range(n - 1):
        pr = [(-.45, -.55), (.55, -.70), (.75, 0), (.55, .70), (-.45, .55)]; f = lambda t, p: A3(np.cos(t) * (R_ * .72 + p[0]), R_ + np.sin(t) * (R_ + p[0] * .9), p[1] * 1.1)
        for j in range(5): a_, b_ = pr[j], pr[(j + 1) % 5]; F.quad(f(q[i], a_), f(q[i], b_), f(q[i + 1], b_), f(q[i + 1], a_), [[.05 + .05 * j, i / n * .75], [.1 + .05 * j, i / n * .75], [.1 + .05 * j, (i + 1) / n * .75], [.05 + .05 * j, (i + 1) / n * .75]], A3(np.cos(q[i]) * (a_[0] + b_[0]), np.sin(q[i]) * (a_[0] + b_[0]), (a_[1] + b_[1]) * 1.5))
    for k, t in enumerate(np.linspace(-1.12, 1.12, 11)): p = A3(np.cos(t) * (R_ * .72 - .42), R_ + np.sin(t) * (R_ - .4), 0); cone(F, p, (-1, -np.sin(t) * .5, 0), 1.9 + .8 * (k % 2) + .5 * np.cos(t), .40, WH if False else [[.62, .1], [.62, .1], [.56, .6], [.56, .6]], 6); [ball(F, (np.cos(t) * (R_ * .72 + .1), R_ + np.sin(t) * (R_ + .1), z), .17, [.7, .4], 6) for z in (-.70, .70)]
    save_s(F, pre + "jaw")
    # the wave that curls forward (-z) with teeth on its lip; 10 wide, 7 high
    F = FM(); q = np.linspace(0, 1, 16); zc = np.interp(q, [0, .25, .55, .78, .92, 1], [3.6, 2.2, 1.5, .3, -1.7, -2.6]); yc = np.interp(q, [0, .25, .55, .78, .92, 1], [0, 1.6, 4.4, 6.4, 6.5, 5.6]); X = np.linspace(-5, 5, 19); g = lambda i, j, s: A3(X[j], yc[i] * (1 + .10 * np.sin(X[j] * 1.7) + .05 * np.sin(X[j] * 4.1)) * (1 - .05 * (abs(X[j]) / 5) ** 3 * 5), zc[i] + .25 * np.sin(X[j] * 2.3 + i * .4)) + A3(0, .0, s * (1.1 * (1 - q[i]) + .12))
    for i in range(15):
        for j in range(18):
            for s in (0, 1): F.quad(g(i, j, s), g(i, j + 1, s), g(i + 1, j + 1, s), g(i + 1, j, s), [[.05 + j * .014, q[i] * .7], [.06 + j * .014, q[i] * .7], [.06 + j * .014, q[i + 1] * .7], [.05 + j * .014, q[i + 1] * .7]], A3(0, zc[i + 1] - zc[i], -(yc[i + 1] - yc[i])) * (-1 if s else 1) if False else (A3(0, .3, 1) if s else A3(0, -.3, -1)) if i < 11 else (A3(0, 1, .2) if s else A3(0, -1, -.2)))
    for i in range(15):
        for j, o in ((0, -1), (18, 1)): F.quad(g(i, j, 0), g(i + 1, j, 0), g(i + 1, j, 1), g(i, j, 1), [[.1, .3]] * 4, (o, 0, 0))
    for j in range(1, 18): cone(F, g(15, j, .4) + [0, .1, 0], (0, -1, -.25), 1.15 + .7 * (j % 2), .22); cone(F, g(6, j, 0) + [0, 0, .05], (0, .45, -1), .7 + .5 * ((j + 1) % 2), .20)
    save_s(F, pre + "wave")
    # crown of a splash, radius about 1, and a flat puddle with a wild edge
    for v in range(2):
        F = FM(); r2 = np.random.RandomState(50 + v)
        for k in range(17): t = k / 17 * 6.283 + r2.uniform(-.1, .1); o = A3(np.sin(t), 0, np.cos(t)); l = r2.uniform(.45, 1.25); cone(F, o * .52, o * .55 + [0, 1, 0], l, .17, [.1, .3], 6, o * .22); ball(F, tuple(o * (.62 + .62 * l) + A3(0, .93 * l, 0)), r2.uniform(.05, .11), [.1, .3], 6)
        save_s(F, pre + f"crown{v}"); F = FM(); t = np.linspace(0, 6.283, 41)[:-1]; r_ = .62 + .16 * np.sin(t * 3 + v) + .10 * np.sin(t * 7 + v * 2) + r2.uniform(-.06, .16, 40); O = np.c_[np.sin(t) * r_, t * 0, np.cos(t) * r_]
        for k in range(40): p, q_ = O[k], O[(k + 1) % 40]; F.tris([[(0, .05, 0), p * .86 + [0, .045, 0], q_ * .86 + [0, .045, 0]]], [[[.1, .3]] * 3], (0, 1, 0)); F.quad(p * .86 + [0, .045, 0], q_ * .86 + [0, .045, 0], q_, p, [[.1, .3]] * 4, A3(p[0], .6, p[2]))
        save_s(F, pre + f"pud{v}")
if "extra" in WHAT:
    F = FM(); cone(F, (0, 0, 0), (0, 1, 0), 1, .19, [[.1, .1], [.2, .1], [.2, .6], [.1, .6]], 7, (0, 0, -.10)); save_s(F, pre + "spike")
if MAN: manifest("ink_" + "_".join(w for w in WHAT if w != "tex"))
