"""python lm_song_final.py mux | phone : mux = locker_man_final_4k_music.mp4 (picture stream of the 4K file copied unchanged, new sound). phone = 720x1280 copy with the song, without numbers, in parts under 4 MB -> ../final_page_v3/"""
import sys, subprocess, os, hashlib, glob
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; F = R + "captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/"; LOW = 0x4000; A = R + "locker_man_final_4k_nomusic.mp4"; W = R + "source/v3_voice_sfx_song.wav"
def run(a): subprocess.run([F + "ffmpeg.exe", "-y", "-v", "error"] + a, check=True, cwd=F, creationflags=LOW)
if sys.argv[1] == "mux":
    O = R + "locker_man_final_4k_music.mp4"; run(["-i", A, "-i", W, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", O])
    h = lambda p: hashlib.md5(subprocess.run([F + "ffmpeg.exe", "-v", "error", "-i", p, "-map", "0:v:0", "-c", "copy", "-bsf:v", "h264_mp4toannexb", "-f", "h264", "-"], capture_output=True, cwd=F, check=True).stdout).hexdigest()
    try: a, b = h(A), h(O); print("picture stream the same:", a == b, a)
    except Exception as e: print("stream compare not possible here:", str(e)[-200:])
    print(round(os.path.getsize(O) / 1e6, 1), "MB")
else:
    O = R + "locker_man_final_music_phone.mp4"; P = R + "final_page_v3/"; os.makedirs(P, exist_ok=True)
    for k in ("1", "2"): run(["-i", A, "-i", W, "-map", "0:v:0"] + ([] if k == "1" else ["-map", "1:a:0"]) + ["-vf", "scale=720:1280:flags=bicubic", "-c:v", "libx264", "-preset", "fast", "-pix_fmt", "yuv420p", "-b:v", "1090k", "-pass", k, "-passlogfile", R + "p3", "-threads", "8", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"] + (["-an", "-f", "null", "NUL"] if k == "1" else ["-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", O]))
    b = open(O, "rb").read(); PT = 3900000; n = 0; L = []
    for i in range(0, len(b), PT): n += 1; q = P + f"final_part_{n:02d}." + ("mp4" if n == 1 else "bin"); open(q, "wb").write(b[i:i + PT]); L.append(q)
    J = b"".join(open(q, "rb").read() for q in L); assert J == b; print("phone", len(b), "parts", n, "sha256", hashlib.sha256(J).hexdigest())
