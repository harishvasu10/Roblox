# prints where each sound starts, peaks and ends
import aud, glob, os, numpy as np
for f in sorted(glob.glob(r"C:\Users\Admin\Downloads\roblox_studio_sample\source\sfx\*.*")):
    if f.endswith("json"): continue
    a = np.abs(aud.Sound.file(f).rechannel(1).resample(48000, 1).data()[:, 0]); w = 480; e = np.array([a[i:i + w].max() for i in range(0, len(a), w)]); p = e.max() + 1e-9; on = np.nonzero(e > p * .1)[0]
    print("S", os.path.basename(f)[:44].ljust(44), "len %.2f peak %.2f start %.2f top %.2f end %.2f" % (len(a) / 48000, p, on[0] / 100, e.argmax() / 100, on[-1] / 100), "".join(" .:-=+*#%@"[min(9, int(9 * x / p))] for x in [e[int(k):max(int(k) + 1, int(k + len(e) / 50))].max() for k in np.arange(50) * len(e) / 50]))
