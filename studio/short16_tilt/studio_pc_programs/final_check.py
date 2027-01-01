# decodes the whole finished film once: number of pictures, black ones, repeated ones, and whether every picture is the one that is on disk now (the strip with the captions left out)
import subprocess, numpy as np, re
from PIL import Image
S = r'C:\Users\HP\Downloads\roblox_studio_short16'; W, H = 54, 96
b = subprocess.run([S + r'\ffmpeg\bin\ffmpeg.exe', '-v', 'error', '-i', S + r'\tilt_4k\tilt_final.mp4', '-map', '0:v', '-vf', f'scale={W}:{H}:flags=area', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
A = np.frombuffer(b.stdout, np.uint8).reshape(-1, H, W, 3).astype(np.float32); print('pictures', len(A), 'decoder messages', repr(b.stderr.decode()[:300]))
print('black', [n for n in range(len(A)) if A[n].mean() < 4]); d = abs(np.diff(A, axis=0)).mean((1, 2, 3)); print('same as the one before', [n + 1 for n in range(len(d)) if d[n] < .02])
bad = []
for n in range(len(A)):
    im = Image.open(S + rf'\rec\film4k\{n:04d}.jpg'); im.draft('RGB', (270, 480)); g = np.asarray(im.convert('RGB').resize((W, H), Image.BOX)).astype(np.float32)
    v = abs(g[:60] - A[n][:60]).mean()
    if v > 4: bad.append((n, round(float(v), 1)))
print('not the picture on disk', bad[:40], len(bad))
a = subprocess.run([S + r'\ffmpeg\bin\ffmpeg.exe', '-hide_banner', '-i', S + r'\tilt_4k\tilt_final.mp4', '-map', '0:a', '-af', 'volumedetect', '-f', 'null', '-'], stderr=subprocess.PIPE).stderr.decode(); print(re.findall(r'(?:mean|max)_volume: [-\d.]+ dB', a))
