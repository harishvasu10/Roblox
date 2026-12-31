"""python bf_check.py [step] : real part positions in Studio, every clip: bodies in bodies, feet, camera in people, his head line, his hands and key before clip 110"""
import sys, json
sys.stdout.reconfigure(encoding="utf-8"); STEP = int(sys.argv[1]) if len(sys.argv) > 1 else 6; sys.argv = [sys.argv[0], "x"]
from bf_look import cut, load, R
from studio import Studio
from filmio import play, stop, awake
s = Studio(); load(s)
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("film did not load")
    awake(); s.luau('''local F=shared.F local K=F.K local PE=K.PE local old=PE.crowd PE.crowd=function(l) shared.cl=l return old(l) end
local V3=Vector3.new local SZ={Torso=V3(2,2,1),Head=V3(1.15,1.1,1.15),RA=V3(1,2,1),LA=V3(1,2,1),RL=V3(1,2,1),LL=V3(1,2,1)}
local function depth(a,sa,b,sb) local ax={a.RightVector,a.UpVector,a.LookVector,b.RightVector,b.UpVector,b.LookVector} for i=1,3 do for j=4,6 do local c=ax[i]:Cross(ax[j]) if c.Magnitude>.05 then ax[#ax+1]=c.Unit end end end local d=b.Position-a.Position local m=99
 for _,n in ax do local ra=(math.abs(n:Dot(a.RightVector))*sa.X+math.abs(n:Dot(a.UpVector))*sa.Y+math.abs(n:Dot(a.LookVector))*sa.Z)/2 local rb=(math.abs(n:Dot(b.RightVector))*sb.X+math.abs(n:Dot(b.UpVector))*sb.Y+math.abs(n:Dot(b.LookVector))*sb.Z)/2 local q=ra+rb-math.abs(d:Dot(n)) if q<=0 then return 0 end m=math.min(m,q) end return m end
function shared.chk(f) F.at(f/30) local o={} local c=F.clip local P={} for n,t in K.posed do P[#P+1]=n end table.sort(P) local z=K.ST.sc
 for i=1,#P do local a=K.posed[P[i]] for j=i+1,#P do local b=K.posed[P[j]] if (a.Torso.Position-b.Torso.Position).Magnitude<8 then for l,sa in SZ do for m,sb in SZ do local arms=(l=="RA" or l=="LA") and (m=="RA" or m=="LA") local d=depth(a[l],sa*z[P[i]],b[m],sb*z[P[j]]) if d>((P[i]=="Hero" and l=="LA" and P[j]=="Lily" and m=="RA") and .9 or arms and .3 or .22) then o[#o+1]=string.format("%s.%s in %s.%s %.2f",P[i],l,P[j],m,d) end end end end end
  local lo=99 for _,l in {"RL","LL"} do local cf,sz=a[l],SZ[l]*z[P[i]] for sx=-1,1,2 do for sy=-1,1,2 do for q=-1,1,2 do lo=math.min(lo,(cf*V3(sx*sz.X/2,sy*sz.Y/2,q*sz.Z/2)).Y) end end end end if not K.home and (lo<-.14 or lo>.16) then o[#o+1]=string.format("%s feet at %.2f",P[i],lo) end
  if shared.cl then for k,e in shared.cl do local d=(e[1].Position-a.Torso.Position)*V3(1,0,1) if d.Magnitude<2.3 then o[#o+1]=string.format("%s in crowd %d %.1f",P[i],k,d.Magnitude) end end end
  if F.cf and (F.cf.Position-a.Torso.Position).Magnitude<2.6 then o[#o+1]="camera in "..P[i] end end
 if shared.cl then for k,e in shared.cl do if F.cf and ((e[1].Position-F.cf.Position)*V3(1,0,1)).Magnitude<2.4 and F.cf.Position.Y<6 then o[#o+1]="camera in crowd "..k end end end
 if K.manOn then local h=K.ML.F.head.Position local q=F.cf:PointToObjectSpace(h) local v=math.tan(math.rad(K.ST.V or 60)/2) local x=540-960*(q.Y/-q.Z)/v local y=960-960*(q.X/-q.Z)/v if q.Z>0 or x<60 or x>1020 or math.abs(y-480)>70 then o[#o+1]=string.format("his head at x %d y %d",x,y) end
  for n,t in K.posed do for l,sa in SZ do local cf=t[l] local w=cf:PointToObjectSpace(h) if math.abs(w.X)<sa.X/2+.8 and math.abs(w.Y)<sa.Y/2+.9 and math.abs(w.Z)<sa.Z/2+.8 then o[#o+1]="his head in "..n.."."..l end end end end
 return c,o end return "ok"''', "Client")
    rows = {}
    for a in range(0, 155, 12):
        fr = [f for n in range(a, min(a + 12, 155)) for f in list(range(cut[n], cut[n + 1], STEP)) + [cut[n + 1] - 1]]
        r = s.luau("local out={} for _,f in {%s} do local ok,c,o=pcall(shared.chk,f) if not ok then out[#out+1]=f..'|0|ERR '..tostring(c) else for _,m in o do out[#out+1]=f..'|'..c..'|'..m end end end return table.concat(out,'\\n')" % ",".join(map(str, fr)), "Client")
        for l in r.split("\n"):
            q = l.split("|")
            if len(q) == 3: rows.setdefault((int(q[1]), " ".join(q[2].split(" ")[:3]) if "crowd" not in q[2] else q[2].rsplit(" ", 2)[0]), []).append((int(q[0]), q[2]))
    print(s.luau("local t={} for k in shared.F.K.ML.F do t[#t+1]=tostring(k) end return table.concat(t,' ')", "Client"))
finally: stop(s); s.close()
for (c, k), v in sorted(rows.items()): w = max(v, key=lambda i: i[1].split(" ")[-1]); print(c, f"{len(v)}x", v[0][0], "-", v[-1][0], w[1])
print(len(rows), "remarks")