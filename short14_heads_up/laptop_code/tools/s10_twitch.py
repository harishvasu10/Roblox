"""python s10_twitch.py folder a b : how far the background (upper left, 432 x 432 of the picture) moves from picture to picture, in pixels: a twitch shows as one odd step"""
import sys, subprocess
try:
    import numpy as np
except ImportError:
    from PIL import Image
    import tempfile, os
    d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); o = os.path.join(tempfile.gettempdir(), "s10_twitch.bin")
    with open(o, "wb") as f:
        for i in range(a, b): f.write(Image.open(rf"SHORT14_FOLDER\{d}\{i:04d}.jpg").convert("L").crop((0, 100, 432, 532)).tobytes())
    sys.exit(subprocess.call([r"C:\Program Files\Blender Foundation\Blender 5.3\5.3\python\bin\python.exe", __file__, o, str(a), str(b)]))
P = np.fromfile(sys.argv[1], np.uint8).reshape(-1, 432, 432).astype(float); a = int(sys.argv[2]); w = np.outer(np.hanning(432), np.hanning(432)); G = [np.fft.fft2((p - p.mean()) * w) for p in P]
for k in range(1, len(P)):
    F = G[k - 1].conj() * G[k]; c = np.fft.ifft2(F / (np.abs(F) + 1e-3)).real; y, x = np.unravel_index(c.argmax(), c.shape); print(a + k, (x + 216) % 432 - 216, (y + 216) % 432 - 216, end=" | ")
