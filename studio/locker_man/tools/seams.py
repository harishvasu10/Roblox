"""python seams.py: which wanted pictures of the second recording were the first ones of a part (no run-up, so kids can still be on their old places). Writes ../again2_rec.json (with run-up) and ../again_want2.json"""
import json
want = json.load(open("../again_want.json")); sl = json.load(open("../slide_list.json")); hold = .3
from filmio import CUT
S = {round(c * 30) for c in CUT}
# the same grouping as fast_fill.py
import os
base = set(range(446, 550)) | set(range(635, 734)) | set(range(895, 1015)) | set(range(2623, 2800)); miss = set(want) - base - set(sl)
rec = set(want)
for i in list(sl) + list(miss): rec |= set(range(max(0, i - 12), i))
rec = json.load(open("../again_rec.json")) if os.path.exists("../again_rec.json") else sorted(rec)
G, cur, sec = [], [], 0
for f in sorted(rec):
    c = hold + (4.7 if cur and f != cur[-1] + 1 else 0)
    if cur and sec + c > 14: G.append(cur); cur, sec, c = [], 0, hold
    cur.append(f); sec += c
G.append(cur); W = set(want); bad = []
print(len(G), "parts", [g[0] for g in G])
for g in G:
    b = [x for x in g[:10] if x in W and x - g[0] < 10 and x - 1 in rec]   # a wanted picture less than 10 after the start of the part, in the middle of a run
    if b and b[0] == g[0] or (b and g[0] - 1 in rec): bad += b
json.dump(sorted(bad), open("../again_want2.json", "w")); print("again", len(bad), bad)
