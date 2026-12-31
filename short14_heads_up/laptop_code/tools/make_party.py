"""Detailed cake, table cloth, balloon, pillow, duvet meshes and glow / shading / fabric pictures (our own, local only)."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
src = open("make_meshes.py", encoding="utf-8-sig").read(); exec(src[:src.index("# atlas")])
pi, sin, cos = math.pi, math.sin, math.cos; rnd = random.Random(11); X = lambda v, a, b: max(0, min(1, (v - a) / (b - a)))
# ------------------------------------------------ palette picture for the cake: 8 x 8 cells of 128
COL = dict(cream=(255, 243, 226), pink=(240, 116, 152), rose=(252, 178, 198), white=(255, 252, 248), choc=(98, 56, 36), gold=(232, 184, 84), green=(84, 146, 62), red=(214, 34, 44), wick=(40, 34, 32), teal=(70, 190, 190), yellow=(255, 212, 86), blue=(92, 142, 232), purple=(162, 112, 214), wrap=(246, 206, 120), blush=(255, 220, 226), silver=(222, 226, 234))
im = Image.new("RGB", (1024, 1024), (255, 255, 255)); d = ImageDraw.Draw(im); CELL = {}
for i, (k, c) in enumerate(COL.items()):
    x, y = i % 8 * 128, i // 8 * 128; CELL[k] = (x, y)
    for r in range(128): d.line((x, y + r, x + 127, y + r), fill=tuple(int(min(255, v * (1.04 - .16 * r / 127))) for v in c))
for i, (p, q) in enumerate((("pink", "white"), ("teal", "white"), ("yellow", "white"), ("blue", "white"), ("purple", "white"))): # candle stripes
    x = i * 128; CELL["st%d" % i] = (x, 512); [d.rectangle((x, 512 + s * 32, x + 127, 512 + s * 32 + 15), fill=COL[p]) or d.rectangle((x, 528 + s * 32, x + 127, 528 + s * 32 + 15), fill=COL[q]) for s in range(16)]
x0, y0 = 768, 512; d.rectangle((x0, y0, 1023, 767), fill=(212, 30, 42)) # strawberry skin
for r in range(256): d.line((x0, y0 + r, 1023, y0 + r), fill=(int(222 - 24 * r / 255), int(26 + 26 * (r < 40) * (40 - r) / 6), 40))
for r in range(9):
    for c in range(12): cx, cy = x0 + 10 + c * 21 + (r % 2) * 10, y0 + 20 + r * 25; d.ellipse((cx - 3, cy - 5, cx + 3, cy + 5), fill=(255, 214, 120), outline=(150, 14, 24))
CELL["berry"] = (x0, y0); im.save(os.path.join(OUT, "cake.png"))
def uvc(k, a=.5, b=.5): x, y = CELL[k]; return ((x + 6 + 116 * a) / 1024, (y + 6 + 116 * b) / 1024)
def surf(m, fn, nu, nv, uv, c=None, wrapu=True):
    e = 1e-3; P = {}
    for i in range(nu + 1):
        for j in range(nv + 1):
            u, v = i / nu, j / nv; p = fn(u, v); a = sub(fn(u + e, v), fn(u - e, v)); b_ = sub(fn(u, min(1, v + e)), fn(u, max(0, v - e))); n = cross(a, b_)
            if sum(x * x for x in n) < 1e-16: vv = v + (.02 if v < .5 else -.02); a = sub(fn(u + e, vv), fn(u - e, vv)); b_ = sub(fn(u, vv + e), fn(u, vv - e)); n = cross(a, b_)
            P[i, j] = (p, norm(n), uv(u, v))
    s = 0; c = c or fn(0, .5)
    cen = c if isinstance(c, tuple) else c
    for p, n, _ in P.values(): s += sum((p[k] - cen[k]) * n[k] for k in range(3))
    f = -1 if s < 0 else 1
    for i in range(nu):
        for j in range(nv):
            q = [P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]]; q = [(p, tuple(f * x for x in n), t) for p, n, t in q]
            for T in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
                g = cross(sub(T[1][0], T[0][0]), sub(T[2][0], T[0][0]))
                if sum(x * x for x in g) < 1e-14: continue
                if sum(x * y for x, y in zip(g, T[0][1])) + sum(x * y for x, y in zip(g, T[2][1])) < 0: T = (T[0], T[2], T[1])
                m.tri(*T)
def lathe(m, prof, seg, k, at=(0, 0, 0), ribs=0, amp=0):
    L = [0]; [L.append(L[-1] + math.dist(prof[i], prof[i + 1])) for i in range(len(prof) - 1)]
    def pr(v):
        s = v * L[-1]
        for i in range(len(prof) - 1):
            if s <= L[i + 1] + 1e-9: w = (s - L[i]) / max(1e-9, L[i + 1] - L[i]); return tuple(a + (b - a) * w for a, b in zip(prof[i], prof[i + 1]))
        return prof[-1]
    def fn(u, v): r, y = pr(v); a = u * 2 * pi; r *= 1 + amp * cos(ribs * a); return (at[0] + r * cos(a), at[1] + y, at[2] + r * sin(a))
    ys = [y for r, y in prof]; surf(m, fn, seg, (len(prof) - 1) * 2, lambda u, v: uvc(k, .5, .9 - .8 * v), (at[0], at[1] + (min(ys) + max(ys)) / 2, at[2]))
def round_tier(R, y0, y1, e=.09): return [(R, y0), (R, y0 + .3 * (y1 - y0)), (R, y1 - e)] + [(R - e + e * cos(a), y1 - e + e * sin(a)) for a in (pi / 8, pi / 4, 3 * pi / 8, pi / 2)] + [(0.001, y1)]
def drip(m, R, y, drops, lo, k, seed):
    r_ = random.Random(seed); D = [((i + r_.uniform(-.25, .25)) / drops * 2 * pi, r_.uniform(.35, 1) * lo, r_.uniform(.5, .72) * pi / drops) for i in range(drops)]
    def Lf(a): return .13 + max(l * math.exp(-(abs((a - c + pi) % (2 * pi) - pi) / w) ** 4) for c, l, w in D)
    def fn(u, v):
        a = u * 2 * pi; L = Lf(a)
        if v < .35: r, yy = (R + .01) * (v / .35), y + .055
        elif v < .5: b = (v - .35) / .15 * pi / 2; r, yy = R + .01 + .075 * sin(b), y - .02 + .075 * cos(b)
        else: w = (v - .5) / .5; bulge = .05 * math.exp(-((w - .86) / .1) ** 2) * X(L, .15, .4); r, yy = R + .085 + bulge - .1 * X(w, .93, 1), y - .02 - L * w
        return (r * cos(a), yy, r * sin(a))
    surf(m, fn, drops * 13, 22, lambda u, v: uvc(k, .5, .15 + .3 * v), (0, y - .4, 0))
def ball(m, c, r, k, nu=8, nv=5, sy=1): surf(m, lambda u, v: (c[0] + r * sin(v * pi) * cos(u * 2 * pi), c[1] + sy * r * cos(v * pi), c[2] + r * sin(v * pi) * sin(u * 2 * pi)), nu, nv, lambda u, v: uvc(k, .5, .1 + .8 * v), c)
def shell(m, a, R, y, s, k): # one piped shell, tail along the ring
    t, o = (-sin(a), 0, cos(a)), (cos(a), 0, sin(a)); c = (R * cos(a), y, R * sin(a))
    def fn(u, v): w = v * pi; th = u * 2 * pi; r = s * .62 * sin(w) ** .8 * (1 - .45 * v) * (1 + .13 * cos(7 * th)); q = s * (.75 - 1.75 * v); return tuple(c[i] + t[i] * q + o[i] * r * cos(th) + (r * sin(th) + s * .12 * sin(w) if i == 1 else 0) for i in range(3))
    surf(m, fn, 21, 6, lambda u, v: uvc(k, .5, .25 + .3 * cos(7 * u * 2 * pi)), c)
def rosette(m, c, s, k, h=1.0, turns=1.1):
    def fn(u, v): th = u * 2 * pi; r = s * (1 - v) ** .62 * (1 + .2 * cos(6 * th)); a = th + v * turns * 2 * pi; return (c[0] + r * cos(a), c[1] + s * h * 1.35 * v, c[2] + r * sin(a))
    surf(m, fn, 30, 9, lambda u, v: uvc(k, .5, .35 + .33 * -cos(6 * u * 2 * pi)), (c[0], c[1] + s * .4, c[2]))
def berry(m, c, s, tilt=0):
    def fn(u, v): w = v * pi; r = s * .62 * sin(w) ** .75 * (1 - .32 * (1 - v) + .1); y = s * (v - .5) * 1.5; th = u * 2 * pi; x, z = r * cos(th), r * sin(th); return (c[0] + x * cos(tilt) - y * sin(tilt), c[1] + s * .72 + y * cos(tilt) + x * sin(tilt), c[2] + z)
    X0, Y0 = CELL["berry"]; surf(m, fn, 14, 9, lambda u, v: ((X0 + 4 + 246 * u) / 1024, (Y0 + 4 + 246 * (1 - v)) / 1024), (c[0], c[1] + s * .72, c[2]))
    top = (c[0] - s * .74 * sin(tilt), c[1] + s * 1.44, c[2])
    for i in range(7): a = i / 7 * 2 * pi; m.flat([top, (top[0] + s * .22 * cos(a - .4), top[1] + .02, top[2] + s * .22 * sin(a - .4)), (top[0] + s * .58 * cos(a), top[1] - s * .12, top[2] + s * .58 * sin(a)), (top[0] + s * .22 * cos(a + .4), top[1] + .02, top[2] + s * .22 * sin(a + .4))], uvc("green", .5, rnd.uniform(.1, .7)), (0, 1, 0))
def tube(m, pts, r, k, n=7):
    def fn(u, v):
        i = min(len(pts) - 2, int(v * (len(pts) - 1))); w = v * (len(pts) - 1) - i; p = tuple(a + (b - a) * w for a, b in zip(pts[i], pts[i + 1])); t = norm(sub(pts[i + 1], pts[i])); q = norm(cross(t, (.13, .9, .41))); s = cross(t, q); a = u * 2 * pi; return tuple(p[j] + r * (q[j] * cos(a) + s[j] * sin(a)) for j in range(3))
    mid = pts[len(pts) // 2]; surf(m, fn, n, len(pts) - 1, lambda u, v: uvc(k, .5, .5), mid)
# ------------------------------------------------ the cake (y = 0 is the table cloth, front = -Z)
m = Mesh(); R1, R2, T0, T1, T2 = 1.95, 1.32, .24, 1.5, 2.42
lathe(m, [(0.01, .0), (1.5, .0), (1.45, .05), (.7, .1), (.6, .15), (2.45, .17), (2.62, .27), (2.58, .3), (2.4, .22), (0.01, .23)], 48, "white"); lathe(m, [(2.6, .25), (2.66, .28), (2.6, .32)], 48, "gold")
lathe(m, round_tier(R1, T0, T1), 72, "cream"); lathe(m, round_tier(R2, T1, T2), 60, "blush"); drip(m, R1, T1, 17, .62, "pink", 3); drip(m, R2, T2, 13, .42, "pink", 5)
for i in range(34): shell(m, i / 34 * 2 * pi, R1 + .05, T0 + .1, .21, "white" if i % 2 else "rose")
for i in range(25): shell(m, i / 25 * 2 * pi, R2 + .05, T1 + .12, .17, "white")
for i in range(12):
    a = (i + .5) / 12 * 2 * pi; c = (1.68 * cos(a), T1 + .05, 1.68 * sin(a)); rosette(m, c, .2, "white" if i % 2 else "cream")
    if i % 2 == 0: berry(m, (c[0], c[1] + .12, c[2]), .24, .25 * cos(a))
    else: ball(m, (c[0], c[1] + .26, c[2]), .085, "gold")
for i in range(44): a = i / 44 * 2 * pi; ball(m, ((R1 + .015) * cos(a), .62, (R1 + .015) * sin(a)), .035, "gold", 6, 4)
for i in range(11): # little piped swags on the lower tier
    a0 = i / 11 * 2 * pi; tube(m, [((R1 + .03) * cos(a0 + w * 2 * pi / 11 / 8), .62 - .17 * sin(w / 8 * pi), (R1 + .03) * sin(a0 + w * 2 * pi / 11 / 8)) for w in range(9)], .026, "rose", 5)
for i in range(150): # sprinkles
    a = rnd.uniform(0, 2 * pi); k = rnd.choice(["teal", "yellow", "blue", "purple", "white", "red"]); r = rnd.choice([rnd.uniform(1.42, 1.93), rnd.uniform(.1, .98)]); y = (T1 if r > R2 else T2) + .075; q = rnd.uniform(0, pi); c = (r * cos(a), y, r * sin(a)); tube(m, [(c[0] - .05 * cos(q), y, c[2] - .05 * sin(q)), (c[0] + .05 * cos(q), y, c[2] + .05 * sin(q))], .019, k, 5)
for i in range(10): # candles in small rosettes
    a = i / 10 * 2 * pi; c = (1.06 * cos(a), T2 + .04, 1.06 * sin(a)); rosette(m, c, .17, "white", .7); x, y = CELL["st%d" % (i % 5)]
    H = .95; surf(m, lambda u, v, c=c: (c[0] + .07 * cos(u * 2 * pi) * (1 if v < .97 else .8), c[1] + .06 + H * v, c[2] + .07 * sin(u * 2 * pi) * (1 if v < .97 else .8)), 10, 14, lambda u, v, x=x, y=y: ((x + 64) / 1024, (y + 8 + 32 * u + 180 * v) / 1024), (c[0], c[1] + .5, c[2]))
    ball(m, (c[0], c[1] + .06 + H, c[2]), .068, "white", 8, 4, .5); tube(m, [(c[0], c[1] + 1.0, c[2]), (c[0] + .008, c[1] + 1.06, c[2]), (c[0] + .015, c[1] + 1.13, c[2])], .012, "wick", 5)
surf(m, lambda u, v: (.52 * v * cos(u * 2 * pi), 1.02 + .33 * v * sin(u * 2 * pi), -(R1 + .13) + .05 * v ** 6), 32, 5, lambda u, v: uvc("white", .5, .2), (0, 1.02, 0)); tube(m, [(.52 * cos(i / 32 * 2 * pi), 1.02 + .33 * sin(i / 32 * 2 * pi), -(R1 + .1)) for i in range(33)], .03, "gold", 6)
zf = -(R1 + .16); tube(m, [(.19, .84, zf), (.19, 1.2, zf), (.27, 1.13, zf)], .042, "pink", 6); tube(m, [(-.12 + .125 * cos(i / 20 * 2 * pi), 1.02 + .18 * sin(i / 20 * 2 * pi), zf) for i in range(21)], .042, "pink", 6)
for x, z, k in ((-3.3, -3.0, "rose"), (-2.0, -3.9, "cream"), (3.1, -3.3, "rose"), (1.9, -4.1, "cream")): # cupcakes
    lathe(m, [(0.01, .0), (.3, .0), (.42, .42), (.38, .44), (0.01, .44)], 40, "wrap", (x, 0, z), 20, .04); rosette(m, (x, .42, z), .4, k, .95, 1.4); ball(m, (x, 1.0, z), .1, "red", 9, 6)
    for i in range(9): a = rnd.uniform(0, 6.28); ball(m, (x + .27 * cos(a), .62 + rnd.uniform(-.06, .1), z + .27 * sin(a)), .025, rnd.choice(["teal", "yellow", "blue", "purple"]), 5, 3)
for x, z, h in ((-3.8, -1.6, 1.4), (3.7, -1.2, 1.7), (3.2, 2.4, 1.3)): # bows on the presents
    for q in range(5): a = q / 5 * 2 * pi; tube(m, [(x + (.32 - .3 * cos(w / 10 * 2 * pi)) * cos(a) + .13 * sin(w / 10 * 2 * pi) * -sin(a), h + .1 + .16 * sin(w / 10 * pi), z + (.32 - .3 * cos(w / 10 * 2 * pi)) * sin(a) + .13 * sin(w / 10 * 2 * pi) * cos(a)) for w in range(11)], .05, "wrap", 5)
    ball(m, (x, h + .16, z), .11, "gold")
allf = m.f; q = -(-len(allf) // 10)
for i in range(10): m.f = allf[i * q:(i + 1) * q]; m.save("cake%d.mesh" % i)
# ------------------------------------------------ table cloth with real folds, lace edge
def cl(u, v):
    a = u * 2 * pi
    if v < .3: r = 5.5 * v / .3; return (r * cos(a), .02, r * sin(a))
    w = (v - .3) / .7; f = sin(17 * a) + .45 * sin(29 * a + 1.3); e = X(w, .04, .5); return ((5.5 + .06 + .3 * w + .2 * f * e * w ** .6) * cos(a), .02 - .06 * (1 - (1 - min(1, w * 9)) ** 2) - 2.35 * w, (5.5 + .06 + .3 * w + .2 * f * e * w ** .6) * sin(a))
m = Mesh(); surf(m, cl, 230, 26, lambda u, v: (u * 26, max(.004, min(.996, (v - .3) / .7)) if v > .3 else .004), (0, -1, 0)); m.save("cloth.mesh")
S = 512; im = Image.new("RGB", (S, S), (250, 246, 240)); d = ImageDraw.Draw(im)
for y in range(0, S, 4): d.line((0, y, S, y), fill=(244, 239, 232))
for x in range(0, S, 4): d.line((x, 0, x, S), fill=(246, 241, 235))
d.rectangle((0, 330, S, 344), fill=(238, 150, 172)); d.rectangle((0, 356, S, 361), fill=(238, 150, 172)); d.rectangle((0, 400, S, S), fill=(238, 150, 172))
for i in range(5): c = i * 128; d.ellipse((c - 62, 372, c + 62, 490), fill=(255, 253, 250)); [d.ellipse((c + 42 * cos(k * pi / 4) - 7, 432 + 38 * sin(k * pi / 4) - 7, c + 42 * cos(k * pi / 4) + 7, 432 + 38 * sin(k * pi / 4) + 7), fill=(238, 150, 172)) for k in range(8)]; d.ellipse((c - 14, 418, c + 14, 446), fill=(238, 150, 172))
im.save(os.path.join(OUT, "cloth.png"))
# ------------------------------------------------ balloon, pillow, duvet
m = Mesh(); surf(m, lambda u, v: ((1.5 * sin(v * pi) ** .92 * (1 - .22 * v ** 2) * cos(u * 2 * pi)), 1.75 - 3.6 * v * (1 - .04 * v) + .0, 1.5 * sin(v * pi) ** .92 * (1 - .22 * v ** 2) * sin(u * 2 * pi)), 36, 24, lambda u, v: (u, v), (0, .1, 0))
surf(m, lambda u, v: ((.05 + .16 * v) * cos(u * 2 * pi), -1.68 - .2 * v, (.05 + .16 * v) * sin(u * 2 * pi)), 12, 2, lambda u, v: (.1, .8), (0, -1.78, 0)); m.save("balloon.mesh")
im = Image.new("RGB", (512, 512), (226, 226, 226)); p = Image.new("L", (512, 512), 0); d = ImageDraw.Draw(p); d.ellipse((330, 70, 400, 180), fill=255); d.ellipse((410, 180, 432, 215), fill=200); p = p.filter(ImageFilter.GaussianBlur(9)); im.paste((255, 255, 255), (0, 0), p)
g = Image.new("L", (1, 512)); [g.putpixel((0, y), int(95 * X(y, 230, 512) ** 1.4)) for y in range(512)]; im.paste((120, 120, 120), (0, 0), g.resize((512, 512))); im.save(os.path.join(OUT, "balloon.png"))
def se(x, p): return math.copysign(abs(x) ** p, x)
def pillow(u, v): a, b = u * 2 * pi, (v - .5) * pi; x, z = se(cos(a), .42), se(sin(a), .42); k = cos(b) ** .55; e = max(abs(x), abs(z)) * k; return (.5 * x * k * (1 - .06 * abs(z)), .5 * se(sin(b), .9) * (1 - .32 * e ** 6) + .012 * sin(9 * x + 4 * z) * k, .5 * z * k * (1 - .06 * abs(x)))
m = Mesh(); surf(m, pillow, 64, 26, lambda u, v: (pillow(u, v)[0] + .5, pillow(u, v)[2] + .5), (0, 0, 0)); m.save("pillow.mesh")
def duv(u, v): # soft cover: puffy squares on top, hanging sides with folds (unit box, y from -0.5 to 0.5)
    x, z = (u - .5) * 1.0, (v - .5) * 1.0; X_ = x * 1.5; side = max(0, abs(X_) - .5); xx = math.copysign(min(abs(X_), .5) + (.035 * (1 - math.exp(-side * 30))), X_)
    y = .3 + .16 * (abs(sin(xx * 5 * pi)) * abs(sin(z * 6 * pi))) ** .35 - 3.1 * side; xx += math.copysign(.018 * sin(z * 34) * min(1, side * 9), X_); return (xx, y + .02 * sin(z * 11 + x * 7), z)
m = Mesh(); surf(m, duv, 90, 72, lambda u, v: (u, v), (0, -5, 0)); m.save("duvet.mesh")
im = Image.new("RGB", (1024, 1024), (236, 128, 160)); d = ImageDraw.Draw(im); C = [(246, 190, 206), (252, 232, 190), (238, 132, 164), (190, 220, 214), (250, 246, 240)]
for i in range(8):
    for j in range(8):
        x, y = i * 128, j * 128; d.rectangle((x, y, x + 127, y + 127), fill=C[(i * 2 + j * 3) % 5]); k = (i + j) % 3; c = C[(i * 2 + j * 3 + 2) % 5]
        if k == 0: [d.ellipse((x + 64 + 24 * cos(a * 1.2566) - 15, y + 64 + 24 * sin(a * 1.2566) - 15, x + 64 + 24 * cos(a * 1.2566) + 15, y + 64 + 24 * sin(a * 1.2566) + 15), fill=c) for a in range(5)]; d.ellipse((x + 52, y + 52, x + 76, y + 76), fill=(255, 214, 110))
        elif k == 1: [d.ellipse((x + 20 + 40 * a, y + 20 + 40 * b, x + 32 + 40 * a, y + 32 + 40 * b), fill=c) for a in range(3) for b in range(3)]
        else: [d.line((x, y + q, x + 127, y + q), fill=c, width=6) for q in range(12, 128, 26)]
        for q in range(0, 128, 14): d.line((x + q, y + 5, x + q + 7, y + 5), fill=(255, 255, 255), width=2); d.line((x + 5, y + q, x + 5, y + q + 7), fill=(255, 255, 255), width=2)
im.save(os.path.join(OUT, "quilt.png")); im2 = Image.new("RGB", (1024, 1024), (58, 112, 146)); d = ImageDraw.Draw(im2)
for i in range(0, 1024, 128): d.rectangle((i, 0, i + 40, 1023), fill=(44, 86, 118)); d.rectangle((i + 60, 0, i + 68, 1023), fill=(196, 214, 222))
o = Image.new("RGB", (1024, 1024), (58, 112, 146)); q = im2.rotate(90); im2 = Image.blend(im2, q, .5); im2.save(os.path.join(OUT, "quiltb.png"))
# ------------------------------------------------ round rug: woven rings with a border pattern and fringe
S = 1536; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = S / 2; R = 700
for i in range(260): a = i / 260 * 2 * pi; d.line((c + R * cos(a), c + R * sin(a), c + (R + 56) * cos(a + .008), c + (R + 56) * sin(a + .008)), fill=(238, 226, 200, 255), width=9)
for r, col in ((R, (44, 82, 108)), (R - 30, (232, 216, 184)), (R - 48, (44, 82, 108)), (R - 170, (232, 216, 184)), (R - 190, (190, 88, 76)), (R - 330, (232, 216, 184)), (R - 350, (74, 128, 132)), (R - 480, (232, 216, 184)), (R - 500, (226, 184, 104))): d.ellipse((c - r, c - r, c + r, c + r), fill=(*col, 255))
def dia(a, r, s, col): x, y = c + r * cos(a), c + r * sin(a); d.polygon([(x + s * cos(a), y + s * sin(a)), (x - s * .8 * sin(a), y + s * .8 * cos(a)), (x - s * cos(a), y - s * sin(a)), (x + s * .8 * sin(a), y - s * .8 * cos(a))], fill=(*col, 255))
for n, r, s, col, c2 in ((36, R - 109, 46, (232, 216, 184), (190, 88, 76)), (26, R - 260, 50, (232, 216, 184), (44, 82, 108)), (18, R - 415, 44, (232, 216, 184), (190, 88, 76)), (8, R - 600, 50, (190, 88, 76), (232, 216, 184))): [dia(i / n * 2 * pi, r, s, col) or dia(i / n * 2 * pi, r, s * .5, c2) for i in range(n)]
n = Image.effect_noise((S, S), 46).convert("L").filter(ImageFilter.GaussianBlur(1.1)); a = im.getchannel("A"); sh = Image.merge("RGB", [n] * 3); rgb = ImageChops.multiply(im.convert("RGB"), sh.point(lambda v: int(min(255, 205 + (v - 128) * 1.1))))
w = ImageDraw.Draw(rgb); [w.ellipse((c - r, c - r, c + r, c + r), outline=None) for r in ()]; rgb.putalpha(a); rgb.resize((1024, 1024), Image.LANCZOS).save(os.path.join(OUT, "rug.png"))
# ------------------------------------------------ glow pictures
def pix(S, f):
    im = Image.new("RGBA", (S, S)); p = im.load()
    for y in range(S):
        for x in range(S): p[x, y] = f((x + .5) / S * 2 - 1, (y + .5) / S * 2 - 1)
    return im
c8 = lambda v: int(max(0, min(255, v)))
def core(x, y): r = math.hypot(x, y); w = math.exp(-(r / .2) ** 2); g = math.exp(-(r / .42) ** 2) * X(r, 1, .7); return (c8(90 + 190 * w + 40 * g), c8(190 + 90 * w), 255, c8(255 * min(1, w * 1.2 + g * .72)))
pix(384, core).save(os.path.join(OUT, "orb1.png"))
def swirl(x, y):
    r = math.hypot(x, y); a = math.atan2(y, x); s = max(0, cos(3 * a - 9 * r)) ** 5 * X(r, .1, .28) * X(r, .9, .55); s2 = max(0, cos(5 * a - 14 * r + 1)) ** 14 * X(r, .15, .3) * X(r, .98, .6); k = min(1, s + s2); h = .5 + .5 * sin(a * 2 + r * 5); return (c8(150 + 105 * s2 + 60 * h), c8(225 - 70 * h + 60 * s2), 255, c8(235 * k))
pix(384, swirl).save(os.path.join(OUT, "orb2.png"))
def ring(x, y):
    r = math.hypot(x, y); a = math.atan2(y, x); k = 0
    for q, (R_, e, ph) in enumerate(((.72, .75, 0), (.84, .55, 1.6))): rr = math.hypot(x * cos(ph) + y * sin(ph), (-x * sin(ph) + y * cos(ph)) / e); k = max(k, math.exp(-((rr - R_) / .018) ** 2) * (.35 + .65 * max(0, cos(a * (q + 1) + q)) ** 2) + .3 * math.exp(-((rr - R_) / .06) ** 2) * max(0, cos(a * (q + 1) + q)))
    return (c8(214 + 60 * k), c8(240), 255, c8(255 * min(1, k)) if r < .99 else 0)
pix(384, ring).save(os.path.join(OUT, "orb3.png"))
def star(x, y): r = math.hypot(x, y); k = math.exp(-(abs(x) * 22 + abs(y) * 2.6)) + math.exp(-(abs(y) * 22 + abs(x) * 2.6)) + .8 * math.exp(-(r / .1) ** 2) + .25 * math.exp(-(r / .32) ** 2); k *= X(r, 1, .7); return (c8(205 + 80 * k), c8(240 + 20 * k), 255, c8(255 * min(1, k)))
pix(192, star).save(os.path.join(OUT, "spark.png"))
def flame(x, y):
    yy = (1 - y) / 2; h = X(yy, .22, .92); w = .2 * math.sin(pi * min(1, h ** .62)) ** .9 * (1.25 - .55 * h) if 0 < h < 1 else 0; b = X(abs(x), w + .035, w - .03) if w > 0 else 0; r = math.hypot(x, (yy - .5) * 1.7); g = .34 * math.exp(-(r / .42) ** 2) * X(r, .98, .6); hot = X(abs(x), w * .8, 0) * (1 - h) if w > 0 else 0
    a = b * (.55 + .45 * X(h, 0, .18)) + g * (1 - b); q = (255, 150 + 90 * (1 - h) + 30 * hot, 40 + 190 * hot) if h > .1 else (150, 170, 255); q = q if b > .3 else (255, 176, 84); return (c8(q[0]), c8(q[1]), c8(q[2]), c8(255 * min(1, a)))
pix(256, flame).save(os.path.join(OUT, "flame.png"))
# ------------------------------------------------ soft shading: walls (dark at floor and ceiling), clothes, floor shadow
def shade(name, f, S=256): im = Image.new("RGBA", (S, S)); p = im.load(); [p.__setitem__((x, y), (24, 18, 20, c8(255 * f((x + .5) / S, (y + .5) / S)))) for x in range(S) for y in range(S)]; im.save(os.path.join(OUT, name))
shade("ao_wall.png", lambda x, y: min(.62, .34 * math.exp(-(1 - y) / .09) + .42 * math.exp(-y / .06) + .2 * math.exp(-x / .04) + .2 * math.exp(-(1 - x) / .04)))
shade("ao_room.png", lambda x, y: min(.6, .24 * math.exp(-(1 - y) / .1) + .3 * math.exp(-y / .13) + .32 * math.exp(-x / .09) + .32 * math.exp(-(1 - x) / .09)))
shade("ao_floor.png", lambda x, y: .75 * (X(max(abs(x - .5), abs(y - .5)), .5, .36)) ** 1.5)
shade("ao_cloth.png", lambda x, y: .2 * X(y, .45, 1) ** 1.6 + .13 * math.exp(-x / .07) + .13 * math.exp(-(1 - x) / .07) + .07 * math.exp(-y / .05))
im = Image.new("RGB", (512, 256), (238, 212, 176)) # lamp shade: warm in the middle
p = im.load(); [p.__setitem__((x, y), (255, c8(250 - 60 * abs(y / 255 - .55) ** 1.2 * 2), c8(222 - 150 * abs(y / 255 - .55) ** 1.1 * 1.7 - (10 if x % 32 < 2 else 0)))) for x in range(512) for y in range(256)]; im.save(os.path.join(OUT, "shade.png"))
# wall paper: fine damask leaves on stripes
S = 512; im = Image.new("RGBA", (S, S), (255, 255, 255, 0)); d = ImageDraw.Draw(im); [d.rectangle((x, 0, x + 127, S), fill=(255, 255, 255, 34)) for x in (0, 256)]; [d.line((x, 0, x, S), fill=(150, 110, 80, 60), width=2) for x in (0, 128, 256, 384)]
def leafp(cx, cy, s, a, col): pts = [(cx + s * (t * cos(a) - .28 * sin(t * pi) * w * sin(a)), cy + s * (t * sin(a) + .28 * sin(t * pi) * w * cos(a))) for w, ts in ((1, range(11)), (-1, range(10, -1, -1))) for t in [q / 10 for q in ts]]; d.polygon(pts, fill=col)
for cx, cy in ((64, 128), (192, 384), (320, 128), (448, 384)):
    for k, a in enumerate((-90, -40, -140, 20, 160, 90)): leafp(cx, cy, (74, 56, 56, 40, 40, 52)[k], math.radians(a), (255, 255, 255, 88) if k < 3 else (150, 120, 90, 60))
    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(206, 150, 110, 120)); d.line((cx, cy + 40, cx, cy + 96), fill=(150, 120, 90, 60), width=4)
im.save(os.path.join(OUT, "wallpaper.png"))
F = lambda s: ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", s); im = Image.new("RGBA", (2048, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(im); W = "HAPPY BIRTHDAY"; C = [(236, 98, 120), (250, 196, 84), (84, 176, 170), (122, 146, 222), (190, 132, 208)]
pts = [(x, 26 + 74 * sin(pi * x / 2048)) for x in range(0, 2049, 16)]; d.line(pts, fill=(250, 246, 236, 255), width=7)
for i, ch in enumerate(W):
    x = 40 + i * 141; y = 30 + 74 * sin(pi * (x + 65) / 2048)
    if ch == " ": continue
    d.polygon([(x, y), (x + 130, y), (x + 130, y + 150), (x + 65, y + 196), (x, y + 150)], fill=C[i % 5]); w = d.textbbox((0, 0), ch, font=F(104)); d.text((x + 65 - (w[0] + w[2]) / 2, y + 2), ch, font=F(104), fill=(255, 253, 248))
im.save(os.path.join(OUT, "banner.png")); print("pictures done")
