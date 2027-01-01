# qcopy.py : for every finished 4K piece tilt_4k\cap\c_NNNN.mp4: checks it (number of pictures, black, repeated) and makes the small copy tilt_4k\q\q_NNNN.mp4 (540 x 960, under 3.9 MB)
import os, glob, subprocess, numpy as np
S = r'C:\Users\HP\Downloads\roblox_studio_short16'; T = S + r'\tilt_4k'; FF = S + r'\ffmpeg\bin\ffmpeg.exe'; os.makedirs(T + r'\q', exist_ok=True); low = 0x4000
P = {int(l.split('-')[0]): int(l.split('-')[1]) for l in open(T + r'\pieces.txt') if '-' in l}
for a in sorted(P):
    c = T + rf'\cap\c_{a:04d}.mp4'; q = T + rf'\q\q_{a:04d}.mp4'
    if not os.path.exists(c) or os.path.exists(q): continue
    k = P[a] - a + 1; rate = int(min(2500, 3.6e6 * 8 / (k / 30) / 1000))
    subprocess.run([FF, '-v', 'error', '-y', '-i', c, '-vf', 'scale=540:960:flags=area', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', f'{rate}k', '-maxrate', f'{int(rate * 1.2)}k', '-bufsize', f'{rate}k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', q + '.t.mp4'], check=True, creationflags=low)
    b = subprocess.run([FF, '-v', 'error', '-i', q + '.t.mp4', '-vf', 'scale=108:192:flags=area', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE, creationflags=low).stdout
    x = np.frombuffer(b, np.uint8).reshape(-1, 192, 108).astype(float); d = abs(np.diff(x, axis=0)).mean((1, 2)); m = x.mean((1, 2))
    jump = [a + i for i in range(1, len(x) - 1) if abs(m[i] - (m[i - 1] + m[i + 1]) / 2) > 4]
    print(f'q_{a:04d}', len(x), 'of', k, 'pictures', 'OK' if len(x) == k else 'WRONG NUMBER', 'black', [a + i for i in range(len(x)) if m[i] < 4], 'repeated', [a + i + 1 for i in range(len(d)) if d[i] < .05], 'flicker', jump, f'{os.path.getsize(q + ".t.mp4") / 1e6:.1f} MB', flush=True)
    os.replace(q + '.t.mp4', q)
