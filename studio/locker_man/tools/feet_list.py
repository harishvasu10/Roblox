"""python feet_list.py [feet.json]: clips where a foot is off the floor (over .12 studs), and pictures where his head jumps and comes back."""
import json, sys
R = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "../feet.json")); g = []
for r in R:
    f = min(r[2], r[3]); h = max(r[2], r[3])
    if f < -100 or h > 90 or (h <= .12 and f >= -.12): continue
    if g and r[0] == g[-1][1] + 1 and r[1] == g[-1][2]: g[-1][1] = r[0]; g[-1][3].append((r[2], r[3]))
    else: g.append([r[0], r[0], r[1], [(r[2], r[3])]])
for a, b, n, v in g: print("clip", n, a, "-", b, "left", min(q[0] for q in v), "to", max(q[0] for q in v), "right", min(q[1] for q in v), "to", max(q[1] for q in v))
d = lambda p, q: sum((p[k] - q[k]) ** 2 for k in (4, 5, 6)) ** .5; o = []
for a, b, c in zip(R, R[1:], R[2:]):
    if b[1] == a[1] == c[1] and b[5] > -60 and a[5] > -60 and c[5] > -60 and d(a, b) > .8 and d(b, c) > .8 and d(a, c) < .5 * d(a, b): o.append((b[0], b[1], round(d(a, b), 1)))
print("single pictures that do not fit:", o)
print("jumps inside a clip:", [(b[0], b[1], round(d(a, b), 1)) for a, b in zip(R, R[1:]) if a[1] == b[1] and a[5] > -60 and b[5] > -60 and d(a, b) > 2.2])
