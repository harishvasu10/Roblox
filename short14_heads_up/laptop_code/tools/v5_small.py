"""small copy of the whole film for the coordinator: 432x768, 30 a second, sound, captions, clip number and time in the corner, 10 parts under 3.8 MB
python v5_small.py -> look/small_v5/part_01.mp4 ... + index.html ; python v5_small.py part k (one part)"""
import sys, os, subprocess, time
ME = os.path.abspath(__file__); ARG = sys.argv[1:]; sys.argv = ["x", "frames_k2", "v3"]; os.environ["SND"] = "source\\s12_mix_v2_water_wuggy.wav"
exec(open(os.path.dirname(ME) + "\\s12_review.py", encoding="utf-8").read().split("\ndef one(i):")[0])
O = R + "look\\small_v5\\"; os.makedirs(O, exist_ok=True); N = 10; W, H = 432, 768; X = [round(END * k / N) for k in range(N + 1)]
F2 = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 17); _c = {}
def pic(i):
    im = Image.open(D + f"{i:04d}.jpg"); im.draft("RGB", (450, 800)); im = im.convert("RGB").resize((W, H), Image.LANCZOS)
    if CP[i]:
        k = (CP[i]["text"], CP[i]["color"])
        if k not in _c: w, y = word(*k); _c[k] = (w.resize((round(w.width * W / 1080), round(w.height * W / 1080)), Image.LANCZOS), round(y * W / 1080))
        w, y = _c[k]; im.paste(w, (0, y), w)
    d = ImageDraw.Draw(im); s = f"clip {OF[i] + 1}   {i // 1800}:{i / 30 % 60:05.2f}"; d.rectangle((0, 0, 12 + d.textlength(s, font=F2), 24), fill=(0, 0, 0)); d.text((6, 2), s, font=F2, fill=(255, 255, 255)); return im
if ARG[:1] == ["part"]:
    k = int(ARG[1]); a, b = X[k], X[k + 1]; out = O + f"part_{k + 1:02d}.mp4"
    p = subprocess.Popen(["HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", "30", "-i", "-", "-ss", str(a / 30), "-t", str((b - a) / 30), "-i", SND if os.path.isabs(SND) else R + SND, "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=nv12", "-c:v", "h264_qsv", "-preset", "veryslow", "-b:v", "1450k", "-maxrate", "3M", "-bufsize", "4M", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", out], stdin=subprocess.PIPE, cwd=F)
    for i in range(a, b): p.stdin.write(pic(i).tobytes())
    p.stdin.close(); assert p.wait() == 0; sys.exit()
sys.exit("switched off: starts several copies of itself. Use v5_end.py small")
t0 = time.time()
for g in range(0, N, 3):
    q = [subprocess.Popen([sys.executable, ME, "part", str(k)]) for k in range(g, min(N, g + 3))]; assert not any([x.wait() for x in q])
L = [f"part_{k + 1:02d}.mp4" for k in range(N)]
for k, f in enumerate(L): print(f, round(os.path.getsize(O + f) / 1e6, 2), "MB", f"{X[k] // 1800}:{X[k] / 30 % 60:04.1f}")
open(O + "index.html", "w", encoding="utf-8").write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Winner Pays v2 small copy</title><meta name="viewport" content="width=device-width"><style>body{margin:0;background:#111;color:#eee;font:16px/1.5 Arial,sans-serif;padding:16px}h1{font-size:28px;margin:0 0 8px}h2{font-size:18px;margin:20px 0 6px}video{width:min(100%,432px);aspect-ratio:9/16;background:#000;display:block}</style></head><body><h1>Winner Pays v2: small copy of the whole film</h1><p>432 x 768, 30 pictures a second, clip number and time in the corner.</p>' + "".join(f'<h2>Part {k + 1}, from {X[k] // 1800}:{X[k] / 30 % 60:04.1f}</h2><video controls playsinline preload="metadata" src="{f}"></video>' for k, f in enumerate(L)) + "</body></html>")
print(round(time.time() - t0), "s")
