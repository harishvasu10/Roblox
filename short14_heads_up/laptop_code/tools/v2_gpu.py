"""(Blender's python) v2_gpu.py : test, first 90 pictures made completely by the graphics chip (decode, enlarge, sharpen, caption, encode), compared with the trial piece made by the processor."""
import sys, os, json, subprocess, time, re
sys.path.append(r"C:\Python313\Lib\site-packages")
import numpy as np
from PIL import Image
R = "SHORT14_FOLDER/"; C4 = R + "look/cap4k/"; L = R + "look/"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; N = 90
CAPS = json.load(open(C4 + "list.json")); q = []
for i in range(N):
    if q and q[-1][0] == CAPS[i]: q[-1][1] += 1
    else: q.append([CAPS[i], 1])
open(L + "gpu_cap.txt", "w").write("ffconcat version 1.0\n" + "".join(f"file '{C4}{c}'\nduration {k / 30:.6f}\n" for c, k in q) + f"file '{C4}{q[-1][0]}'\n")
def full(p, n, o): subprocess.run([CC, "-y", "-v", "error", "-i", p, "-vf", f"select='eq(n,{n})'", "-frames:v", "1", L + o], check=True); return np.asarray(Image.open(L + o).convert("RGB")).astype(np.float32)
sharp = lambda a: float(np.abs(np.diff(a[600:1800, 1100:2000].mean(2), axis=1)).mean())
ref = full(L + "trial4k/00.mp4", 60, "gpu_ref.png"); print("processor: sharpness", round(sharp(ref), 3))
for d in map(int, sys.argv[1:] or ["0", "25"]):
    out = L + f"gpu_{d}.mp4"; t = time.time()
    fc = f"[0:v]hwdownload,format=nv12,format=yuv420p,setparams=range=pc:colorspace=bt470bg:color_primaries=bt709:color_trc=bt709,colorspace=ispace=bt470bg:irange=pc:iprimaries=bt709:itrc=bt709:space=bt709:range=tv:primaries=bt709:trc=bt709:format=yuv420p,format=nv12,hwupload=extra_hw_frames=40,vpp_qsv=w=2160:h=3840:scale_mode=2:detail={d},hwdownload,format=nv12,format=yuv420p[p];[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[c];[p][c]overlay=0:2330:eof_action=repeat:format=yuv420,format=nv12[v]"
    r = subprocess.run([CC, "-y", "-hide_banner", "-benchmark", "-init_hw_device", "qsv=q", "-filter_hw_device", "q", "-hwaccel", "qsv", "-hwaccel_device", "q", "-hwaccel_output_format", "qsv", "-c:v", "mjpeg_qsv", "-framerate", "30", "-i", R + "frames_k2/%04d.jpg", "-f", "concat", "-safe", "0", "-i", L + "gpu_cap.txt", "-filter_complex", fc, "-map", "[v]", "-c:v", "h264_qsv", "-preset", "medium", "-bf", "0", "-profile:v", "high", "-b:v", "60M", "-maxrate", "85M", "-bufsize", "120M", "-g", "60", "-frames:v", str(N), "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-video_track_timescale", "15360", out], capture_output=True, text=True)
    m = re.search(r"utime=([\d.]+)s stime=([\d.]+)s", r.stderr); print("detail", d, "code", r.returncode, "seconds", round(time.time() - t, 1), "cpu per picture", round((float(m[1]) + float(m[2])) / N, 2) if m else "", "" if r.returncode == 0 else r.stderr[-900:], flush=True)
    if r.returncode: continue
    a = full(out, 60, f"gpu_{d}.png"); print("  size", a.shape, "difference", round(float(np.abs(a - ref).mean()), 2), "colour shift", [round(float((a - ref)[..., k].mean()), 2) for k in range(3)], "sharpness", round(sharp(a), 3), flush=True)
    o = np.asarray(Image.open(R + "frames_k2/0060.jpg").convert("RGB").resize((270, 480), Image.BOX)).astype(float)[:280]; e = np.asarray(Image.open(L + f"gpu_{d}.png").convert("RGB").resize((270, 480), Image.BOX)).astype(float)[:280]; A = np.vstack([o[..., k].ravel() for k in range(3)] + [np.ones(o[..., 0].size)]).T
    print("  to the original:", round(float(np.abs(e - o).mean()), 2), [np.linalg.lstsq(A, e[..., k].ravel(), rcond=None)[0].round(3).tolist() for k in range(3)], flush=True)
    ex = lambda f: subprocess.run([CC, "-v", "error", "-i", f, "-map", "0:v", "-c", "copy", "-bsf:v", "h264_mp4toannexb", "-frames:v", "1", "-f", "h264", "-"], capture_output=True).stdout[:80].hex()
    print("  head of the stream, chip     ", ex(out)); print("  head of the stream, processor", ex(L + "seg4k/03.mp4"))