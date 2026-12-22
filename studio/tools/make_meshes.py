"""Our own realistic trees, bushes and car as Roblox .mesh files (local only)."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy")
def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def add(a, b, k=1): return (a[0]+b[0]*k, a[1]+b[1]*k, a[2]+b[2]*k)
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def norm(a): l = math.sqrt(sum(x*x for x in a)) or 1; return (a[0]/l, a[1]/l, a[2]/l)
class Mesh:
    def __init__(s): s.f = []
    def tri(s, a, b, c): s.f.append((a, b, c))
    def quad(s, P, N, U):
        s.tri(*[(P[i], N[i], U[i]) for i in (0, 1, 2)]); s.tri(*[(P[i], N[i], U[i]) for i in (0, 2, 3)])
    def flat(s, P, uv=(.5, .5), out=None):
        n = norm(cross(sub(P[1], P[0]), sub(P[2], P[0])))
        if out and sum(x*y for x, y in zip(n, out)) < 0: P = P[::-1]; n = (-n[0], -n[1], -n[2])
        for i in range(1, len(P)-1): s.tri(*[(P[k], n, uv) for k in (0, i, i+1)])
    def save(s, name):
        v = "".join("[%.4f,%.4f,%.4f][%.3f,%.3f,%.3f][%.4f,%.4f,0]" % (*p, *n, u[0], 1-u[1]) for t in s.f for p, n, u in t)
        open(os.path.join(OUT, name), "w", newline="\n").write("version 1.01\n%d\n%s" % (len(s.f), v)); print(name, len(s.f), "tris")
# atlas: left half bark, right half 4x8 leaf cells
def atlas(name, greens, seed):
    random.seed(seed); S = 512; im = Image.effect_noise((64, 16), 90).resize((256, 512), Image.BICUBIC).convert("L"); im2 = Image.effect_noise((256, 128), 60).resize((256, 512)).convert("L")
    bark = Image.blend(im, im2, .4); bark = Image.merge("RGB", [bark.point(lambda v, c=c: int(c * (.45 + .75 * v / 255))) for c in (112, 88, 66)])
    A = Image.new("RGB", (S, S)); A.paste(bark, (0, 0)); d = ImageDraw.Draw(A)
    for r in range(8):
        for c in range(4):
            g = random.choice(greens); k = random.uniform(.72, 1.22); x, y = 256 + c * 64, r * 64
            for i in range(64): d.line([(x, y+i), (x+63, y+i)], fill=tuple(int(min(255, q * k * (.8 + .4 * i / 63))) for q in g))
            d.line([(x+32, y), (x+32, y+63)], fill=tuple(int(min(255, q * k * 1.25)) for q in g), width=4)
    A.save(os.path.join(OUT, name))
def leaf(m, p, n, size, rnd):
    t = norm(cross(n, (rnd.random()-.5, rnd.random()-.5, rnd.random()-.5))); b = cross(n, t); c, r = rnd.randrange(4), rnd.randrange(8)
    u0, v0, w = .5 + c * .125 + .01, r * .125 + .01, .105; w2 = size * .36
    P = [add(p, b, -size/2), add(add(p, t, w2), b, size*.02), add(p, b, size/2), add(add(p, t, -w2), b, size*.02)]
    m.quad(P, [m.n] * 4, [(u0+w/2, v0), (u0+w, v0+w/2), (u0+w/2, v0+w), (u0, v0+w/2)])
def limb(m, a, b, r0, r1, seg=9):
    ax = norm(sub(b, a)); t = norm(cross(ax, (.3, .1, 1))); q = cross(ax, t); L = math.dist(a, b)
    for i in range(seg):
        A = [2*math.pi*k/seg for k in (i, i+1)]; N = [add(tuple(x*math.cos(z) for x in t), q, math.sin(z)) for z in A]
        P = [add(a, N[0], r0), add(b, N[0], r1), add(b, N[1], r1), add(a, N[1], r0)]
        U = [(.5*i/seg, 0), (.5*i/seg, min(1, L/12)), (.5*(i+1)/seg, min(1, L/12)), (.5*(i+1)/seg, 0)]
        n = cross(sub(P[1], P[0]), sub(P[2], P[0]))
        if sum(x*y for x, y in zip(n, N[0])) < 0: P, U, N2 = P[::-1], U[::-1], [N[1], N[1], N[0], N[0]]
        else: N2 = [N[0], N[0], N[1], N[1]]
        m.quad(P, N2, U)
def cluster(m, c, r, count, size, rnd):
    for _ in range(count):
        d = norm((rnd.gauss(0, 1), rnd.gauss(.15, 1), rnd.gauss(0, 1))); k = rnd.uniform(.72, 1.04)
        p = (c[0]+d[0]*r[0]*k, c[1]+d[1]*r[1]*k, c[2]+d[2]*r[2]*k); m.n = norm(add(d, (0, .35, 0)))
        leaf(m, p, norm(add(d, (rnd.gauss(0, .35), rnd.gauss(0, .35), rnd.gauss(0, .35)))), size * rnd.uniform(.75, 1.25), rnd)
def tree(name, seed, H=13, R=7.5, n=8800):
    rnd = random.Random(seed); m = Mesh(); top = (rnd.uniform(-.6, .6), H, rnd.uniform(-.6, .6)); limb(m, (0, -.4, 0), (0, 1.2, 0), 1.5, 1.0); limb(m, (0, 1.2, 0), top, 1.0, .55)
    C = [((0, H+5.5, 0), (R*.62, R*.55, R*.62))]
    for i in range(8):
        a = i / 8 * 2 * math.pi + rnd.uniform(-.3, .3); rr = R * rnd.uniform(.55, .78); y = H + rnd.uniform(-1.2, 4.0); c = (math.cos(a)*rr, y, math.sin(a)*rr); q = R * rnd.uniform(.40, .52); C.append((c, (q, q*.8, q)))
        limb(m, (0, H*rnd.uniform(.55, .85), 0), c, .42, .12, 6)
    for c, r in C: cluster(m, c, r, n // len(C), .92, rnd)
    m.save(name)
def bush(name, seed, n=1700, box=False):
    rnd = random.Random(seed); m = Mesh()
    for i in range(6): a = i * 1.05; cluster(m, (math.cos(a)*.9, 1.1 + rnd.random()*.5, math.sin(a)*.9), (1.25, 1.15, 1.25), n // 6, .42, rnd)
    m.save(name)
atlas("leaf_green.png", [(74, 112, 44), (88, 128, 50), (60, 96, 40), (104, 138, 58)], 3); atlas("leaf_dark.png", [(48, 86, 44), (58, 98, 48), (70, 108, 52)], 4)
atlas("leaf_pink.png", [(70, 112, 48), (82, 124, 54), (226, 120, 158), (240, 170, 190), (66, 104, 46)], 5)
for i in range(3): tree(f"tree{i}.mesh", 10+i, H=[13, 11, 14][i], R=[7.5, 6.8, 6.6][i])
bush("bush.mesh", 5)
# ---- car: smooth lofted body along z (front = -z). each station: z, belt height, bottom, half width
body, glass = Mesh(), Mesh()
Z = [-8.3, -8.1, -7.4, -5.5, -3.2, 0, 3.2, 5.6, 7.4, 8.1, 8.3]; top = [2.1, 2.55, 2.85, 3.1, 3.35, 3.5, 3.55, 3.5, 3.35, 3.0, 2.4]; hw = [2.5, 2.9, 3.15, 3.25, 3.3, 3.32, 3.3, 3.25, 3.1, 2.9, 2.6]
def ring(z, t, w):
    pts = [(-w*.86, .95), (-w, 1.25), (-w*1.01, 2.0), (-w*.985, t-.35), (-w*.9, t-.05), (-w*.55, t+.06), (0, t+.1)]; pts += [(-x, y) for x, y in pts[-2::-1]]; return [(x, y, z) for x, y in pts]
def loft(m, R, uv=(.5, .5)):
    V = {}
    def nrm(i, j):
        a = R[max(0, i-1)][j]; b = R[min(len(R)-1, i+1)][j]; c = R[i][max(0, j-1)]; d = R[i][min(len(R[0])-1, j+1)]
        n = norm(cross(sub(d, c), sub(b, a))); o = (R[i][j][0], R[i][j][1]-1.6, 0); return n if sum(x*y for x, y in zip(n, o)) >= 0 else tuple(-x for x in n)
    for i in range(len(R)-1):
        for j in range(len(R[0])-1):
            P = [R[i][j], R[i][j+1], R[i+1][j+1], R[i+1][j]]; N = [nrm(i, j), nrm(i, j+1), nrm(i+1, j+1), nrm(i+1, j)]
            g = cross(sub(P[1], P[0]), sub(P[2], P[0]))
            if sum(x*y for x, y in zip(g, N[0])) < 0: P, N = P[::-1], N[::-1]
            m.quad(P, N, [uv]*4)
R = [ring(*q) for q in zip(Z, top, hw)]; loft(body, R); body.flat(R[0], out=(0, 0, -1)); body.flat(R[-1], out=(0, 0, 1))
def cab(z, y, w): return [(-w*1.06, 3.3, z), (-w, y-.25, z), (-w*.85, y, z), (0, y+.08, z), (w*.85, y, z), (w, y-.25, z), (w*1.06, 3.3, z)]
G = [cab(-3.7, 3.35, 2.8), cab(-1.3, 5.05, 2.5), cab(0, 5.3, 2.5), cab(2.6, 5.25, 2.5), cab(5.9, 3.6, 2.75)]; loft(glass, G)
roof = [[(x*1.01, y+.05, z) for x, y, z in r[1:6]] for r in (cab(-1.2, 5.06, 2.5), cab(0, 5.3, 2.5), cab(2.7, 5.25, 2.5))]; loft(body, roof)
for sx in (-1, 1):
    for z0, z1, y0, y1 in ((-3.7, -1.2, 3.3, 5.0), (.75, 1.1, 3.3, 5.05), (5.9, 2.7, 3.45, 5.1)): # pillars
        P = [(sx*2.98, y0, z0-.14), (sx*2.98, y0, z0+.2), (sx*2.56, y1, z1+.2), (sx*2.56, y1, z1-.14)]; body.flat(P, out=(sx, .1, 0))
body.save("car_body.mesh"); glass.save("car_glass.mesh")
