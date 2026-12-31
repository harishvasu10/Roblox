"""One finished piece of the film straight from the 4K pictures to the final format (captions on, BT.709, closed GOP 15), so that the end is only a plain join plus sound.
python seg4k.py make A B        : pictures A..B (B included) of film/k4 -> final/seg/s_AAAAA.mp4   (pictures 0-90 = opening 10000+)
python seg4k.py small A B out   : small copy 360x640 of that piece, without sound
python seg4k.py join out.mp4    : all pieces must follow each other without a hole (0 to 5123), copies them together and adds mix.m4a"""
import sys, json, subprocess, os, glob, re, threading
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = "SHORT14_FOLDER/final/"; K4 = "SHORT14_FOLDER/film/k4/"; S = D + "seg/"; os.makedirs(S, exist_ok=True)
CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; FD = "HOME_FOLDER/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc"; os.chdir(FD); FF, FP = FD + "/ffmpeg.exe", FD + "/ffprobe.exe"; LOW = subprocess.BELOW_NORMAL_PRIORITY_CLASS; Y0, BH, END = 2400, 700, 5124
def count(p): return int(re.sub(r"\D", "", subprocess.check_output([FP, "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p]).decode()))
def make(a, b):
    src = [K4 + f"{f + (10000 if f < 91 else 0):05d}.jpg" for f in range(a, b + 1)]; src = [p.replace("/film/k4/", "/film/k4fix/") if os.path.exists(p.replace("/film/k4/", "/film/k4fix/")) else p for p in src]; gone = [p for p in src if not os.path.exists(p)]; assert not gone, ("missing", len(gone), gone[:5])
    CAP = json.load(open(D + "captions.json", encoding="utf8")); FT = D + "GneefFallback-Bold.ttf"; T = D + f"cap_png/s_{a:05d}"; os.makedirs(T, exist_ok=True); keys, run = {}, []
    def png(key):   # the same drawing as in final4k_hp.py
        k = "empty" if key is None else "c%03d" % keys.setdefault(key, len(keys)); im = Image.new("RGBA", (2160, BH))
        if key:
            t, col = key; f = ImageFont.truetype(FT, 180); w = f.getlength(t)
            if w > 1560: f = ImageFont.truetype(FT, int(180 * 1560 / w))
            x, yy = 1079, 1335 * 2 - Y0
            ImageDraw.Draw(im).text((x + 8, yy + 10), t, font=f, fill=(0, 0, 0, 166), stroke_width=14, stroke_fill=(0, 0, 0, 166), anchor="ms"); im = im.filter(ImageFilter.GaussianBlur(5))
            ImageDraw.Draw(im).text((x, yy), t, font=f, fill=col, stroke_width=14, stroke_fill="#000000", anchor="ms")
        im.save(f"{T}/{k}.png"); return k + ".png"
    for f in range(a, b + 1):
        c = next((c for c in reversed(CAP) if round(c["start"] * 30) <= f < round(c["end"] * 30)), None); k = (c["text"], c["color"]) if c else None
        if run and run[-1][0] == k: run[-1][1] += 1
        else: run.append([k, 1])
    with open(T + "/list.txt", "w") as o:
        o.write("ffconcat version 1.0\n"); [o.write(f"file {png(k)}\nduration {n / 30:.6f}\n") for k, n in run]; o.write(f"file {png(run[-1][0])}\n")
    n = b - a + 1; out = S + f"s_{a:05d}.mp4"; tmp = S + f"part_{a:05d}.mp4"
    A = subprocess.Popen([CC, "-v", "error", "-y", "-filter_complex_threads", "2", "-threads", "2", "-f", "image2pipe", "-c:v", "mjpeg", "-r", "30", "-i", "-", "-f", "concat", "-safe", "0", "-i", T + "/list.txt", "-filter_complex",
        f"[1:v]fps=30,scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[c];[0:v]scale=2160:3840:in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setpts=N/30/TB[v];[v][c]overlay=0:{Y0}:eof_action=repeat,format=nv12[o]",
        "-map", "[o]", "-an", "-frames:v", str(n), "-r", "30", "-c:v", "h264_qsv", "-async_depth", "2", "-preset", "medium", "-profile:v", "high", "-b:v", "47M", "-maxrate", "55M", "-bufsize", "94M", "-g", "15", "-bf", "2",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-video_track_timescale", "15360", tmp], stdin=subprocess.PIPE, creationflags=LOW)
    def feed():
        try:
            for p in src: A.stdin.write(open(p, "rb").read())
        except (BrokenPipeError, OSError): pass
        finally:
            try: A.stdin.close()
            except OSError: pass
    t = threading.Thread(target=feed); t.start(); ra = A.wait(); t.join(); assert ra == 0, ("ffmpeg", ra); assert count(tmp) == n, ("pictures", count(tmp), n)
    os.replace(tmp, out); print(out, a, "-", b, n, "pictures %.0f MB" % (os.path.getsize(out) / 1e6), flush=True)
def small(a, b, out):
    subprocess.run([CC, "-y", "-v", "error", "-i", S + f"s_{a:05d}.mp4", "-an", "-vf", "scale=360:640,format=nv12", "-c:v", "h264_qsv", "-b:v", "1300k", "-maxrate", "2000k", "-bufsize", "3000k", "-movflags", "+faststart", out], check=True, creationflags=LOW); print(out, "%.1f MB" % (os.path.getsize(out) / 1e6))
def join(out):
    L = sorted(glob.glob(S + "s_*.mp4")); e = 0
    for p in L: a = int(re.search(r"s_(\d+)", p)[1]); assert a == e, ("hole or overlap at", a, e); e = a + count(p)
    assert e == int(os.environ.get("END", END)), e; open(S + "list.txt", "w").write("".join(f"file '{p}'\n" for p in L))
    subprocess.run([CC, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", S + "list.txt", "-i", D + "mix.m4a", "-map", "0:v", "-map", "1:a", "-c", "copy", "-bsf:v", "h264_metadata=sample_aspect_ratio=1/1", "-aspect", "9:16", "-t", str(e / 30), "-movflags", "+faststart", out], check=True); print("joined", out, count(out), "pictures %.0f MB" % (os.path.getsize(out) / 1e6))
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "make": make(int(sys.argv[2]), int(sys.argv[3]))
    elif c == "small": small(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    else: join(sys.argv[2])
