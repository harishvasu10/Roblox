"""four views of the empty beach -> one wide soft picture for behind the teeth"""
import subprocess, numpy as np
FF = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"
R = "SHORT14_FOLDER/"; W, H = 540, 960
def rd(n):
    b = subprocess.run([FF, "-v", "error", "-i", R + "look/f2/%04d.jpg" % n, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
V = [(a, rd(n)) for a, n in ((-42, 5220), (-14, 5215), (14, 5210), (42, 5204))]
F = H / 2 / np.tan(np.radians(29)); p = np.arctan((480 - 230 / 568 * 960) / F)
OW, OH = 1024, 384
th = np.radians(np.linspace(-56, 56, OW))[None].repeat(OH, 0); el = np.radians(np.linspace(20, -19, OH))[:, None].repeat(OW, 1)
out = np.zeros((OH, OW, 3)); ws = np.zeros((OH, OW, 1))
for a, im in V:
    d = th - np.radians(a); x, y, z = np.cos(el) * np.sin(d), np.sin(el), np.cos(el) * np.cos(d)
    y2, z2 = y * np.cos(p) + z * np.sin(p), z * np.cos(p) - y * np.sin(p); z2 = np.where(z2 > .1, z2, np.nan)
    u, v = W / 2 + F * x / z2, H / 2 - F * y2 / z2; ok = (u > 1) & (u < W - 2) & (v > 1) & (v < H - 2)
    ui, vi = np.nan_to_num(u, nan=0).clip(0, W - 1).astype(int), np.nan_to_num(v, nan=0).clip(0, H - 1).astype(int)
    w = (ok * np.clip((np.radians(16.6) - abs(d)) / np.radians(4), .001, 1))[..., None]; out += im[vi, ui] * w; ws += w
o = (out / np.maximum(ws, 1e-6)).clip(0, 255).astype(np.uint8)
print("empty", float((ws <= 0).mean()))
for f in (R + "assets/bubbleboy/", "HOME_FOLDER/AppData/Local/Roblox/Versions/version-f5b76192db064e09/content/bubbleboy/", R + "look/"):
    subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-i", "-", "-vf", "gblur=1.6", f + "s12_q5_mouthview.png"], input=o.tobytes())
