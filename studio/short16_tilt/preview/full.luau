local PA,PB=__A,__B local VM=workspace
SHOT=nil
local function n(v) return string.format("%.2f,%.2f,%.2f",v.X,v.Y,v.Z) end
local function one(tag,c,f,fn) local ok,e=pcall(fn,f) if not ok then print("ERR "..tag.." "..f.." "..tostring(e)) return end
 for k,w in E.A.moved do print(string.format("MOVED %s %d %s %.2f %.2f %.2f",tag,f,k,w.X,w.Y,w.Z)) end table.clear(E.A.moved) for _,w in E.A.warn do print("WARN "..tag.." "..f.." "..w) end
 print(string.format("CAMX %s %d %s %s %.2f %.2f",tag,f,n(ST_.C),n(ST_.Fw),ST_.V,ST_.Roll or 0))
 for k,w in E.C.who do local F=w.F if F and F.Torso and w.__h~=true and F.Torso.Position.Y>-300 then local a,b=ST_.px(F.Head.Position) local function m(q) return n(q.Position)..","..string.format("%.3f,%.3f,%.3f,%.3f,%.3f,%.3f,%.3f,%.3f,%.3f",table.unpack(q.m)) end
  print(string.format("W %s %d %s %.2f %.0f %.0f %s %s %s %s %s %s",tag,f,k,w.z,a or -1,b or -1,m(F.Torso),m(F.Head),m(F.RL),m(F.LL),w.wrR and n(w.wrR) or "-",w.wrL and n(w.wrL) or "-")) end end end
for f=PA,PB do if f<4680 then local c=E.clip(f) one("c"..c,c,f,S["c"..c]) else local h=({"hA","hB","hC"})[(f-4680)//105+1] one(h,h,(f-4680)%105,S[h]) end end
print("@@end")
