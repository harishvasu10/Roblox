"""python feet_cmp.py: per clip, how far his chest or head stands off between the old run (feet.json) and the new code (feet_new.json)."""
import json
A = {r[0]: r for r in json.load(open("../feet.json")) if len(r) > 5}; B = {r[0]: r for r in json.load(open("../feet_new.json")) if len(r) > 5}; o = {}
for i, b in B.items():
    a = A.get(i)
    if not a or b[5] < -60 or a[5] < -60: continue
    d = max(sum((a[k] - b[k]) ** 2 for k in (4, 5, 6)) ** .5, sum((a[k] - b[k]) ** 2 for k in (7, 8, 9)) ** .5)
    if d > .12: o.setdefault(b[1], []).append((d, i))
for n, l in sorted(o.items()): print("clip", n, len(l), "pictures, most", round(max(l)[0], 2), "at", max(l)[1], "|", min(q[1] for q in l), "-", max(q[1] for q in l))
