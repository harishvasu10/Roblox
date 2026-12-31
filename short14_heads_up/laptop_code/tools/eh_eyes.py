"""python eh_eyes.py first last step : row of Clutchmaw's eyes (percent from the top, rule 25, allowed 22 to 30) per clip, from the camera of the film itself"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
a, b, st = map(int, sys.argv[1:4]); s = Studio(); C = {}
try:
    for i in range(a, b, st * 40):
        r = s.luau('local F=shared.F local o={} for _,f in {' + ",".join(map(str, range(i, min(b, i + st * 40), st))) + '} do local y,x,g,c=F.eyes(f) local fn=F.K.F and F.K.F.headAt o[#o+1]=f..":"..c..":"..(y and fn and math.round(y*100) or "x")..":"..(x and math.round(x*100) or "x")..":"..(g and math.round(g*100) or "x") end return table.concat(o," ")')
        for q in r.strip().strip('"').split():
            f, c, y, x, g = q.split(":"); C.setdefault(int(c), []).append((int(f), y, x, g))
finally: s.close()
bad = 0
for c, l in sorted(C.items()):
    v = [(f, int(y), int(x)) for f, y, x, g in l if y != "x"]; seen = [q for q in v if abs(q[2]) <= 55 and -10 < q[1] < 110]
    off = [q for q in seen if not 22 <= q[1] <= 30]; bad += len(off)
    print(f"clip {c}: ", "not in this clip" if not v else "outside the picture" if not seen else f"{min(q[1] for q in seen)} to {max(q[1] for q in seen)} %, seen in {len(seen)} of {len(l)}" + (", OFF at " + " ".join(f"{f}={y}(side {x})" for f, y, x in off[:8]) if off else ""))
print("pictures off:", bad)
