import subprocess, wave, numpy as np
F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc" + "\\"; R = r"SHORT14_FOLDER" + "\\"
for v, x in (("butterfingers_final_4k_music.mp4", "v2_mix.wav"), ("butterfingers_final_4k_nomusic.mp4", "v2_mix_nomusic.wav")):
    a = np.frombuffer(subprocess.run([F + "ffmpeg.exe", "-v", "error", "-i", R + v, "-map", "0:a", "-c:a", "pcm_s16le", "-f", "wav", "-"], capture_output=True, cwd=F).stdout[78:], np.int16); a = a[:len(a) // 2 * 2].reshape(-1, 2)[:, 0].astype(float)
    w = wave.open(R + "source\\" + x); b = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, 2)[:, 0].astype(float)
    for t in (2, 52, 84, 120, 165):
        p, q = a[t * 48000:(t + 3) * 48000], b[t * 48000:(t + 3) * 48000]; n = 1 << 19; c = np.fft.irfft(np.fft.rfft(p, n) * np.conj(np.fft.rfft(q, n)), n); k = int(c.argmax()); k = k - n if k > n // 2 else k; print(v[21:28], t, "s: shift", round(k / 48, 2), "ms, match", round(np.corrcoef(p, q)[0, 1], 4))