"""The fast 4K: CapCut's own ffmpeg sharpens, enlarges (lanczos), puts the captions on (look/caps.mkv, drawn at 4K) and makes the film with the Intel graphics chip.
python k_fast.py test a b name [x264]   pictures a..b-1 -> look/name.mp4, with the time
python k_fast.py film [x264]            Backwards.mp4 (2160x3840, about 80 Mbps) with sound; needs all pictures and look/gain_k.json
python k_fast.py phone                  "Backwards phone copy.mp4" (720x1280) out of Backwards.mp4"""
import sys, os, io, json, time, subprocess, glob
AR = sys.argv[1:]; sys.argv = ["x", "none"]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
R = "SHORT14_FOLDER/"; D = R + "frames_k/"; CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; SND = R + "source/s10_mix_tp.wav"; Y = 2330
G = {int(k): v for k, v in json.load(open(R + "look/gain_k.json")).items()} if os.path.exists(R + "look/gain_k.json") else {}
BT = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
def run(a, b, out, sound=False, x264=False):
    t0 = time.time()
    fc = (f"[0:v]unsharp=5:5:0.42:5:5:0,scale=2160:3840:flags=lanczos:in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p[p];"
          f"[1:v]trim=end_frame={b - a},setpts=PTS-STARTPTS,scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[c];[p][c]overlay=0:{Y}:eof_action=pass:format=yuv420,format={'yuv420p' if x264 else 'nv12'}[v]")
    enc = ["-c:v", "libx264", "-preset", "superfast"] if x264 else ["-c:v", "h264_qsv", "-preset", "medium"]
    c = [CC, "-y", "-hide_banner", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-ss", f"{a / 30:.5f}", "-i", R + "look/caps.mkv"] + (["-i", SND] if sound else []) + ["-filter_complex", fc, "-map", "[v]"] + (["-map", "2:a", "-c:a", "aac", "-b:a", "320k"] if sound else []) + enc + ["-profile:v", "high", "-b:v", "80M", "-maxrate", "105M", "-bufsize", "160M", "-g", "60", "-r", "30"] + BT + ["-movflags", "+faststart", out]
    p = subprocess.Popen(c, stdin=subprocess.PIPE, creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS)
    for k in range(a, b):
        d = open(D + f"{k:04d}.jpg", "rb").read()
        if k in G: im = Image.open(io.BytesIO(d)).convert("RGB").point([min(255, int(i * G[k] + .5)) for i in range(256)] * 3); f = io.BytesIO(); im.save(f, "JPEG", quality=97, subsampling=2); d = f.getvalue()
        p.stdin.write(d)
        if (k - a) % 250 == 0: print(k, round((time.time() - t0) / 60, 1), "min", flush=True)
    p.stdin.close(); assert p.wait() == 0; print(os.path.basename(out), round(os.path.getsize(out) / 1e6, 1), "MB", round(time.time() - t0), "s", round((b - a) / (time.time() - t0), 1), "pictures a second", flush=True)
if __name__ == "__main__":
    if AR[0] == "test": run(int(AR[1]), int(AR[2]), R + f"look/{AR[3]}.mp4", x264="x264" in AR)
    if AR[0] == "film":
        m = [k for k in range(4993) if not os.path.exists(D + f"{k:04d}.jpg")]; assert not m, m[:20]; assert not os.path.exists(R + "Backwards.mp4"), "exists"; run(0, 4993, R + "Backwards.mp4", True, "x264" in AR)
    if AR[0] == "phone": subprocess.run([CC, "-y", "-hide_banner", "-loglevel", "error", "-hwaccel", "d3d11va", "-i", R + "Backwards.mp4", "-vf", "scale=720:1280:flags=area", "-c:v", "h264_qsv", "-preset", "slow", "-b:v", "2600k", "-maxrate", "5M", "-bufsize", "10M", "-g", "60"] + BT + ["-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", R + "Backwards phone copy.mp4"], check=True)
