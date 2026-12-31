"""(python of Blender) s10_limit.py [ceiling, default -1.5]  source/s10_mix.wav -> source/s10_mix_tp.wav
True-peak limiter (4x oversampled) on the finished mix: one gain for voice, song and effects together, so the voice and its distance to the song stay the same. The voice file is not touched.
Then it packs the sound as AAC like the review films do, unpacks it and measures the true peak again."""
import numpy as np, wave, subprocess, os, sys
R = r"SHORT14_FOLDER\source" + "\\"; F = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"
CE = float(sys.argv[1]) if len(sys.argv) > 1 else -1.5; TMP = os.environ["TEMP"] + "\\s10_tp"; db = lambda v: round(20 * np.log10(max(v, 1e-9)), 2)
def read(p): w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).astype(np.float64) / 32768; w.close(); return a
n = np.arange(-24, 25); H = [np.sinc(n - k / 4) * np.hanning(51)[1:-1] for k in range(4)]; H = [h / h.sum() for h in H]
def tp(x): return np.maximum.reduce([np.abs(np.convolve(x[:, c], h, "same")) for c in range(x.shape[1]) for h in H]) # biggest value around every sample
def save(p, x): w = wave.open(p, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes((np.clip(x, -1, 1) * 32767).round().astype("<i2").tobytes()); w.close()
X = read(R + "s10_mix.wav"); print("before: true peak", db(tp(X).max()), "dB"); lim = 10 ** ((CE - .05) / 20); Q = X.copy(); G = np.ones(len(X))
for _ in range(3):
    need = np.minimum(1, lim / np.maximum(tp(Q), 1e-9))
    if need.min() >= .9999: break
    w = 240; p = np.pad(need, w, constant_values=1); mn = np.minimum.reduce([p[i:i + len(need)] for i in range(0, 2 * w + 1, 4)] ); k = np.hanning(w + 2)[1:-1]; k /= k.sum(); g = np.minimum(np.convolve(np.pad(mn, w, mode="edge"), k, "same")[w:-w], need); Q *= g[:, None]; G *= g
save(R + "s10_mix_tp.wav", Q); Q = read(R + "s10_mix_tp.wav"); print("after: true peak", db(tp(Q).max()), "dB, turned down at most", db(G.min()), "dB, in", round((G < .999).mean() * 100, 2), "% of the time, whole level", round(db(np.sqrt((Q ** 2).mean())) - db(np.sqrt((X ** 2).mean())), 3), "dB")
for br in ("256k", "128k", "112k"):
    subprocess.run([F + "\\ffmpeg.exe", "-y", "-v", "error", "-i", R + "s10_mix_tp.wav", "-c:a", "aac", "-b:a", br, TMP + ".mp4"], cwd=F, check=True); subprocess.run([F + "\\ffmpeg.exe", "-y", "-v", "error", "-i", TMP + ".mp4", "-c:a", "pcm_s16le", TMP + ".wav"], cwd=F, check=True); print("in the video, AAC", br, "true peak", db(tp(read(TMP + ".wav")).max()), "dB")
