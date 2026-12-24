"""python safe.py ../dump_v3.json   -> counts per clip: is his whole head inside the safe box (x 150-888, y 288-1248 of 1080x1920), and is it there at all?"""
import json, math, sys
from filmio import CUT, N
X0, X1, Y0, Y1 = 150, 888, 288, 1248
def pts(d, f):
    """head and jaw corners in camera space (right, up, forward)"""
    out = []
    for b, m in ((d[0], f[4]), (d[1], f[5])):
        if not m: return None
        p, r, u = m[0:3], m[3:6], m[6:9]; k = [r[1] * u[2] - r[2] * u[1], r[2] * u[0] - r[0] * u[2], r[0] * u[1] - r[1] * u[0]]  # Roblox: z axis = right x up
        for x in (b[0], b[3]):
            for y in (b[1], b[4]):
                for z in (b[2], b[5]): q = [p[i] + r[i] * x + u[i] * y + k[i] * z for i in range(3)]; out.append((q[0], q[1], -q[2]))
    return out
def move(P, back=0, yaw=0, pitch=0):
    """camera steps back along its view, then turns right by yaw and up by pitch (degrees)"""
    cy, sy, cp, sp = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), math.cos(math.radians(pitch)), math.sin(math.radians(pitch)); o = []
    for x, y, z in P: z += back; x, z = x * cy - z * sy, x * sy + z * cy; y, z = y * cp - z * sp, y * sp + z * cp; o.append((x, y, z))
    return o
def box(P, v):
    """picture box x0 y0 x1 y1 of the points in 1080x1920; None if one is behind the camera"""
    if min(p[2] for p in P) < .5: return None
    k = 960 / math.tan(math.radians(v) / 2); X = [540 + k * p[0] / p[2] for p in P]; Y = [960 - k * p[1] / p[2] for p in P]; return min(X), min(Y), max(X), max(Y)
def ok(b, e=1): return b is not None and b[0] >= X0 - e and b[2] <= X1 + e and b[1] >= Y0 - e and b[3] <= Y1 + e
if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); C = {}
    for f in d[2]:
        c = C.setdefault(f[1] or 0, [0, 0, 0, 0, None, 0, []]); c[0] += 1; P = pts(d, f)
        if f[6] > 0:
            c[1] += 1; b = P and box(P, f[3])
            if not ok(b): c[2] += 1
            if b is None or b[2] < 0 or b[0] > 1080 or b[3] < 0 or b[1] > 1920: c[3] += 1
            c[4] = c[4] or b; c[5] = b; c[6].append((b[1] + b[3]) / 2 if b else 0)
    t = [0, 0, 0]; r = lambda b: "behind" if b is None else " ".join(f"{x:.0f}" for x in b)
    for n in sorted(C):
        c = C[n]
        if c[1]: t[0] += c[1]; t[1] += c[2]; t[2] += c[3]; print(f"{n:3d} frames {c[0]:3d} he is in {c[1]:3d} | out of box {c[2]:3d} | no head {c[3]:3d} | first {r(c[4])} | last {r(c[5])} | mid y {sum(c[6]) / len(c[6]):.0f}")
    print("all frames", len(d[2]), "with him", t[0], "FAIL box", t[1], "FAIL no head", t[2])
