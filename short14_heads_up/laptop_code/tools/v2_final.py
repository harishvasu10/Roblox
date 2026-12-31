"""The finished film out of frames_v2 (1800x3200). Every scene is encoded once into its own piece, the pieces are joined without a new encode.
python v2_final.py small            720p copy with clip numbers  -> butterfingers_v2_check.mp4 + parts and scene sheets in v2_check_page
python v2_final.py phone            720p copy without numbers    -> butterfingers_final_phone.mp4 + parts in v2_final_page
python v2_final.py 4k [scene,...]   pieces 2160x3840, 30 fps, about 80 Mbps, H.264, captions drawn at 4K, no numbers -> k4\\s01.mp4 ... (only missing or older than their pictures)
python v2_final.py join             -> bf_4k_picture.mp4, then the films with sound (picture stream copied)
python v2_final.py test f,f,...     single finished 4K pictures"""
import sys, io, os, json, time, subprocess, hashlib, re, shutil
from collections import deque
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = sys.argv[1:]; sys.argv = ["x", "frames_v2"]; HERE = os.path.dirname(os.path.abspath(__file__)); _src = open(HERE + "\\bf_review.py", encoding="utf-8").read(); exec(_src.split("\ndef one(i):")[0])
_s = open(r"HOME_FOLDER\Downloads\roblox_studio_locker_man\tools\lm_final4k.py", encoding="utf-8").read(); exec("_4 = {}\n" + _s[_s.index("def word4"):_s.index("\ndef one(i):")])
SC = [(1, 10), (11, 15), (16, 27), (28, 33), (34, 41), (42, 54), (55, 62), (63, 71), (72, 80), (81, 87), (88, 95), (96, 105), (106, 116), (117, 125), (126, 135), (136, 145), (146, 152), (153, 155)]
SEG = [(S[a - 1], S[b]) for a, b in SC]; K4 = R + "k4\\"
BRIGHT = {"#fa89ac": "#FF4F9E", "#ffd27a": "#FFD21A", "#fc5a5f": "#FF1414", "#ff9f43": "#FF9200", "#7dc8fc": "#38C4FF", "#ffffff": "#FFFFFF"} # Lily, Grandma, Mr. Lullaby, Sam, the brother: strong colours, drawn after every light step
for _c in CAP: _c["color"] = BRIGHT[_c["color"].lower()]
LUL = "44" # the approved voice, unchanged
_G = {int(k): v for k, v in json.load(open(R + 'look\\gain.json')).items()} # exposure steps of Studio, see v2_gain.py + v2_gain2.py
def even(im, k): g = _G.get(k); return im.point([min(255, int(i * g + .5)) for i in range(256)] * 3) if g else im
def big(k):
    im = even(Image.open(D + f"{k:04d}.jpg").convert("RGB"), k); assert im.size == (1800, 3200), k; im = im.filter(ImageFilter.UnsharpMask(radius=1.3, percent=42, threshold=2)).resize((2160, 3840), Image.LANCZOS)
    if CP[k]: w, y = word4(CP[k]["text"], CP[k]["color"]); im.paste(w, (0, y), w)
    return im
def small(k, num):
    im = Image.open(D + f"{k:04d}.jpg"); assert im.size == (1800, 3200), k; im.draft("RGB", (900, 1600)); im = even(im.convert("RGB"), k).resize((1080, 1920), Image.BICUBIC)
    if num: t = TAG[OF[k]]; im.paste(t, (30, 30), t)
    if CP[k]: w, y = word(CP[k]["text"], CP[k]["color"]); im.paste(w, (0, y), w)
    return im.resize((720, 1280), Image.LANCZOS)
def bmp(q): k, m = q; f = io.BytesIO(); (big(k) if m == 0 else small(k, m == 1)).save(f, "BMP"); return f.getvalue()
def start():
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
BT = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
def feed(P, a, b, mode, args, H):
    p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "bmp", "-framerate", "30", "-i", "-"] + args, stdin=subprocess.PIPE, creationflags=LOW, cwd=F); q = deque()
    for k in range(a, b):
        q.append(P.apply_async(bmp, ((k, mode),)))
        if len(q) >= 3 * H: p.stdin.write(q.popleft().get())
    while q: p.stdin.write(q.popleft().get())
    p.stdin.close(); assert p.wait() == 0
def probe(p, *a): return subprocess.run([F + "ffprobe.exe", "-v", "error", *a, p], capture_output=True, text=True, cwd=F).stdout
def packets(p): return re.findall(r"\d+", probe(p, "-select_streams", "v", "-show_entries", "packet=size", "-of", "csv=p=0"))
def parts(ph, P):
    os.makedirs(P, exist_ok=True); [os.remove(P + f) for f in os.listdir(P) if f.startswith("part_")]; b = open(ph, "rb").read(); n = []
    for i in range(0, len(b), 3900000): f = f"part_{i // 3900000 + 1:02d}." + ("mp4" if i == 0 else "bin"); open(P + f, "wb").write(b[i:i + 3900000]); n.append(f)
    assert b"".join(open(P + f, "rb").read() for f in n) == b; shutil.copy(ph, P + "video.mp4"); print(os.path.basename(ph), len(b), "bytes, parts", len(n), "sha256", hashlib.sha256(b).hexdigest(), flush=True)
if __name__ == "__main__":
    t0 = time.time(); H = 5; m = A[0]
    miss = [i for i in range(END) if not os.path.exists(D + f"{i:04d}.jpg")]; print("missing", len(miss), miss[:20], flush=True)
    if m == "test": [big(k).save(R + f"look\\k4_{k:04d}.png") for k in map(int, A[1].split(","))]
    if m in ("small", "phone"):
        assert not miss; tmp = R + "t_small.mkv"; ph = R + ("butterfingers_v2_check.mp4" if m == "small" else "butterfingers_final_phone.mp4"); snd = R + f"source\\v2_mix_{LUL}.wav"
        with Pool(H, start) as P: feed(P, 0, END, 1 if m == "small" else 2, ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-threads", "6"] + BT + [tmp], H)
        print("pictures", round(time.time() - t0), "s", flush=True)
        for k in ("1", "2"): subprocess.run([FF, "-y", "-v", "error", "-i", tmp] + (["-i", snd, "-map", "0:v", "-map", "1:a"] if k == "2" else []) + ["-c:v", "libx264", "-preset", "fast", "-b:v", "2100k", "-pass", k, "-passlogfile", R + "p2v", "-threads", "8"] + BT + (["-an", "-f", "null", "NUL"] if k == "1" else ["-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", ph]), check=True, creationflags=LOW, cwd=F)
        os.remove(tmp); parts(ph, R + ("v2_check_page\\" if m == "small" else "v2_final_page\\")); print(probe(ph, "-show_entries", "stream=codec_name,width,height,nb_frames,duration", "-of", "compact"), round(time.time() - t0), "s")
    if m == "4k":
        os.makedirs(K4, exist_ok=True); L = [int(x) for x in A[1].split(",")] if len(A) > 1 else range(1, 19)
        with Pool(H, start) as P:
            for n in L:
                a, b = SEG[n - 1]; out = K4 + f"s{n:02d}.mp4"
                if any(i in range(a, b) for i in miss): print("scene", n, "not complete, left out", flush=True); continue
                if os.path.exists(out) and os.path.getmtime(out) > max(os.path.getmtime(D + f"{i:04d}.jpg") for i in range(a, b)) and len(packets(out)) == b - a: continue
                feed(P, a, b, 0, ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "superfast", "-profile:v", "high", "-b:v", "80M", "-maxrate", "100M", "-bufsize", "140M", "-g", "60", "-threads", "8", "-video_track_timescale", "15360"] + BT + [K4 + "t.mp4"], H); os.replace(K4 + "t.mp4", out); print("scene", n, b - a, "pictures", round(os.path.getsize(out) / 1e6), "MB", round(time.time() - t0), "s", flush=True)
    if m == "join":
        old = [n for n, (a, b) in enumerate(SEG, 1) if os.path.getmtime(K4 + f"s{n:02d}.mp4") < max(os.path.getmtime(D + f"{i:04d}.jpg") for i in range(a, b))]; assert not old, old
        open(K4 + "list.txt", "w").write("".join(f"file 's{n:02d}.mp4'\n" for n in range(1, 19))); pic = R + "bf_4k_picture.mp4"; subprocess.run([FF, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", K4 + "list.txt", "-c", "copy", pic], check=True, cwd=F); z = packets(pic); print("pictures", len(z)); assert len(z) == END and all(int(p) - int(q) in (0, 41) for p, q in zip(z, [x for n in range(1, 19) for x in packets(K4 + f"s{n:02d}.mp4")])); [os.remove(K4 + f"s{n:02d}.mp4") for n in range(1, 19)] # little disk space: the joined picture holds the same packets
        for out, wav in ((R + "butterfingers_final_4k_music.mp4", f"v2_mix_{LUL}.wav"), (R + "butterfingers_final_4k_nomusic.mp4", f"v2_mix_nomusic_{LUL}.wav")):
            subprocess.run([FF, "-y", "-v", "error", "-i", pic, "-i", R + "source\\" + wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", out], check=True, cwd=F); print(out, round(os.path.getsize(out) / 1e6, 1), "MB, every picture the same as in the master:", packets(out) == z); print(probe(out, "-show_entries", "stream=codec_name,width,height,nb_frames,r_frame_rate,bit_rate,color_space,duration,channels", "-of", "compact"))
        for n in ("voice", "sfx", "music"): shutil.copy(R + f"source\\v2_{n}_{LUL}.wav", R + f"butterfingers_{ {'voice': 'voice', 'sfx': 'effects', 'music': 'music'}[n] }_only.wav")
