"""every picture of the finished 4K file, decoded: count, black pictures, pictures unlike both neighbours; and the same small picture made from our own frames"""
import subprocess, io, numpy as np, json
from PIL import Image
F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc" + "\\"; R = r"SHORT14_FOLDER" + "\\"
p = subprocess.Popen([F + "ffmpeg.exe", "-v", "warning", "-i", R + "butterfingers_final_4k_music.mp4", "-map", "0:v", "-vf", "scale=72:128:flags=area,format=rgb24", "-c:v", "png", "-f", "image2pipe", "-"], stdout=subprocess.PIPE, stderr=open(R + "look\\odd4k.txt", "w"), cwd=F); A = []
buf = b''
while True:
    q = p.stdout.read(1 << 16); buf += q
    while True:
        k = buf.find(b'IEND\xaeB`\x82')
        if k < 0: break
        A.append(np.asarray(Image.open(io.BytesIO(buf[:k + 8])).convert('L'), np.float32)); buf = buf[k + 8:]
    if not q: break
print("pictures", len(A), "exit", p.wait(), "messages:", open(R + "look\\odd4k.txt").read()[:300]); C = set(int(x) for x in open(R + "tools\\v2_cuts.txt").read().split(","))
print("dark", [i for i, a in enumerate(A) if a.mean() < 12]); d = lambda a, b: float(np.abs(a - b).mean())
odd = [(i, round(d(A[i], A[i - 1]), 1), round(d(A[i], A[i + 1]), 1), round(d(A[i - 1], A[i + 1]), 1)) for i in range(1, len(A) - 1) if i not in C and i + 1 not in C and min(d(A[i], A[i - 1]), d(A[i], A[i + 1])) > 6 and d(A[i - 1], A[i + 1]) < .6 * min(d(A[i], A[i - 1]), d(A[i], A[i + 1]))]; print("odd", odd)
print("two same pictures in a row", [i for i in range(1, len(A)) if d(A[i], A[i - 1]) < .02])