"""python v2_review4.py [folder=frames_k2] : the 720p film with clip numbers, captions and sound out of the pictures that are there. A picture that is missing repeats the one before (pass 1: 10 pictures a second).
-> winner_pays_v4_720p.mp4 and page folder review_page_v4 (film in one file, under 30 MB). Three parts at once."""
import sys, os, io, subprocess, time, json
from concurrent.futures import ThreadPoolExecutor
FOLD = sys.argv[1] if len(sys.argv) > 1 else "frames_k2"; PART = sys.argv[2:4]; sys.argv = ["x", FOLD, "v3"]; os.environ["SND"] = "source\\s12_mix_v2_water_wuggy.wav"
exec(open(os.path.dirname(os.path.abspath(__file__)) + "\\s12_review.py", encoding="utf-8").read().split("\ndef one(i):")[0])
have = sorted(int(f[:4]) for f in os.listdir(D) if f.endswith(".jpg")); src, last = [], None; hs = set(have)
for i in range(END):
    if i in hs: last = i
    elif i in S or last is None: last = next((k for k in have if k >= i), last) # a cut never shows the clip before
    src.append(last)
W, H = 720, 1280; _c = {}
def base(k):
    im = Image.open(D + f"{k:04d}.jpg"); im.draft("RGB", (900, 1600)); return im.convert("RGB").resize((W, H), Image.LANCZOS)
def small(im): return im.resize((round(im.width * W / 1080), round(im.height * W / 1080)), Image.LANCZOS)
def raw(i, b):
    im = b.copy(); n = OF[i]
    if ("t", n) not in _c: _c[("t", n)] = small(TAG[n])
    im.paste(_c[("t", n)], (20, 20), _c[("t", n)])
    if CP[i]:
        k = (CP[i]["text"], CP[i]["color"])
        if k not in _c: w, y = word(*k); _c[k] = (small(w), round(y * W / 1080))
        w, y = _c[k]; im.paste(w, (0, y), w)
    q = io.BytesIO(); im.save(q, "JPEG", quality=93, subsampling=0); return q.getvalue()
if PART:
    a, b = map(int, PART); out = R + f"seg_v4_{a}.mp4"
    p = subprocess.Popen(["HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe", "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=nv12", "-c:v", "h264_qsv", "-preset", "medium", "-b:v", "4500k", "-maxrate", "9M", "-bufsize", "18M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE, cwd=F)
    lk, lb, sk, sb = None, None, None, None
    for i in range(a, b):
        if src[i] != lk: lk = src[i]; lb = base(lk)
        k = (lk, OF[i], CP[i] and CP[i]["text"]); sb = sb if k == sk else raw(i, lb); sk = k; p.stdin.write(sb)
    p.stdin.close(); assert p.wait() == 0; sys.exit()
sys.exit("switched off: starts several copies of itself. Use v5_end.py small")
t0 = time.time(); print("pictures", len(have), "of", END); X = [0, S[51], S[102], END]
q = [subprocess.Popen([sys.executable, os.path.abspath(__file__), FOLD, str(X[k]), str(X[k + 1])]) for k in range(3)]; assert [x.wait() for x in q] == [0, 0, 0]
open(R + "seg_v4.txt", "w").write("".join("file '" + (R + f"seg_v4_{X[k]}.mp4").replace("\\", "/") + "'\n" for k in range(3))); out = "HOME_FOLDER/Downloads/Winner Pays 720p clip numbers.mp4"; assert not os.path.exists(out)
subprocess.run([FF, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", R + "seg_v4.txt", "-i", SND, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-t", str(END / 30), "-movflags", "+faststart", out], check=True, cwd=F)
P = R + "review_page_v4\\"; os.makedirs(P, exist_ok=True); subprocess.run(["HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe", "-y", "-v", "error", "-i", out, "-c:v", "h264_qsv", "-preset", "veryslow", "-b:v", "1180k", "-maxrate", "4M", "-bufsize", "8M", "-c:a", "copy", "-movflags", "+faststart", P + "film.mp4"], check=True)
print(round(os.path.getsize(out) / 1e6, 1), "MB", round(time.time() - t0), "s", subprocess.run([F + "ffprobe.exe", "-v", "error", "-show_entries", "stream=codec_name,width,height,nb_frames,duration", "-of", "compact", out], capture_output=True, text=True, cwd=F).stdout)
