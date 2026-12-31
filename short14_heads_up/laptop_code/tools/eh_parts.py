"""python eh_parts.py film.mp4 outname first_frame,cut,cut,...,last_frame [width] : small copies in parts, each under 3.8 MB, H.264 + AAC, 30 fps -> look/<outname>_1.mp4 ...  Also python eh_parts.py ... one  for one single file."""
import sys, os, subprocess, time, guard
R = "SHORT14_FOLDER/"; F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc" + "\\"
src, nm, cuts = os.path.abspath(sys.argv[1]), sys.argv[2], list(map(int, sys.argv[3].split(","))); w = int(sys.argv[4]) if len(sys.argv) > 4 else 720; h = w * 16 // 9
if __name__ == "__main__":
    guard.start("eh_parts", minutes=20, mingb=1.0, minpc=6)
    for k, (a, b) in enumerate(zip(cuts, cuts[1:]), 1):
        d = (b - a) / 30; out = R + f"look/{nm}_{k}.mp4"; rate = int(min(3.45 * 8e6 / d - 96000, 6e6)); t = time.time()
        for n in ("1", "2"):
            p = guard.popen([F + "ffmpeg.exe", "-y", "-v", "error", "-ss", f"{a / 30:.5f}", "-t", f"{d:.5f}", "-i", src, "-vf", f"scale={w}:{h}:flags=lanczos", "-c:v", "libx264", "-preset", "medium", "-pix_fmt", "yuv420p", "-b:v", str(rate), "-maxrate", str(int(rate * 1.8)), "-bufsize", str(rate * 2), "-pass", n, "-passlogfile", R + "look/pp", "-threads", "4"] + (["-an", "-f", "null", "NUL"] if n == "1" else ["-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", out]), cwd=F); assert p.wait() == 0
        mb = os.path.getsize(out) / 1e6; print(k, a, b, round(mb, 2), "MB", "TOO BIG" if mb > 3.8 else "ok", round(time.time() - t), "s", flush=True)
    guard.report()
