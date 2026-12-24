"""python center.py: after solve.py and slide.py. In 141-143 the camera turns so that the middle of his body comes to the middle of the picture (x 540): eased in over 141 and 142, exact in 143. Changes only the turn in ../src/Aim.luau."""
import re, math
from cam3 import *
from filmio import CUT
D = load("../dump_v3.json"); F = D[2]; F0 = [round(c * 30) for c in CUT]; P = "../src/Aim.luau"; T = open(P).read()
a, c1, b = F0[140], F0[142], F0[143]; W = (0, 8.5, .4); worst = 0; out = []; sb = 0
G = {}
def aim(bs, f, g, w):   # turn so that his body moves the part w of the way to the middle
    y = g[1]
    for _ in range(12): c = cam(bs, g[0], y, g[2], f[3] + g[3]); q = px(c, W); y += math.degrees(math.atan((540 - q[0]) / c[4])) * .95
    return g[1] + (y - g[1]) * w
for i in range(a, b):
    m = re.search(r"\[%d\]=\{([^}]*)\}" % i, T); g = [float(x) for x in m.group(1).split(",")] if m else [0, 0, 0, 0]   # back, turn, tilt, lens
    f = F[i]; bs = base(f); u = min(1, (i - a) / (c1 - 4 - a)); w = u * u * (3 - 2 * u); b0 = g[0]
    if i < c1 + 14 and f[4]:
        while g[0] < b0 + 14:
            y = aim(bs, f, g, w); bx = box(cam(bs, g[0], y, g[2], f[3] + g[3]), corners(D, f))
            if bx and bx[2] <= 880: break
            g[0] += .25
    G[i] = [g, w, m]; g.append(g[0] - b0)
ex = [G[i][0][4] for i in range(a, b)]
ex = [max(ex[max(0, i - 6):i + 7]) for i in range(len(ex))]; ex = [sum(ex[max(0, i - 7):i + 8]) / len(ex[max(0, i - 7):i + 8]) for i in range(len(ex))]
for i in range(a, b):
    g, w, m = G[i]; f = F[i]; bs = base(f); g[0] += ex[i - a] - g[4]; g.pop(); g[1] = aim(bs, f, g, w); c = cam(bs, g[0], g[1], g[2], f[3] + g[3]); q = px(c, W)
    if i >= c1: worst = max(worst, abs(q[0] - 540))
    if f[4] and i < c1 + 14:
        bx = box(c, corners(D, f)); out += [] if ok(bx) else [(i, [round(x) for x in bx])]
    e = "[%d]={%s}" % (i, ",".join(f"{x:.3f}" for x in g))
    T = T.replace(m.group(0), e) if m else T.replace(",hide={", "," + e + ",hide={", 1)
print("extra steps back, most:", round(max(ex), 1), "camera z most back", min(base(F[i])[0][2] for i in range(a, b)))
open(P, "w", newline="\n").write(T); print("body off the middle in 143, most:", round(worst, 1), "px; head outside the box:", len(out), out[:4])