"""python bf_fit2.py       : measures the framing correction of every picture 918..4984, smooths it inside each take and writes it as K.FT into src/BV2b.luau
python bf_fit2.py check : with the table: where are hero or Lily still cut, how even is the camera"""
import sys, json, math, re, os
sys.stdout.reconfigure(encoding="utf-8"); CHECK = "check" in sys.argv; sys.argv = [sys.argv[0], "x"]
B = r"SHORT14_FOLDER\src\BV2b.luau"
if not CHECK: t = open(B, encoding="utf-8").read(); t = re.sub(r"K\.FT = \{.*\} --FT", "K.FT = {} --FT", t); open(B, "w", encoding="utf-8", newline="").write(t)
from bf_look import cut, load, R
from studio import Studio
from filmio import play, stop, awake
s = Studio(); load(s); D = {}; TK = {}; PO = {}; G = {}
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("film did not load")
    awake()
    for n in range(28, 153):
        r = s.luau(f'''local F=shared.F local K=F.K K.fitRaw={"nil" if CHECK else "true"} local o={{}} for f={cut[n-1]},{cut[n]-1} do F.at(f/30) local q=not K.fitRaw and (K.FT[f] or {{0,0,0,1}}) or K.raw or {{0,0,0,1}} local lo,hi=0,1080 if K.FIT[K.c] and K.posed.Hero and K.posed.Lily then lo,hi=K.ends() lo=lo or 0 hi=hi or 1080 end o[#o+1]=string.format("%d:%.4f:%.4f:%.4f:%.5f:%.0f:%.0f:%.2f:%d:%.2f:%.2f:%.2f",f,q[1],q[2],q[3],q[4],lo,hi,K.ST.V,K.tk,F.cf.X,F.cf.Y,F.cf.Z) end K.fitRaw=nil return table.concat(o,",")''', "Client").strip().strip('"')
        try:
            for q in r.split(","): q = q.split(":"); D[int(q[0])] = [float(v) for v in q[1:8]]; TK[int(q[0])] = int(q[8]); PO[int(q[0])] = [float(v) for v in q[9:12]]
        except Exception: print(n, "?", r[:300])
finally: stop(s)
fr = sorted(D)
if CHECK:
    for n in range(28, 153):
        C = range(cut[n - 1], cut[n]); L = [f for f in C if f in D and (abs(D[f][1]) > .01 or D[f][3] > 1.0005)]
        if not L: continue
        w = max(C, key=lambda f: max(-D[f][4], D[f][5] - 1080)); V = [D[f][6] for f in C]
        print(f"clip {n}: {len(L)} of {len(C)} corrected, worst cut {max(-D[w][4], D[w][5]-1080):.0f} px at {w}, start {max(-D[C[0]][4], D[C[0]][5]-1080):.0f} end {max(-D[C[-1]][4], D[C[-1]][5]-1080):.0f}, view {min(V):.0f}..{max(V):.0f}, step {max([abs(a-b) for a, b in zip(V, V[1:])] or [0]):.1f}")
else:
    json.dump({str(f): D[f] for f in fr}, open(R + "look/fit_raw.json", "w")); O = {}; g = 0; last = None
    for f in fr: # a new piece at every cut where the camera jumps
        if last is None or TK[f] != TK[last] or f in cut and math.dist(PO[f], PO[last]) > 1.6: g += 1
        last = f; G[f] = g
    for f in fr:
        a = b = f
        while G.get(a - 1) == G[f]: a -= 1
        while G.get(b + 1) == G[f]: b += 1
        sg = 2.0 if TK[f] == 19 else 3.0; w = [0.] * 4; W = 0
        for g in range(f - 10, f + 11):
            h = 2 * a - g if g < a else 2 * b - g if g > b else g; h = max(a, min(b, h)); k = math.exp(-((g - f) / sg) ** 2 / 2); W += k
            for i in range(4): w[i] += k * D[h][i]
        w = [v / W for v in w]
        if abs(w[0]) + abs(w[1]) + abs(w[2]) > .02 or w[3] > 1.0008: O[f] = w
    t = open(B, encoding="utf-8").read(); assert t.count("K.FT = {} --FT") == 1
    T = "K.FT = {" + ",".join("[%d]={%.3f,%.3f,%.3f,%.4f}" % (f, *w) for f, w in O.items()) + "} --FT"
    t = t.replace("K.FT = {} --FT", T); open(B, "w", encoding="utf-8", newline="").write(t); print("table", len(O), "pictures, file", len(t)); json.dump(sorted(O), open(R + "look/fit_changed.json", "w"))
