"""python k_places.py [first clip-last clip] : THE PLACE CHECK, for every film. Reads out of Studio (no filming) where hero, Dad, Jake, Inkjaw (feet), the green book and the glasses are in the first and the last picture of every hall shot,
and lists every jump between two neighbouring shots: moved more than 1.5 studs, turned to the other side of Inkjaw, or there / not there. Look / camera side too. -> look/places.txt"""
import sys, re, json, os
os.environ["LOOK"] = "1"; A = sys.argv[1:]; sys.argv = ["x", "1"]
from s10_look import *
from s10_look import load
a0, a1 = map(int, (A[0] if A else "32-179").split("-")); src = open(R + "src/LookRows.luau", encoding="utf-8").read(); ROWS = [(int(a), int(b)) for a, b in re.findall(r'^\t\{(\d+), (\d+), "', src, re.M) if int(a) >= a0 and int(b) <= a1]
LUA = '''local K,F=shared.F.K,shared.F local out={} local function v(p) return p and string.format("%.1f/%.1f/%.1f",p.X,p.Y,p.Z) or "-" end local ST=K.ST
for _,f in ipairs({FRAMES}) do local ok,e=pcall(F.at,f/30) local r={tostring(f),ok and "ok" or "ERR "..tostring(e):sub(1,90)}
 local C=ST.C local Fw=ST.Fw local R=Fw:Cross(Vector3.new(0,1,0)).Unit local U=R:Cross(Fw) local h=2*math.tan(math.rad(ST.V)/2)/1920
 local function px(p) if not p then return "" end local d=(p-C):Dot(Fw) if d<.5 then return "@behind" end return string.format("@%d,%d",540+(p-C):Dot(R)/d/h,960-(p-C):Dot(U)/d/h) end
 for _,n in ipairs({"Hero","Dad","Jake"}) do local q=K.posed[n] r[#r+1]=q and v(q.Torso.Position)..px(q.Head.Position) or "-" end
 r[#r+1]=K.ijOn and v(K.root and K.LROW and K.headAt)..px(K.headAt) or "-" r[#r+1]=K.bkOn and K.bookAt and v(K.bookAt)..px(K.bookAt) or "-" r[#r+1]=v(C) out[#out+1]=table.concat(r,"|") if #out%20==0 then task.wait() end end return table.concat(out,"\\n")'''
s = Studio(); load(s)
try:
    if not play(s): raise SystemExit("did not load")
    P = [f for a, b in ROWS for f in (cut[a - 1], cut[b] - 1)]; T = {}
    for k in range(0, len(P), 60):
        for l in s.luau(LUA.replace("FRAMES", ",".join(map(str, P[k:k + 60]))), "Client").splitlines():
            q = l.split("|"); T[int(q[0])] = q[1:]
finally: stop(s); s.close()
N = ["hero", "Dad", "Jake", "Inkjaw", "book"]; p3 = lambda x: None if x == "-" else tuple(map(float, x.split("@")[0].split("/"))); sx = lambda x: int(x.split("@")[1].split(",")[0]) if "@" in x and "behind" not in x else None
out = []; pr = None
for a, b in ROWS:
    f, g = cut[a - 1], cut[b] - 1; u, w = T[f], T[g]; out.append(f"clip {a}-{b} pictures {f}-{g} | " + " | ".join(f"{n} {u[i + 1]} -> {w[i + 1]}" for i, n in enumerate(N) if u[i + 1] != "-" or w[i + 1] != "-") + f" | cam {u[6]}" + ("" if u[0] == "ok" == w[0] else " ERROR " + u[0] + w[0]))
    if pr and pr[0] == a - 1:
        J = []
        for i, n in enumerate(N):
            x, y = p3(pr[1][i + 1]), p3(u[i + 1])
            if (x is None) != (y is None): J.append(f"{n} {'appears' if x is None else 'is gone'}")
            elif x and ((x[0] - y[0]) ** 2 + (x[2] - y[2]) ** 2) ** .5 > 1.5: J.append(f"{n} moved {((x[0] - y[0]) ** 2 + (x[2] - y[2]) ** 2) ** .5:.1f}")
        for i, n in ((4, "Inkjaw"), (5, "book"), (2, "Dad")): # which side of hero in the picture
            e = [sx(q[i]) - sx(q[1]) if sx(q[i]) is not None and sx(q[1]) is not None else None for q in (pr[1], u)]
            if None not in e and e[0] * e[1] < 0 and min(map(abs, e)) > 60: J.append(f"{n} changes side of hero in the picture")
        out.append(f"   JUMP {pr[0]} > {a}: " + "; ".join(J) if J else f"   ok {pr[0]} > {a}")
    pr = (b, w)
open(R + "look/places.txt", "w", encoding="utf-8").write("\n".join(out)); print("\n".join(out[:0]), len(ROWS), "shots", sum("JUMP" in l for l in out), "jumps")
