"""python s10_samplepage.py s3 frames_v3 : private page for a camera sample. Needs backwards_review_<v>.mp4 and _phone.mp4 and source/film/shots_v3_sample.json.
Makes sample_page_<v>: film.mp4 (1080p, under 30 MB), part_NN pieces of the 720p copy (at most 3.9 MB), sheet.jpg (one picture of each shot), index.html"""
import sys, os, json, subprocess, hashlib, shutil
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; F = "HOME_FOLDER/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc"; LOW = subprocess.BELOW_NORMAL_PRIORITY_CLASS
V, D = sys.argv[1], R + sys.argv[2] + "/"; P = R + f"sample_page_{V}/"; os.makedirs(P, exist_ok=True); big = R + f"backwards_review_{V}.mp4"; ph = R + f"backwards_review_{V}_phone.mp4"; S = json.load(open(R + "source/film/shots_v3_sample.json"))
if os.path.getsize(big) < 30e6: shutil.copyfile(big, P + "film.mp4")
else:
    for k in ("1", "2"): subprocess.run([F + "/ffmpeg.exe", "-y", "-v", "error", "-i", big, "-c:v", "libx264", "-preset", "fast", "-b:v", "6800k", "-pass", k, "-passlogfile", R + "p4", "-threads", "8", "-pix_fmt", "yuv420p"] + (["-an", "-f", "null", "NUL"] if k == "1" else ["-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", P + "film.mp4"]), check=True, creationflags=LOW, cwd=F)
b = open(ph, "rb").read(); n = 0
for i in range(0, len(b), 3900000): n += 1; open(P + f"part_{n:02d}." + ("mp4" if n == 1 else "bin"), "wb").write(b[i:i + 3900000])
J = b"".join(open(P + f"part_{i:02d}." + ("mp4" if i == 1 else "bin"), "rb").read() for i in range(1, n + 1)); assert J == b; sha = hashlib.sha256(b).hexdigest()
w, h, C = 216, 384, 10; sh = Image.new("RGB", (w * C, h * 3)); ft = ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", 26)
for k in range(30):
    f = (S[k] + S[k + 1]) // 2; im = Image.open(D + f"{f:04d}.jpg").convert("RGB").resize((w - 4, h - 4), Image.LANCZOS); x, y = k % C * w, k // C * h; sh.paste(im, (x, y)); d = ImageDraw.Draw(sh); d.rectangle((x, y, x + 46, y + 34), fill=(12, 14, 24)); d.text((x + 23, y + 16), str(k + 1), font=ft, fill="white", anchor="mm")
sh.save(P + "sheet.jpg", quality=84)
open(P + "index.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Backwards camera sample</title>
<meta name="claude:search" content="Private 31-second camera sample of the animated Short Backwards with the creature Inkjaw: 30 new camera shots with voice, song, sounds and captions.">
<style>
:root{{color-scheme:dark;--bg:#160f0b;--ink:#f7ead2;--wood:#57301a}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Georgia,serif;overflow-x:clip}}
header{{background:var(--wood);padding:32px 16px}}header div,section{{max-width:1100px;margin:auto}}section{{padding:28px 16px}}
h1,h2{{line-height:1.1;margin:0 0 12px}}h1{{font-size:clamp(30px,6vw,48px)}}h2{{font-size:26px}}p{{max-width:62ch;margin:0 0 12px}}
video{{display:block;width:min(100%,420px);aspect-ratio:9/16;background:#000}}
.sheet{{overflow-x:auto}}.sheet img{{display:block;width:2160px;max-width:none;height:auto}}a{{color:#ffd071}}code{{overflow-wrap:anywhere;font-size:14px}}
</style></head><body>
<header><div><h1>Backwards: new camera, first 31 seconds</h1><p>30 new camera shots, planned like the Simon Says Short. The number in the corner is the clip number.</p></div></header>
<section><video controls playsinline preload="metadata" src="film.mp4"></video></section>
<section><h2>The 30 shots</h2><p>One picture from the middle of each shot. Scroll sideways, or <a href="sheet.jpg">open the full sheet</a>.</p>
<div class="sheet" tabindex="0" role="region" aria-label="Sheet of the 30 shots"><img src="sheet.jpg" alt="One numbered picture from each of the 30 camera shots"></div></section>
<section><h2>Small copy in {n} parts</h2><p>Only for passing the video on (720 x 1280). SHA-256 of the joined file: <code>{sha}</code></p></section>
</body></html>''')
for f in sorted(os.listdir(P)): print(f, os.path.getsize(P + f))
print("joined", len(b), sha)
