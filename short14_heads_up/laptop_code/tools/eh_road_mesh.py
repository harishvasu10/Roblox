"""<blender python> eh_road_mesh.py : new models only, no file in src is touched. Lines for EHProps.luau go to look/road_lines.txt (used by fix16.py)
eh_p7_bridge.mesh = the bridge without its bumpy paving; eh_r_way.mesh = one smooth road strip over the hump, with picture coordinates (12 studs = one picture)"""
import sys, os, struct, shutil, numpy as np
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T); os.chdir(T)
import eh_mesh as EM
R = os.path.dirname(T) + "/"
src = open(T + "/eh_props.py", encoding="utf-8").read(); a = src.index('if want("bridge"):'); b = src.index("\n# ----", a) if "\n# ----" in src[a:] else src.index("\nif want(", a)
blk = src[a:b]; q = "m = boxes(SZ, TT, np.array(RR)); T.append((m, percol(m, CC))); T.append((surf(lambda u, v: np.stack([-4.35"
assert blk.count(q) == 1; blk = blk.replace(q, "T.append((surf(lambda u, v: np.stack([-4.35").replace("- .02 - .10 * np.abs(u - .5)", "- .16")
g = {}; exec("from eh_mesh import *\nimport numpy as np\nwant = lambda n: True\ndef W(n, parts): write('p7', n, parts)\n" + blk, g)
# road strip: middle line, height as deck() in S13a / S13f
z = np.concatenate([np.arange(-60, -8, 2.), np.arange(-8, 24, .4), np.arange(24, 132, 1.5)]); cx = np.where(z > 24, 6 * np.sin((z - 24) * .025), 0.); h = 1.55 * np.exp(-((z - 8) / 7) ** 2) + .055
w = np.where(np.abs(z - 8) < 13.2, 4.28, 4.66); M = np.stack([cx, h, z], 1); d = np.gradient(M, axis=0); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(M, axis=0), axis=1))]
sd = np.stack([d[:, 2], 0 * z, -d[:, 0]], 1); sd /= np.linalg.norm(sd, axis=1)[:, None]; n = np.cross(d, sd); n /= np.linalg.norm(n, axis=1)[:, None]; n[n[:, 1] < 0] *= -1
K = np.linspace(-1, 1, 7); P = (M[:, None] + sd[:, None] * (w[:, None] * K)[..., None]); U = np.stack([(w[:, None] * K) / 12 + .5, np.broadcast_to(s[:, None] / 12, (len(z), 7))], -1); N = np.broadcast_to(n[:, None], P.shape)
# outer edge goes down 0.2 so that no gap is seen beside the road
E = []
for k in (0, 6): e = P[:, k].copy(); e[:, 1] -= .2; E.append(e)
P = np.concatenate([E[0][:, None], P, E[1][:, None]], 1); U = np.concatenate([U[:, :1], U, U[:, -1:]], 1); N = np.concatenate([N[:, :1], N, N[:, -1:]], 1); c = P.shape[1]
i = (np.arange(len(z) - 1)[:, None] * c + np.arange(c - 1)).ravel()[:, None]; F = np.concatenate([i + [0, 1, c], i + [1, c + 1, c]]).astype("<u4"); P, N, U = P.reshape(-1, 3), N.reshape(-1, 3), U.reshape(-1, 2)
bad = np.einsum("ij,ij->i", np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]), N[F].sum(1)) < 0; F[bad] = F[bad][:, ::-1]
lo, hi = P.min(0), P.max(0); ce = (lo + hi) / 2; v = np.zeros(len(P), np.dtype([("p", "<f4", 3), ("n", "<f4", 3), ("u", "<f4", 2), ("t", "i1", 4), ("c", "u1", 4)])); v["p"] = P - ce; v["n"] = N; v["u"] = U; v["t"] = (127, 0, 0, 127); v["c"] = 255
f = "eh_r_way.mesh"; open(os.path.join(EM.OUT, f), "wb").write(b"version 2.00\n" + struct.pack("<HBBII", 12, 40, 12, len(v), len(F)) + v.tobytes() + F.tobytes()); shutil.copy2(os.path.join(EM.OUT, f), os.path.join(EM.SAFE, f))
L = [EM.LINES["bridge"].replace("E_bridge ", "E_bridgeflat "), '\tE_way = {V(%g,%g,%g), V(%g,%g,%g), "road", "eh_r_way"},' % (*(hi - lo), *ce)]
open(R + "look/road_lines.txt", "w").write("\n".join(L)); print("\n".join(L)); print("way", len(P), "points", len(F), "faces, facing up:", bool((np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])[:, 1] >= -1e-6).mean() > .7))
