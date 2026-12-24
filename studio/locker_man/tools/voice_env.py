# run in Blender: decode the voice, print silences in the first 17 s
import aud, numpy as np
s = aud.Sound(r"C:\Users\Admin\Downloads\roblox_studio_locker_man\source\bubble_boy_full_voice_adam_1.35x.mp3")
rate, ch = s.specs; d = s.data(); print("RATE", rate, ch, len(d) / rate)
m = np.abs(d[: int(17 * rate)]).max(axis=1); h = int(rate * 0.01)
e = np.array([np.sqrt(np.mean(d[i:i + h] ** 2)) for i in range(0, len(m) - h, h)]); db = 20 * np.log10(e + 1e-6)
q = db < -38; i = 0
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        if j - i >= 4: print("GAP %.2f-%.2f (%.2f)" % (i / 100, j / 100, (j - i) / 100))
        i = j
    else: i += 1
