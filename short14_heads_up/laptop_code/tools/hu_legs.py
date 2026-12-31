"""python hu_legs.py step [first last] : legs, feet, body, head of every visible person against every block of the place (floor, carpet, ground, chairs, desks, walls).
Real box against real box (15 axes), depth in studs, everything above LIM. Meshes are counted with their box and marked ~ (box is larger than the shape)."""
import sys, os, time
sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test, hu_check
from studio import Studio
st = int(sys.argv[1]); a, b = (int(x) for x in sys.argv[2:4]) if len(sys.argv) > 3 else (91, 5123)
L = [int(x) for x in os.environ["PICS"].split(",")] if os.environ.get("PICS") else list(range(a, b + 1, st))
CODE = r'''
local F=shared.F local C=F.C local V3=Vector3.new local ACC=shared.LEGACC or {} shared.LEGACC=ACC
local function depth(c1,h1,c2,h2)
 local A={c1.RightVector,c1.UpVector,-c1.LookVector} local B={c2.RightVector,c2.UpVector,-c2.LookVector} local a={h1.X,h1.Y,h1.Z} local b={h2.X,h2.Y,h2.Z} local d=c2.Position-c1.Position local best=1e9
 local function ax(v) local m=v.Magnitude if m<.05 then return true end v=v/m local o=-math.abs(d:Dot(v)) for i=1,3 do o+=a[i]*math.abs(A[i]:Dot(v))+b[i]*math.abs(B[i]:Dot(v)) end if o<=LIM then return false end if o<best then best=o end return true end
 for i=1,3 do if not ax(A[i]) or not ax(B[i]) then return 0 end end for i=1,3 do for j=1,3 do if not ax(A[i]:Cross(B[j])) then return 0 end end end return best end
for _,f in {LIST} do F.at(f/30) local bx={} for n,w in C.who do if not w.hid and w.F and w.F.Torso and w.F.Torso.Position.Y>-40 then local z=w.z or 1 for _,k in {"RL","LL"} do if w.F[k] then bx[#bx+1]={n,k,w.F[k],V3(.47,.97,.47)*z} end end bx[#bx+1]={n,"torso",w.F.Torso,V3(.95,.95,.47)*z} bx[#bx+1]={n,"head",w.F.Head,V3(.57,.57,.57)*z} end end
 if #bx>0 and shared.F.K.RM and workspace:FindFirstChild("Room14") then local RM=shared.F.K.RM for j=0,4 do for i=1,5 do local d=RM.desk[j] and RM.desk[j][i] if d then for _,x in {{"desk top",d.cf*CFrame.new(0,2.85,0),V3(2.15,.1,1.35)},{"desk box",d.cf*CFrame.new(0,2.4,-.52),V3(1.95,.4,.65)},{"chair back",d.seat*CFrame.new(0,2.92,.92),V3(1.1,.4,.07)}} do for _,q in bx do if (q[3].Position-x[2].Position).Magnitude<4 then local dd=depth(q[3],q[4],x[2],x[3]) if dd>LIM then local k=q[1].." "..q[2].." | "..x[1]..j..i local g=ACC[k] if not g then ACC[k]={dd,f,1,f,f,""} else g[3]+=1 g[5]=f if dd>g[1] then g[1]=dd g[2]=f end end end end end end end end end end
 if #bx>0 then for _,m in workspace:GetChildren() do if (m:IsA("Model") or m:IsA("Folder")) and m.Name~="Cast" and m.Name~="Lights" and m.Name~="Grimthumb" and m.Name~="Thumbs14" and m.Name~="Coat14" then for _,p in m:GetDescendants() do if p:IsA("BasePart") and not p.Name:match("^R_chair") and not p.Name:match("^R_desk") and p.Transparency<.9 and p.Position.Y>-150 then local h=p.Size/2 local r=h.Magnitude local c=p.CFrame
  for _,q in bx do local e=c:PointToObjectSpace(q[3].Position) if math.abs(e.X)<h.X+1.2 and math.abs(e.Y)<h.Y+1.2 and math.abs(e.Z)<h.Z+1.2 then local d=depth(q[3],q[4],c,h) if d>LIM then
   local block=p:IsA("Part") and p.Shape==Enum.PartType.Block and not p:FindFirstChildOfClass("SpecialMesh") local k=q[1].." "..q[2].." | "..m.Name.."/"..(p.Parent==m and "" or p.Parent.Name.."/")..p.Name..(block and "" or "~") local g=ACC[k] if not g then ACC[k]={d,f,1,f,f,string.format("%.1fx%.1fx%.1f y%.2f",p.Size.X,p.Size.Y,p.Size.Z,p.Position.Y)} else g[3]+=1 g[5]=f if d>g[1] then g[1]=d g[2]=f end end end end end end end end end end end
local n=0 for _ in ACC do n+=1 end return "pairs "..n'''
END = r'''local l={} for k,e in shared.LEGACC do l[#l+1]={e[1],string.format("%.2f at %d (%d-%d, %d) %s [%s]",e[1],e[2],e[4],e[5],e[3],k,e[6])} end table.sort(l,function(a,b) return a[1]>b[1] end) local o={} for i=1,math.min(#l,1500) do o[i]=l[i][2] end return table.concat(o,"\n")'''
guard.start("hu_legs", minutes=15, mingb=1.0, minpc=6); eh_test.calm(120); s = Studio(); t = time.time()
try:
    assert eh_test.put(s, [m for m in eh_test.BASE if m not in hu_check.EX] + hu_check.EX, "Film14")
    s.luau("shared.LEGACC=nil return 1")
    for k in range(0, len(L), 24):
        r = s.luau(CODE.replace("LIST", ",".join(map(str, L[k:k + 24]))).replace("LIM", ".05"), timeout=90)
        if k % 240 == 0 or "pairs" not in str(r): print(L[k], str(r)[:300], round(time.time() - t), "s", flush=True)
    open(eh_test.R + "look/legs.txt", "w", encoding="utf-8").write(s.luau(END)); print("done", round(time.time() - t), "s")
finally: s.close()
guard.report()
