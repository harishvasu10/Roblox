"""python eh_make.py folder a b out.mp4 [phone.mp4] [test n,n,..]: film from film/<folder>, clip number top left, captions, sound source/eh_mix.wav. phone = small copy 540x960"""
import io, subprocess, sys, os, time, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import guard
R = "SHORT14_FOLDER/"; F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc" + "\\"; FF = F + "ffmpeg.exe"; LOW = subprocess.BELOW_NORMAL_PRIORITY_CLASS
D, A0, B0, out = R + f"film/{sys.argv[1]}/", int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
C = json.load(open(R + "kit/egg_hunt_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C.get("clips") or list(C.values())[0]
CAP = json.load(open(R + "source/eh_captions.json", encoding="utf-8")); Y = json.load(open(R + "captions_kit/styles/gneef.json", encoding="utf-8")); FT = ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", 34); _w, _t = {}, {}
def tag(n):
    if n not in _t:
        im = Image.new("RGBA", (300, 100)); d = ImageDraw.Draw(im); w = d.textlength(str(n), font=FT) + 26; d.rounded_rectangle((0, 0, w, 48), 10, fill=(12, 14, 24, 220)); d.text((w / 2, 24), str(n), font=FT, fill=(255, 255, 255, 255), anchor="mm"); _t[n] = im.crop((0, 0, int(w) + 2, 50))
    return _t[n]
def word(text, col):
    if (text, col) not in _w:
        f = ImageFont.truetype("C:/Windows/Fonts/tahomabd.ttf", Y["fontSize"]); L = f.getlength(text)
        if L > Y["maxWidth"]: f = ImageFont.truetype("C:/Windows/Fonts/tahomabd.ttf", int(Y["fontSize"] * Y["maxWidth"] / L))
        k = 3; f3 = f.font_variant(size=f.size * k); W, H = 1080, 260; im = Image.new("RGBA", (W * k, H * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im); base = 170
        d.text((Y["centerX"] * k, base * k), text, font=f3, anchor="ms", fill=col, stroke_width=round(Y["outline"]["width"] * k), stroke_fill=Y["outline"]["color"]); d.text((Y["centerX"] * k, base * k), text, font=f3, anchor="ms", fill=col)
        im = im.resize((W, H), Image.LANCZOS); sh = Image.new("L", (W, H), 0); q = Y["shadow"]; sh.paste(im.getchannel("A").point(lambda v: int(v * .65)), (q["x"], q["y"])); sh = sh.filter(ImageFilter.GaussianBlur(q["blur"] / 2))
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); o.putalpha(sh); _w[(text, col)] = (Image.alpha_composite(o, im), Y["baselineY"] - base)
    return _w[(text, col)]
def cap(i):
    c = None
    for q in CAP:
        if round(q["start"] * 30) > i: break
        c = q
    return c if c and i < round(c["end"] * 30) else None
def one(i):
    im = Image.open(D + f"{i:05d}.jpg").convert("RGB"); im = im if im.size == (1080, 1920) else im.resize((1080, 1920), Image.LANCZOS); t = tag(next(c["n"] for c in C if c["startFrame"] <= i < c["endFrame"])); im.paste(t, (30, 30), t); c = cap(i)
    if c: w, y = word(c["text"], c["color"]); im.paste(w, (0, y), w)
    return im
if "test" in sys.argv:
    L = list(map(int, sys.argv[sys.argv.index("test") + 1].split(","))); sh = Image.new("RGB", (360 * len(L), 640))
    for k, i in enumerate(L): sh.paste(one(i).resize((360, 640), Image.LANCZOS), (360 * k, 0))
    sh.save(R + "look/make_test.jpg", quality=90); sys.exit()
miss = [i for i in range(A0, B0) if not os.path.exists(D + f"{i:05d}.jpg")]; print("missing", len(miss), miss[:20]); assert not miss
guard.start("eh_make", minutes=20, mingb=1.0, minpc=6); t0 = time.time(); V = "scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p"; TAGS = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-ss", str(A0 / 30), "-t", str((B0 - A0) / 30), "-i", R + "source/eh_mix.wav", "-map", "0:v", "-map", "1:a", "-vf", V, "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-threads", "4", *TAGS, "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], stdin=subprocess.PIPE, creationflags=LOW, cwd=F)
for i in range(A0, B0): f = io.BytesIO(); one(i).save(f, "JPEG", quality=97, subsampling=0); p.stdin.write(f.getvalue())
p.stdin.close(); assert p.wait() == 0; print("film", round(os.path.getsize(out) / 1e6, 1), "MB", round(time.time() - t0), "s", flush=True)
if len(sys.argv) > 5:
    mb = float(os.environ.get("MB", "3.6")); rate = int(mb * 8e6 / ((B0 - A0) / 30) - 100000)
    for k in ("1", "2"): subprocess.run([FF, "-y", "-v", "error", "-i", out, "-vf", "scale=540:960:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-b:v", str(rate), "-pass", k, "-passlogfile", R + "look/p2", "-threads", "4"] + (["-an", "-f", "null", "NUL"] if k == "1" else ["-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", sys.argv[5]]), check=True, creationflags=LOW, cwd=F)
    print("phone", round(os.path.getsize(sys.argv[5]) / 1e6, 2), "MB", round(time.time() - t0), "s")
guard.report()
