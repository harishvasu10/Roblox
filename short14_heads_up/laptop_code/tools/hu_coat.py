"""Coats of the coat room and the red raincoat. python eh_build.py hu_coat.py <version letter> body
Zero = the hook. The coat hangs to -y, its front looks to -z, the wall is on the +z side. Two pieces a coat: cloth (coatN) and trims (trimN). Writes src/HUCoat.luau (names R_coat0 ...)"""
import sys, os, shutil, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lm_lib
_v = [d for d in glob.glob(os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "*", "content", "bubbleboy"))]; lm_lib.OUT = max(_v, key=os.path.getmtime)
from s10_lib import *
OUT = lm_lib.OUT; a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; pre = f"hc_{V}_"; HERE = os.path.dirname(os.path.abspath(__file__)); PI = np.pi
_s = open(os.path.join(HERE, "s12_crook.py"), encoding="utf-8").read(); exec(_s[_s.index("def surf("):_s.index("def limb(")])
def prof(R, v, k): R = np.asarray(R, float); t = np.linspace(0, 1, len(R)); q = spline(np.c_[R[:, k], R[:, k], R[:, k]], 80)[:, 0]; return np.interp(v, np.linspace(0, 1, 80), q)
def body(W, L, D, amp, seed, ribs=0, flare=1.0, nu=96, nv=60):
    p = np.random.RandomState(seed).uniform(0, 6.28, 4)
    R = [(-.10, .05 * W, .05 * D), (-.16, .15 * W, .22 * D), (-.30, .25 * W, .36 * D), (-.46, .335 * W, .44 * D), (-.34 * L, .345 * W, .46 * D), (-.60 * L, .36 * W * flare, .47 * D), (-.84 * L, .385 * W * flare, .49 * D), (-L, .40 * W * flare, .50 * D), (-L, .375 * W * flare, .45 * D), (-L + .16, .30 * W, .30 * D), (-L + .22, .02, .02)]
    def f(u, v):
        v = np.clip(v, 0, 1); an = u * 2 * PI; k = sm(v, .22, .75); s, c = np.sin(an), np.cos(an); e = 2.6; r = (np.abs(s) ** e + np.abs(c) ** e) ** (-1 / e)
        fo = 1 + amp * k * (.6 * np.sin(5 * an + p[0] + 1.4 * v) + .4 * np.sin(9 * an + p[1] - 2 * v)) + .02 * np.sin(3 * an + p[2] + 9 * v)
        if ribs: fo = fo + .10 * np.abs(np.sin(v * PI * ribs)) ** .6 * sm(v, .16, .26) * (1 - sm(v, .72, .80)) - .05
        return np.stack([s * r * prof(R, v, 1) * fo, prof(R, v, 0), -c * r * prof(R, v, 2) * fo], -1)
    return surf(f, nu, nv), lambda y: np.interp(-y, [-q[0] for q in R[:8]], [q[2] for q in R[:8]])
def sleeve(o, W, L, D, s, seed, ribs=0, l=.66):
    rs = np.random.RandomState(seed + int(s) + 5); K = spline(np.array([(s * .30 * W, -.44, .02), (s * .40 * W, -.62, 0), (s * .455 * W, -.30 * L - .2, -.04), (s * .465 * W, -.5 * L, -.07), (s * .45 * W, -l * L, -.10)]), 40); x = np.linspace(0, 1, 40)
    r = .125 * W * np.interp(x, [0, .08, .5, .97, .985, 1], [.75, 1.05, 1, .92, .82, .05]) * (1 + .05 * np.sin(x * 21 + seed) + .03 * np.sin(x * 47)); r = r * (1 + (.13 * np.abs(np.sin(x * PI * ribs)) ** .6 - .06)) if ribs else r; tube(o, K, r, 18, v01=True, flat=1.25); return K
def cyl(o, at, r, h, n=14): tube(o, np.array([at, A3(*at) - [0, 0, h]]).repeat(2, 0) + [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, -.004]], [.001, r, r, .001], n)
def hood(at, r, seed, front=True, nu=80, nv=54):
    p = np.random.RandomState(seed).uniform(0, 6.28, 3)
    def f(u, v):
        an = u * 2 * PI; th = v * PI; d = np.stack([np.sin(th) * np.sin(an), np.cos(th), -np.sin(th) * np.cos(an)], -1); ro = np.hypot(d[..., 0], d[..., 1] * 1.04 + .06); z = d[..., 2]; fr = sm(-z, .0, .15) * (1 - sm(ro, .60, .80)); z2 = z * (1 - fr) + .55 * fr; w = 1 + .035 * np.sin(4 * an + p[0]) * np.sin(th) + .03 * np.sin(th * 7 + p[1])
        return A3(*at) + np.stack([d[..., 0] * r[0] * w, d[..., 1] * r[1] * w - .10 * r[1] * sm(-z, .2, 1) * (d[..., 1] > 0) * d[..., 1], z2 * r[2]], -1)
    return surf(f, nu, nv)
T = {}
def save(n, m, t): m.save(pre + "coat" + n, "none"); t.save(pre + "trim" + n, "none")
W, L, D = 1.12, 3.05, .62
# 0 parka: hood lies on the back, thick rim, zip, two big pockets
o, z = body(W, L, D, .05, 1); m = Mesh(); m.join(o); t = Mesh(); K = [sleeve(m, W, L, D, s, 1) for s in (1, -1)]; rim = lambda q: np.stack([.27 * np.sin(q), -.28 + .10 * np.cos(q) * 1.6, -.02 - .20 * np.abs(np.cos(q / 2)) * 0 - .16 * np.cos(q) * -1], -1); q = np.linspace(0, 2 * PI, 40); tube(t, rim(q), .085 * (1 + .14 * np.sin(q * 17)), 10); m.join(surf(lambda u, v: A3(0, -.42, .20) + np.stack([np.sin(v * PI) * np.sin(u * 2 * PI) * .30, np.cos(v * PI) * .26, -np.sin(v * PI) * np.cos(u * 2 * PI) * .15], -1), 24, 16))
rbox(t, (.045, L * .72, .05), .015, .4, t=(0, -L * .55, -z(-L * .5) - .01)); [rbox(m, (.30, .36, .07), .03, .3, t=(s * .20, -L * .70, -z(-L * .7) + .005)) for s in (1, -1)]; [tube(t, k[-6:-1], .145 * W, 16, flat=1.2) for k in K]; save("0", m, t)
# 1 wool coat: collar, wooden toggles, no hood
o, z = body(W, L * 1.04, D * .92, .035, 2, flare=1.06); m = Mesh(); m.join(o); t = Mesh(); K = [sleeve(m, W, L, D, s, 2) for s in (1, -1)]; [rbox(m, (.30, .30, .07), .03, .3, rot("z", s * 24) @ rot("x", 14), (s * .15, -.36, -.25)) for s in (1, -1)]
for i in range(4): y = -.72 - i * .46; tube(t, spline(np.array([(-.11, y, -z(y) - .035), (0, y + .012, -z(y) - .055), (.11, y, -z(y) - .035)]), 8), [.01, .034, .04, .04, .04, .04, .034, .01], 8)
rbox(m, (.05, L * .78, .03), .012, .4, t=(.055, -L * .58, -z(-L * .5) - .01)); [rbox(m, (.28, .10, .05), .02, .3, t=(s * .21, -L * .62, -z(-L * .62) - .0)) for s in (1, -1)]; save("1", m, t)
# 2 puffer: thick rolls, high collar, zip
o, z = body(W * .98, L * .86, D * 1.12, .02, 3, ribs=9); m = Mesh(); m.join(o); t = Mesh(); K = [sleeve(m, W, L * .92, D, s, 3, 8) for s in (1, -1)]; q = np.linspace(0, 2 * PI, 36); [tube(m, np.stack([.215 * np.sin(q), 0 * q - .24 - .10 * i, -.17 * np.cos(q)], -1), .072, 10) for i in range(2)]; rbox(t, (.05, L * .70, .06), .015, .4, t=(0, -L * .48, -z(-L * .45) - .04)); [tube(t, k[-5:-1], .135 * W, 16, flat=1.2) for k in K]; save("2", m, t)
# red raincoat: hood up and low like a head, six big buttons, thick folds, drops at the hem come from the scene
W2, L2, D2 = 2.35, 4.75, 1.15; o, z = body(W2, L2, D2, .085, 7, flare=1.12, nu=150, nv=90); m = Mesh(); m.join(o, t=(0, -.95, 0)); t = Mesh(); K = [sleeve(m, W2, L2, D2, s, 7, 0, .70) for s in (1, -1)]; m2 = Mesh(); m2.join(o, t=(0, -.95, 0)); [sleeve_ for sleeve_ in ()]
n = Mesh(); [sleeve(n, W2, L2, D2, s, 7, 0, .70) for s in (1, -1)]; m2.join(n, t=(0, -.95, 0)); m2.join(hood((0, -.78, -.10), (.66, .74, .56), 7)); rbox(m2, (.16, L2 * .80, .05), .02, .4, t=(.0, -.95 - L2 * .56, -z(-L2 * .5) - .03)); [rbox(m2, (.62, .16, .09), .03, .3, t=(s * .52, -.95 - L2 * .62, -z(-L2 * .62) - .0)) for s in (1, -1)]
for i in range(6): y = -.62 - i * .66; c = Mesh(); tube(c, np.array([(0, 0, 0), (0, 0, -.001), (0, 0, -.05), (0, 0, -.075), (0, 0, -.076)]), [.001, .125, .13, .10, .001], 20); t.join(c, t=(0, -.95 + y, -z(y) - .055))
d = surf(lambda u, v: A3(0, -.82, -.30) + np.stack([np.sin(v * PI) * np.sin(u * 2 * PI) * .47, np.cos(v * PI) * .53, -np.sin(v * PI) * np.cos(u * 2 * PI) * .05], -1), 30, 20); m2.save(pre + "coatR", "none"); t.save(pre + "trimR", "none"); d.save(pre + "darkR", "none")
v = lambda q: "V(%s)" % ",".join("%g" % x for x in q); open(os.path.join(R0, "src", "HUCoat.luau"), "w").write("-- written by tools/hu_coat.py\nlocal V = Vector3.new\nreturn {\n%s\n}\n" % "\n".join('\tR_%s = {%s, %s, "none", "%s"},' % (k.split("_", 2)[2], v(q["size"]), v(q["c"]), k) for k, q in MAN.items())); print({k.split("_", 2)[2]: (q["tris"], q["size"]) for k, q in MAN.items()}, OUT)
for n_ in os.listdir(OUT):
    if n_.startswith(pre): shutil.copy2(os.path.join(OUT, n_), os.path.join(SAFE, n_))
print("done body")
