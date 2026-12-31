"""His chained book, its paint and the furniture meshes of the library. blender -b --factory-startup -P s10_book.py -- <version> [tex,book,lib]
Book units: 1 = 1 stud at scale 1. It stands upright: width x, height y, the front cover looks to -z, the back (spine) is at x = -W/2. Closed size 6.4 x 9.4 x 1.9."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WHAT = a[1].split(",") if len(a) > 1 else ["tex", "book", "lib"]; pre = f"s10_{V}_"
W0, H0 = 6.4, 9.4
if "tex" in WHAT or "leather" in WHAT:
    W = H = 1024; n1, n2, n3 = fbm(W, H, 6, 6, 3), fbm(W, H, 70, 3, 5), fbm(W, H, 24, 4, 9); c = mix(A3(10, 52, 40), A3(20, 92, 66), np.clip(.45 + n1 * .8, 0, 1)); c = mix(c, A3(96, 132, 76), np.clip(n1 + n3 * .5 - .46, 0, .5)); c = mix(c, A3(5, 20, 17), np.clip(-n1 - .25, 0, .8)); crack = np.clip(1 - np.abs(n3) * 14, 0, 1) * (n1 > -.1); c *= (1 - crack * .55 + n2 * .12)[..., None]
    y, x = np.mgrid[0:H, 0:W] / H; b = np.minimum(np.minimum(x, 1 - x), np.minimum(y, 1 - y)); g = np.exp(-((b - .085) / .006) ** 2) + np.exp(-((b - .105) / .003) ** 2); wear = np.clip(.75 + n3 * .9, 0, 1); q = np.clip(g * wear, 0, 1); c = mix(c, A3(222, 168, 72), q * .9); r = np.clip(.62 + n2 * .1 - q * .22, .2, 1); pics(pre, "leather", c, n2 * .5 - crack * 1.6 + n3 * .5 - q, r, q * .6, 2.2)
    W = H = 512; n1, n2 = fbm(W, H, 7, 5, 13), fbm(W, H, 60, 3, 15); c = mix(A3(58, 56, 58), A3(34, 32, 34), np.clip(.5 + n1, 0, 1)); rust = np.clip(n1 * 1.3 + n2 * .6 - .12, 0, .85); c = mix(c, A3(112, 62, 34), rust); pics(pre, "iron", c, n2 + n1 * .5, np.clip(.46 + rust * .4 + n2 * .1, 0, 1), .85 - rust * .7, 2.); c = mix(A3(222, 164, 70), A3(150, 100, 40), np.clip(.45 + n1, 0, 1)); c = mix(c, A3(64, 92, 76), np.clip(n1 + n2 * .5 - .42, 0, .5)); pics(pre, "brass", c, n2 * .7, np.clip(.36 + n1 * .2, 0, 1), .9, 1.6)
if "tex" in WHAT:
    # one page: old paper with lines of back-to-front looking ink scribble; and the empty page with a drawn frame
    W, H = 1024, 1536; c, h = paper(W, H, 51, 26); y, x = np.mgrid[0:H, 0:W]; e = np.minimum(np.minimum(x, W - x), np.minimum(y, H - y)) / W; c = mix(c, BROWN * .8, np.clip(.75 - e * 16 + fbm(W, H, 20, 4, 5), 0, .8)); base = c.copy(); r = np.full((H, W), .86); rs = np.random.RandomState(4); ink = np.zeros((H, W))
    def pen(P, w):
        for p, q in zip(P[:-1], P[1:]):
            n = max(2, int(np.hypot(*(q - p)) * 1.2)); X = np.linspace(p[0], q[0], n); Y = np.linspace(p[1], q[1], n); k = int(np.ceil(w)) + 1
            for dy in range(-k, k + 1):
                for dx in range(-k, k + 1): i = np.clip((Y + dy).astype(int), 0, H - 1), np.clip((X + dx).astype(int), 0, W - 1); ink[i] = np.maximum(ink[i], np.clip(w + .6 - np.hypot(dx, dy), 0, 1))
    for row in range(26):
        xx = 120.; yy = 150 + row * 48
        while xx < W - 150:
            for _ in range(rs.randint(2, 8)): t = np.linspace(0, 1, 7); sh = rs.randint(0, 4); L = rs.uniform(12, 20); up = rs.choice([10, 13, 24]); Q = [np.c_[xx + L * t, yy - up * np.sin(t * np.pi)], np.c_[xx + L / 2 + L / 2 * np.cos(t * 6.3), yy - 7 + 8 * np.sin(t * 6.3)], np.c_[xx + 3 + 0 * t, yy - up * 1.2 * t], np.c_[xx + L * t, yy - 7 + 8 * np.sin(t * 9)]][sh]; pen(Q, 1.5); xx += L + 2
            xx += rs.uniform(16, 26)
            if xx > W - 200: break
    c = mix(base, INK, ink * .82); splat(c, r, 12, 26, W, H, .012, .9); pics(pre, "page", c, h, r, 0, 1.4)
    ink[:] = 0
    for k, m in enumerate((90, 112)):
        for q in range(3): j = lambda p: p + rs.uniform(-3, 3, p.shape); t = np.linspace(0, 1, 30)[:, None]; [pen(j(np.array(p, float) * (1 - t) + np.array(o, float) * t), 2.4 - k) for p, o in (((m, m), (W - m, m)), ((W - m, m), (W - m, H - m)), ((W - m, H - m), (m, H - m)), ((m, H - m), (m, m)))]
    c = mix(base, INK, ink * .9); r = np.full((H, W), .86); pics(pre, "blank", c, h, r, 0, 1.4)
def box(fm, lo, hi, uv, skip=(), jit=None):
    lo, hi = np.array(lo, float), np.array(hi, float)
    for k in range(3):
        i, j = (k + 1) % 3, (k + 2) % 3
        for s in (0, 1):
            if (k, s) in skip: continue
            P = np.zeros((4, 3)); P[:, k] = (lo, hi)[s][k]; P[:, i] = [lo[i], hi[i], hi[i], lo[i]]; P[:, j] = [lo[j], lo[j], hi[j], hi[j]]; o = np.zeros(3); o[k] = s * 2 - 1; fm.quad(*P, uv(P, k), o)
def bev(fm, c, size, b, uv, R=np.eye(3)):
    h = np.array(size, float) / 2; P = [np.array([sx * (h[0] - (b if k != 0 else 0)), sy * (h[1] - (b if k != 1 else 0)), sz * (h[2] - (b if k != 2 else 0))]) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1) for k in range(3)]; hull(fm, np.array(P) @ np.asarray(R).T + np.array(c, float), uv)
tri = lambda sc: (lambda T, n: (lambda ax: np.stack([np.take_along_axis(T, np.where(ax == 0, 2, 0)[:, None, None].repeat(3, 1), 2)[..., 0] / sc + .37, np.take_along_axis(T, np.where(ax == 1, 2, 1)[:, None, None].repeat(3, 1), 2)[..., 0] / sc + .61], -1))(np.abs(n).argmax(1)))
def smooth(m, name, mat): m.save(name, mat)
if "book" in WHAT:
    # cover: a thick leather board, rounded and dented at the edges. x 0..W0 from the hinge outward, y centred, z 0 (outside, looks to -z) .. .28
    for nm, z0 in (("cover", 0),):
        m = Mesh(); rbox(m, (W0, H0, .30), .09, .8, np.eye(3), (W0 / 2, 0, .15), 1., 3); P, N, U, F = m.all(); d = .035 * wob(P[:, 0] * .5, P[:, 1] * .5, 2.); edge = np.minimum(np.minimum(P[:, 0], W0 - P[:, 0]), H0 / 2 - np.abs(P[:, 1])); P = P + N * d[:, None] * (edge < .3)[:, None]; U = np.c_[P[:, 0] / W0, .5 - P[:, 1] / H0]; o = Mesh(); o.add(P, N, U, F); o.save(pre + nm, "leather")
    m = Mesh(); t = np.linspace(-np.pi / 2, np.pi / 2, 13); Y = np.linspace(-H0 / 2, H0 / 2, 40); rib = .10 * sum(np.exp(-((Y - y) / .16) ** 2) for y in (-3.6, -1.9, 1.9, 3.6)); G = np.array([[(-np.cos(q) * (.42 + r), y, 1.03 + np.sin(q) * (1.05 + r * .5)) for q in t] for y, r in zip(Y, rib)]); du, dv = np.gradient(G, axis=1), np.gradient(G, axis=0); N = nrm(np.cross(du, dv)); N *= np.sign((N * [-1, 0, 0]).sum(-1).mean()); U = np.dstack(np.meshgrid(np.linspace(.2, .8, 13), np.linspace(.02, .98, 40))); m.add(G.reshape(-1, 3), N.reshape(-1, 3), U.reshape(-1, 2), grid(13, 40)); G2 = G * [.75, 1, 1] + [.03, 0, 0]; m.add(G2.reshape(-1, 3), -N.reshape(-1, 3), U.reshape(-1, 2), grid(13, 40)); m.save(pre + "spine", "leather")
    # pages: a thick block with wavy edges, the top page is a picture side (front, -z)
    for nm, z0, z1, sd in (("block", .34, 1.72, 1), ("thin", .30, .46, 2)):
        B = FM(); rs = np.random.RandomState(sd); n = 14 if nm == "block" else 3; zs = np.linspace(z0, z1, n + 1); q = [(W0 - .42 - .07 * rs.rand(), H0 / 2 - .32 - .05 * rs.rand()) for _ in range(n)]
        for i in range(n):
            x1, y1 = q[i]; fr = i == 0
            box(B, (.06, -y1, zs[i]), (x1, y1, zs[i + 1]), lambda P, k: np.c_[P[:, 0] / W0, .5 - P[:, 1] / H0] if k == 2 else np.c_[.04 + .9 * (P[:, 1] + 5) / 10, .012 + .02 * (P[:, 2] - z0)] if k == 0 else np.c_[P[:, 0] / W0 * .9 + .05, .012 + .02 * (P[:, 2] - z0)], ((0, 0),))
        B.save(pre + nm, "page")
    # one loose page, bent; flat mesh, both sides. x 0..5.9 from the hinge
    for nm, mat in (("leaf", "page"), ("frame", "blank")):
        w, hh = W0 - .5, H0 / 2 - .36; S = FM(); L = torn([(0, -hh), (w, -hh), (w, hh), (0, hh)], .030, .16, 7, notch=.02); sheet(S, L, [], lambda x, y: -.10 * np.sin(np.clip(x / w, 0, 1) * np.pi) + .015 * wob(x * .4, y * .4), .015, lambda P: np.c_[P[:, 0] / w, .5 - P[:, 1] / (2 * hh)], None or (lambda n: np.full((n, 2), .02)), 8, .55); S.save(pre + nm, mat)
    # brass: corner cap (for +x +y, others by turning), clasp plate, studs
    C = FM(); Z = lambda P: np.c_[P[:, 0] * .3 + .3, P[:, 1] * .3 + .3]; sheet(C, torn([(0, 0), (-1.5, 0), (-1.18, -.36), (-.62, -.44), (-.44, -.62), (-.36, -1.18), (0, -1.5)], .006, .12, 11), [], lambda x, y: 0 * x, .06, Z, lambda n: np.full((n, 2), .3), 12, .3); [hull(C, [(x + r * np.cos(t), y + r * np.sin(t), z) for t in np.linspace(0, 6.28, 9) for r, z in ((.13, 0), (.08, -.09))], tri(3)) for x, y in ((-.24, -.24), (-1.12, -.18), (-.18, -1.12))]
    box(C, (-.02, -1.5, 0), (.06, .06, .36), lambda P, k: np.c_[P[:, 1] * .3 + .5, P[:, 2] * .3 + .5]); box(C, (-1.5, -.02, 0), (.06, .06, .36), lambda P, k: np.c_[P[:, 0] * .3 + .5, P[:, 2] * .3 + .5]); C.save(pre + "corner", "brass")
    # chain link (long side y), padlock
    m = Mesh(); t = np.linspace(0, 2 * np.pi, 25); C = np.c_[np.sin(t) * .24 , np.cos(t) * .24 + np.sign(np.cos(t)) * .16 * np.minimum(1, np.abs(np.cos(t)) * 5), t * 0]; tube(m, C, .085, 9, (0, 0, 0), 1.2, closed=False); m.save(pre + "link", "iron")
    K = FM(); bev(K, (0, 0, 0), (1.25, 1.15, .46), .12, tri(3)); bev(K, (0, -.02, -.25), (.95, .85, .08), .03, tri(3)); hull(K, [(.13 * np.cos(q), .13 * np.sin(q) + .05, z) for q in np.linspace(0, 6.28, 11) for z in (-.29, -.30)], lambda T, n: np.full((len(T), 3, 2), .5)); K.save(pre + "lock", "iron"); m = Mesh(); q = np.linspace(0, np.pi, 15); tube(m, np.r_[[[.36, .4, 0]], np.c_[np.cos(q) * .36, .75 + np.sin(q) * .42, q * 0], [[-.36, .4, 0]]], .10, 9, (0, .6, 0), 1.2); m.save(pre + "bow", "iron")
manifest("book_" + "_".join(w for w in WHAT if w != "tex")) if MAN else None
if "book" in WHAT:
    I = np.eye(3); it = [("cover", rot("y", 150), (0, 0, 0), 1), ("spine", I, (0, 0, 0), 1), ("block", I, (0, 0, 0), 1), ("frame", rot("y", 0), (.05, 0, .27), 1), ("cover", rot("y", 180) @ np.diag([-1., 1, 1]) if False else I, (0, 0, 1.76), 1), ("leaf", rot("y", 60), (.05, 0, .2), 1), ("lock", I, (3.1, 1.6, -.1), 1), ("bow", I, (3.1, 1.6, -.1), 1)]
    for sx, sy in ((1, 1), (1, -1)): it.append(("corner", np.diag([1., sy, 1]), (W0, sy * H0 / 2, 1.72), 1))
    for y in (-1.6, 1.6): it += [("link", rot("z", 90) @ rot("y", 90 * (i % 2)) @ I, (.3 + i * .46, y, .10), 1) for i in range(14)]
    look(os.path.join(R0, "peek", "book.png"), it, (0, 40, 180), 800)
