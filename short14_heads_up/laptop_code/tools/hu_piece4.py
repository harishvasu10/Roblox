"""python hu_piece4.py outdir folder first last [shift] : 4K pieces p_<first picture>.mp4 (2160x3840, 30 fps, no captions, no sound) of at most 600 pictures for final/final4k.py.
Pictures 0-90 are the opening (10000+). shift = picture number that counts as 0 (only for tests). One ffmpeg, low priority. JPEG colours (bt601, full range) -> video colours (bt709)."""
import sys, os, subprocess
R = "SHORT14_FOLDER/"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"
out, fo, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); sh = int(sys.argv[5]) if len(sys.argv) > 5 else 0; os.makedirs(out, exist_ok=True)
src = lambda f: R + f"film/{fo}/{f + (10000 if f < 91 else 0):05d}.jpg"
gone = [f for f in range(a, b + 1) if not os.path.exists(src(f))]; assert not gone, ("missing", len(gone), gone[:20])
for s in range(a, b + 1, 600):
    e = min(s + 599, b); name = f"{out}/p_{s - sh:05d}.mp4"
    p = subprocess.Popen([CC, "-y", "-hide_banner", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", "30", "-i", "-", "-an", "-vf", "scale=2160:3840:in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=nv12", "-c:v", "h264_qsv", "-preset", "slow", "-b:v", "120M", "-maxrate", "160M", "-bufsize", "240M", "-g", "30", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart", name], stdin=subprocess.PIPE, creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS)
    for f in range(s, e + 1): p.stdin.write(open(src(f), "rb").read())
    p.stdin.close(); assert p.wait() == 0; print(name, s, "-", e, "%.0f MB" % (os.path.getsize(name) / 1e6), flush=True)
