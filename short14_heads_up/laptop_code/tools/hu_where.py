"""python hu_where.py f1,f2,... : without filming. Where things are in the picture (percent from left, percent from top), size of the face, which eyes are free (rays against the arms, desks, lids and children as balls and boxes)."""
import sys; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test, hu_check; from studio import Studio
EX = hu_check.EX; fr = sys.argv[1]
LUA = r'''local F=shared.F local K=F.K local GR=K.GR local C=K.C local out={}
local function pct(p) local c=F.cf*CFrame.Angles(0,0,-math.pi/2) local q=c:PointToObjectSpace(p) local cam=workspace.CurrentCamera local fv=math.rad(F.ST.V) local h=math.tan(fv/2) local x,y=q.X/-q.Z/(h*9/16),q.Y/-q.Z/h return string.format("%d/%d",50+50*x,50-50*y),-q.Z end
for _,f in {@@} do local ok,e=xpcall(F.at,debug.traceback,f/30) if not ok then return tostring(e) end local L={tostring(f)..":"}
local A=GR.F local function add(n,p) local s,d=pct(p) L[#L+1]=n.." "..s.." d"..math.floor(d) end
if A.arms and A.arms.LT then add("eyes",A.headAt) add("top",A.tower*Vector3.new(0,13*.92,2)) add("LTtip",A.arms.LT.tip) add("LTpalm",A.arms.LT.c*Vector3.new(0,-1.5,0)) add("LTelb",A.arms.LT.el)
 local cam=F.cf.Position local free={} local B=GR.balls() local bx=GR.boxes() for i,e in A.eyes do local d=(e-cam) local n=d.Magnitude local u=d.Unit local hit=nil for _,b in B do local v=b[3]-cam local t=v:Dot(u) if t<n-.3 and t>0 and (v-u*t).Magnitude<b[4]*1.05 then hit=b[2] break end end
  if not hit then local b=bx[4] local o1=b[2]:PointToObjectSpace(cam) local o2=b[2]:PointToObjectSpace(e) for k=0,60 do local p=o1:Lerp(o2,.9+.0985*k/60) if math.abs(p.X)<b[3].X/2 and math.abs(p.Y)<b[3].Y/2 and math.abs(p.Z)<b[3].Z/2 then hit="lid" break end end end
  if not hit then for n2,w in C.who do if w.F and w.F.Head and typeof(w.F.Head)=="CFrame" and w.F.Head.Position.Y>-100 then local v=w.F.Head.Position-cam local t=v:Dot(u) if t<n-.3 and t>0 and (v-u*t).Magnitude<1.0 then hit=n2 break end end end end
  free[#free+1]=hit or "FREE" end L[#L+1]="| "..table.concat(free,",") end
for _,n in {"Hero","Lily","Jake"} do local w=C.who[n] local t=w and (w.tipR or w.mtipR or w.wrR) if t then add(n,t) L[#L]=L[#L]..string.format(" (%.1f,%.1f,%.1f)",t.X,t.Y,t.Z) end end out[#out+1]=table.concat(L,"  ") end
return table.concat(out,"\n")'''.replace('@@', fr)
if __name__ == "__main__":
    guard.start("hu_where", minutes=3, mingb=1.0, minpc=6); s = Studio()
    try:
        assert eh_test.put(s, [m for m in eh_test.BASE if m not in EX] + EX, "Film14"); print(s.luau(LUA))
        if "kids" in sys.argv: print(s.luau('local o={} for n,w in shared.F.C.who do if w.F and typeof(w.F.Head)=="CFrame" then local p=shared.F.C.desk(n) if p then p=p.cf.Position o[#o+1]=string.format("%s %.1f,%.1f",n,p.X,p.Z) end end end return table.concat(o,"  ")'))
    finally: s.close()
    guard.report()
