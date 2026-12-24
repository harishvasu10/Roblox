"""python lm_final5.py [first last | test i,i,..] [helpers]: the finished film, only encoded once: 2160x3840, 30 fps, about 80 Mbps, H.264, captions drawn at 4K, no numbers.
Pictures = source/final_list.json out of frames_rv3_big; Lanczos, a light sharpening before the enlarging (no bright edges), captions = source/locker_man_captions_final.json -> ../t_4k.mp4 (picture only)"""
import sys
from multiprocessing import Pool
A = sys.argv[1:]; sys.argv = ["x", "frames_rv3"]; exec(open("lm_final4k.py", encoding="utf-8").read().split("\ndef one(i):")[0]); sys.argv = ["x"] + A
from PIL import ImageFilter
LST = json.load(open(R + "source/final_list.json")); END = len(LST); CAP = json.load(open(R + "source/locker_man_captions_final.json", encoding="utf-8")); CP = [cap(i) for i in range(END)]
def one(k):
    im = Image.open(R + f"frames_rv3_big\\{LST[k]:04d}.jpg").convert("RGB"); assert im.size[0] >= 1700, k; im = im.filter(ImageFilter.UnsharpMask(radius=1.3, percent=42, threshold=2)).resize((2160, 3840), Image.LANCZOS)
    if CP[k]: w, y = word4(CP[k]["text"], CP[k]["color"]); im.paste(w, (0, y), w)
    return im
def bmp(k): f = io.BytesIO(); one(k).save(f, "BMP"); return f.getvalue()
def start():
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
if __name__ == "__main__":
    if A and A[0] == "test":
        for k in map(int, A[1].split(",")): one(k).save(R + f"final_test_{k:04d}.png")
        sys.exit()
    a0, a1 = (int(A[0]), int(A[1])) if len(A) > 1 else (0, END); H = int(A[2]) if len(A) > 2 else 4; t0 = time.time(); out = R + ("t_4k_part.mp4" if len(A) > 1 else "t_4k.mp4"); print("pictures", a1 - a0, flush=True)
    p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "image2pipe", "-c:v", "bmp", "-framerate", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "superfast", "-profile:v", "high", "-b:v", "80M", "-maxrate", "100M", "-bufsize", "140M", "-g", "60", "-threads", "8",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE, creationflags=LOW, cwd=F)
    with Pool(H, start) as P:
        q = deque()
        for k in range(a0, a1):
            q.append(P.apply_async(bmp, (k,)))
            if len(q) >= 3 * H: p.stdin.write(q.popleft().get())
            if k % 250 == 249: print(k + 1, round(time.time() - t0), "s", flush=True)
        while q: p.stdin.write(q.popleft().get())
    p.stdin.close(); assert p.wait() == 0; print("4K", a1 - a0, "pictures", round(os.path.getsize(out) / 1e6, 1), "MB", round(time.time() - t0), "s")
