"""python lm_review.py <framesdir> [v1] [test n,n,..]: review video of Locker Man: clip number (top left), captions in Gneef's style, voice + effects; phone copy; parts under 4 MB; numbered sheet.
test = only write a few finished pictures to ../review_test_*.jpg"""
import io, subprocess, sys, os, time, json, hashlib
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = r"SHORT14_FOLDER" + "\\"; F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc" + "\\"; FF = F + "ffmpeg.exe"; LOW = subprocess.BELOW_NORMAL_PRIORITY_CLASS
D = R + sys.argv[1] + "\\"; V = sys.argv[2] if len(sys.argv) > 2 else "v1"; SND = R + "source\\bf_mix.wav"
S = [c["startFrame"] for c in json.load(open(R + "kit/studio_brief/butterfingers_full_clips.json", encoding="utf-8"))] + [5070]; N = 155; END = 5070; assert len(S) == 156
CAP = json.load(open(R + "source/bf_captions.json", encoding="utf-8")); Y = json.load(open(r"SHORT14_FOLDER\captions_kit\styles\gneef.json", encoding="utf-8"))
FT = ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", 44)
def tag(n):
    im = Image.new("RGBA", (400, 200)); d = ImageDraw.Draw(im); w = d.textlength(str(n), font=FT) + 34
    d.rounded_rectangle((0, 0, w, 62), 12, fill=(12, 14, 24, 255), outline=(255, 255, 255, 255), width=3); d.text((w / 2, 31), str(n), font=FT, fill=(255, 255, 255, 255), anchor="mm"); return im.crop((0, 0, int(w) + 2, 64))
TAG = [tag(n) for n in range(1, N + 1)]; _w = {}
def word(text, col): # same numbers as captions_kit/src/Captions.jsx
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
CP = [cap(i) for i in range(END)]; OF = [max(k for k in range(N) if i >= S[k]) for i in range(END)]
def one(i):
    im = Image.open(D + f"{i:04d}.jpg").convert("RGB"); assert im.size == (1080, 1920), i; t = TAG[OF[i]]; im.paste(t, (30, 30), t)
    if CP[i]: w, y = word(CP[i]["text"], CP[i]["color"]); im.paste(w, (0, y), w)
    return im
def jpg(i): f = io.BytesIO(); one(i).save(f, "JPEG", quality=97, subsampling=0); return f.getvalue()
if len(sys.argv) > 3 and sys.argv[3] == "test":
    for i in map(int, sys.argv[4].split(",")): one(i).save(R + f"review_test_{i:04d}.jpg", quality=92)
    sys.exit()
miss = [i for i in range(END) if not os.path.exists(D + f"{i:04d}.jpg")]; print("missing", len(miss), miss[:40]); assert not miss
t0 = time.time(); out = R + f"butterfingers_review_{V}.mp4"; ph = R + f"butterfingers_review_{V}_phone.mp4"
for c in CAP: word(c["text"], c["color"])
p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-i", SND, "-map", "0:v", "-map", "1:a", "-vf", "scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-threads", "8",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], stdin=subprocess.PIPE, creationflags=LOW, cwd=F)
with ThreadPoolExecutor(6) as ex:
    for a in range(0, END, 24):
        for b in ex.map(jpg, range(a, min(END, a + 24))): p.stdin.write(b)
p.stdin.close(); assert p.wait() == 0; print("review", round(os.path.getsize(out) / 1e6, 1), "MB", round(time.time() - t0), "s", flush=True)
for k in ("1", "2"): subprocess.run([FF, "-y", "-v", "error", "-i", out, "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-preset", "fast", "-b:v", "2100k", "-pass", k, "-passlogfile", R + "p2", "-threads", "8"] + (["-an", "-f", "null", "NUL"] if k == "1" else ["-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", ph]), check=True, creationflags=LOW, cwd=F)
b = open(ph, "rb").read(); P = R + f"review_page_{V}\\"; os.makedirs(P, exist_ok=True); PT = 3900000; k = 0
for i in range(0, len(b), PT): k += 1; open(P + f"part_{k:02d}." + ("mp4" if k == 1 else "bin"), "wb").write(b[i:i + PT])
J = b"".join(open(P + f"part_{i:02d}." + ("mp4" if i == 1 else "bin"), "rb").read() for i in range(1, k + 1)); assert J == b
print("phone", round(len(b) / 1e6, 2), "MB, parts", k, "join byte for byte OK", len(b), hashlib.sha256(b).hexdigest(), round(time.time() - t0), "s", flush=True)
W, H, C = 240, 427, 17; sh = Image.new("RGB", (W * C, H * ((N + C - 1) // C)), (20, 24, 50)); f2 = ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", 28)
for n in range(N):
    im = Image.open(D + f"{S[n] + int((S[n + 1] - S[n]) * .6):04d}.jpg").convert("RGB").resize((W, H), Image.LANCZOS); x, y = n % C * W, n // C * H; sh.paste(im, (x, y)); d = ImageDraw.Draw(sh); d.rectangle((x, y, x + 66, y + 38), fill=(12, 14, 24)); d.text((x + 33, y + 19), str(n + 1), font=f2, fill=(255, 255, 255), anchor="mm")
sh.save(R + f"butterfingers_review_{V}_sheet.jpg", quality=82); sh.save(P + "sheet.jpg", quality=80); print("sheet", sh.size, os.path.getsize(P + "sheet.jpg"), round(time.time() - t0), "s")
