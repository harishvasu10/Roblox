"""Checks the finished review file itself: python s12_final_check.py winner_pays_review_v1_phone.mp4 -> length, size, pictures, loudness, sound against the mix, sheet of every 6th second."""
import sys, subprocess, re, os, json
from PIL import Image
R = "SHORT14_FOLDER/"; F = "HOME_FOLDER/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/"; v = R + sys.argv[1]
run = lambda *a: subprocess.run([F + "ffmpeg.exe", "-hide_banner", *a], capture_output=True, cwd=F)
e = run("-i", v).stderr.decode("utf-8", "replace"); print(*[l.strip() for l in e.splitlines() if "Duration" in l or "Stream" in l], sep="\n")
e = run("-stats", "-i", v, "-map", "0:v", "-f", "null", "NUL").stderr.decode("utf-8", "replace"); print("pictures", (re.findall(r"frame=\s*(\d+)", e) or [e[-600:]])[-1], "errors", sum("error" in l.lower() for l in e.splitlines()))
def pcm(p):
    import array; b = run("-i", p, "-vn", "-ac", "1", "-ar", "8000", "-f", "wav", "-").stdout; a = array.array("h"); a.frombytes(b[b.index(b"data") + 8:][:(len(b) - b.index(b"data") - 8) // 2 * 2]); return a
a, b = pcm(v), pcm(R + "source/s12_mix.wav"); print("sound seconds", len(a) / 8000, "mix", len(b) / 8000, "loudest", max(map(abs, a)) / 32768)
env = lambda x: [sum(map(abs, x[i:i + 800])) / 800 for i in range(0, len(x) - 800, 800)]
A, B = env(a), env(b); best = min(range(-3, 4), key=lambda d: sum(abs(A[i] - B[i + d]) for i in range(5, min(len(A), len(B)) - 5))); print("sound shift against the mix (0.1 s steps):", best); q = [i / 10 for i in range(len(A) - 20) if max(A[i:i + 20]) < 60]; print("silent for 2 s at:", q[:10])
D = R + "look/final_v1/"; os.makedirs(D, exist_ok=True); run("-y", "-i", v, "-vf", "fps=1/6,scale=180:320", D + "f_%03d.jpg")
L = sorted(f for f in os.listdir(D) if f.startswith("f_")); s = Image.new("RGB", (180 * 10, 320 * ((len(L) + 9) // 10)))
for i, f in enumerate(L): s.paste(Image.open(D + f), (i % 10 * 180, i // 10 * 320))
s.save(D + "sheet.jpg", quality=88); print("sheet", len(L))
