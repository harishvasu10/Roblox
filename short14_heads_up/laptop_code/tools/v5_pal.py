# the upper jaw with one closed, smooth, ridged roof (the old one had open edges that looked like torn flaps)
import os, struct, sys, shutil
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
R = "SHORT14_FOLDER\\"; C = "HOME_FOLDER\\AppData\\Local\\Roblox\\Versions\\version-f5b76192db064e09\\content\\bubbleboy\\"
b = open(R + "assets\\bubbleboy\\s12_p2_mthU.mesh", "rb").read(); h = b.index(b"\n") + 1; hs, vs, fs = struct.unpack_from("<HBB", b, h); nv, nf = struct.unpack_from("<II", b, h + 4)
D = np.dtype([("p", "<f4", 3), ("n", "<f4", 3), ("u", "<f4", 2), ("t", "u1", 4), ("c", "u1", 4)]); v = np.frombuffer(b, D, nv, h + hs).copy(); F = np.frombuffer(b, "<u4", nf * 3, h + hs + nv * vs).reshape(-1, 3).copy(); ce = np.array((-0.0015, .4558, .5314)); P = v["p"] + ce
n = 49 * 90; s = nv - n; Q = P[s:].reshape(90, 49, 3); print("old roof", nv, n, Q[0, 0], Q[0, 24], Q[-1, 0], Q[-1, 24])
assert abs(Q[-1, 24, 2] - 9.2) < .05 and abs(Q[0, 0, 2] + 7.2) < .05, "the roof is not the last piece"
ar = np.linspace(-1.28, 1.28, 400); gx, gz = 7.2 * np.sin(ar) / np.sin(1.28), 4.6 - 11.8 * np.cos(ar) ** .8; w = lambda z: np.interp(z, gz[200:], gx[200:], right=7.2)
u, k = np.meshgrid(np.linspace(-1, 1, 49), np.linspace(0, 1, 90)); z = -7.15 + 16.35 * k ** 1.7
def surf(u, z): a = np.abs(u); H = 3.3 * (1 - np.exp(-(z + 7.15) / 1.5)); y = -.35 + H * (1 - a ** 2.6) ** .75; y = y + .11 * np.sin(z * 3.4 + 1.2 * a) * (1 - a ** 2) * np.clip((z + 6.6) / 1.5, 0, 1) * np.clip((6 - z) / 5, .25, 1) - .10 * np.exp(-(u / .035) ** 2) * np.clip((z + 6) / 2, 0, 1); return np.stack([u * (w(z) + .15), y, z], -1)
N0 = surf(u, z); du = surf(np.clip(u + .004, -1, 1), z) - surf(np.clip(u - .004, -1, 1), z); dz = surf(u, z + .02) - surf(u, z - .02); N = np.cross(du, dz); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9; N *= -np.sign(N[..., 1:2] + 1e-9)
v["p"][s:] = N0.reshape(-1, 3) - ce; v["n"][s:] = N.reshape(-1, 3)
lo, hi = v["p"].min(0), v["p"].max(0); c = (lo + hi) / 2; v["p"] -= c; c = c + ce
out = b"version 2.00\n" + struct.pack("<HBBII", 12, 40, 12, nv, nf) + v.tobytes() + F.astype("<u4").tobytes()
for d in (C, R + "assets\\bubbleboy\\"): open(d + "s12_q5_mthU.mesh", "wb").write(out)
print("MF: V3(%g, %g, %g), V3(%g, %g, %g)" % (*(hi - lo), *c))
