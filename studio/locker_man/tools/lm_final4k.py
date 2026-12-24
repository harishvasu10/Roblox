"""python lm_final4k.py <framesdir> [first last | test i,i]: the final film in 4K, 2160x3840, 30 fps, about 70 Mbps, captions drawn at 4K, NO clip numbers, no music.
-> ../locker_man_final_4k_nomusic.mp4, ../locker_man_voice_only.wav, ../locker_man_effects_only.wav. With first last: only a speed test, ../t_4k.mp4"""
import sys, re
ARGV = sys.argv; SRC = open("lm_review.py", encoding="utf-8").read().split("def one(i):")[0]; exec(SRC); import shutil, wave
from collections import deque
_4 = {}
def word4(text, col):
    if (text, col) not in _4:
        f = ImageFont.truetype("C:/Windows/Fonts/tahomabd.ttf", Y["fontSize"]); L = f.getlength(text)
        if L > Y["maxWidth"]: f = ImageFont.truetype("C:/Windows/Fonts/tahomabd.ttf", int(Y["fontSize"] * Y["maxWidth"] / L))
        k = 4; f3 = f.font_variant(size=f.size * k); W, H = 1080, 260; im = Image.new("RGBA", (W * k, H * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im); base = 170
        d.text((Y["centerX"] * k, base * k), text, font=f3, anchor="ms", fill=col, stroke_width=round(Y["outline"]["width"] * k), stroke_fill=Y["outline"]["color"]); d.text((Y["centerX"] * k, base * k), text, font=f3, anchor="ms", fill=col)
        im = im.resize((W * 2, H * 2), Image.LANCZOS); sh = Image.new("L", (W * 2, H * 2), 0); q = Y["shadow"]; sh.paste(im.getchannel("A").point(lambda v: int(v * .65)), (q["x"] * 2, q["y"] * 2)); sh = sh.filter(ImageFilter.GaussianBlur(q["blur"]))
        o = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); o.putalpha(sh); _4[(text, col)] = (Image.alpha_composite(o, im), (Y["baselineY"] - base) * 2)
    return _4[(text, col)]
def one(i):
    b = D[:-1] + f"_big\\{i:04d}.jpg"; im = Image.open(b if os.path.exists(b) else D + f"{i:04d}.jpg").convert("RGB"); assert im.size[0] >= 1080, i; im = im.resize((2160, 3840), Image.LANCZOS)
    if CP[i]: w, y = word4(CP[i]["text"], CP[i]["color"]); im.paste(w, (0, y), w)
    return im
def jpg(i): f = io.BytesIO(); one(i).save(f, "JPEG", quality=96, subsampling=0); return f.getvalue()
if len(ARGV) > 3 and ARGV[2] == "test":
    for i in map(int, ARGV[3].split(",")): one(i).save(R + f"final_test_{i:04d}.jpg", quality=93)
    sys.exit()
part = len(ARGV) > 3; a0, a1 = (int(ARGV[2]), int(ARGV[3])) if part else (0, END); miss = [i for i in range(a0, a1) if not os.path.exists(D + f"{i:04d}.jpg")]; assert not miss, miss[:20]
out = R + ("t_4k.mp4" if part else "locker_man_final_4k_nomusic.mp4"); t0 = time.time()
for c in CAP: word4(c["text"], c["color"])
snd = [] if part else ["-i", R + "source\\v3_voice_sfx.wav"]; amap = [] if part else ["-map", "1:a", "-c:a", "aac", "-b:a", "320k"]
p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-"] + snd + ["-map", "0:v"] + amap + ["-vf", "scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p",
    "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-b:v", "70M", "-maxrate", "90M", "-bufsize", "120M", "-g", "60", "-threads", "8", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE, creationflags=LOW, cwd=F)
with ThreadPoolExecutor(6) as ex:
    q = deque()
    for i in range(a0, a1):
        q.append(ex.submit(jpg, i))
        if len(q) >= 18: p.stdin.write(q.popleft().result())
        if i % 500 == 499: print(i + 1, round(time.time() - t0), "s", flush=True)
    while q: p.stdin.write(q.popleft().result())
p.stdin.close(); assert p.wait() == 0; print("4K", a1 - a0, "pictures", round(os.path.getsize(out) / 1e6, 1), "MB", round(time.time() - t0), "s", flush=True)
if not part:
    shutil.copy(R + "source/v3_voice_only.wav", R + "locker_man_voice_only.wav"); shutil.copy(R + "source/v3_sfx_mix.wav", R + "locker_man_effects_only.wav")
    for n in ("locker_man_voice_only.wav", "locker_man_effects_only.wav"): w = wave.open(R + n); print(n, w.getnframes() / w.getframerate(), "s")
