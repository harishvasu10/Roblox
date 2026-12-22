"""Our own seamless surface textures (brick, cobble, siding, shingles, asphalt, planks, concrete, plaster).
Saved as light/dark overlays so they keep each part's own colour."""
import os, numpy as np
OUT = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy")
S = 1024; rng = np.random.default_rng(5); Y, X = np.mgrid[0:S, 0:S]
def noise(beta, ax=1, ay=1):
    f = np.hypot(np.fft.fftfreq(S)[:, None] * S * ay, np.fft.fftfreq(S)[None] * S * ax); f[0, 0] = 1
    n = np.fft.ifft2(np.fft.fft2(rng.standard_normal((S, S))) / f ** beta).real; return (n - n.mean()) / n.std()
def save(name, d):
    d = np.clip(d, -.85, .6); a = (np.abs(d) * 255).astype(np.uint8); c = np.where(d > 0, 255, 0).astype(np.uint8)
    np.ascontiguousarray(np.dstack([c, c, c, a])).tofile(os.path.join(os.environ["TEMP"], f"tile_{name}.raw"))
def sm(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
fine, mid, big = noise(.3), noise(1), noise(1.7)
def blocks(nx, ny, shift=.5):
    h, w = S / ny, S / nx; r = (Y // h).astype(int); x = (X + (r % 2) * w * shift) % S; c = (x // w).astype(int) % nx
    t = rng.uniform(-1, 1, (ny, nx))[r, c]; return x % w, Y % h, w, h, t
u, v, w, h, t = blocks(4, 10); e = np.minimum(np.minimum(u, w - u), np.minimum(v, h - v)) + mid * 1.2
save("brick", np.where(e < 5, .34 + fine * .05, t * .15 + fine * .06 + mid * .05 - .06) - .28 * (sm(e, 11, 5) * (e >= 5)) * (v > h / 2) + .10 * (sm(e, 12, 6) * (e >= 5)) * (v <= h / 2))
# cobbles
n = 9; P = np.array([((i + .5 + rng.uniform(-.27, .27)) * S / n, (j + .5 + rng.uniform(-.27, .27)) * S / n) for i in range(n) for j in range(n)]); T = rng.uniform(-1, 1, n * n)
f1 = np.full((S, S), 1e9); f2 = f1.copy(); idx = np.zeros((S, S), int)
for k, (a, b) in enumerate(P):
    dx = np.abs(X - a); dx = np.minimum(dx, S - dx); dy = np.abs(Y - b); dy = np.minimum(dy, S - dy); d = (dx ** 3 + dy ** 3) ** (1 / 3)
    m = d < f1; f2 = np.where(m, f1, np.minimum(f2, d)); idx = np.where(m, k, idx); f1 = np.where(m, d, f1)
g = f2 - f1 + mid * 1.5; save("cobble", np.where(g < 9, -.5 + fine * .05, T[idx] * .13 + fine * .05 + mid * .05 + .04 - .3 * sm(g, 26, 9)))
def boards(ny, gap, grain): h = S / ny; v = Y % h; t = rng.uniform(-1, 1, ny)[(Y // h).astype(int)]; return v, h, t
gr = noise(1.1, .06, 1.6); v, h, t = boards(6, 0, 0); save("siding", gr * .035 + t * .03 + big * .03 + .08 * sm(v, 14, 0) - .42 * sm(v, h - 16, h - 5))
gr = noise(1.0, .05, 1.4); v, h, t = boards(4, 0, 0); save("plank", gr * .085 + t * .11 + fine * .02 - .6 * (sm(v, 6, 1) + sm(v, h - 6, h - 1)))
save("wood", gr * .08 + big * .04)
u, v, w, h, t = blocks(7, 8); j = rng.uniform(0, 1, 1); sh = t * .15 + fine * .07 + mid * .05 - .5 * sm(v, h - 14, h - 3) + .1 * sm(v, 20, 0) - .45 * (sm(u, 6, 1) + sm(u, w - 6, w - 1)); save("shingle", sh); save("shingleR", np.rot90(sh))
save("asphalt", fine * .13 + mid * .05 + big * .05 + .22 * (fine > 2.1)); save("concrete", fine * .045 + mid * .06 + big * .05); save("plaster", fine * .025 + mid * .035 + big * .02)
g = np.rint(X / 8) + np.rint(Y / 8); save("fabric", .05 * np.sin(X * np.pi / 4) * np.sin(Y * np.pi / 4) + mid * .03)
