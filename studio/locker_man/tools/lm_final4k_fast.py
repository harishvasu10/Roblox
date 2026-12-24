"""python lm_final4k_fast.py <framesdir> [first last [preset [bmp|jpg]]]: as lm_final4k.py, quicker: pictures go to the encoder as BMP (no second JPEG), made by separate processes, only the captions of the pictures in hand are drawn."""
import sys
from multiprocessing import Pool
A = sys.argv[1:]; SRC = open("lm_final4k.py", encoding="utf-8").read()
def r(a, b):
    global SRC; assert SRC.count(a) == 1, (a, SRC.count(a)); SRC = SRC.replace(a, b)
PRE = A[3] if len(A) > 3 else "superfast"
r("def jpg(i): f = io.BytesIO(); one(i).save(f, \"JPEG\", quality=96, subsampling=0); return f.getvalue()", "def jpg(i): f = io.BytesIO(); one(i).save(f, 'BMP'); return f.getvalue()")
r('for c in CAP: word4(c["text"], c["color"])\n', ""); r('"-c:v", "mjpeg"', '"-c:v", "bmp"'); r('"-preset", "veryfast"', f'"-preset", "{PRE}"'); r("scale=in_color_matrix=bt601:in_range=pc:", "scale=")
HEAD, TAIL = SRC.split("if len(ARGV) > 3 and ARGV[2] == \"test\":"); sys.argv = ["x"] + A[:3]; exec(HEAD)
def start():
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
if __name__ == "__main__":
    a = TAIL.index("with ThreadPoolExecutor(6) as ex:"); b = TAIL.index("p.stdin.close()")
    exec("if len(ARGV) > 3 and ARGV[2] == \"test\":" + TAIL[:a]); n = 0
    with Pool(int(A[4]) if len(A) > 4 else 4, start) as P:
        q = deque()
        for i in range(a0, a1):
            q.append(P.apply_async(jpg, (i,)))
            if len(q) >= 12: p.stdin.write(q.popleft().get())
            if i % 250 == 249: print(i + 1, round(time.time() - t0), "s", flush=True)
        while q: p.stdin.write(q.popleft().get())
    exec(TAIL[b:])
