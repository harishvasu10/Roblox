"""python bf_frame.py [all]: start, middle, end of every clip: are hero and Lily whole in the picture, is Mr. Lullaby seen with his whole head or not at all"""
import sys, re
sys.stdout.reconfigure(encoding="utf-8"); ALL = "all" in sys.argv; sys.argv = [sys.argv[0], "x"]
from bf_look import cut, load, R
from studio import Studio
from filmio import play, stop, awake
s = Studio(); load(s)
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("film did not load")
    awake(); s.luau('''local F=shared.F local K=F.K local V3=Vector3.new local SZ={Torso=V3(2,2,1),Head=V3(1.15,1.1,1.15),RA=V3(1,2,1),LA=V3(1,2,1),RL=V3(1,2,1),LL=V3(1,2,1)}
function shared.fr(f) F.at(f/30) local v=math.tan(math.rad(K.ST.V or 60)/2) local function px(p) local q=F.cf:PointToObjectSpace(p) if q.X>-.0 and false then return nil end if q.Z>-.2 then return nil end local r=CFrame.new(q) return 540-960*(q.Y/-q.Z)/v,960-960*(q.X/-q.Z)/v end shared.px=px
 local o={} for n,t in K.posed do if n=="Hero" or n=="Lily" then local a,b,c,d=9e9,-9e9,9e9,-9e9 local bad for l,sz in SZ do sz=sz*K.ST.sc[n] for i=0,7 do local x,y=px(t[l]*V3((i%2-.5)*sz.X,(math.floor(i/2)%2-.5)*sz.Y,(math.floor(i/4)-.5)*sz.Z)) if x then a=math.min(a,x) b=math.max(b,x) c=math.min(c,y) d=math.max(d,y) else bad=true end end end if not bad and b>0 and a<1080 then o[#o+1]=string.format("%s x %d..%d y %d..%d",n,a,b,c,d) end end end table.sort(o)
 if K.manOn then local M=K.ML.F local hx,hy=px(M.head.Position) local hin=hx and hx>90 and hx<990 and hy>150 local n=0 for k,cf in M do local x,y=px(cf.Position) if x and x>0 and x<1080 and y>0 and y<1920 then n+=1 end end if hin then o[#o+1]=string.format("head %d %d",hx,hy) elseif n>0 then o[#o+1]="MAN CUT "..n.." pieces, head "..tostring(hx and math.floor(hx)).." "..tostring(hy and math.floor(hy)) end end return F.clip.."|"..f.."|"..table.concat(o," ; ") end return "ok"''', "Client")
    for a in range(0, 155, 15):
        fr = [f for n in range(a, min(a + 15, 155)) for f in (cut[n], (cut[n] + cut[n + 1]) // 2, cut[n + 1] - 1)]
        r = s.luau("local o={} for _,f in {%s} do local ok,m=pcall(shared.fr,f) o[#o+1]=ok and m or (f..' ERR '..tostring(m)) end return table.concat(o,'\\n')" % ",".join(map(str, fr)), "Client")
        for l in r.split("\n"):
            xs = [tuple(map(int, m)) for m in re.findall(r"x (-?\d+)\.\.(-?\d+)", l)]
            if ALL or "ERR" in l or "MAN CUT" in l or any(x0 < -15 or x1 > 1095 for x0, x1 in xs): print(l)
    print(s.luau('local m="" for k in shared.F.MISS do m=m..k.."," end return "miss "..m', "Client"))
finally: stop(s); s.close()
