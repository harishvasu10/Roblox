"""python hu_zfight.py frame,frame,... : same-surface test (rule 0.03 studs): visible flat faces that look the same way, overlap and lie closer than 0.03 studs. Blocks of the place, of Clutchmaw and of the people; thin flat meshes count with their top face."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import guard
from studio import Studio
guard.start("hu_zfight", minutes=5, mingb=1.0, minpc=6)
import eh_test, hu_check; eh_test.calm(45)
s = Studio()
CODE = r'''
local F=shared.F local LM={} for n,ps in F.ST.parts do for _,q in ps do LM[q[1]]=q[2]..(q.s and '*' or '')..(q[1].Transparency>.05 and '~' or '')..' '..q[1].Color:ToHex() end end local function LB(p) return LM[p] or p.Name..'?' end local out={} local seen={} local tot=0
local function faces(p) local c,z=p.CFrame,p.Size/2 if p:IsA("MeshPart") then return {{c.UpVector,z.Y,c.RightVector,z.X*.8,c.LookVector,z.Z*.8}} end return {{c.RightVector,z.X,c.UpVector,z.Y,c.LookVector,z.Z},{-c.RightVector,z.X,c.UpVector,z.Y,c.LookVector,z.Z},{c.UpVector,z.Y,c.RightVector,z.X,c.LookVector,z.Z},{-c.UpVector,z.Y,c.RightVector,z.X,c.LookVector,z.Z},{c.LookVector,z.Z,c.RightVector,z.X,c.UpVector,z.Y},{-c.LookVector,z.Z,c.RightVector,z.X,c.UpVector,z.Y}} end
local function scan(name,root,f0)
 local L={} for _,p in root:GetDescendants() do if p:IsA("BasePart") and p.Transparency<.95 and p.Position.Y>-150 and not p:FindFirstChildOfClass("SpecialMesh") and not p.Name:match("leaf") and ((p:IsA("Part") and p.Shape==Enum.PartType.Block) or (p:IsA("MeshPart") and p.Size.Y<.12 and p.Size.Magnitude>1)) then L[#L+1]=p end end
 local B={} for _,p in L do for _,f in faces(p) do local d=(p.Position+f[1]*f[2]):Dot(f[1]) for o=0,1 do local k=string.format("%d %d %d %d",math.round(f[1].X*50),math.round(f[1].Y*50),math.round(f[1].Z*50),math.floor(d/.12+o*.5)*2+o) B[k]=B[k] or {} table.insert(B[k],{p,f,d}) end end end
 local n=0 for _,l in B do if #l<500 then for i=1,#l do for j=i+1,#l do local a,b=l[i],l[j] if a[1]~=b[1] and math.abs(a[3]-b[3])<(tonumber("TOL")) and (a[1].Color~=b[1].Color or a[1].Material~=b[1].Material) then
  local f,g=a[2],b[2] local dv=b[1].Position-a[1].Position local function ov(ax,h) return h+math.abs(ax:Dot(g[3]))*g[4]+math.abs(ax:Dot(g[5]))*g[6]-math.abs(dv:Dot(ax)) end local o1,o2=ov(f[3],f[4]),ov(f[5],f[6])
  if o1>.05 and o2>.05 then
  local function span(ax,q) local h=math.abs(ax:Dot(q[2][3]))*q[2][4]+math.abs(ax:Dot(q[2][5]))*q[2][6] local m=ax:Dot(q[1].Position) return m-h,m+h end local a1,a2=span(f[3],a) local b1,b2=span(f[3],b) local a3,a4=span(f[5],a) local b3,b4=span(f[5],b) local u0,u1,v0,v1=math.max(a1,b1),math.min(a2,b2),math.max(a3,b3),math.min(a4,b4) local free=false
  for iu=1,3 do for iv=1,3 do local P=f[1]*(math.max(a[3],b[3])+.012)+f[3]*(u0+(u1-u0)*(iu*.4-.3+.0))+f[5]*(v0+(v1-v0)*(iv*.4-.3)) local cov=false for _,p in L do if p~=a[1] and p~=b[1] and not p:IsA("MeshPart") then local q=p.CFrame:PointToObjectSpace(P) local z=p.Size/2 if math.abs(q.X)<z.X and math.abs(q.Y)<z.Y and math.abs(q.Z)<z.Z then cov=true break end end end if not cov then free=true end end end if not free then continue end
  local c=workspace.CurrentCamera.CFrame.Position local see=(c-a[1].Position):Dot(f[1])>0 local key=name..a[1].Name..b[1].Name..math.floor(a[1].Position.X)..math.floor(a[1].Position.Z) if see and not seen[key] then seen[key]=true n+=1 tot+=1 if #out<60 then out[#out+1]=string.format("f%d %s: %s & %s at %.1f %.2f %.1f gap %.3f overlap %.2f x %.2f",f0,name,LB(a[1]),LB(b[1]),a[1].Position.X,a[1].Position.Y,a[1].Position.Z,math.abs(a[3]-b[3]),o1,o2) end end end end end end end end return n,#L end
for _,f in {LIST} do F.at(f/30) local t={} for _,m in workspace:GetChildren() do if (m:IsA("Model") or m:IsA("Folder")) and m.Name~="Cast" and m.Name~="Lights" then local n,k=scan(m.Name,m,f) t[#t+1]=m.Name.." "..n.."/"..k end end local cn,ck=0,0 for _,m in workspace.Cast:GetChildren() do local n,k=scan(m.Name,m,f) cn+=n ck+=k end out[#out+1]="f"..f..": "..table.concat(t,", ")..", people "..cn.."/"..ck end
out[#out+1]="TOTAL "..tot return table.concat(out,"\n")'''
try:
    assert eh_test.put(s, [m for m in eh_test.BASE if m not in hu_check.EX] + hu_check.EX, "Film14")
    print(s.luau(CODE.replace("LIST", sys.argv[1]).replace("TOL", sys.argv[2] if len(sys.argv) > 2 else ".03")))
finally: s.close()
