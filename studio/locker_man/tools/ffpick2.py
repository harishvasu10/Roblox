"""python ffpick.py <tag> <outdir> [first last]: finds each film picture in the slow-motion recordings by its code and saves it
upright, 1080x1920. Same result as allpick.py/pick.py, but one ffmpeg pass per part instead of two Blender passes."""
import subprocess, glob, sys, json, os, time, math
from concurrent.futures import ThreadPoolExecutor
from threading import Semaphore
R = r"C:\Users\Admin\Downloads\roblox_studio_locker_man" + "\\"; FF = R + r"captions_kit\node_modules\@remotion\compositor-win32-x64-msvc\ffmpeg.exe"; FP = FF.replace("ffmpeg.exe", "ffprobe.exe")
from PIL import Image
LOW = subprocess.BELOW_NORMAL_PRIORITY_CLASS; tag, out = sys.argv[1:3]; O = R + out + "\\"; os.makedirs(O, exist_ok=True); t0 = time.time(); EX = ThreadPoolExecutor(5); SEM = Semaphore(12); JOBS = []
K = range(int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else range(len(glob.glob(R + f"fast_{tag}_*.json")))
for k in K:
    V = json.load(open(R + f"fast_{tag}_{k}.json", encoding="utf-8"))["artifacts"]["video"]
    p = subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", V], capture_output=True, text=True, cwd=os.path.dirname(FF)); W, H = map(int, p.stdout.strip().split(",")[:2]); assert W * 9 <= H * 16 + 40, f"RECORD VIEW IS OFF ({W}x{H}): run studio_view.py record and record again"
    P = subprocess.Popen([FF, "-v", "error", "-i", V, "-f", "image2pipe", "-c:v", "rawvideo", "-pix_fmt", "rgb24", "-vsync", "0", "-"], stdout=subprocess.PIPE, creationflags=LOW, cwd=os.path.dirname(FF)); n = W * H * 3; last = None; found = {}; prev = None
    w2, h2 = W * .97, W * .97 * 9 / 16
    def flush(c, b): SEM.acquire(); found[c] = 1; JOBS.append(EX.submit(save, c, b))
    def save(c, b, W=W, H=H, w2=w2, h2=h2):
      try:
        im = Image.frombuffer("RGB", (W, H), b, "raw", "RGB", 0, 1); im = im.resize((1920, 1080), Image.LANCZOS, box=((W - w2) / 2, max(0, (H - h2) / 2), (W + w2) / 2, min(H, (H + h2) / 2))); im.transpose(Image.ROTATE_90).save(O + f"{c:04d}.jpg", quality=97, subsampling=0)
      finally: SEM.release()
    y = int(H * (1 - .0072)); cur = None; held = []
    while True:
        b = P.stdout.read(n)
        if len(b) < n: break
        c = []
        for j in range(16):
            x0, x1 = int(W * (.2 + j * .03 + .010)), int(W * (.2 + j * .03 + .020)); s = b[(y * W + x0) * 3:(y * W + x1) * 3]; c.append(sum(s) / len(s) / 255)
        code = None
        if c[0] > .6 and c[15] < .4:
            v = sum(1 << (j - 1) for j in range(1, 14) if c[j] > .5)
            if (bin(v).count("1") % 2 == 1) == (c[14] > .5) and v != 8191: code = v
        if code != cur:
            if cur is not None and held: flush(cur, held[-2] if len(held) > 2 else held[-1])   # a late copy, never the changing one
            cur, held = code, []
        if code is not None: held = (held + [b])[-2:] if len(held) < 3 else held
        if code is not None and len(held) >= 2: held = held[-2:]
    if cur is not None and held: flush(cur, held[-1])
    P.wait(); [j.result() for j in JOBS]; JOBS.clear(); print("part", k, f"{W}x{H}", "found", len(found), (min(found), max(found)) if found else "", "missing", sorted(set(range(min(found), max(found) + 1)) - set(found)) if found else "ALL", round(time.time() - t0), "s", flush=True)
