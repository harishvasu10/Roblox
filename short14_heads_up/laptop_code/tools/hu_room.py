"""Classroom of "Heads Up, Seven Up". python eh_build.py hu_room.py <version letter> tex,body
Writes hu_<v>_<piece>.mesh and pictures wood, dark, lino, wall, ceil, board; src/HURoom.luau lists the pieces (KT.mesh names R_<piece>).
Studs. Floor = y 0, front of every piece looks to -z (towards the board wall). W = wood, M = steel, P = painted, plain colour given in Luau."""
import sys, os, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WHAT = a[1]; pre = f"hu_{V}_"; I3 = np.eye(3); RY = rot("y", 90)
SAFE = os.path.join(R0, "assets", "bubbleboy")
def mirror(c): c = np.concatenate([c, c[:, ::-1]], 1); return np.concatenate([c, c[::-1]], 0)   # repeats without a seam
if WHAT == "tex":
    def wood(n, lo, hi, seed):
        w = h = 512; rs = np.random.RandomState(seed); y, x = np.mgrid[0:h, 0:w]; wav = noise(w, h, 2, seed + 1, 2) * 26 + noise(w, h, 5, seed + 2, 4) * 7; g = np.zeros((h, w))
        for f, k in ((14, .45), (37, .34), (90, .24), (170, .16)): g += np.interp((x + wav) / w * f % f, np.arange(f + 1), rs.uniform(-1, 1, f + 1)) * k
        pore = sm(noise(w, h, 150, seed + 5, 14), .45, .95); c = mix(lo, hi, np.clip(.52 + g * .42 + fbm(w, h, 2, 3, seed + 3) * .25, 0, 1)); c = c * (1 - .22 * pore)[..., None]; png(mirror(c), pre + n)
    wood("wood", A3(118, 82, 56), A3(180, 138, 98), 11); wood("dark", A3(78, 54, 40), A3(124, 90, 64), 31)
    # floor: calm warm linoleum, one picture = 12 x 12 studs, joints 6 studs apart
    N = 1024; rs = np.random.RandomState(4); f = mirror((noise(512, 512, 200, 5) * .5 + noise(512, 512, 90, 6) * .5)[..., None])[..., 0]; big = mirror(fbm(512, 512, 3, 4, 7)[..., None])[..., 0]; c = A3(198, 174, 144) * (1 + .045 * f + .05 * big)[..., None]
    y, x = np.mgrid[0:N, 0:N]; j = np.minimum(np.abs((x % 512) - 256), np.abs((y % 512) - 256)); chk = ((x + 256) // 512 + (y + 256) // 512) % 2; c = c * (1 - .055 * chk)[..., None]; c = c * (1 - .30 * np.exp(-(j / 1.5) ** 2))[..., None]; png(c, pre + "lino")
    c = 246 * (1 + .012 * mirror(noise(512, 512, 120, 8)[..., None])[..., 0] + .022 * mirror(fbm(512, 512, 4, 4, 9)[..., None])[..., 0]); png(np.repeat(c[..., None], 3, 2), pre + "wall")
    # ceiling: panels 7 x 7 studs, a little speckled
    n1 = mirror(noise(512, 512, 170, 12)[..., None])[..., 0]; e = np.minimum(np.minimum(x, N - 1 - x), np.minimum(y, N - 1 - y)); c = 240 * (1 + .02 * n1 - .05 * sm(n1, .55, .8)) * (1 - .32 * np.exp(-(e / 5.) ** 2)); png(np.repeat(c[..., None], 3, 2), pre + "ceil")
    # chalk board 2:1 with wiped chalk
    W, H = 1024, 512; y, x = np.mgrid[0:H, 0:W]; k = np.zeros((H, W))
    for i in range(34): cx, cy, an, l = rs.uniform(0, W), rs.uniform(40, H - 40), rs.uniform(-.35, .35), rs.uniform(90, 260); u, v = (x - cx) * np.cos(an) + (y - cy) * np.sin(an), -(x - cx) * np.sin(an) + (y - cy) * np.cos(an); k += np.exp(-(u / l) ** 4 - (v / 22) ** 4) * rs.uniform(.02, .07) * (1 + .6 * noise(W, H, 200, 40 + i % 5, 20))
    c = A3(52, 98, 78) * (1 + .05 * fbm(W, H, 6, 4, 14))[..., None]; c = mix(c, A3(206, 220, 208), np.clip(k, 0, .4)); png(c, pre + "board")
if WHAT == "body":
    def box(m, s, t, R=I3, b=.06, uv=6., seed=1): rbox(m, s, b, 9., R, t, uv, seed)
    def lying(m, s, t, b=.06, uv=6., seed=1): rbox(m, (s[2], s[1], s[0]), b, 9., RY, t, uv, seed)     # grain runs along x
    def pipe(m, L, r=.09, n=10, k=0): tube(m, spline(L, k) if k else L, r, n)
    def sv(m, name, mat): assert len(m.all()[0]) < 65000; m.save(pre + name, mat)
    # ---- pupil's desk: lid top at 2.95, box, deeper front panel, four steel legs with bars
    w = Mesh(); lying(w, (4.3, .20, 2.7), (0, 2.85, 0), .085, 5.2, 2); lying(w, (3.9, .30, 2.24), (0, 2.60, .02), .05, 5.2, 3); lying(w, (3.9, .66, .12), (0, 2.40, -1.12), .05, 5.2, 4); sv(w, "deskW", "wood")
    m = Mesh()
    for s in (1, -1):
        for z in (1, -1): pipe(m, [(s * 1.74, 2.46, z * .98), (s * 1.80, 1.3, z * 1.05), (s * 1.87, .10, z * 1.13)], .095)
        pipe(m, [(s * 1.845, .52, -1.10), (s * 1.845, .52, 1.10)], .06)
    pipe(m, [(-1.83, .52, -1.0), (1.83, .52, -1.0)], .06)
    for x in (-1.7, 1.7): rivet(m, (x, 2.52, -1.18), (0, 0, -1), .05); rivet(m, (x, 2.24, -1.18), (0, 0, -1), .05)
    sv(m, "deskM", "steel"); m = Mesh()
    for s in (1, -1):
        for z in (1, -1): pipe(m, [(s * 1.87, .13, z * 1.13), (s * 1.876, .012, z * 1.137)], .125); rivet(m, (s * 1.876, .012, z * 1.137), (0, -1, 0), .12)
    sv(m, "deskF", "rubber")
    # ---- chair: zero = floor under the child; seat top 1.25, back at z +.62
    w = Mesh(); lying(w, (2.2, .16, 1.9), (0, 1.17, -.12), .075, 5.2, 5); o = Mesh(); lying(o, (2.24, .92, .14), (0, 0, 0), .065, 5.2, 6)
    P, N, U, F = o.all(); P[:, 2] += -.10 * (P[:, 0] / 1.1) ** 2; w.add(P + [0, 3.05, .90], N, U, F); sv(w, "chairW", "wood"); m = Mesh()
    for s in (1, -1): pipe(m, [(s * .92, 3.36, .985), (s * .92, 2.4, .97), (s * .92, 1.4, .86), (s * .93, .75, .90), (s * .95, .06, 1.02)], .078, 10, 14); pipe(m, [(s * .90, 1.08, -.92), (s * .95, .06, -1.02)], .078); pipe(m, [(s * .92, 1.05, -.9), (s * .92, 1.05, .86)], .06)
    pipe(m, [(-.92, .55, .92), (.92, .55, .92)], .05); sv(m, "chairM", "steel")
    # ---- teacher's desk 8.4 x 3.8, top 3.7, front panel, drawers at her side (+z looks away from the class? she sits at -z)
    w = Mesh(); lying(w, (8.4, .26, 3.8), (0, 3.57, 0), .11, 6, 7)
    for s in (1, -1): box(w, (1.9, 3.36, 3.3), (s * 2.95, 1.78, 0), I3, .07, 6, 8 + s)
    lying(w, (4.1, 2.3, .16), (0, 2.25, 1.35), .05, 6, 10)
    for s in (1, -1):
        for y in (.75, 1.78, 2.81): lying(w, (1.62, .88, .10), (s * 2.95, y, -1.68), .045, 6, int(y * 9))
    sv(w, "tdeskW", "dark"); m = Mesh()
    for s in (1, -1):
        for y in (.75, 1.78, 2.81): pipe(m, [(s * 2.95 - .35, y, -1.72), (s * 2.95 - .33, y, -1.86), (s * 2.95 + .33, y, -1.86), (s * 2.95 + .35, y, -1.72)], .05)
    sv(m, "tdeskM", "steel")
    # ---- small helper table, top 2.95, open so that the boots can be seen
    w = Mesh(); lying(w, (4.0, .18, 2.4), (0, 2.86, 0), .08, 5, 11); lying(w, (3.5, .34, .10), (0, 2.6, -.98), .04, 5, 12); lying(w, (3.5, .34, .10), (0, 2.6, .98), .04, 5, 13)
    for s in (1, -1):
        box(w, (.10, .34, 1.9), (s * 1.75, 2.6, 0), I3, .04, 5, 14)
        for z in (1, -1): box(w, (.26, 2.76, .26), (s * 1.72, 1.38, z * .94), I3, .06, 5, 15)
    sv(w, "helpW", "wood")
    # ---- door leaf 6.1 x 9.4, hinge at 0, runs to +x; frame round an opening of 6.2 x 9.5
    w = Mesh(); box(w, (6.1, 9.4, .26), (3.05, 4.72, 0), I3, .05, 6, 16)
    for y, h in ((2.3, 3.4), (6.7, 4.2)):
        for z in (-1, 1): box(w, (4.6, h, .10), (3.05, y, z * .15), I3, .045, 6, int(y * 3))
    sv(w, "doorW", "dark"); m = Mesh()
    for z in (-1, 1): pipe(m, [(5.55, 4.55, z * .13), (5.55, 4.55, z * .42), (4.85, 4.55, z * .42)], .085, 10); pipe(m, [(5.55, 4.55, z * .125), (5.55, 4.55, z * .19)], .20, 14)
    sv(m, "doorM", "steel"); w = Mesh()
    for s in (0, 1): box(w, (.55, 10.0, 1.1), (-.32 + s * 6.84, 5.0, 0), I3, .07, 6, 20 + s)
    lying(w, (7.4, .55, 1.1), (3.1, 9.82, 0), .07, 6, 22); sv(w, "dframeW", "dark")
    # ---- window: frame 13.4 x 12.6 with one upright and one bar, sill. zero = middle of its lower edge, room side = -z
    w = Mesh()
    for x in (-6.55, 0, 6.55): box(w, (.42 if x else .30, 12.6, .55), (x, 6.3, 0), I3, .07, 6, 30 + int(x))
    for y in (.2, 8.3, 12.4): lying(w, (13.4, .42 if y != 8.3 else .28, .5), (0, y, .01), .07, 6, 34)
    lying(w, (14.2, .30, 1.7), (0, -.12, -.55), .10, 6, 35); sv(w, "winP", "paint")
    # ---- chalk board 20 x 7.4 : frame and tray. zero = middle, room side +z
    w = Mesh()
    for s in (1, -1): box(w, (.42, 8.2, .34), (s * 10.2, 0, .1), I3, .07, 6, 40 + s); lying(w, (20.8, .42, .34), (0, s * 3.9, .1), .07, 6, 42 + s)
    lying(w, (20.0, .14, .75), (0, -4.1, .52), .05, 6, 45); sv(w, "bframeW", "wood")
    # ---- low cabinet 9 x 4.4 x 2.6 with two doors, open shelf 9 x 9 x 2, both stand with their back at +z
    w = Mesh(); lying(w, (9.2, .24, 2.8), (0, 4.4, 0), .09, 6, 50); box(w, (9, 4.05, 2.5), (0, 2.25, .08), I3, .06, 6, 51); lying(w, (8.7, .26, 2.2), (0, .13, .1), .03, 6, 52)
    for s in (1, -1): box(w, (4.2, 3.55, .14), (s * 2.2, 2.28, -1.2), I3, .06, 6, 53 + s)
    sv(w, "cabW", "wood"); m = Mesh(); [pipe(m, [(s * .42, 2.75, -1.26), (s * .42, 2.75, -1.42), (s * .42, 1.95, -1.42), (s * .42, 1.95, -1.26)], .05) for s in (1, -1)]; sv(m, "cabM", "steel")
    w = Mesh(); lying(w, (9, .22, 2), (0, 9.0, 0), .07, 6, 60); lying(w, (9, .22, 2), (0, .2, 0), .05, 6, 61); box(w, (8.8, 8.8, .12), (0, 4.6, .92), I3, .03, 6, 62)
    for x in (-4.4, 0, 4.4): box(w, (.2, 8.8, 1.96), (x, 4.6, 0), I3, .05, 6, 63)
    for y in (2.4, 4.6, 6.8): lying(w, (8.7, .18, 1.8), (0, y, .02), .05, 6, 64)
    sv(w, "shelfW", "wood")
    # ---- cloak rail 11 long with hooks, at the wall
    w = Mesh(); lying(w, (11, .7, .16), (0, 0, 0), .05, 6, 70); lying(w, (11, .16, 1.5), (0, .9, -.68), .05, 6, 71); sv(w, "railW", "wood"); m = Mesh()
    for k in range(8): x = -4.9 + k * 1.4; pipe(m, [(x, .12, -.08), (x, .05, -.42), (x, -.18, -.46), (x, -.10, -.62), (x, .06, -.66)], .045, 8, 10); rivet(m, (x, .06, -.67), (0, .3, -1), .07)
    sv(m, "railM", "steel")
    # ---- ceiling lamp 9.6 long: housing and the glowing tube part
    m = Mesh(); box(m, (9.6, .30, 1.5), (0, -.02, 0), I3, .10, 6, 75); [box(m, (.12, .30, 1.42), (s * 4.72, -.26, 0), I3, .05, 6, 76) for s in (1, -1)]; [pipe(m, [(s * 3.4, .1, 0), (s * 3.4, 1.0, 0)], .05) for s in (1, -1)]; sv(m, "lampM", "paint"); m = Mesh(); [pipe(m, [(-4.6, -.31, z), (4.6, -.31, z)], .13, 12) for z in (-.36, .36)]; sv(m, "lampG", "glow")
    # ---- radiator 10 x 3.2, globe, clock, bag, bottle, book, pencil pot, bin
    m = Mesh(); [box(m, (.42, 3.0, .5), (-4.9 + k * .52, 1.9, 0), I3, .16, 6, 80) for k in range(20)]; pipe(m, [(-5.3, 3.1, 0), (5.3, 3.1, 0)], .11); pipe(m, [(-5.3, .7, 0), (5.3, .7, 0)], .11); [pipe(m, [(s * 5.25, .7, 0), (s * 5.25, .02, 0)], .11) for s in (1, -1)]; sv(m, "radP", "paint")
    m = Mesh(); u, v = np.meshgrid(np.linspace(0, 1, 41), np.linspace(0, 1, 25)); q = np.stack([np.sin(v * np.pi) * np.sin(u * 2 * np.pi), np.cos(v * np.pi), -np.sin(v * np.pi) * np.cos(u * 2 * np.pi)], -1).reshape(-1, 3); m.add(q * 1.05, q, np.c_[u.ravel(), v.ravel()], grid(41, 25)); sv(m, "globe", "map")
    m = Mesh(); an = np.linspace(-1.9, 1.9, 24); pipe(m, np.c_[1.22 * np.cos(an), 1.22 * np.sin(an), 0 * an], .06); pipe(m, [(0, -1.1, 0), (0, -1.75, 0)], .08); th = np.linspace(0, 1, 8); tube(m, np.c_[0 * th, -1.95 + .22 * th, 0 * th], .75 * (1 - th ** 2.2) + .06, 24); sv(m, "globeM", "steel")
    m = Mesh(); an = np.linspace(0, 2 * np.pi, 49); tube(m, np.c_[1.45 * np.cos(an), 1.45 * np.sin(an), 0 * an], .15, 12, closed=False); sv(m, "clockM", "steel")
    m = Mesh(); box(m, (1.7, 2.1, .9), (0, 1.07, 0), I3, .30, 3, 90); box(m, (1.30, .95, .34), (0, .72, -.55), I3, .15, 3, 91); box(m, (1.62, .80, .98), (0, 1.86, -.02), I3, .28, 3, 92); pipe(m, [(-.28, 2.2, .1), (-.2, 2.52, .1), (.2, 2.52, .1), (.28, 2.2, .1)], .055, 8, 12); [pipe(m, [(s * .5, 2.0, .42), (s * .56, 1.3, .66), (s * .5, .3, .44)], .085, 8, 12) for s in (1, -1)]; sv(m, "bag", "cloth")
    m = Mesh(); y = np.array([0, .03, .10, .95, 1.10, 1.20, 1.23]); tube(m, np.c_[0 * y, y, 0 * y], np.array([.02, .20, .23, .23, .17, .11, .10]), 18); sv(m, "bottle", "glass"); m = Mesh(); y = np.array([0, .02, .20, .22]); tube(m, np.c_[0 * y, y + 1.18, 0 * y], np.array([.14, .15, .14, .02]), 16); sv(m, "cap", "plain")
    m = Mesh(); box(m, (1.0, .05, 1.36), (0, .025, 0), I3, .02); box(m, (1.0, .05, 1.36), (0, .235, 0), I3, .02); box(m, (.06, .26, 1.36), (.49, .13, 0), I3, .025); sv(m, "bookC", "plain"); m = Mesh(); box(m, (.92, .17, 1.26), (-.01, .13, 0), I3, .012); sv(m, "bookP", "paper")
    m = Mesh(); tube(m, [(0, 0, 0), (.86, 0, 0)], .05, 6); sv(m, "penB", "plain"); m = Mesh(); tube(m, [(.86, 0, 0), (1.0, 0, 0), (1.02, 0, 0)], [.05, .012, .002], 6); sv(m, "penT", "plain"); m = Mesh(); tube(m, [(-.10, 0, 0), (0, 0, 0)], .053, 8); rivet(m, (-.10, 0, 0), (-1, 0, 0), .05); sv(m, "penE", "plain")
    m = Mesh(); y = np.array([0, .01, 1.7, 1.78, 1.75, .12, .11]); tube(m, np.c_[0 * y, y, 0 * y], np.array([.02, .66, .84, .84, .78, .60, .01]), 28); sv(m, "bin", "steel")
    v = lambda q: "V(%s)" % ",".join("%g" % x for x in q); open(os.path.join(R0, "src", "HURoom.luau"), "w").write("-- written by tools/hu_room.py\nlocal V = Vector3.new\nreturn {\n%s\n}\n" % "\n".join('\tR_%s = {%s, %s, "%s", "%s"},' % (k.split("_", 2)[2], v(q["size"]), v(q["c"]), "none", k) for k, q in MAN.items())); print({k.split("_", 2)[2]: q["tris"] for k, q in MAN.items()}, sum(q["tris"] for q in MAN.values()))
for n in os.listdir(OUT):
    if n.startswith(pre): shutil.copy2(os.path.join(OUT, n), os.path.join(SAFE, n))
print("done", WHAT)
