"""python s10_test6.py : joins the six test shots (frames_test6) with captions and their own sound -> test6/test_6_shots.mp4, and six pictures old above new -> test6/old_new.jpg + pair_1..6.jpg"""
import os, sys, io, subprocess, wave, array
from PIL import Image, ImageDraw, ImageFont
R = "SHORT14_FOLDER/"; sys.argv = ["s10_review.py", "frames_test6", "t6", "lib"]; src = open(R + "tools/s10_review.py", encoding="utf-8").read().split("def one(i):")[0]; exec(src)
O = R + "test6/"; os.makedirs(O, exist_ok=True); P = [(0, 48), (1184, 1237), (1452, 1505), (1851, 1889), (2857, 2939), (4346, 4413)]; NAME = ["Start", "Paper skin", "The finger", "The wolf", "Dad", "The book rips"]
def new(i): return R + f"frames_test6/{i:04d}.jpg"
def old(i): return next(p for p in (R + f"{d}/{i:04d}.jpg" for d in ("frames_v4", "frames_v3", "frames_v1")) if os.path.exists(p))
def capd(im, i):
    if CP[i]: w, y = word(CP[i]["text"], CP[i]["color"]); im.paste(w, (0, y), w)
    return im
miss = [i for a, b in P for i in range(a, b + 1) if not os.path.exists(new(i))]; print("missing", miss); assert not miss
w = wave.open(SND); sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth(); out = wave.open(O + "s.wav", "wb"); out.setnchannels(ch); out.setsampwidth(sw); out.setframerate(sr)
for a, b in P:
    w.setpos(int(a / 30 * sr)); n = int((b + 1) / 30 * sr) - int(a / 30 * sr); d = w.readframes(n)
    if sw == 2: # 10 ms soft edges, so the joins do not click
        s = array.array("h", d); m = len(s) // ch; k = sr // 100
        for j in range(k):
            for c in range(ch): s[j * ch + c] = int(s[j * ch + c] * j / k); s[(m - 1 - j) * ch + c] = int(s[(m - 1 - j) * ch + c] * j / k)
        d = s.tobytes()
    out.writeframes(d)
out.close()
p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-i", O + "s.wav", "-map", "0:v", "-map", "1:a", "-vf", "scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "9M", "-bufsize", "18M", "-threads", "6", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", O + "test_6_shots.mp4"], stdin=subprocess.PIPE, cwd=F)
for a, b in P:
    for i in range(a, b + 1): f = io.BytesIO(); capd(Image.open(new(i)).convert("RGB"), i).save(f, "JPEG", quality=96, subsampling=0); p.stdin.write(f.getvalue())
p.stdin.close(); assert p.wait() == 0; print("video", round(os.path.getsize(O + "test_6_shots.mp4") / 1e6, 1), "MB")
T = ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", 30); W, H = 405, 720; big = Image.new("RGB", (W * 6 + 50, H * 2 + 70), (16, 18, 26))
for k, (a, b) in enumerate(P):
    i = [21, 1225, 1500, 1884, 2925, 4390][k]; pr = Image.new("RGB", (W * 2 + 10, H + 60), (16, 18, 26)); d = ImageDraw.Draw(pr)
    for j, im in enumerate((Image.open(old(i)), Image.open(new(i)))):
        im = im.convert("RGB").resize((W, H), Image.LANCZOS); big.paste(im, (k * (W + 10), 30 + j * (H + 10) + (0 if j == 0 else 0))); pr.paste(im, (j * (W + 10), 60)); d.text((j * (W + 10) + 12, 10), ("OLD: " if j == 0 else "NEW: ") + NAME[k], font=T, fill=(255, 255, 255))
    pr.save(O + f"pair_{k + 1}.jpg", quality=90)
big.save(O + "old_new.jpg", quality=88); print("pictures ok")