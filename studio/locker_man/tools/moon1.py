"""python moon1.py: window picture with ONE soft moon in the sky behind the trees -> bubbleboy/lm_window_onemoon.png (the other windows use lm_window_nomoon.png)"""
import glob, math, os
from PIL import Image
c = os.path.dirname(max(glob.glob(os.environ["LOCALAPPDATA"] + "/Roblox/Versions/*/content/bubbleboy/gym_window1.png"), key=os.path.getmtime)) + "/"
a = Image.open(c + "gym_window1.png").convert("RGB"); b = Image.open(c + "lm_window_nomoon.png").convert("RGB")
cx, cy, r = 600, 250, 67; X, Y, R = 560, 372, 78
m = a.crop((cx - r, cy - r, cx + r, cy + r)).resize((2 * R, 2 * R), Image.LANCZOS); o = b.copy(); p, q, s = b.load(), o.load(), m.load()
for y in range(Y - R * 2, Y + R * 2):
    row = sorted(sum(p[x, y]) for x in range(1024)); sky = row[int(1024 * .93)]
    for x in range(X - R * 2, X + R * 2):
        d = math.hypot(x - X, y - Y); t = min(1, max(0, (sky * .93 - sum(p[x, y])) / (sky * .12)))
        if d < R + 1:
            k = min(1, R + .5 - d); v = s[min(2 * R - 1, max(0, x - X + R)), min(2 * R - 1, max(0, y - Y + R))]; v = [w * f for w, f in zip(v, (.74, .78, .86))]; n = [p[x, y][i] * (1 - k) + v[i] * k for i in range(3)]
        else: g = .16 * max(0, 1 - (d - R) / (R * .8)) ** 2; n = [p[x, y][i] + (170 - p[x, y][i]) * g for i in range(3)]
        q[x, y] = tuple(int(n[i] * (1 - t) + p[x, y][i] * t) for i in range(3))
o.save(c + "lm_window_onemoon.png"); o.crop((256, 0, 768, 1024)).resize((400, 800)).save("C:/Users/Admin/Downloads/roblox_studio_locker_man/t_look.jpg")
