"""The soft bulge of the gray egg under our boy's jacket: a wide, low cloth hill with folds and seams (E_bulge, tinted with the colour of the jacket) and the zipper that runs over it (E_bulgezip).
"<blender python.exe>" eh_bulge.py b1     writes the meshes and joins their lines into src/EHProps.luau (only while nothing is filmed).
Frame = body of the boy: x picture left, y up, front -z. The surface formula is repeated in Cast13.luau (PE.bulgeZ)."""
import sys, numpy as np
import eh_mesh as EM
from eh_mesh import *
VER = sys.argv[1]; Z0, H, YC = -.55, .68, -.24
def rho(x, y):
    d = y - YC; ry = np.where(d > 0, .92, .74); rx = .98 - .10 * np.clip(d, 0, 1); return np.sqrt((x / rx) ** 2 + (d / ry) ** 2)
def hill(x, y): return np.clip(1 - rho(x, y) ** 2.3, 0, 1) ** 1.2
def folds(x, y):
    q = rho(x, y); a = np.arctan2(y - YC, x); w = np.clip((q - .34) / .3, 0, 1) * np.clip((1.02 - q) / .22, 0, 1)
    f = .013 * np.sin(7 * a + 2.6 * np.sin(2 * a + .6) + 1.5 * q) * (1 + .6 * np.sin(3 * a + 1)) * w                                             # drawn cloth all round the edge
    for x0, y0, x1, y1, k in ((-.16, .16, -.62, .52, .040), (.18, .12, .60, .56, .038), (-.30, -.58, -.70, -.78, .036), (.26, -.60, .72, -.74, .038), (-.42, .02, -.86, .10, .030), (.44, -.04, .88, .04, .030)):   # six real creases that pull to the shoulders and the hem
        d = np.array([x1 - x0, y1 - y0]); L = np.hypot(*d); d = d / L; s = (x - x0) * d[0] + (y - y0) * d[1]; n = -(x - x0) * d[1] + (y - y0) * d[0] + .03 * np.sin(s * 9); u = np.clip(s / L, 0, 1); f = f - k * np.exp(-(n / .035) ** 2) * np.sin(u * pi) ** .7 + .6 * k * np.exp(-((n - .075) / .045) ** 2) * np.sin(u * pi) ** .7
    return f * np.clip(np.abs(x) / .14, 0, 1)
def z(x, y): return Z0 - H * hill(x, y) - folds(x, y) * (hill(x, y) > .004)
def sheet(u, v): x = (u * 2 - 1) * 1.0; y = YC + np.where(v > .5, (v * 2 - 1) * .94, (v * 2 - 1) * .76); return np.stack([x, y, z(x, y)], -1)
def cloth(P, N):
    x, y = P[:, 0], P[:, 1]; f = folds(x, y); c = 1 + np.clip(f * 7, -.30, .10); c = c * (1 - .16 * np.exp(-((np.abs(x) - .30) / .012) ** 2)); st = (np.sin(y * 62) > .1) * np.exp(-((np.abs(x) - .335) / .010) ** 2); c = c * (1 - .28 * st); c = c * (1 - .10 * np.clip((-.45 - y) / .4, 0, 1)); return np.tile(A3(255, 255, 255), (len(P), 1)) * np.clip(c, .5, 1)[:, None]
m = surf(sheet, 150, 150); P, N, U, F = m.all(); N = np.where((N[:, 2] > 0)[:, None], -N, N); keep = hill(P[:, 0], P[:, 1])[F].max(1) > 0; o = Mesh(); o.add(P, N, U, F[keep]); write(VER, "bulge", [(o, cloth)])
ys = np.linspace(YC + .90, YC - .72, 61); T = []; X = np.array([-.055, .055])
G = np.stack([np.repeat(X[None], 61, 0), np.repeat(ys[:, None], 2, 1), np.repeat((z(0 * ys, ys) - .016)[:, None], 2, 1)], -1); n = np.gradient(z(0 * ys, ys), ys); NN = nrm(np.stack([0 * ys, n, -np.ones(61)], -1)); t = Mesh(); t.add(G.reshape(-1, 3), np.repeat(NN, 2, 0), np.zeros((122, 2)), grid(2, 61)); T.append((t, (24, 44, 50)))
s = np.r_[0, np.cumsum(np.hypot(np.diff(ys), np.diff(z(0 * ys, ys))))]; q = np.arange(.02, s[-1], .082)
for i, d in enumerate(q): y = np.interp(d, s, ys); zz = z(np.array(0.), np.array(y)); a = np.degrees(np.arctan(np.interp(y, ys[::-1], n[::-1]))); T.append((box((.078, .036, .034), (.02 if i % 2 else -.02, y, float(zz) - .030), .008, rot("x", a)), (206, 214, 220)))
write(VER, "bulgezip", T); manifest("eh_props.py + eh_props2.py + eh_bulge.py")
