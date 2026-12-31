"""python hu_piece.py outdir folders first last [first last ...] : hand-over film WITHOUT numbers, captions, sound. Pieces of at most 150 pictures, p_<first picture>.mp4, each at most 4,000,000 bytes.
folders = rB,r1 : the first folder that holds the picture wins. Pictures 0-90 are the opening (10000+)."""
import sys, os, subprocess
R = "SHORT14_FOLDER/"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; LIM = 4_000_000
out, fo = sys.argv[1], sys.argv[2].split(","); a = list(map(int, sys.argv[3:])); os.makedirs(out, exist_ok=True)
def src(f):
    for d in fo:
        p = R + f"film/{d}/{f + (10000 if f < 91 else 0):05d}.jpg"
        if os.path.exists(p): return p
    raise SystemExit(f"picture {f} is missing")
todo = [(s, min(s + 149, y)) for x, y in zip(a[::2], a[1::2]) for s in range(x, y + 1, 150)]
for s, e in todo: [src(f) for f in range(s, e + 1)]
for s, e in todo:
    n = e - s + 1; kb = min(9000, int(LIM * 8 / (n / 30) / 1000 * .93)); name = f"{out}/p_{s:05d}.mp4"; data = b"".join(open(src(f), "rb").read() for f in range(s, e + 1))
    while True:
        subprocess.run([CC, "-y", "-hide_banner", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", "30", "-i", "-", "-an", "-c:v", "h264_qsv", "-preset", "slow", "-pix_fmt", "nv12", "-b:v", f"{kb}k", "-maxrate", f"{kb * 3 // 2}k", "-bufsize", f"{kb * 2}k", "-movflags", "+faststart", name], input=data, check=True)
        z = os.path.getsize(name)
        if z <= LIM: break
        kb = int(kb * LIM / z * .97)
    print(f"p_{s:05d}.mp4 {s}-{e} {n} pictures {z / 1e6:.2f} MB {kb} kbit", flush=True)
