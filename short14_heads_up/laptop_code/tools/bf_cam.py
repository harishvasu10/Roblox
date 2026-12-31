"""python bf_cam.py [first] [last] : real camera of every picture from Studio -> look/cam.json; per clip: speed (studs/s), turning (degrees/s), his head in pixels, people in pixels at start / middle / end"""
import sys, json, math
sys.stdout.reconfigure(encoding="utf-8"); A = [int(x) for x in sys.argv[1:]] or [1, 27]; sys.argv = [sys.argv[0], "x"]
from bf_look import cut, load, R
from studio import Studio
from filmio import play, stop, awake
s = Studio(); load(s); Z = []
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("film did not load")
    awake(); print(s.luau('''local F=shared.F local K=F.K local ST=K.ST
function shared.row(f) F.at(f/30) local c,w=ST.C,ST.Fw local o={f,F.clip,c.X,c.Y,c.Z,w.X,w.Y,w.Z,ST.V,ST.Roll} local e={} if K.manOn then local h=K.ML.F.head local x,y,z=ST.px(h.Position) local t=ST.px and select(2,ST.px(h*Vector3.new(0,1.6,0))) local b=select(2,ST.px(h*Vector3.new(0,-1.7,0))) e[#e+1]=string.format("MAN %d %d z%.1f top%d chin%d",x,y,z,t,b) end
 for n,p in K.posed do local x,y,z=ST.px(p.Head.Position) local fx,fy=ST.px((p.RL*CFrame.new(0,-1*ST.sc[n],0)).Position) e[#e+1]=string.format("%s %d %d feet%d z%.1f",n,x,y,fy,z) end if K.boxOn then local x,y,z=ST.px(K.MB.F.body.Position) e[#e+1]=string.format("BOX %d %d z%.1f",x,y,z) end o[#o+1]=table.concat(e," | ") return o end return "ok"''', "Client"))
    for a in range(cut[A[0] - 1], cut[A[1]], 60):
        r = s.luau("local o={} for f=%d,%d do local ok,q=pcall(shared.row,f) if ok then o[#o+1]=q else return 'ERR '..f..' '..tostring(q) end end return game:GetService('HttpService'):JSONEncode(o)" % (a, min(a + 60, cut[A[1]]) - 1), "Client")
        if r.startswith("ERR"): print(r[:900]); break
        Z += json.loads(r)
finally: stop(s); s.close()
json.dump(Z, open(R + "look/cam.json", "w"))
for n in range(A[0], A[1] + 1):
    q = [z for z in Z if z[1] == n]
    if len(q) < 3: continue
    sp = [math.dist(a[2:5], b[2:5]) * 30 for a, b in zip(q, q[1:])]; tu = [math.degrees(math.acos(max(-1, min(1, sum(x * y for x, y in zip(a[5:8], b[5:8])))))) * 30 for a, b in zip(q, q[1:])]
    ms, mt = sorted(sp)[len(sp) // 2], sorted(tu)[len(tu) // 2]; print(f"{n:3d} speed {ms:5.1f} (least {min(sp):4.1f})  turn {mt:5.1f} (least {min(tu):4.1f} most {max(tu):5.0f})", "" if ms >= 6 or mt >= 14 else "  <<< TOO SLOW")
    for i in (0, len(q) // 2, -1): print("      ", q[i][0], q[i][10])
