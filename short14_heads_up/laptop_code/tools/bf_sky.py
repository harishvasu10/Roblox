"""(run with the python inside Blender, then bf_sky_save.py) Skies of Butterfingers: night (soft clouds, small stars, ONE moon towards +Z), day, dawn. Six faces each -> bf1_<name>_<face>.png. python bf_sky.py night|day|dawn"""
import os, sys, numpy as np
O = os.environ["LOCALAPPDATA"] + "/Roblox/Versions/version-f5b76192db064e09/content/bubbleboy/"; S = 1024; W = sys.argv[1]
rs = np.random.RandomState(4); T = rs.rand(64, 64, 64).astype(np.float32)
def noise(P):
    i = np.floor(P).astype(int); f = P - i; f = f * f * (3 - 2 * f); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + T[(i[..., 0] + a) % 64, (i[..., 1] + b) % 64, (i[..., 2] + c) % 64] * np.abs(1 - a - f[..., 0]) * np.abs(1 - b - f[..., 1]) * np.abs(1 - c - f[..., 2])
    return r
def fbm(P, n=5): return sum(noise(P * 2 ** k + 7 * k) * .5 ** k for k in range(n)) / sum(.5 ** k for k in range(n))
def sm(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def ramp(e, st): return np.stack([np.interp(e, [s[0] for s in st], [s[1][k] for s in st]) for k in range(3)], -1)
v, u = np.meshgrid((np.arange(S) + .5) / S * 2 - 1, (np.arange(S) + .5) / S * 2 - 1, indexing="ij"); o = np.ones_like(u)
RAY = {"Ft": (u, -v, -o), "Bk": (-u, -v, o), "Lf": (-o, -v, -u), "Rt": (o, -v, u), "Up": (u, o, v), "Dn": (u, -o, -v)}
star = np.random.RandomState(9).normal(size=(2600, 3)); star /= np.linalg.norm(star, axis=1)[:, None]; mag = np.random.RandomState(8).rand(2600) ** 3
MOON = np.array((-.52, .60, 1.)); MOON /= np.linalg.norm(MOON); SUN = np.array((.75, .10, 1.)); SUN /= np.linalg.norm(SUN)
for f, r in RAY.items():
    D = np.stack(r, -1).astype(np.float32); D /= np.linalg.norm(D, axis=-1, keepdims=True); e = D[..., 1]; h = np.maximum(e, 0) + .22
    Q = np.stack([D[..., 0] / h * 1.5 + 20, e * 1.2 + 3, D[..., 2] / h * 1.5 + 20], -1); w = fbm(Q * .7 + 9, 3)[..., None]; c = fbm(Q + w * 1.4); c2 = fbm(Q * 1.02 + w * 1.4 + np.array((.10, .05, .12))); vis = sm(e, .02, .22)
    if W == "night":
        C = ramp(e, [(-1, (22, 26, 46)), (-.05, (58, 58, 84)), (.0, (156, 112, 96)), (.05, (112, 92, 116)), (.14, (54, 66, 122)), (.36, (24, 38, 92)), (1, (9, 16, 50))]); cl = sm(c, .50, .74) * vis
        if f != "Dn":
            P = star @ np.stack([D[S // 2, S // 2]]).T; a = np.array(r[0].shape); idx = np.where(P[:, 0] > .45)[0]; ax = {"Ft": 2, "Bk": 2, "Lf": 0, "Rt": 0, "Up": 1}[f]
            for k in idx:
                s = star[k] / abs(star[k][ax]); uu = {"Ft": s[0], "Bk": -s[0], "Lf": -s[2], "Rt": s[2], "Up": s[0]}[f]; vv = s[2] if f == "Up" else -s[1]
                if abs(uu) > .995 or abs(vv) > .995 or star[k][1] < .03: continue
                x, y = (uu + 1) / 2 * S, (vv + 1) / 2 * S; R = .75 + 1.1 * mag[k]; x0, y0 = int(x) - 4, int(y) - 4; yy, xx = np.mgrid[max(0, y0):min(S, y0 + 9), max(0, x0):min(S, x0 + 9)]
                g = np.exp(-((xx + .5 - x) ** 2 + (yy + .5 - y) ** 2) / R ** 2) * (.45 + .55 * mag[k]) * (1 - cl[yy, xx]); C[yy, xx] += g[..., None] * np.array((235, 240, 255))
        lit = np.clip((c - c2) * 5 + .5, 0, 1); m = (D * MOON).sum(-1); C = C * (1 - cl[..., None] * .72) + cl[..., None] * .72 * (np.array((46, 58, 106)) + lit[..., None] * np.array((54, 58, 70)) + sm(m, .6, 1)[..., None] * np.array((40, 44, 50)))
        ang = np.degrees(np.arccos(np.clip(m, -1, 1))); C += (np.exp(-(ang / 7.) ** 2) * 34)[..., None] * np.array((.8, .9, 1.2)); disc = sm(ang, 2.35, 2.22); mm = fbm(D * 60 + 3, 4); C = C * (1 - disc[..., None]) + disc[..., None] * (np.array((250, 246, 226)) * (.80 + .30 * sm(mm, .38, .62))[..., None])
    elif W == "day":
        C = ramp(e, [(-1, (120, 140, 130)), (-.02, (196, 216, 226)), (.04, (190, 220, 240)), (.25, (104, 172, 232)), (1, (40, 108, 204))]); cl = sm(c, .52, .66) * vis; lit = np.clip((c - c2) * 7 + .62, 0, 1); C = C * (1 - cl[..., None] * .96) + cl[..., None] * .96 * (np.array((178, 196, 222)) + lit[..., None] * np.array((76, 58, 33)))
    else:
        s = (D * SUN).sum(-1); warm = sm(s, -.4, 1)[..., None]; A = ramp(e, [(-1, (110, 90, 110)), (-.02, (255, 196, 150)), (.06, (255, 172, 140)), (.2, (236, 150, 170)), (.45, (148, 132, 190)), (1, (84, 104, 180))]); B = ramp(e, [(-1, (100, 90, 116)), (-.02, (232, 176, 176)), (.12, (206, 156, 188)), (.4, (128, 126, 188)), (1, (84, 104, 180))]); C = A * warm + B * (1 - warm)
        cl = sm(c, .48, .68) * vis; lit = np.clip((c - c2) * 6 + .5, 0, 1)[..., None]; C = C * (1 - cl[..., None] * .9) + cl[..., None] * .9 * (np.array((170, 118, 160)) * (1 - lit) + lit * (np.array((255, 176, 150)) * warm + np.array((244, 170, 190)) * (1 - warm))); C += (np.exp(-(np.degrees(np.arccos(np.clip(s, -1, 1))) / 16) ** 2) * 60)[..., None] * np.array((1, .8, .5))
    C += rs.uniform(-1.2, 1.2, C.shape); np.ascontiguousarray(np.clip(C, 0, 255).astype(np.uint8)).tofile(os.environ["TEMP"] + f"/bf1_{W}_{f}.raw")
print("ok", W)
