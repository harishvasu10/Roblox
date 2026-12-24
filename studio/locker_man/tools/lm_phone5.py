"""python lm_phone5.py [test i,i]: 720x1280 copy of the finished film with the song, captions, no numbers -> ../locker_man_final_music_phone.mp4 and parts under 4 MB in ../final_page_v3/"""
import sys, glob
from multiprocessing import Pool
A = sys.argv[1:]; sys.argv = ["x", "frames_rv3"]; exec(open("lm_review.py", encoding="utf-8").read().split("def one(i):")[0]); from collections import deque
LST = json.load(open(R + "source/final_list.json")); END = len(LST); CAP = json.load(open(R + "source/locker_man_captions_final.json", encoding="utf-8")); CP = [cap(i) for i in range(END)]
def bmp(k):
    im = Image.open(R + f"frames_rv3\\{LST[k]:04d}.jpg").convert("RGB")
    if CP[k]: w, y = word(CP[k]["text"], CP[k]["color"]); im.paste(w, (0, y), w)
    f = io.BytesIO(); im.resize((720, 1280), Image.LANCZOS).save(f, "BMP"); return f.getvalue()
def start():
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
if __name__ == "__main__":
    if A:
        for k in map(int, A[1].split(",")): Image.open(io.BytesIO(bmp(k))).save(R + f"final_phone_{k:04d}.jpg", quality=92)
        sys.exit()
    O = R + "locker_man_final_music_phone.mp4"; t0 = time.time()
    p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "bmp", "-framerate", "30", "-i", "-", "-i", R + "source\\v3_voice_sfx_song.wav", "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-b:v", "1150k", "-maxrate", "2600k", "-bufsize", "5200k",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", O], stdin=subprocess.PIPE, creationflags=LOW, cwd=F)
    with Pool(2, start) as P:
        q = deque()
        for k in range(END):
            q.append(P.apply_async(bmp, (k,)))
            if len(q) >= 24: p.stdin.write(q.popleft().get())
        while q: p.stdin.write(q.popleft().get())
    p.stdin.close(); assert p.wait() == 0; d = R + "final_page_v3\\"; os.makedirs(d, exist_ok=True)
    for o in glob.glob(d + "final_part_*"): os.remove(o)
    b = open(O, "rb").read(); PT = 3900000; L = []
    for i in range(0, len(b), PT): n = len(L) + 1; q = d + f"final_part_{n:02d}." + ("mp4" if n == 1 else "bin"); open(q, "wb").write(b[i:i + PT]); L.append(q)
    J = b"".join(open(q, "rb").read() for q in L); assert J == b; print("phone", len(b), "parts", len(L), "sha256", hashlib.sha256(J).hexdigest(), round(time.time() - t0), "s")
