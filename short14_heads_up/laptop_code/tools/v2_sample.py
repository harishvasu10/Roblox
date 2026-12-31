"""python v2_sample.py : puts the sample (clips 1-26, pictures 0-911) together: 720p video, page folder sample_page_v2, small sheets, byte pieces. Writes only new files."""
import subprocess, sys, os, json, hashlib, shutil
from PIL import Image, ImageDraw, ImageFont
R = r"SHORT14_FOLDER" + "\\"; N = 912
P = R + "sample_page_v2\\"; B = R + "sample_bytes_v2\\"
for d in (P, B): os.makedirs(d, exist_ok=True)
os.environ["SND"] = "source\\s12_mix_v2.wav"; subprocess.run([sys.executable, "s12_review.py", "frames_v2", "sample_v2", "piece", "0", str(N)], check=True, cwd=R + "tools")
src = R + "winner_pays_review_sample_v2_phone.mp4"; out = R + "winner_pays_sample_v2.mp4"; shutil.copyfile(src, out); shutil.copyfile(out, P + "sample.mp4")
F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc" + "\\"
print(subprocess.run([F + "ffprobe.exe", "-v", "error", "-count_frames", "-show_entries", "stream=codec_type,width,height,nb_read_frames,duration", "-of", "csv=p=0", out], capture_output=True, text=True, cwd=F).stdout)
b = open(out, "rb").read(); S = 3900000; k = 0
for i in range(0, len(b), S): k += 1; open(B + f"piece_{k:02d}." + ("mp4" if k == 1 else "bin"), "wb").write(b[i:i + S])
print("pieces", k, "bytes", len(b), hashlib.sha256(b).hexdigest())
CL = [c["startFrame"] for c in json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8"))][:26] + [N]
W, H, C = 200, 356, 9; ft = ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", 24); sh = Image.new("RGB", (W * C, H * 3), (20, 24, 50)); d = ImageDraw.Draw(sh)
for n in range(26):
    x, y = n % C * W, n // C * H; sh.paste(Image.open(R + f"frames_v2/{int(CL[n] + (CL[n + 1] - CL[n]) * .6):04d}.jpg").convert("RGB").resize((W, H), Image.LANCZOS), (x, y)); d.rectangle((x, y, x + 52, y + 32), fill=(12, 14, 24)); d.text((x + 26, y + 16), str(n + 1), font=ft, fill="white", anchor="mm")
sh.save(P + "sheet.jpg", quality=80); print("sheet", os.path.getsize(P + "sheet.jpg"))
