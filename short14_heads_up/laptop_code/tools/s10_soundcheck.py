"""blender python s10_soundcheck.py video.mp4 : is the sound of the video in time with s10_mix.wav (before the limiter), at 8 places"""
import sys, subprocess, numpy as np
F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"; R = r"SHORT14_FOLDER"
def rd(p): return np.frombuffer(subprocess.run([F + r"\ffmpeg.exe", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", "8000", "-c:a", "pcm_s16le", "-f", "wav", "-"], capture_output=True, cwd=F).stdout[100:].ljust(2)[: None], "<i2").astype(np.float64)
a, b = rd(R + r"\source\s10_mix.wav"), rd(sys.argv[1]); print("seconds", round(len(a) / 8000, 3), round(len(b) / 8000, 3))
for t in np.linspace(3, 158, 8):
    i = int(t * 8000); x, y = a[i:i + 32000], b[i:i + 32000]; n = min(len(x), len(y)); x, y = x[:n], y[:n]
    c = np.fft.irfft(np.fft.rfft(y, 2 * n) * np.fft.rfft(x, 2 * n).conj()); k = int(c.argmax()); k = k - 2 * n if k > n else k
    print(f"{t:6.1f} s  shift {k / 8:.1f} ms  alike {c.max() / np.sqrt((x * x).sum() * (y * y).sum()):.4f}")
