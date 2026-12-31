import subprocess, numpy as np
F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc" + "\\"; R = r"SHORT14_FOLDER" + "\\"
def tp(x): # 4 x oversampled by FFT in blocks
    m = 0
    for i in range(0, len(x), 1 << 18):
        b = x[max(0, i - 2048):i + (1 << 18) + 2048]; n = len(b); X = np.fft.rfft(b); y = np.fft.irfft(np.concatenate([X, np.zeros(2 * n + 1 - len(X))]), 4 * n) * 4; m = max(m, abs(y[4096:-4096]).max())
    return m
import sys
for p in sys.argv[1:] or ["v2_mix.wav", "v2_mix_nomusic.wav"]:
    if p.endswith(".wav"): o = R + "look\\tp.mp4"; subprocess.run([F + "ffmpeg.exe", "-y", "-v", "error", "-i", R + "source\\" + p, "-c:a", "aac", "-b:a", "320k", o], check=True, cwd=F)
    else: o = R + p
    a = np.frombuffer(subprocess.run([F + "ffmpeg.exe", "-v", "error", "-i", o, "-map", "0:a", "-c:a", "pcm_s16le", "-f", "wav", "-"], capture_output=True, cwd=F).stdout[78:], np.int16)
    a = a[:len(a) // 2 * 2].reshape(-1, 2) / 32768.; print(p, "after AAC: true peak", [round(20 * np.log10(tp(a[:, c])), 2) for c in (0, 1)], "length", len(a) / 48000)
