"""small video of the test places with their film time: Blender python v2_testclip.py"""
import sys, subprocess
sys.path.append(r"C:\Python313\Lib\site-packages")
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; FF = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"
P = [(150, 239), (300, 329), (545, 609), (900, 923), (966, 1016), (1140, 1160), (1745, 1770), (2045, 2059), (2240, 2285), (2950, 2990)]
F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 26)
p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "540x960", "-r", "30", "-i", "-", "-c:v", "h264_qsv", "-global_quality", "27", "-pix_fmt", "nv12", "-movflags", "+faststart", R + "look/winner_pays_flicker_test.mp4"], stdin=subprocess.PIPE)
for a, b in P:
    for n in range(a, b + 1):
        im = Image.open(f"{R}look/tank_b/{n:04d}.jpg" if 966 <= n <= 1016 else f"{R}frames_k2/{n:04d}.jpg"); im.draft("RGB", (540, 960)); im = im.convert("RGB").resize((540, 960), Image.LANCZOS)
        d = ImageDraw.Draw(im); d.rectangle((0, 0, 118, 40), fill=(0, 0, 0)); d.text((10, 5), f"{n // 1800}:{n / 30 % 60:04.1f}", font=F, fill=(255, 255, 255)); p.stdin.write(im.tobytes())
p.stdin.close(); print("exit", p.wait())
