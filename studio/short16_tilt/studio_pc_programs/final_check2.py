# the finished film against the pictures on disk (after one common colour curve) and against the approved review's colours
import subprocess, numpy as np, os
from PIL import Image
S = r'C:\Users\HP\Downloads\roblox_studio_short16'; W, H = 54, 96
b = subprocess.run([S + r'\ffmpeg\bin\ffmpeg.exe', '-v', 'error', '-i', S + r'\tilt_4k\tilt_final.mp4', '-map', '0:v', '-vf', f'scale={W}:{H}:flags=area', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
A = np.frombuffer(b.stdout, np.uint8).reshape(-1, H, W, 3)[:, :60].astype(np.float32); print('pictures', len(A), 'decoder messages', repr(b.stderr.decode()[:300]))
G = np.zeros_like(A)
for n in range(len(A)):
    im = Image.open(S + rf'\rec\film4k\{n:04d}.jpg'); im.draft('RGB', (270, 480)); G[n] = np.asarray(im.convert('RGB').resize((W, H), Image.BOX))[:60]
x = np.c_[G[::20].reshape(-1, 3), np.ones(len(G[::20]) * 60 * W)]; M = np.linalg.lstsq(x, A[::20].reshape(-1, 3), rcond=None)[0]; print('common colour curve', M.round(3).tolist())
v = np.array([abs(G[n] @ M[:3] + M[3] - A[n]).mean() for n in range(len(A))]); print('usual difference', np.median(v).round(2), 'largest', [(int(n), round(float(v[n]), 1)) for n in v.argsort()[::-1][:8]])
print('fits a neighbour better', [n for n in range(1, len(A) - 1) if min(abs(G[k] @ M[:3] + M[3] - A[n]).mean() for k in (n - 1, n + 1)) < v[n] - .3][:20])
o = np.load(S + r'\rec\review54.npy')[:, :60].astype(np.float32); c = A[:1374:5] - o[:1374:5]; print('0 to 1373 against the approved review: mean colour', c.mean((0, 1, 2)).round(2), 'picture difference', abs(c).mean().round(2))
