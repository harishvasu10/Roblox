"""The finished film of Short 10 out of frames_k (1800x3200), made from v2_final.py.
python k_final.py test f,f,...   single finished 4K pictures -> look/k4_NNNN.png
python k_final.py film           Backwards.mp4 (2160x3840, 30 fps, about 65 Mbps, H.264, captions drawn at 4K, no clip numbers) and in the same run "Backwards phone copy.mp4" (720x1280)
python k_final.py part a b       a short trial t_part.mp4 to measure speed and size"""
import sys, io, os, json, time, subprocess, shutil
from collections import deque
from multiprocessing import Pool
A = sys.argv[1:]; sys.argv = ["x", "frames_k"]; HERE = os.path.dirname(os.path.abspath(__file__)); exec(open(HERE + "\\s10_review.py", encoding="utf-8").read().split("\ndef one(i):")[0])
_s = open(r"HOME_FOLDER\Downloads\roblox_studio_locker_man\tools\lm_final4k.py", encoding="utf-8").read(); exec("_4 = {}\n" + _s[_s.index("def word4"):_s.index("\ndef one(i):")])
_g = R + "look\\gain_k.json"; GN = {int(k): v for k, v in json.load(open(_g)).items()} if os.path.exists(_g) else {}
def big(k):
    im = Image.open(D + f"{k:04d}.jpg").convert("RGB"); assert im.size == (1800, 3200), k; g = GN.get(k)
    if g: im = im.point([min(255, int(i * g + .5)) for i in range(256)] * 3)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.3, percent=42, threshold=2)).resize((2160, 3840), Image.LANCZOS)
    if CP[k]: w, y = word4(CP[k]["text"], CP[k]["color"]); im.paste(w, (0, y), w)
    return im
def bmp(k): f = io.BytesIO(); big(k).save(f, "BMP"); return f.getvalue()
def start(): import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
BT = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
def run(a, b, out, ph):
    c = "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"; snd = ["-ss", str(a / 30), "-t", str((b - a) / 30), "-i", SND]
    p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "bmp", "-framerate", "30", "-i", "-"] + snd + ["-filter_complex", f"[0:v]split[x][y];[x]{c}[v];[y]scale=720:1280:flags=area:out_color_matrix=bt709:out_range=tv,format=yuv420p[w]",
        "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-preset", "superfast", "-profile:v", "high", "-b:v", "65M", "-maxrate", "90M", "-bufsize", "130M", "-g", "60", "-threads", "8"] + BT + ["-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", out,
        "-map", "[w]", "-map", "1:a", "-c:v", "libx264", "-preset", "fast", "-crf", "23", "-maxrate", "5M", "-bufsize", "10M", "-threads", "2"] + BT + ["-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", ph], stdin=subprocess.PIPE, creationflags=LOW, cwd=F)
    q = deque(); t0 = time.time(); H = 5
    with Pool(H, start) as P:
        def put(): p.stdin.write(q.popleft().get())
        for k in range(a, b):
            q.append(P.apply_async(bmp, (k,)))
            if len(q) >= 3 * H: put()
            if k % 250 == 0: print(k, round((time.time() - t0) / 60, 1), "min", round(shutil.disk_usage("C:/").free / 2**30, 2), "GB free", flush=True)
        while q: put()
    p.stdin.close(); assert p.wait() == 0
    for o in (out, ph): print(os.path.basename(o), round(os.path.getsize(o) / 1e6, 1), "MB", round(time.time() - t0), "s", subprocess.run([F + "ffprobe.exe", "-v", "error", "-show_entries", "stream=codec_name,width,height,nb_frames,r_frame_rate,duration,bit_rate,color_space", "-of", "compact", o], capture_output=True, text=True, cwd=F).stdout, flush=True)
if __name__ == "__main__":
    if A[0] == "test": [big(k).save(R + f"look\\k4_{k:04d}.png") for k in map(int, A[1].split(","))]
    if A[0] == "part": run(int(A[1]), int(A[2]), R + "look\\t_part.mp4", R + "look\\t_part_phone.mp4")
    if A[0] == "film":
        miss = [i for i in range(END) if not os.path.exists(D + f"{i:04d}.jpg")]; assert not miss, miss[:20]; assert not os.path.exists(R + "Backwards.mp4") or "again" in A; run(0, END, R + "Backwards.mp4", R + "Backwards phone copy.mp4")
