"""python nomoon.py: window picture without its moon -> bubbleboy/lm_window_nomoon.png (the hall may show only one round light)."""
import math, glob, os, shutil
from PIL import Image
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; D = os.path.dirname(max(glob.glob(os.environ["LOCALAPPDATA"] + "/Roblox/Versions/*/content/bubbleboy/gym_window1.png"), key=os.path.getmtime))
im = Image.open(D + "/gym_window1.png").convert("RGB"); p = im.load(); cx, cy = 600, 250
ring = [p[int(cx + 76 * math.cos(a / 50)), int(cy + 76 * math.sin(a / 50))] for a in range(314)]; c = [sum(q[i] for q in ring) / len(ring) for i in range(3)]
for y in range(cy - 75, cy + 76):
    for x in range(cx - 75, cx + 76):
        r = math.hypot(x - cx, y - cy)
        if r < 75:
            a = math.atan2(y - cy, x - cx); q = p[int(cx + 77 * math.cos(a)), int(cy + 77 * math.sin(a))]; k = (r / 75) ** 2
            p[x, y] = tuple(round(c[i] * (1 - k) + q[i] * k) for i in range(3))
# the glow round the old moon goes down to the colour of the sky at the same height
for y in range(0, 700):
    base = p[20, y] if y < 300 else None
    if base is None: break
    for x in range(0, 1024):
        q = p[x, y]; d = math.hypot(x - cx, y - cy); k = max(0, 1 - d / 420) * .75
        if k > 0 and sum(q) > sum(base): p[x, y] = tuple(round(q[i] * (1 - k) + base[i] * k) for i in range(3))
im.save(D + "/lm_window_nomoon.png"); im.save(R + "assets_raw/lm_window_nomoon.png"); print("saved", D)
