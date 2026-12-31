"""small copy of the whole film from the pictures, film time in the corner, 9 parts: Blender python v2_mini.py [N processes]
-> look/mini_page/p1.mp4 ... p9.mp4 (432x768, all 30 pictures a second, no sound, no captions)"""
import sys, os, subprocess, time
sys.path.append(r"C:\Python313\Lib\site-packages")
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
R = "SHORT14_FOLDER/"; FF = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; O = R + "look/mini_page/"; B = [round(5229 * k / 9) for k in range(10)]
def part(k):
    t = time.time(); F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
    p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "432x768", "-r", "30", "-i", "-", "-c:v", "h264_qsv", "-global_quality", "28", "-pix_fmt", "nv12", "-movflags", "+faststart", f"{O}p{k + 1}.mp4"], stdin=subprocess.PIPE)
    for n in range(B[k], B[k + 1]):
        im = Image.open(f"{R}frames_k2/{n:04d}.jpg"); im.draft("RGB", (432, 768)); im = im.convert("RGB").resize((432, 768), Image.BILINEAR)
        d = ImageDraw.Draw(im); d.rectangle((0, 0, 92, 28), fill=(0, 0, 0)); d.text((6, 3), f"{n // 1800}:{n / 30 % 60:05.2f}", font=F, fill=(255, 255, 255)); p.stdin.write(im.tobytes())
    p.stdin.close(); return k + 1, p.wait(), round(os.path.getsize(f"{O}p{k + 1}.mp4") / 1e6, 2), round(time.time() - t)
if __name__ == "__main__":
    os.makedirs(O, exist_ok=True)
    with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 5) as ex:
        for r in ex.map(part, range(9)): print(*r, flush=True)
