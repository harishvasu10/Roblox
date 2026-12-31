"""(Blender's python) v2_check4k.py [file] : final check of the finished film. Every picture is decoded once by the graphics chip: count, black, white, repeated, unlike both neighbours; sound: loudness, peak, silent places; 8 clips on one sheet (look/final8.jpg)."""
import sys, json, subprocess, re
sys.path.append(r"C:\Python313\Lib\site-packages")
import guard; guard.start("check4k", 15, 1.5, 9)
import numpy as np
from PIL import Image, ImageDraw
F = sys.argv[1] if len(sys.argv) > 1 else "HOME_FOLDER/Downloads/Winner Pays.mp4"; R = "SHORT14_FOLDER/"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"
FP = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); CUT = {c["startFrame"] for c in C}
print(subprocess.run([FP + "\\ffprobe.exe", "-v", "error", "-show_entries", "stream=codec_name,profile,width,height,pix_fmt,color_space,color_range,avg_frame_rate,nb_frames,duration,sample_rate,channels,bit_rate:format=duration,size,bit_rate", "-of", "compact", F], capture_output=True, text=True, cwd=FP).stdout)
au = guard.popen([CC, "-hide_banner", "-nostats", "-i", F, "-map", "0:a", "-af", "silencedetect=n=-55dB:d=0.7,ebur128=peak=true:framelog=quiet", "-f", "null", "-"], stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
W, H = 108, 192; p = guard.popen([CC, "-v", "error", "-hwaccel", "qsv", "-hwaccel_output_format", "qsv", "-c:v", "h264_qsv", "-i", F, "-map", "0:v", "-vf", f"vpp_qsv=w={W}:h={H}:format=nv12,hwdownload,format=nv12,format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
P = []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    P.append(np.frombuffer(b, np.uint8).astype(np.float32))
n = len(P); m = np.array([x.mean() for x in P]); d = lambda a, b: float(np.abs(P[a] - P[b]).mean())
print("pictures", n, "| black", [i for i in range(n) if m[i] < 8], "| white", [i for i in range(n) if m[i] > 245], "| plain", [i for i in range(n) if P[i].reshape(H, W)[:110].std() < 6], "| repeated", [i for i in range(1, n) if d(i, i - 1) < .01])
odd = []
for i in range(1, n - 1):
    if i in CUT or i + 1 in CUT: continue
    a, b, c = d(i - 1, i), d(i, i + 1), d(i - 1, i + 1)
    if min(a, b) > 4 and c < .6 * min(a, b): odd.append((i, round(a, 1), round(b, 1), round(c, 1)))
print("unlike both neighbours", odd)
e = au.communicate()[1]; print("sound:", re.findall(r"silence_(?:start|end): [\d.]+", e), re.findall(r"I:\s+-?[\d.]+ LUFS", e)[-1:], re.findall(r"Peak:\s+-?[\d.]+ dBFS", e)[-1:])
S = Image.new("RGB", (300 * 8, 533)); L = (1, 8, 82, 127, 138, 144, 145, 152)
for k, q in enumerate(L):
    f = C[q - 1]["startFrame"] + int((C[q - 1]["endFrame"] - C[q - 1]["startFrame"]) * .55); subprocess.run([CC, "-y", "-v", "error", "-ss", f"{(f + .2) / 30:.4f}", "-i", F, "-frames:v", "1", "-vf", "scale=300:533", R + "look/f8.png"]); im = Image.open(R + "look/f8.png").convert("RGB"); ImageDraw.Draw(im).text((6, 6), f"clip {q}", fill=(255, 0, 0)); S.paste(im, (300 * k, 0))
S.save(R + "look/final8.jpg", quality=92); print("sheet look/final8.jpg")
