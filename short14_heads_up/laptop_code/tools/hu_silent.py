"""python hu_silent.py film/<folder> clipA clipB out.mp4 width kbit : film WITHOUT sound, clip number in the corner. Clips 1 to 3 come from pictures 10000+.
python hu_silent.py strip film/<folder> out.jpg n,n,n : pictures side by side"""
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; C = json.load(open(R + "kit/heads_up_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]
if sys.argv[1] == "strip":
    L = [int(x) for x in sys.argv[4].split(",")]; w, h = 300, 533; S = Image.new("RGB", (min(6, len(L)) * w, -(-len(L) // 6) * h)); F = ImageFont.truetype("tahomabd.ttf", 28)
    for i, f in enumerate(L): im = Image.open(R + f"{sys.argv[2]}/{f:05d}.jpg").resize((w, h), Image.LANCZOS); ImageDraw.Draw(im).text((6, 2), str(f), font=F, fill="white", stroke_width=3, stroke_fill="black"); S.paste(im, (i % 6 * w, i // 6 * h))
    S.save(sys.argv[3], quality=88); print(S.size); sys.exit()
fo, A, B, out, w, kb = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6]); h = w * 16 // 9; F = ImageFont.truetype("tahomabd.ttf", int(64 * w / 1080)); n = 0
st = [int(c["startFrame"]) for c in C] + [5124]
p = subprocess.Popen([CC, "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-an", "-c:v", "h264_qsv", "-preset", "slow", "-pix_fmt", "nv12", "-b:v", f"{kb}k", "-maxrate", f"{kb * 3 // 2}k", "-bufsize", f"{kb * 2}k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for k in range(A, B + 1):
    for f in range(st[k - 1], st[k]):
        im = Image.open(R + f"{fo}/{f + (10000 if f < 91 else 0):05d}.jpg").convert("RGB"); im = im if im.size == (w, h) else im.resize((w, h), Image.LANCZOS); ImageDraw.Draw(im).text((int(.03 * w), int(.02 * w)), str(k), font=F, fill="white", stroke_width=max(2, int(6 * w / 1080)), stroke_fill="black"); p.stdin.write(im.tobytes()); n += 1
p.stdin.close(); assert p.wait() == 0; print(out, round(os.path.getsize(out) / 1e6, 2), "MB", n, "pictures", round(n / 30, 2), "s")
