"""python eh_jump.py first last : jumps inside a shot, picture by picture, without filming: camera (degrees), Clutchmaw's house and every figure's head (studs).
A jump = one step much larger than the steps before and after it. Cuts between shots do not count."""
import sys, json, re, time, os
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
a, b = map(int, sys.argv[1:3]); s = Studio(); D = {}; t0 = time.time(); OUT = "SHORT14_FOLDER/look/jump/"; os.makedirs(OUT, exist_ok=True)
CODE = '''local F=shared.F local K=F.K local o={} local function n(v) return string.format("%.3f",v) end for f=@A,@B do local y,x,g,c=F.eyes(f) local cf=F.ST and F.ST.cf or shared.ST and shared.ST.cf or workspace.CurrentCamera.CFrame local l,p,r=cf.LookVector,cf.Position,cf.RightVector
local q={f,n(l.X),n(l.Y),n(l.Z),n(p.X),n(p.Y),n(p.Z),n(r.Y)} if K.F and K.F.house and K.F.house.Position.Y>-100 and K.F.headAt then local h=K.F.house.Position q[#q+1]="C="..n(h.X)..","..n(h.Y)..","..n(h.Z) end for w,v in K.posed or {} do if v.Head then local h=v.Head.Position q[#q+1]=w.."="..n(h.X)..","..n(h.Y)..","..n(h.Z) end end o[#o+1]=table.concat(q,"|") end return table.concat(o," ")'''
try:
    for i in range(a, b, 40):
        r = s.luau(CODE.replace("@A", str(i)).replace("@B", str(min(b, i + 40) - 1)))
        for q in r.strip().strip('"').split():
            v = q.split("|")
            try: D[int(v[0])] = ([float(z) for z in v[1:8]], {w.split("=")[0]: [float(z) for z in w.split("=")[1].split(",")] for w in v[8:]})
            except ValueError: print("odd answer:", r[:300]); raise SystemExit
finally: s.close()
json.dump(D, open(OUT + f"{a}_{b}.json", "w")); print(len(D), "pictures", round(time.time() - t0), "s")
