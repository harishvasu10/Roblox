"""python hu_fr_dump.py : asks Studio for the camera (without corrections) and the outer points of all groups of hu_fr_spec.txt, every 5th picture -> look/fr/dump.txt"""
import sys, os, re, time; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test, hu_check
from studio import Studio
R = eh_test.R
def spec():
    S = []
    for l in open(R + "tools/hu_fr_spec.txt", encoding="utf-8"):
        if l.startswith("#") or not l.strip(): continue
        p = [x.strip() for x in l.split(";")]; a, b = map(int, p[0].split()); g = lambda s: [x for x in re.split(r",(?=[A-Za-z])", s) if x]
        S.append(dict(a=a, b=b, act=g(p[1]), main=g(p[2]), fl=p[3].split()))
    return S
def frames(s): L = list(range(s["a"], s["b"] + 1, 5)); return L + ([s["b"]] if L[-1] != s["b"] else [])
if __name__ == "__main__":
    S = spec(); G = {}
    for s in S:
        gs = list(dict.fromkeys(s["act"] + s["main"] + (["TOWER"] if "T" in s["fl"] else []) + [g.rstrip("^!*") + "!" for g in s["main"] if g[0] in "HLJSPBNK" and ":" not in g]))
        for f in frames(s): G.setdefault(f, []).extend(g for g in gs if not g.startswith("box@"))
        for g in gs:
            if g.startswith("box@"): G.setdefault(int(g[4:].split(":")[0]), []).append(g)
    only = [int(x) for x in sys.argv[1].split("-")] if len(sys.argv) > 1 else None
    L = sorted(f for f in G if not only or only[0] <= f <= only[1]); print(len(L), "pictures"); code = open(R + "look/frdump.luau", encoding="utf-8").read()
    guard.start("hu_fr_dump", minutes=14, mingb=.9, minpc=5); eh_test.calm(60); s = Studio(); out = []
    try:
        assert eh_test.put(s, [m for m in eh_test.BASE if m not in hu_check.EX] + hu_check.EX, "Film14")
        for i in range(0, len(L), 24):
            P = L[i:i + 24]; t = time.time()
            q = "local GROUPS={" + ",".join(f"[{f}]={{" + ",".join(f'"{g}"' for g in G[f]) + "}" for f in P) + "}"
            r = s.luau("local F=shared.F F.nofr=true local o={} " + q + " for _,f in {" + ",".join(map(str, P)) + "} do F.at(f/30) local ok,e=xpcall(function() " + code + ' end,debug.traceback) if not ok then o[#o+1]="ERR "..f.." "..e end end F.nofr=nil return table.concat(o,"\\n")')
            out += r.split("\n"); e = [x for x in r.split("\n") if x.startswith("ERR")] or ([] if "|" in r else [r[:400]]); print(P[0], "%.1f s" % (time.time() - t), e[:2], flush=True)
    finally: s.close()
    p = R + "look/fr/dump.txt"; old = {}
    if only and os.path.exists(p): old = {x.split("|")[0]: x for x in open(p, encoding="utf-8").read().split("\n") if "|" in x}
    old.update({x.split("|")[0]: x for x in out if "|" in x and not x.startswith("ERR")}); open(p, "w", encoding="utf-8").write("\n".join(old.values())); print(len(old), "lines")
