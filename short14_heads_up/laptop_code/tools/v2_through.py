"""python v2_through.py first last step tag : what goes through what in the WHOLE scene, only what the camera sees, sorted by how big the overlap looks (part of the picture height, in %). Films nothing.
People (limbs), the creature (pieces, made smaller for fur), and every other visible part (walls, floor, furniture, props). Also the camera: inside a part or closer than 0.5 set units. -> look/through_<tag>.json"""
import sys, json, time
ARGV = sys.argv[:]; sys.argv = [sys.argv[0], "x"]
from s12_look import cut, load
sys.argv = ARGV
from filmio import play, stop
from studio import Studio
sys.stdout.reconfigure(encoding="utf-8")
a, b, st, tag = int(ARGV[1]), int(ARGV[2]), int(ARGV[3]), ARGV[4]
CODE = r'''
local F=shared.F local K=F.K local ST=K.ST local V3=Vector3.new
local LIMB={Torso=1,Head=1,RA=1,LA=1,RL=1,LL=1,RAx=1,LAx=1,RLx=1,LLx=1}
local function sat(c1,s1,c2,s2) local d=c2.Position-c1.Position if d.Magnitude>(s1.Magnitude+s2.Magnitude)/2 then return 0 end
 local A={c1.RightVector,c1.UpVector,c1.LookVector} local B={c2.RightVector,c2.UpVector,c2.LookVector} local h1={s1.X/2,s1.Y/2,s1.Z/2} local h2={s2.X/2,s2.Y/2,s2.Z/2} local m=1e9
 local function ax(v) if v.Magnitude<1e-3 then return true end v=v.Unit local q=-math.abs(d:Dot(v)) for i=1,3 do q+=h1[i]*math.abs(A[i]:Dot(v))+h2[i]*math.abs(B[i]:Dot(v)) end if q<=0 then return false end if q<m then m=q end return true end
 for i=1,3 do if not ax(A[i]) or not ax(B[i]) then return 0 end end
 for i=1,3 do for j=1,3 do if not ax(A[i]:Cross(B[j])) then return 0 end end end return m end
local W={{"^hand",.72},{"^flat",.6},{"^headH",.74},{"^jawF",.7},{"^arm",.55},{"^leg",.55},{"^torsoF",.8},{"^foot",.6}}
shared.thru=function(L) local out={} for _,f in ipairs(L) do
 local ok,e=xpcall(F.at,debug.traceback,f/30) if not ok then out[#out+1]={f,"ERROR",tostring(e):sub(1,120),0,0,0,0} continue end
 local Z=K.Z or 1 local cam=ST.cf*CFrame.Angles(0,0,-math.pi/2) local th=math.tan(math.rad(K.CM.fov)/2)
 local function see(p) local q=cam:PointToObjectSpace(p) if q.Z>-.05 then return nil end local y=.5-q.Y/(-q.Z*th*2) local x=.5+q.X/(-q.Z*th*2)*16/9 if x<0 or x>1 or y<0 or y>1 then return nil end return x,y,-q.Z end
 local own={} local G={} for n,ps in ST.parts do local best={} for _,p in ps do own[p[1]]=true local k=p[2] if LIMB[k] and p[1]:IsA("BasePart") and p[1].Position.Y>-150 and p[1].Transparency<.9 then local s=p[1].Size local v=s.X*s.Y*s.Z if not best[k] or v>best[k][3] then best[k]={p[1].CFrame,s,v} end end end if best.Torso then G[#G+1]={n,best} end end table.sort(G,function(p,q) return p[1]<q[1] end)
 local C={} for _,p in K.CK.M:GetDescendants() do if p:IsA("BasePart") then own[p]=true if p.Position.Y>-150 then for _,w in W do if p.Name:match(w[1]) then C[p.Name]={p.CFrame,p.Size*w[2]} break end end end end end
 local R={} local near={} for _,p in workspace:GetDescendants() do if p:IsA("BasePart") and p.Transparency<.6 and p.Position.Y>-150 and not p:IsA("Terrain") then
  local s=p.Size local q=p.CFrame:PointToObjectSpace(cam.Position) local dx,dy,dz=math.max(math.abs(q.X)-s.X/2,0),math.max(math.abs(q.Y)-s.Y/2,0),math.max(math.abs(q.Z)-s.Z/2,0) local dd=math.sqrt(dx*dx+dy*dy+dz*dz)/Z
  if dd<.5 then near[#near+1]={p.Name,math.floor(dd*100)/100,p:IsA("MeshPart")} end
  if not own[p] and s.Magnitude>.35*Z then local pr=p.Parent and p.Parent.Name or "" R[#R+1]={pr.."/"..p.Name,p.CFrame,p:IsA("MeshPart") and s*.7 or (p:IsA("Part") and p.Shape~=Enum.PartType.Block) and s*.75 or p:IsA("Part") and s or s*.6,p:IsA("MeshPart") and "m" or "b"} end end end
 for _,q in near do out[#out+1]={f,"CAMERA",q[1]..(q[3] and " (mesh)" or ""),q[2],99,.5,.5} end
 local function add(x,y,m,cx,sx,cy,sy) if m/Z<.12 then return end local p=(sx.Magnitude<sy.Magnitude) and cx.Position or cy.Position local u,v,d=see(p) if not u then return end local pc=m/(d*th*2)*100 if pc>=.6 then out[#out+1]={f,x,y,math.floor(m/Z*100)/100,math.floor(pc*10)/10,math.floor(u*100)/100,math.floor(v*100)/100} end end
 for i=1,#G do local n,bi=G[i][1],G[i][2]
  for j=i+1,#G do local q=G[j] if (bi.Torso[1].Position-q[2].Torso[1].Position).Magnitude<9*Z then for ka,x in bi do for kb,y in q[2] do add(n.."."..ka,q[1].."."..kb,sat(x[1],x[2],y[1],y[2]),x[1],x[2],y[1],y[2]) end end end end
  for ka,x in bi do for kb,y in C do add(n.."."..ka,"wuggy."..kb,sat(x[1],x[2],y[1],y[2]),x[1],x[2],y[1],y[2]) end
   if see(x[1].Position) then for _,y in R do if (y[2].Position-x[1].Position).Magnitude<(y[3].Magnitude+x[2].Magnitude)/2 then add(n.."."..ka,y[4]..":"..y[1],sat(x[1],x[2],y[2],y[3]),x[1],x[2],y[2],y[3]) end end end end end
 for kb,x in C do if see(x[1].Position) then for _,y in R do if (y[2].Position-x[1].Position).Magnitude<(y[3].Magnitude+x[2].Magnitude)/2 then add("wuggy."..kb,y[4]..":"..y[1],sat(x[1],x[2],y[2],y[3]),x[1],x[2],y[2],y[3]) end end end end end
 return game:GetService("HttpService"):JSONEncode(out) end
return "ready"'''
s = Studio(); load(s); t0 = time.time(); L = list(range(a, b, st)); rows, done, n = [], 0, 6
OUT = f"../look/through_{tag}.json"
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-1500:]); raise SystemExit("film did not load")
    print(s.luau(CODE, "Client")[:300], flush=True); i = 0
    while i < len(L):
        r = s.luau("return shared.thru({%s})" % ",".join(map(str, L[i:i + n])), "Client").strip()
        if r[:1] != "[": print("STOPPED at", L[i], r[:500], flush=True); break
        rows += json.loads(r) if r != "[]" else []; i += n; done = min(i, len(L))
        if i % 60 == 0: json.dump(rows, open(OUT, "w")); print(L[min(i, len(L) - 1)], done, "of", len(L), len(rows), "rows", round(time.time() - t0), "s", flush=True)
finally: stop(s); s.close()
json.dump(rows, open(OUT, "w")); print("checked", done, "of", len(L), "pictures,", len(rows), "rows,", round(time.time() - t0), "s")
