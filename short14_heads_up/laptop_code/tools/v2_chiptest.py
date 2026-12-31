"""Only ffmpeg, no Studio: which way of enlarging costs the least processor time (24 pictures)."""
import subprocess, re, time
C = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; R = "SHORT14_FOLDER/"; N = 24
out = ["-c:v", "h264_qsv", "-preset", "medium", "-bf", "0", "-profile:v", "high", "-b:v", "75M", "-maxrate", "100M", "-bufsize", "150M", "-g", "60"]
CM = "in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv"
A = {"now": ([], "unsharp=5:5:0.42:5:5:0,scale=2160:3840:flags=lanczos:" + CM + ",format=nv12"),
     "nosharp": ([], "scale=2160:3840:flags=lanczos:" + CM + ",format=nv12"),
     "bicubic": ([], "unsharp=5:5:0.42:5:5:0,scale=2160:3840:flags=bicubic:" + CM + ",format=nv12"),
     "chip": (["-init_hw_device", "qsv=q", "-filter_hw_device", "q"], "unsharp=5:5:0.42:5:5:0,scale=flags=fast_bilinear:" + CM + ",format=nv12,hwupload=extra_hw_frames=32,scale_qsv=2160:3840:mode=hq"),
     "decode": ([], None)}
for n, (pre, f) in A.items():
    t = time.time()
    q = subprocess.run([C, "-y", "-hide_banner", "-benchmark"] + pre + ["-framerate", "30", "-start_number", "118", "-i", R + "frames_k2/%04d.jpg"] + (["-vf", f] + out if f else ["-f", "null"]) + ["-frames:v", str(N), R + f"look/chip_{n}.mp4" if f else "-"], capture_output=True, text=True, creationflags=0x4000)
    m = re.search(r"utime=([\d.]+)s stime=([\d.]+)s", q.stderr)
    print(n, q.returncode, "cpu per picture", round((float(m[1]) + float(m[2])) / N, 2) if m and q.returncode == 0 else q.stderr[-500:], "clock", round(time.time() - t, 1), flush=True)
    if f and q.returncode == 0: subprocess.run([C, "-y", "-v", "error", "-i", R + f"look/chip_{n}.mp4", "-vf", "select='eq(n,10)',crop=900:900:900:500", "-frames:v", "1", R + f"look/chip_{n}.png"])
