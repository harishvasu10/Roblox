import aud, glob, os, numpy as np # blender -b -P creepy_env.py : loudness of each creepy sound per 0.1 s (dB) and its sharp cracks
for p in sorted(glob.glob(r"C:\Users\Admin\Downloads\roblox_studio_locker_man\source\creepy\*.mp3")):
    x = aud.Sound.file(p).rechannel(1).resample(48000, 2).data()[:, 0].astype(float); n = 4800; e = [np.sqrt((x[i:i + n] ** 2).mean() + 1e-12) for i in range(0, len(x) - n, n)]
    m = 480; f = np.array([np.abs(x[i:i + m]).max() for i in range(0, len(x) - m, m)]); hits = [round(i * .01, 2) for i in range(3, len(f)) if f[i] > .35 * f.max() and f[i] > 2.2 * f[i - 3:i].max()]
    print("ENV", os.path.basename(p), "peak", round(20 * np.log10(np.abs(x).max()), 1), " ".join(str(round(20 * np.log10(v))) for v in e), "| cracks", hits)
