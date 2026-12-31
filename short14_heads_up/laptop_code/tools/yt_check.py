"""(Blender's python) yt_check.py original new pictures : checks a YouTube copy against its original: streams, start times, picture count, time stamps, sound equal, box order, SSIM of 6 pictures."""
import json, subprocess, sys, struct, hashlib
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
A, B, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
K = "HOME_FOLDER/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"
def run(*a): return subprocess.run(a, capture_output=True, cwd=K).stdout
for f in (A, B):
    d = json.loads(run(K + "/ffprobe.exe", "-v", "error", "-show_entries", "format=duration,size,bit_rate,start_time:stream=codec_name,profile,level,width,height,pix_fmt,field_order,has_b_frames,avg_frame_rate,r_frame_rate,nb_frames,start_time,duration,bit_rate,color_range,color_space,color_transfer,color_primaries,sample_rate,channels", "-of", "json", f))
    print(f); print("  ", d["format"]); [print("  ", {k: v for k, v in s.items() if k != "disposition"}) for s in d["streams"]]
b = open(B, "rb"); p = 0; L = []
while True:
    b.seek(p); h = b.read(16)
    if len(h) < 8: break
    s, t = struct.unpack(">I4s", h[:8]); s = struct.unpack(">Q", h[8:16])[0] if s == 1 else s
    L.append(t.decode());
    if t == b"moov": b.seek(p); print("edit list in the file:", b"elst" in b.read(s))
    if s == 0: break
    p += s
print("boxes", L)
q = run(K + "/ffprobe.exe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time,flags", "-of", "csv=p=0", B).decode().split()
T = sorted(float(x.split(",")[0]) for x in q); key = [float(x.split(",")[0]) for x in q if "K" in x.split(",")[1]]; d = np.diff(T)
print("pictures", len(T), "wanted", N, "first", T[0], "last", T[-1], "steps", round(d.min(), 5), round(d.max(), 5), "key pictures", len(key), "largest distance", round(max(np.diff(key)) * 30, 2))
h = [hashlib.md5(run(K + "/ffmpeg.exe", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "s16le", "-")).hexdigest() for f in (A, B)]; print("sound exactly the same:", h[0] == h[1])
def pic(f, n): return np.frombuffer(run(CC, "-v", "error", "-ss", f"{n / 30 - .01:.4f}", "-i", f, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"), np.uint8)
def ssim(x, y):
    f = lambda a: a[:a.shape[0] // 8 * 8, :a.shape[1] // 8 * 8].reshape(a.shape[0] // 8, 8, a.shape[1] // 8, 8).astype(np.float32); x, y = f(x), f(y)
    mx, my = x.mean((1, 3)), y.mean((1, 3)); vx, vy = (x * x).mean((1, 3)) - mx ** 2, (y * y).mean((1, 3)) - my ** 2; c = (x * y).mean((1, 3)) - mx * my
    return float((((2 * mx * my + 6.5) * (2 * c + 58.5)) / ((mx ** 2 + my ** 2 + 6.5) * (vx + vy + 58.5))).mean())
for n in [int(N * r) for r in (.02, .2, .4, .6, .8, .98)]:
    a, c = pic(A, n), pic(B, n); W, H = 2160, 3840; ya, yc = a[:W * H].reshape(H, W), c[:W * H].reshape(H, W); g = lambda y: float(np.abs(np.diff(y.astype(np.int16), axis=1)).mean())
    m = c if n == 0 else pic(B, n + 1); o = ssim(ya, m[:W * H].reshape(H, W))
    print(f"picture {n}: SSIM {ssim(ya, yc):.4f} (next picture {o:.4f}) | mean difference {np.abs(ya.astype(int) - yc).mean():.2f} of 255 | colour {a[W * H:].mean():.2f} -> {c[W * H:].mean():.2f} | sharpness {g(ya):.2f} -> {g(yc):.2f}")
