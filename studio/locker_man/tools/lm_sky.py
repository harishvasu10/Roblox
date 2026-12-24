"""Day sky, six pictures day_*.png for the game folder (blender python): blue above, pale at the horizon, a few soft clouds that stay inside each side picture."""
import numpy as np, os
from lm_lib import png
N = 512
u, v = np.meshgrid(np.linspace(-1, 1, N), np.linspace(1, -1, N))
HOR, MID, TOP, GRD = (np.array(c, float) for c in ((236, 226, 208), (150, 196, 234), (72, 134, 206), (196, 206, 196)))
def grad(e):
    a = np.clip(e / 28, 0, 1)[..., None]; b = np.clip((e - 22) / 60, 0, 1)[..., None]
    c = HOR + (MID - HOR) * a ** .7; c = c + (TOP - c) * b
    return np.where((e < 0)[..., None], HOR + (GRD - HOR) * np.clip(-e / 12, 0, 1)[..., None], c)
def noise(seed):
    r = np.random.default_rng(seed); out = np.zeros((N, N)); amp = 1
    for k in (4, 8, 16, 32, 64):
        g = r.random((2 * k + 2, k + 2)); x = (u + 1) / 2 * k; y = (1 - v) * k; i, j = np.minimum(y.astype(int), 2 * k), x.astype(int); f, h = y - i, x - j; f = f * f * (3 - 2 * f); h = h * h * (3 - 2 * h)
        out += amp * ((g[i, j] * (1 - h) + g[i, j + 1] * h) * (1 - f) + (g[i + 1, j] * (1 - h) + g[i + 1, j + 1] * h) * f); amp *= .55
    return (out - out.min()) / (out.max() - out.min())
e = np.degrees(np.arctan2(v, np.sqrt(1 + u * u)))
for n, s in (("Bk", 3), ("Ft", 5), ("Lf", 8), ("Rt", 11)):
    w = np.clip((1 - abs(u)) / .25, 0, 1) * np.clip((v - .12) / .15, 0, 1) * np.clip((.92 - v) / .2, 0, 1)
    k = np.clip((noise(s) - .52) / .22, 0, 1) * w; c = grad(e); png(c + (np.array([252, 250, 246.]) - c) * (k * .85)[..., None], f"day_{n}")
r = np.sqrt(u * u + v * v) + 1e-6; png(grad(np.degrees(np.arctan2(1, r))), "day_Up"); png(grad(-np.degrees(np.arctan2(1, r))), "day_Dn"); print("sky ok")