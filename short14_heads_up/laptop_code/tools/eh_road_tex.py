"""<blender python> eh_road_tex.py : three flat grounds, 1024x1024 = 12 x 12 studs, seamless, plus one very soft large stain layer -> assets/bubbleboy/eh_r_*.png"""
import numpy as np, os
from PIL import Image
O = "SHORT14_FOLDER/assets/bubbleboy/"; N = 1024; R = np.random.default_rng(5)
def noise(s): # seamless soft noise, s = size of the spots in points
    f = np.fft.fft2(R.normal(0, 1, (N, N))); q = np.hypot(np.fft.fftfreq(N)[:, None], np.fft.fftfreq(N)[None]); x = np.fft.ifft2(f * np.exp(-(q * s) ** 2 * 2)).real; return x / x.std()
def save(n, c, a=None):
    c = np.clip(c, 0, 255).astype(np.uint8); im = Image.fromarray(c)
    if a is not None: im.putalpha(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
    im.save(O + n + ".png"); print(n, im.size, im.mode)
Y, X = np.mgrid[0:N, 0:N].astype(float)
def rows(nx, ny, joint, col, var, jcol, grain):
    w, h = N / nx, N / ny; j = np.floor(Y / h).astype(int); x = (X + (j % 2) * w / 2) % N; i = np.floor(x / w).astype(int) % nx
    d = np.minimum(np.minimum(x % w, w - x % w), np.minimum(Y % h, h - Y % h)); k = np.clip((d - joint / 2) / 1.6 + .5, 0, 1) # soft edge, no steps
    t = R.normal(0, 1, (ny, nx)).clip(-1.6, 1.6)[j, i]; u = R.normal(0, 1, (ny, nx)).clip(-1.6, 1.6)[j, i]
    c = np.array(col, float) * (1 + var * t)[..., None] + (u * var * 60)[..., None] * np.array([1, 0, -1.])
    c = c * (1 + grain * .5 * noise(1.0) + grain * .7 * noise(9))[..., None]
    return c * k[..., None] + np.array(jcol, float) * (1 - k)[..., None]
save("eh_r_a", rows(3, 4, 4.5, (200, 190, 176), .014, (150, 141, 130), .020))     # A: slabs 4 x 3 studs
save("eh_r_c", rows(10, 20, 4.0, (188, 134, 110), .034, (158, 122, 104), .024))    # C: bricks 1.2 x .6 studs
g = (1 + .035 * noise(.8) + .022 * noise(2.6) + .012 * noise(26))[..., None]
save("eh_r_b", np.array((122, 122, 126), float) * g)                               # B: asphalt
save("eh_r_p", np.array((186, 178, 168), float) * (1 + .018 * noise(.8) + .012 * noise(3) + .010 * noise(30))[..., None]) # B: plain plaza
s = noise(120) + .6 * noise(50); save("eh_r_s", np.zeros((N, N, 3)) + (70, 62, 58), 255 * .085 * np.clip(s * .5 + .5, 0, 1.6)) # soft stains, over all three
