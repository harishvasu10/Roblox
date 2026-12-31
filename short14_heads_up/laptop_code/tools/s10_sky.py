"""Sunset that turns to blue dusk, first stars, one moon. blender -b --factory-startup -P s10_sky.py -- <version> -> s10_<v>_sky_<face>.png (already turned the way Studio wants them)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
V = sys.argv[sys.argv.index("--") + 1]; S = 1024; rs = np.random.RandomState(4); T = rs.rand(64, 64, 64).astype(np.float32)
def n3(P):
    i = np.floor(P).astype(int); f = P - i; f = f * f * (3 - 2 * f); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + T[(i[..., 0] + a) % 64, (i[..., 1] + b) % 64, (i[..., 2] + c) % 64] * np.abs(1 - a - f[..., 0]) * np.abs(1 - b - f[..., 1]) * np.abs(1 - c - f[..., 2])
    return r
f3 = lambda P, n=5: sum(n3(P * 2 ** k + 7 * k) * .5 ** k for k in range(n)) / sum(.5 ** k for k in range(n)); ramp = lambda e, st: np.stack([np.interp(e, [s[0] for s in st], [s[1][k] for s in st]) for k in range(3)], -1)
v, u = np.meshgrid((np.arange(S) + .5) / S * 2 - 1, (np.arange(S) + .5) / S * 2 - 1, indexing="ij"); o = np.ones_like(u); RAY = {"Ft": (u, -v, -o), "Bk": (-u, -v, o), "Lf": (-o, -v, -u), "Rt": (o, -v, u), "Up": (u, o, v), "Dn": (u, -o, -v)}
st = np.random.RandomState(9).normal(size=(1500, 3)); st = nrm(st); mg = np.random.RandomState(8).rand(1500) ** 3; MOON = nrm(A3(-.25, .40, 1)); SUN = nrm(A3(.35, .02, 1))
for f, r in RAY.items():
    D = np.stack(r, -1); D /= np.linalg.norm(D, axis=-1, keepdims=True); e = D[..., 1]; h = np.maximum(e, 0) + .22; Q = np.stack([D[..., 0] / h * 1.4 + 20, e * 1.2 + 3, D[..., 2] / h * 1.4 + 20], -1); w = f3(Q * .7 + 9, 3)[..., None]; c, c2 = f3(Q + w * 1.4), f3(Q * 1.02 + w * 1.4 + A3(.10, .05, .12)); vis = sm(e, .02, .20); s = (D * SUN).sum(-1); warm = sm(s, -.5, .95)[..., None]
    A = ramp(e, [(-1, (40, 30, 50)), (-.03, (255, 150, 70)), (.06, (252, 132, 74)), (.16, (226, 100, 104)), (.30, (138, 74, 136)), (.52, (62, 58, 132)), (1, (20, 30, 92))]); B = ramp(e, [(-1, (36, 30, 54)), (-.03, (176, 108, 122)), (.10, (128, 84, 134)), (.30, (72, 62, 130)), (.55, (40, 48, 118)), (1, (20, 30, 92))]); C = A * warm + B * (1 - warm)
    cl = sm(c, .52, .72) * vis; lit = np.clip((c - c2) * 6 + .5, 0, 1)[..., None]
    if f != "Dn":
        ax = {"Ft": 2, "Bk": 2, "Lf": 0, "Rt": 0, "Up": 1}[f]
        for k in np.where(st @ D[S // 2, S // 2] > .45)[0]:
            q = st[k] / abs(st[k][ax]); uu = {"Ft": q[0], "Bk": -q[0], "Lf": -q[2], "Rt": q[2], "Up": q[0]}[f]; vv = q[2] if f == "Up" else -q[1]
            if abs(uu) > .995 or abs(vv) > .995 or st[k][1] < .30: continue
            x, y = (uu + 1) / 2 * S, (vv + 1) / 2 * S; R_ = .8 + 1.2 * mg[k]; x0, y0 = int(x) - 4, int(y) - 4; yy, xx = np.mgrid[max(0, y0):min(S, y0 + 9), max(0, x0):min(S, x0 + 9)]; g = np.exp(-((xx + .5 - x) ** 2 + (yy + .5 - y) ** 2) / R_ ** 2) * (.5 + .5 * mg[k]) * (1 - cl[yy, xx]) * sm(st[k][1], .30, .5); C[yy, xx] += g[..., None] * A3(235, 235, 255)
    C = C * (1 - cl[..., None] * .85) + cl[..., None] * .85 * (A3(88, 56, 108) * (1 - lit) + lit * (A3(255, 142, 92) * warm + A3(150, 96, 140) * (1 - warm))); C += (np.exp(-(np.degrees(np.arccos(np.clip(s, -1, 1))) / 20) ** 2) * 46)[..., None] * A3(1, .7, .3)
    ang = np.degrees(np.arccos(np.clip((D * MOON).sum(-1), -1, 1))); C += (np.exp(-(ang / 6.) ** 2) * 26)[..., None] * A3(1, .95, .9); d = sm(ang, 2.5, 2.36); mm = f3(D * 60 + 3, 4); C = C * (1 - d[..., None]) + d[..., None] * (A3(252, 244, 218) * (.82 + .26 * sm(mm, .38, .62))[..., None]); C = np.clip(C, 0, 255)
    if f in ("Up", "Dn"): C = C[::-1]
    png(C, f"s10_{V}_sky_" + {"Lf": "Rt", "Rt": "Lf"}.get(f, f)); print("sky", f, flush=True)
