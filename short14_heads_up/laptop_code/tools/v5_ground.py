"""Ground meshes of the fix round: beach sand and sea (x = along the shore, z = out to sea, 0 = the water's edge). The picture on them is bent everywhere, so no pattern repeats. Also grass and lane.
python v5_ground.py folder folder   -> s12_q5_<name>.mesh and src_v5new/S5Props.luau"""
import numpy as np, sys, struct, time
R = r"SHORT14_FOLDER" + "\\"; OUT = [R + "source\\"] + [a.rstrip("\\/") + "\\" for a in sys.argv[1:]]; T0 = time.time(); MAN = []
def axis(lo, a, b, hi, st, g=1.28): # fine between a and b, wider and wider outside
    m = list(np.arange(a, b + st / 2, st)); d = st; x = m[-1]
    while x < hi: d *= g; x = min(hi, x + d); m.append(x)
    d = st; x = m[0]; q = []
    while x > lo: d *= g; x = max(lo, x - d); q.append(x)
    return np.array(q[::-1] + m)
class Wv: # smooth noise of any place: many sines
    def __init__(s, seed, wl, n=14, spread=3.2, main=0.):
        r = np.random.default_rng(seed); k = 2 * np.pi / (wl * r.uniform(.6, 1.7, n)); a = main + r.uniform(-spread, spread, n); s.q = np.c_[k * np.cos(a), k * np.sin(a), r.uniform(0, 6.28, n)]
    def __call__(s, x, z): return sum(np.sin(a * x + b * z + c) for a, b, c in s.q) / np.sqrt(len(s.q) / 2)
def write(name, X, Z, Y, U, V, C, flip=False):
    nx, nz = len(X), len(Z); x, z = np.meshgrid(X, Z); P = np.stack([x, Y, z], -1); dx = np.gradient(Y, X, axis=1); dz = np.gradient(Y, Z, axis=0); N = np.stack([-dx, np.ones_like(Y), -dz], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
    lo, hi = P.reshape(-1, 3).min(0), P.reshape(-1, 3).max(0); ce = (lo + hi) / 2; v = np.zeros(nx * nz, np.dtype([("p", "<f4", 3), ("n", "<f4", 3), ("u", "<f4", 2), ("t", "i1", 4), ("c", "u1", 4)])); v["p"] = P.reshape(-1, 3) - ce; v["n"] = N.reshape(-1, 3); v["u"] = np.stack([U, V], -1).reshape(-1, 2)
    v["t"] = (127, 0, 0, 127); v["c"] = np.dstack([np.clip(C, 0, 255), np.full(Y.shape, 255.)]).reshape(-1, 4).astype(np.uint8); i = np.arange(nx * nz).reshape(nz, nx); a, b, c, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, 1:].ravel(), i[1:, :-1].ravel(); f = np.r_[np.c_[a, c, b], np.c_[a, d, c]].astype("<u4")
    e1, e2 = P.reshape(-1, 3)[f[0, 1]] - P.reshape(-1, 3)[f[0, 0]], P.reshape(-1, 3)[f[0, 2]] - P.reshape(-1, 3)[f[0, 0]]; assert np.cross(e1, e2)[1] > 0
    data = b"version 2.00\n" + struct.pack("<HBBII", 12, 40, 12, len(v), len(f)) + v.tobytes() + f.tobytes()
    for o in OUT: open(o + f"s12_q5_{name}.mesh", "wb").write(data)
    s = hi - lo; MAN.append("\tS5%s = {V(%g,%g,%g), V(%g,%g,%g), \"none\", \"s12_q5_%s\"}," % (name, *np.maximum(s, .001), *ce, name)); print(name, len(v), "points", len(f), "faces", round(time.time() - T0, 1), "s")
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def bent(x, z, st, amp, wl, sd, turn): w1, w2 = Wv(sd, wl), Wv(sd + 1, wl * .8); c, s = np.cos(turn), np.sin(turn); a, b = x + amp * w1(x, z), z + amp * w2(x, z); return (a * c - b * s) / st, (a * s + b * c) / st
# sand
X, Z = axis(-1000, -170, 170, 1000, 2.0), axis(-980, -110, 34, 34, 2.0); x, z = np.meshgrid(X, Z); u, v = bent(x, z, 21., 2.3, 70, 1, .5); y = -.045 * np.maximum(z + .5, 0) - .012 * (1 + Wv(7, 11)(x, z)) * sm(-z, 2, 8)
t = 1 + .030 * Wv(3, 34)(x, z) + .022 * Wv(4, 9)(x, z); c = np.array([255., 247, 230]) * t[..., None]; c[..., 2] *= 1 + .022 * Wv(5, 48)(x, z); write("sand", X, Z, y, u, v, np.minimum(c, 255))
# sea: swells of many lengths, mostly rolling to the beach, flat at the edge
X, Z = axis(-1000, -320, 180, 1000, 1.7), axis(0, 0, 150, 2000, 1.5); x, z = np.meshgrid(X, Z); far = 1 - sm(np.hypot(np.maximum(np.abs(x + 70) - 260, 0), np.maximum(z - 150, 0)), 0, 60); w = .5 * Wv(11, 26, 9, .38, np.pi / 2)(x, z) + .34 * Wv(12, 13, 12, .6, np.pi / 2)(x, z) + .16 * Wv(13, 8, 12, 1.0, np.pi / 2)(x, z); w = np.where(w > 0, np.abs(w) ** 1.35 * 1.1, w * .7)
y = w * .34 * sm(z, 1, 26) * far; u, v = bent(x, z, 52., 7., 84, 21, .22); K = [0, 5, 14, 34, 70, 150, 420, 2020]; col = np.stack([np.interp(z + 5 * Wv(14, 30)(x, z) * sm(z, 2, 20), K, q) for q in ([196, 150, 104, 62, 34, 22, 20, 52], [212, 218, 210, 190, 160, 126, 110, 134], [176, 196, 202, 200, 186, 168, 158, 178])], -1)
write("sea", X, Z, y, u, v, col * (1 + .24 * np.clip(w, -1, 1.4) * far)[..., None])
# grass and lane: flat, bent pictures
for nm, st, amp, sd, tint, k in (("grass", 17., 3.6, 31, (255, 255, 255), .075), ("lane", 12., .0, 41, (255, 255, 255), .05)):
    X, Z = axis(-400, -70, 70, 400, 2.5), axis(-200, -40, 90, 400, 2.5); x, z = np.meshgrid(X, Z); u, v = bent(x, z, st, amp, 40, sd, .3 if amp else 0); c = np.array(tint, float) * (.93 + k * Wv(sd + 3, 26)(x, z) + k * .6 * Wv(sd + 4, 8)(x, z))[..., None]; c[..., 0] *= 1 + .05 * Wv(sd + 5, 33)(x, z); write(nm, X, Z, x * 0, u, v, np.minimum(c, 255))
open(R + "src_v5new\\S5Props.luau", "w").write("-- written by tools/v5_ground.py and v5_props.py\nlocal V = Vector3.new\nreturn {\n" + "\n".join(MAN) + "\n}\n")
