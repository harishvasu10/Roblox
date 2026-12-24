"""Camera maths shared by safe3.py and solve.py. A dump row: [frame, clip, [p3, look3, right3], view angle, head cf, jaw cf, parts in picture, Lag, Lily, Max, dial]; all places in place coordinates."""
import math, json
X0, X1, Y0, Y1 = 150, 888, 288, 1248
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def norm(a): m = math.sqrt(dot(a, a)); return (a[0] / m, a[1] / m, a[2] / m)
def corners(d, f):
    out = []
    for b, m in ((d[0], f[4]), (d[1], f[5])):
        if not m: return None
        p, r, u = m[0:3], m[3:6], m[6:9]; k = cross(r, u)
        for x in (b[0], b[3]):
            for y in (b[1], b[4]):
                for z in (b[2], b[5]): out.append(tuple(p[i] + r[i] * x + u[i] * y + k[i] * z for i in range(3)))
    return out
def base(f):
    c = f[2]; p, d, R = c[0:3], norm(c[3:6]), c[6:9]; r0 = norm(cross(d, (0, 1, 0))); u0 = cross(r0, d)
    return p, math.atan2(d[0], d[2]), math.asin(max(-1, min(1, d[1]))), math.atan2(dot(R, u0), dot(R, r0)), d
def cam(b, back=0, yaw=0, pitch=0, v=70):
    """the same steps as view() in Flights.luau"""
    p, y0, a0, roll, d = b; q = tuple(p[i] - d[i] * back for i in range(3)); y, a = y0 + math.radians(yaw), a0 + math.radians(pitch); l = (math.sin(y) * math.cos(a), math.sin(a), math.cos(y) * math.cos(a))
    r0 = norm(cross(l, (0, 1, 0))); u0 = cross(r0, l); c, s = math.cos(roll), math.sin(roll); r = tuple(r0[i] * c + u0[i] * s for i in range(3)); u = tuple(u0[i] * c - r0[i] * s for i in range(3)); return q, l, r, u, 960 / math.tan(math.radians(v) / 2)
def px(c, w):
    q, l, r, u, k = c; e = (w[0] - q[0], w[1] - q[1], w[2] - q[2]); z = dot(e, l)
    if z < .4: return None
    return 540 + k * dot(e, r) / z, 960 - k * dot(e, u) / z
def box(c, P):
    X = [px(c, w) for w in P]
    if None in X: return None
    return min(q[0] for q in X), min(q[1] for q in X), max(q[0] for q in X), max(q[1] for q in X)
def ok(b, e=1.5): return b is not None and b[0] >= X0 - e and b[2] <= X1 + e and b[1] >= Y0 - e and b[3] <= Y1 + e
def inpic(b): return b is not None and b[2] > 0 and b[0] < 1080 and b[3] > 0 and b[1] < 1920
def load(p): return json.load(open(p))
