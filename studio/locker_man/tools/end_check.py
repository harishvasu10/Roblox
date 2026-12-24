"""python end_check.py <video in project folder>: pictures out of the finished file at the joins and at spoken words -> ../t_end.jpg, stream facts"""
import sys, subprocess
from PIL import Image, ImageDraw
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; F = R + "captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/"; V = R + sys.argv[1]
print(subprocess.run([F + "ffprobe.exe", "-v", "error", "-show_entries", "stream=codec_name,profile,pix_fmt,width,height,nb_frames,r_frame_rate,bit_rate,color_space,duration,channels,sample_rate", "-of", "compact", V], capture_output=True, text=True, cwd=F).stdout)
L = [100, 1000, 2300, 2302, 2303, 2305, 2323, 2475, 3010, 3412, 3548, 3570, 3806, 4258, 4262, 4270, 4285, 4286, 4290, 4700, 4746, 4750, 5010, 5031]; o = Image.new("RGB", (12 * 182, 2 * 342)); d = ImageDraw.Draw(o)
for k, n in enumerate(L):
    subprocess.run([F + "ffmpeg.exe", "-y", "-v", "error", "-ss", f"{max(0, n / 30 - .005):.4f}", "-i", V, "-frames:v", "1", "-vf", "scale=180:320", R + "t_end_one.png"], check=True, cwd=F)
    o.paste(Image.open(R + "t_end_one.png").convert("RGB"), (k % 12 * 182, k // 12 * 342 + 18)); d.text((k % 12 * 182 + 3, k // 12 * 342 + 3), f"{n}  {n / 30:.2f} s", fill="white")
o.save(R + "t_end.jpg", quality=90)
