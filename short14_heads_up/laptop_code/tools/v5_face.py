"""measures in EVERY picture how far from the top the monster's face is (rule: 23 to 27 %), without filming. python v5_face.py [first last] [step]
-> look/face5.json {picture: [y, x, size]} and a table per clip"""
import sys, json, time; sys.stdout.reconfigure(encoding="utf-8")
from s12_look import cut, load, R
from studio import Studio
from filmio import play, stop
a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, cut[-1]); st = int(sys.argv[3]) if len(sys.argv) > 3 else 3; T0 = time.time(); D = {}
s = Studio(); load(s)
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("film did not load")
    L = sorted(set(range(a, b, st)) | {c for c in cut if a <= c < b} | {c - 1 for c in cut if a <= c - 1 < b})
    for k in range(0, len(L), 90):
        q = s.luau("local o={} for _,i in {%s} do local ok,y,x,g=pcall(shared.F.eyes,i) if not ok then o[#o+1]=i..' ERR '..tostring(y) elseif y then o[#o+1]=string.format('%%d %%.3f %%.3f %%.3f',i,y,x,g) end end return table.concat(o,'\\n')" % ",".join(map(str, L[k:k + 90])), "Client")
        for l in q.splitlines():
            p = l.split()
            if len(p) > 1 and p[1] == "ERR": print(l[:300]); continue
            if len(p) == 4 and p[0].isdigit(): D[int(p[0])] = [float(v) for v in p[1:]]
finally: stop(s); s.close()
old = json.load(open(R + "look/face5.json")) if len(sys.argv) > 2 else {}; old = {k: v for k, v in old.items() if not a <= int(k) < b}; old.update({str(k): v for k, v in D.items()}); json.dump(old, open(R + "look/face5.json", "w"))
for c in range(len(cut) - 1):
    q = [(i, D[i]) for i in D if cut[c] <= i < cut[c + 1]]
    if not q: continue
    q.sort(); inn = [v for _, v in q if abs(v[1]) < .55 and -.1 < v[0] < 1.05]; bad = [v for v in inn if not .23 <= v[0] <= .27]
    print(f"clip {c + 1:3d}  y first {q[0][1][0]:.2f} middle {q[len(q) // 2][1][0]:.2f} last {q[-1][1][0]:.2f}  x {q[0][1][1]:+.2f} {q[-1][1][1]:+.2f}  size {q[-1][1][2]:.2f}  {'ok' if not bad else 'WRONG %d of %d' % (len(bad), len(q))}{'' if inn else ' (never in the picture)'}")
print(round(time.time() - T0), "s", len(D), "pictures with him")
