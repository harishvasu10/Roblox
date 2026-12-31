"""middle picture of every clip on three sheets with height lines at 25 % and 55 % of the picture -> look/all_1..3.jpg (for counting wide and close shots); and switches off the last self-starting lines"""
import json, os
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]
for n in ("v2_review3.py", "s12_review.py"):
    t = open(R + "tools/" + n, encoding="utf-8").read(); a = "q = [subprocess.Popen([sys.executable"
    if "switched off" not in t: assert t.count(a) == 1, n; t = t.replace(a, 'sys.exit("switched off: starts several copies of itself. Use v5_end.py small"); ' + a); compile(t, n, "exec"); open(R + "tools/" + n, "w", encoding="utf-8", newline="").write(t); print("ok", n)
w, h, F = 135, 240, ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
for s in range(3):
    o = Image.new("RGB", (w * 13, h * 4))
    for k in range(51):
        c = C[s * 51 + k]; i = (c["startFrame"] + c["endFrame"]) // 2; im = Image.open(f"{R}frames_k2/{i:04d}.jpg"); im.draft("RGB", (225, 400)); im = im.convert("RGB").resize((w, h)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 38, 22), fill=(0, 0, 0)); d.text((3, 0), str(s * 51 + k + 1), font=F, fill=(255, 255, 0)); d.rectangle((0, 0, w - 1, h - 1), outline=(0, 0, 0)); d.line((3, 239 - 60, 3, 239), fill=(0, 255, 0), width=3); d.line((w - 4, 239 - 132, w - 4, 239), fill=(255, 0, 0), width=3); o.paste(im, (k % 13 * w, k // 13 * h))
    o.save(f"{R}look/all_{s + 1}.jpg", quality=88)
