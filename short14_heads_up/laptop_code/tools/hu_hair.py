"""Hair of the class, sculpted in locks like the hero's. python eh_build.py hu_hair.py <version letter> body
Zero = middle of the head (1.25 high and wide), face = -z. No pictures: the colour comes from the part. Writes src/HUHair.luau"""
import sys, os, json, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; pre = f"hh_{V}_"; HERE = os.path.dirname(os.path.abspath(__file__))
_s = open(os.path.join(HERE, "s12_crook.py"), encoding="utf-8").read(); exec(_s[_s.index("def surf("):_s.index("def limb(")])
RS = np.random.RandomState(14); PI = np.pi
def headr(d):
    q = np.hypot(d[..., 0], d[..., 2]); return .645 / ((q ** 7 + np.abs(d[..., 1]) ** 7) ** (1 / 7))
def fib(n, seed=0): i = np.arange(n) + .5; y = 1 - 2 * i / n; f = i * 2.399963 + seed; r = np.sqrt(1 - y * y); return np.stack([r * np.cos(f), y, r * np.sin(f)], -1)
def bumps3(d, C, w):
    """soft balls on a ball: height 0..1"""
    m = np.zeros(d.shape[:-1])
    for c in C: g = np.arccos(np.clip((d * c).sum(-1), -1, 1)) / w; m = np.maximum(m, np.sqrt(np.clip(1 - g * g, 0, 1)))
    return m
def ang(y, r=.645): return np.arctan2(r, y)       # height of the hairline on the head -> angle from the top
def cap(line, k=20, amp=.05, t=.11, twist=.5, seed=0, curl=None, w=.2, end=.02, nu=200, nv=44, lift=None, part_=None):
    """line(az) = height of the hairline; az 0 = face, grows to +x"""
    rs = np.random.RandomState(seed); ph = rs.uniform(0, 6.28, 5); C = None if curl is None else fib(curl, seed)
    def f(u, v):
        v = np.clip(v, 0, 1); az = u * 2 * PI; L = ang(line(az)); th = L * v; d = np.stack([np.sin(th) * np.sin(az), np.cos(th), -np.sin(th) * np.cos(az)], -1); r = headr(d); az2 = az + .10 * np.sin(3 * az + ph[0]) + .06 * np.sin(7 * az + ph[1]) + twist * v * np.sin(az + ph[2])
        az2 = az2 + (1.5 + (part_ or 0)) * (1 - v) ** 2.2
        lock = np.abs(np.cos(k * az2 / 2 + .5 * np.sin(5 * v + ph[3]))) ** .7 if k else 0; body = t * np.sqrt(np.clip(1 - np.clip((v - .72) / .28, 0, 1) ** 2.4, 0, 1)); h = body + (amp * (lock - .5) * sm(v, .05, .42) if k else 0) * np.sqrt(np.clip(1 - np.clip((v - .8) / .2, 0, 1) ** 3, 0, 1))
        if C is not None: h = h + amp * bumps3(d, C, w) * np.clip((1 - v) * 7, 0, 1)
        if lift is not None: h = h + lift(d, v)
        return d * (r + np.maximum(h, 0) + end * (1 - v) - .01 * v)[..., None]
    return surf(f, nu, nv)
def ball(c, r, n=0, amp=0., w=.3, sq=(1, 1, 1), nu=48, seed=0, spiral=0):
    C = fib(n, seed) if n else None
    def f(u, v):
        d = np.stack([np.sin(v * PI) * np.sin(u * 2 * PI), np.cos(v * PI), -np.sin(v * PI) * np.cos(u * 2 * PI)], -1); h = 1 + (amp * bumps3(d, C, w) if n else 0)
        if spiral: h = h + amp * np.abs(np.cos((u * 2 * PI * 1 + v * PI * spiral))) ** .6
        return A3(*c) + d * r * h[..., None] * A3(*sq) if not np.isscalar(h) else A3(*c) + d * r * A3(*sq)
    return surf(f, nu, nu * 2 // 3)
def lockt(m, L, r, sides=8): L = spline(np.asarray(L, float), 14); x = np.linspace(0, 1, len(L)); tube(m, L, r * np.interp(x, [0, .15, .5, .85, 1], [.7, 1, 1, .62, .04]), sides, v01=True)
face = lambda az: np.exp(-(((az + PI) % (2 * PI) - PI) / .95) ** 4)     # 1 in front, 0 at the sides and the back
back = lambda az: np.exp(-(((az % (2 * PI)) - PI) / 1.25) ** 4)
def sv(m, n): c = len(m.all()[0]); assert c < 65000; m.save(pre + n, "hair")
def one(n, *ms): o = Mesh(); [o.join(m) for m in ms]; sv(o, n)
one("bob", cap(lambda z: .44 * face(z) - .56 * (1 - face(z)), 26, .045, .15, .15, 1))
one("puffs", cap(lambda z: .42 * face(z) - .20 * (1 - face(z)) - .1 * back(z), 0, .055, .05, 0, 2, 150, .17), *[ball((s * .70, .72, .16), .43, 120, .13, .21, seed=s + 3, nu=72) for s in (1, -1)])
one("curls", cap(lambda z: .42 * face(z) - .22 * (1 - face(z)) - .1 * back(z), 0, .20, .10, 0, 4, 62, .30, nu=170, nv=60))
one("short", cap(lambda z: .44 * face(z) - .06 * (1 - face(z)) - .2 * back(z), 0, .035, .075, 0, 5, 260, .12, nu=170, nv=60))
one("bun", cap(lambda z: .42 * face(z) - .16 * (1 - face(z)) - .3 * back(z), 30, .035, .12, 0, 6, lift=lambda d, v: .08 * np.exp(-((d[..., 1] - .7) / .3) ** 2) * (d[..., 2] < 0)), ball((0, .74, .42), .36, 0, .10, .3, (1, .82, 1), spiral=5, nu=72))
one("crop", cap(lambda z: (.38 + .06 * np.sin(z * 1. + .8)) * face(z) - .12 * (1 - face(z)) - .22 * back(z), 17, .075, .13, .9, 7, part_=1.4))
o = Mesh(); o.join(cap(lambda z: .42 * face(z) - .10 * (1 - face(z)) - .2 * back(z), 16, .05, .09, .3, 8))
for i, d in enumerate(fib(64, 1)):
    if d[1] > .18 and not (d[2] < -.75 and d[1] < .45): p = d * headr(d[None])[0]; up = nrm(d + A3(0, .75, .10)); lockt(o, [p, p + up * .20 + d * .05, p + up * RS.uniform(.34, .50) + A3(0, 0, -.05)], .125)
sv(o, "spike")
def tails(z, l, y=.05, x=.70, r=.17):
    o = Mesh()
    for s in (1, -1):
        for k in range(7): q = k / 7 * 2 * PI; e = A3(np.cos(q), 0, np.sin(q)); b = A3(s * x, y, z); lockt(o, [b, b + A3(s * .16, -.10, 0) + e * r * .7, b + A3(s * .20, -l * .5, .02) + e * r, b + A3(s * .10, -l, .04) + e * r * .25], .105)
        lockt(o, [A3(s * x, y, z), A3(s * (x + .2), y - l * .5, z), A3(s * (x + .1), y - l * .95, z)], .17)
    return o
one("tails", cap(lambda z: .40 * face(z) - .20 * (1 - face(z)) - .3 * back(z), 24, .04, .10, .2, 9), tails(.10, .85))
one("long", cap(lambda z: .40 * face(z) - .48 * (1 - face(z)) - .14 * back(z), 24, .05, .14, .4, 10, part_=.8), (lambda o: ([lockt(o, [A3(np.sin(q) * .66, .05, .02 + np.cos(q) * .66), A3(np.sin(q) * .80, -.45, .02 + np.cos(q) * .74), A3(np.sin(q) * .74, -.98 + .1 * abs(q), .04 + np.cos(q) * .70)], .16) for q in np.linspace(-1.5, 1.5, 13)], o)[1])(Mesh()))
def pony():
    o = Mesh()
    for k in range(8): q = k / 8 * 2 * PI; e = A3(np.cos(q), .3 * np.sin(q), np.sin(q)); b = A3(0, .62, .52); lockt(o, [b, b + A3(0, .16, .30) + e * .12, b + A3(0, -.28, .52) + e * .17, b + A3(0, -.82, .44) + e * .05], .11)
    return o
one("pony", cap(lambda z: .42 * face(z) - .14 * (1 - face(z)) - .3 * back(z), 28, .035, .09, .0, 11), pony())
one("mop", cap(lambda z: (.40 + .04 * np.sin(z * 6)) * face(z) - .30 * (1 - face(z)) - .1 * back(z), 12, .12, .17, 1.3, 12))
one("wavy", cap(lambda z: .40 * face(z) - .40 * (1 - face(z)) - .1 * back(z), 13, .06, .13, 1.9, 13, 40, .34))
# ---- slim arms with real hands (size 1 = one R6 unit). Limbs run from their joint to -y, back of the hand = -z, thumb side = -x of a right hand
def rb(o, s, t, b, R=np.eye(3)): rbox(o, s, b, 9., R, t, 3., 3)
o = Mesh(); rb(o, (.76, 1.12, .76), (0, -.50, 0), .15); one("armU", o)
o = Mesh(); rb(o, (.70, 1.06, .68), (0, -.47, 0), .14); rb(o, (.77, .24, .75), (0, -.90, 0), .09); one("armF", o)
o = Mesh(); rb(o, (.62, 1.10, .58), (0, -.49, 0), .15); one("armS", o)
def digit(o, L, r): L = spline(np.asarray(L, float), 16); x = np.linspace(0, 1, 16); tube(o, L, np.asarray(r)[0] * np.sqrt(np.clip(1 - np.clip((x - .80) / .205, 0, 1) ** 2, .01, 1)) * np.sqrt(np.clip(1 - np.clip((.12 - x) / .125, 0, 1) ** 2, .01, 1)), 12, v01=True)
o = Mesh(); rb(o, (.60, .46, .42), (0, -.17, .0), .15)
for i in range(4): x = (i - 1.5) * .152; q = .03 * abs(i - 1.3); digit(o, [(x, -.22, -.16), (x, -.40 + q, -.20), (x, -.58 + q, -.10), (x, -.59 + q, .10), (x, -.46 + q, .25), (x, -.26, .25)], [.088])
one("fist", o)
o = Mesh(); rb(o, (.60, .46, .27), (0, -.18, 0), .11)
for i in range(4): x = (i - 1.5) * .150; l = (.36, .43, .41, .32)[i]; digit(o, [(x, -.30, .0), (x * 1.04, -.44, -.02), (x * 1.08, -.40 - l * .55, .0), (x * 1.10, -.38 - l, .07)], [.080])
one("flat", o)
# thumb: runs to +y, bends to +x (away from the fist), flat pad
o = Mesh(); digit(o, [(-.02, -.12, 0), (0, .08, 0), (.02, .24, 0), (.09, .40, 0), (.20, .54, 0)], [.112]); one("thumb", o)
v = lambda q: "V(%s)" % ",".join("%g" % x for x in q); open(os.path.join(R0, "src", "HUHair.luau"), "w").write("-- written by tools/hu_hair.py\nlocal V = Vector3.new\nreturn {\n%s\n}\n" % "\n".join('\tH_%s = {size = %s, centre = %s, file = "%s"},' % (k.split("_", 2)[2], v(q["size"]), v(q["c"]), k) for k, q in MAN.items())); print({k.split("_", 2)[2]: q["tris"] for k, q in MAN.items()})
for n in os.listdir(OUT):
    if n.startswith(pre): shutil.copy2(os.path.join(OUT, n), os.path.join(SAFE, n))
print("done body")
