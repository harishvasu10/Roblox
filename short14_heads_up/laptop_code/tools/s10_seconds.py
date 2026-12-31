"""python s10_seconds.py video.mp4 out.jpg [step] : one finished picture every <step> pictures (30 = every second) with captions, as a sheet in look"""
import sys, subprocess
from PIL import Image, ImageDraw
F = "HOME_FOLDER/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc"; R = "SHORT14_FOLDER/"; st = int(sys.argv[3]) if len(sys.argv) > 3 else 30; W, H, C = 216, 384, 11
p = subprocess.Popen([F + "/ffmpeg.exe", "-v", "error", "-threads", "3", "-i", R + sys.argv[1], "-vf", f"scale={W}:{H}", "-f", "image2pipe", "-c:v", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, cwd=F); L = []; i = 0
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    if i % st == st // 2: L.append((i, Image.frombytes("RGB", (W, H), b)))
    i += 1
s = Image.new("RGB", (W * C, H * ((len(L) + C - 1) // C)))
for k, (f, im) in enumerate(L): s.paste(im, (k % C * W, k // C * H)); ImageDraw.Draw(s).text((k % C * W + 4, k // C * H + H - 16), f"{f / 30:.1f}", fill="white", stroke_width=2, stroke_fill="black")
s.save(R + "look/" + sys.argv[2], quality=86); print(i, "pictures")
