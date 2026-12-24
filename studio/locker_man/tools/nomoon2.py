"""python nomoon2.py: window picture without its moon -> bubbleboy/lm_window_nomoon.png (the hall may show only one round light)."""
import math, glob, os
from PIL import Image
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; D = os.path.dirname(max(glob.glob(os.environ["LOCALAPPDATA"] + "/Roblox/Versions/*/content/bubbleboy/gym_window1.png"), key=os.path.getmtime))
im = Image.open(D + "/gym_window1.png").convert("RGB"); p = im.load(); s = im.copy().load(); cx, cy, H = 600, 250, 800
# colour of the sky in each row, from the sides where the moon does not shine (trees are darker, stars are rare)
rows = []
for y in range(H):
    l = sorted((s[x, y] for x in list(range(0, 150)) + list(range(985, 1024))), key=sum); rows.append(l[int(len(l) * .8)])
def base(y): a = rows[max(0, y - 20):y + 21]; return [sum(q[i] for q in a) / len(a) for i in range(3)]
for y in range(H):
    b = base(y)
    for x in range(1024):
        q = s[x, y]
        if sum(q) <= sum(b): continue                                    # tree or plain sky
        near = sorted((s[min(1023, max(0, x + i)), min(1023, max(0, y + j))] for i, j in ((-3, 0), (3, 0), (0, -3), (0, 3))), key=sum)[1]
        star = y < 500 and math.hypot(x - cx, y - cy) > 90 and sum(q) - sum(near) > 40 and all(sum(s[min(1023, max(0, x + i)), min(1023, max(0, y + j))]) > .85 * sum(b) for i in (-6, -3, 0, 3, 6) for j in (-6, -3, 0, 3, 6))
        p[x, y] = tuple(max(0, min(255, round(b[i] + (max(0, q[i] - near[i]) if star else 0)))) for i in range(3))
im.save(D + "/lm_window_nomoon.png"); im.save(R + "assets_raw/lm_window_nomoon.png"); print("saved", D)

