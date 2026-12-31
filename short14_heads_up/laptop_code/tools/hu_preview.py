"""python hu_preview.py folder first last+1 out.mp4 [width] [kbit] : small film with voice and captions out of film/<folder>. Numbers in the corner = clip."""
import sys, os, json, glob, subprocess
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"
fo, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; w = int(sys.argv[5]) if len(sys.argv) > 5 else 720; kb = int(sys.argv[6]) if len(sys.argv) > 6 else 4600; h = w * 16 // 9; z = w / 1080
W = json.load(open(R + "kit/heads_up_words_exact.json", encoding="utf-8")); COL = {"narrator": (255, 255, 255), "hero": (255, 255, 255)}; F = ImageFont.truetype("C:/Windows/Fonts/tahomabd.ttf", int(104 * z))
CLIPS = [0, 26, 53, 91, 119, 155, 178, 219, 260, 283, 313, 353, 389, 422, 460, 480, 513, 542, 577, 598, 624, 668, 701, 749, 784, 825, 869, 896, 921, 936, 950, 963, 998, 1027]
def word(f):
    t = f / 30; c = None
    for i, q in enumerate(W):
        n = W[i + 1]["start"] if i + 1 < len(W) else q["end"]
        if q["start"] <= t + 1e-4 < max(n, q["end"]): c = q
    return c
v = sorted(glob.glob(R + "kit/*.flac")); print([os.path.basename(x) for x in v][:2], "...", len(v)); lst = R + "look/voice.txt"; open(lst, "w").write("".join(f"file '{x.replace(chr(92), '/')}'\n" for x in v))
p = subprocess.Popen([CC, "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-f", "concat", "-safe", "0", "-i", lst, "-filter_complex", f"[1:a]atrim={a / 30:.5f}:{b / 30:.5f},asetpts=PTS-STARTPTS[s]", "-map", "0:v", "-map", "[s]", "-c:v", "h264_qsv", "-preset", "slow", "-pix_fmt", "nv12", "-b:v", f"{kb}k", "-maxrate", f"{kb * 3 // 2}k", "-bufsize", f"{kb * 2}k", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
BASE = int(os.environ.get("BASE", "0")); CUT = int(os.environ.get("CUT", "0"))   # pictures before CUT come from BASE + number
for f in range(a, b):
    im = Image.open(R + f"film/{fo}/{f + (BASE if f < CUT else 0):05d}.jpg").convert("RGB").resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im); q = word(f)
    if q: d.text((w / 2, 1335 * z), q["word"], font=F, fill=COL.get(q.get("speaker"), (255, 255, 255)), stroke_width=int(9 * z), stroke_fill=(0, 0, 0), anchor="ms")
    p.stdin.write(im.tobytes())
p.stdin.close(); assert p.wait() == 0; print(out, round(os.path.getsize(out) / 1e6, 2), "MB", (b - a) / 30, "s")
