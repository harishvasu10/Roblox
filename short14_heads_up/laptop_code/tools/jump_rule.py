"""python jump_rule.py film.mp4 a b : the coordinator's flicker rule on a finished film, pictures a..b.
Median over the picture (caption band 62-80 % of the height left out) of picture minus previous and picture minus next; same sign and both 1.0 or more = flicker."""
import sys, subprocess
import numpy as np
CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; a, b = int(sys.argv[2]), int(sys.argv[3]); W, H = 270, 480; s = max(0, a - 1); n = b + 1 - s + 1
P = subprocess.Popen([CC, "-v", "error", "-threads", "4", "-ss", "%.4f" % (max(0, s / 30 - .005)), "-i", sys.argv[1], "-frames:v", str(n), "-vf", f"scale={W}:{H}:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
F = np.frombuffer(P.stdout.read(), np.uint8).reshape(-1, H, W).astype(np.int16); m = np.ones(H, bool); m[int(H * .62):int(H * .80)] = False; F = F[:, m]; bad = []
def md(d):   # median with a fraction, so that 0.9 and 1.4 are not the same
    v = d.ravel(); k = float(np.median(v)); lo, eq = (v < k).mean(), (v == k).mean(); return k - .5 + (.5 - lo) / max(eq, 1e-6)
for i in range(1, len(F) - 1):
    p, q = md(F[i] - F[i - 1]), md(F[i] - F[i + 1])
    if p * q > 0 and min(abs(p), abs(q)) >= 1: bad.append((s + i, round(p, 1), round(q, 1)))
print(a, b, "pictures read", len(F), "| flicker by the rule:", len(bad), bad[:60])
