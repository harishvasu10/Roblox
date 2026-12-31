"""python v2_thru.py first last step tag [cop] : fast check with Studio's own space search. Films nothing.
What goes through what (people's limbs, the creature's pieces, every other visible part), only what the camera sees, + camera inside / nearer than 0.5 to a part. With cop: also surfaces that lie in each other (nearer than 0.03 and looking the same way), for the first picture of every shot.
-> look/thru_<tag>.json {through: [picture, a, b, depth, % of the picture, x, y], cop: [...]}. Saves after every call, so it can be read while it runs."""
import sys, json, time
ARGV = sys.argv[:]; sys.argv = [sys.argv[0], "x"]
from s12_look import cut, load, shots
sys.argv = ARGV
from filmio import play, stop
from studio import Studio
sys.stdout.reconfigure(encoding="utf-8")
a, b, st, tag = int(ARGV[1]), int(ARGV[2]), int(ARGV[3]), ARGV[4]; COP = "cop" in ARGV
CODE = r'''
local F=shared.F local K=F.K local ST=K.ST local V3=Vector3.new
local LIMB={Torso=1,Head=1,RA=1,LA=1,RL=1,LL=1,RAx=1,LAx=1,RLx=1,LLx=1}
local function sat(c1,s1,c2,s2) local d=c2.Position-c1.Position
 local A={c1.RightVector,c1.UpVector,c1.LookVector} local B={c2.RightVector,c2.UpVector,c2.LookVector} local h1={s1.X/2,s1.Y/2,s1.Z/2} local h2={s2.X/2,s2.Y/2,s2.Z/2} local m=1e9
 local function ax(v) if v.Magnitude<1e-3 then return true end v=v.Unit local q=-math.abs(d:Dot(v)) for i=1,3 do q+=h1[i]*math.abs(A[i]:Dot(v))+h2[i]*math.abs(B[i]:Dot(v)) end if q<=0 then return false end if q<m then m=q end return true end
 for i=1,3 do if not ax(A[i]) or not ax(B[i]) then return 0 end end
 for i=1,3 do for j=1,3 do if not ax(A[i]:Cross(B[j])) then return 0 end end end return m end
local W={{"^hand",.72},{"^flat",.6},{"^headH",.74},{"^jawF",.7},{"^arm",.55},{"^leg",.55},{"^torsoF",.8},{"^foot",.6}}
local OP=OverlapParams.new() OP.MaxParts=400
local function vis(p) return p:IsA("BasePart") and p.Transparency<.6 and p.Position.Y>-150 end
local function eff(p) local s=p.Size if p:IsA("MeshPart") then return s*.7 elseif p:IsA("Part") then return p.Shape~=Enum.PartType.Block and s*.75 or s end return s*.6 end
local function name(p) local pr=p.Parent and p.Parent.Name or "" return (p:IsA("MeshPart") and "m:" or "b:")..pr.."/"..p.Name..string.format("[%.1f %.1f %.1f @ %.1f %.1f %.1f]",p.Size.X/K.Z,p.Size.Y/K.Z,p.Size.Z/K.Z,p.Position.X/K.Z,p.Position.Y/K.Z,p.Position.Z/K.Z) end
local function prep() for _,p in workspace:GetDescendants() do if p:IsA("BasePart") and not p.CanQuery then p.CanQuery=true end end end
local function eye() local cam=ST.cf*CFrame.Angles(0,0,-math.pi/2) local th=math.tan(math.rad(K.CM.fov)/2) return cam,th,function(p) local q=cam:PointToObjectSpace(p) if q.Z>-.05 then return nil end local y=.5-q.Y/(-q.Z*th*2) local x=.5+q.X/(-q.Z*th*2)*16/9 if x<0 or x>1 or y<0 or y>1 then return nil end return x,y,-q.Z end end
shared.thru=function(L) local out={} for _,f in ipairs(L) do
 local ok,e=xpcall(F.at,debug.traceback,f/30) if not ok then out[#out+1]={f,"ERROR",tostring(e):sub(1,120),0,0,0,0} continue end prep()
 local Z=K.Z or 1 local cam,th,see=eye()
 local own={} local U={} for n,ps in ST.parts do local best={} for _,p in ps do own[p[1]]=1 local k=p[2] if LIMB[k] and vis(p[1]) then local s=p[1].Size local v=s.X*s.Y*s.Z if not best[k] or v>best[k][2] then best[k]={p[1],v} end end end for k,q in best do U[q[1]]={n,k,q[1].CFrame,q[1].Size,q[1]} end end
 for _,p in K.CK.M:GetDescendants() do if p:IsA("BasePart") then own[p]=1 if vis(p) then for _,w in W do if p.Name:match(w[1]) then U[p]={"wuggy",p.Name,p.CFrame,p.Size*w[2],p} break end end end end end
 for _,p in workspace:GetPartBoundsInRadius(cam.Position,.5*Z,OP) do if vis(p) then local s=p.Size local q=p.CFrame:PointToObjectSpace(cam.Position) local dx,dy,dz=math.max(math.abs(q.X)-s.X/2,0),math.max(math.abs(q.Y)-s.Y/2,0),math.max(math.abs(q.Z)-s.Z/2,0) local dd=math.sqrt(dx*dx+dy*dy+dz*dz)/Z if dd<.5 then out[#out+1]={f,"CAMERA",name(p),math.floor(dd*100)/100,99,.5,.5} end end end
 for p,x in U do if see(x[3].Position) then for _,q in workspace:GetPartBoundsInBox(x[3],x[4],OP) do if q~=p then local y=U[q] local cy,sy,ny
   if y then if y[1]==x[1] or (see(y[3].Position) and tostring(y[1]..y[2])<tostring(x[1]..x[2])) then continue end cy,sy,ny=y[3],y[4],y[1].."."..y[2]
   elseif own[q] or not vis(q) or q.Size.Magnitude<.35*Z then continue else cy,sy=q.CFrame,eff(q) end
   local m=sat(x[3],x[4],cy,sy) if m/Z<.12 then continue end local u,v,d=see((x[4].Magnitude<sy.Magnitude) and x[3].Position or cy.Position) if not u then continue end local pc=m/(d*th*2)*100
   if pc>=.6 then out[#out+1]={f,x[1].."."..x[2],ny or name(q),math.floor(m/Z*100)/100,math.floor(pc*10)/10,math.floor(u*100)/100,math.floor(v*100)/100} end end end end end end
 return game:GetService("HttpService"):JSONEncode(out) end
shared.cop=function(f) F.at(f/30) prep() local Z=K.Z or 1 local cam,th,see=eye() local out,seen={}, {}
 local function faces(p) local c,z=p.CFrame,p.Size/2 local cyl=p:IsA("Part") and p.Shape==Enum.PartType.Cylinder if cyl then return {{c.RightVector,z.X,c.UpVector,z.Y*.7,c.LookVector,z.Z*.7},{-c.RightVector,z.X,c.UpVector,z.Y*.7,c.LookVector,z.Z*.7}} end return {{c.RightVector,z.X,c.UpVector,z.Y,c.LookVector,z.Z},{-c.RightVector,z.X,c.UpVector,z.Y,c.LookVector,z.Z},{c.UpVector,z.Y,c.RightVector,z.X,c.LookVector,z.Z},{-c.UpVector,z.Y,c.RightVector,z.X,c.LookVector,z.Z},{c.LookVector,z.Z,c.RightVector,z.X,c.UpVector,z.Y},{-c.LookVector,z.Z,c.RightVector,z.X,c.UpVector,z.Y}} end
 local function good(p) return p:IsA("Part") and (p.Shape==Enum.PartType.Block or p.Shape==Enum.PartType.Cylinder) and p.Position.Y>-150 and not p:FindFirstChildOfClass("SpecialMesh") and (p.Transparency<.95 or p:FindFirstChildOfClass("Decal") or p:FindFirstChildOfClass("Texture")) end
 for _,p in workspace:GetDescendants() do if p:IsA("BasePart") and good(p) then for _,q in workspace:GetPartBoundsInBox(p.CFrame,p.Size+V3(.06,.06,.06)*Z,OP) do if q~=p and not seen[q] and good(q) then for _,g in faces(p) do for _,h in faces(q) do if g[1]:Dot(h[1])>.9995 then
   local gap=math.abs((p.Position+g[1]*g[2]-q.Position-h[1]*h[2]):Dot(g[1]))/Z if gap<.03 and (p.Color~=q.Color or p.Material~=q.Material or p:FindFirstChildOfClass("Texture") or q:FindFirstChildOfClass("Texture")) and (cam.Position-(p.Position+g[1]*g[2])):Dot(g[1])>0 then
   local dv=q.Position-p.Position local function ov(ax,half) local r=math.abs(ax:Dot(h[3]))*h[4]+math.abs(ax:Dot(h[5]))*h[6] return math.min(half+r-math.abs(dv:Dot(ax)),2*half,2*r) end local o1,o2=ov(g[3],g[4]),ov(g[5],g[6])
   if o1>.04*Z and o2>.04*Z then local sm=p.Size.Magnitude<q.Size.Magnitude and p or q local u,v,d=see(sm.Position) if u then local pc=math.min(o1,o2)/(d*th*2)*100 local px=math.max(o1,o2)/(d*th*2)*100 if pc>.12 and px>1 then out[#out+1]={f,name(p),name(q),math.floor(gap*1000)/1000,math.floor(px*10)/10,math.floor(u*100)/100,math.floor(v*100)/100} end end end end end end end end end seen[p]=true end end
 return game:GetService("HttpService"):JSONEncode(out) end
shared.own=function(L) local out={} for _,f in ipairs(L) do local ok,e=xpcall(F.at,debug.traceback,f/30) if not ok then out[#out+1]={f,"ERROR",tostring(e):sub(1,120),0,0,0,0} continue end local Z=K.Z or 1 local cam,th,see=eye()
 for n,ps in ST.parts do local z=ST.sc[n] or 1 local fr=K.posed[n] if not fr then continue end local seen=false for _,p in ps do if vis(p[1]) then seen=true break end end if not seen then continue end
  local body={} if fr.Torso then body[#body+1]={"Torso",fr.Torso,V3(1.96,1.96,.96)*z} end if fr.Head then body[#body+1]={"Head",fr.Head,V3(1.2,1.2,1.2)*z} end
  for _,l in {"RA","LA"} do local c=fr[l.."x"] or fr[l] if c then local hc=c*CFrame.new(0,-.75*z,0) local hs=V3(.9,1.2,.9)*z for _,b in body do local m=sat(hc,hs,b[2],b[3]) if m/z>.18 then local u,v,d=see(hc.Position) if u then local pc=m/(d*th*2)*100 if pc>.5 then out[#out+1]={f,n.."."..l,"own "..b[1],math.floor(m/Z*100)/100,math.floor(pc*10)/10,math.floor(u*100)/100,math.floor(v*100)/100} end end end end end end end end
 return game:GetService("HttpService"):JSONEncode(out) end
return "ready"'''
s = Studio(); load(s); t0 = time.time(); L = list(range(a, b, st)); R = {"through": [], "cop": [], "done": a}; OUT = f"SHORT14_FOLDER/look/thru_{tag}.json"
save = lambda: json.dump(R, open(OUT, "w"))
def ask(code):
    r = s.luau(code, "Client").strip()
    if r[:1] not in "[{": print("ANSWER", code[:60], r[:400], flush=True); return []
    r = json.loads(r); return r if isinstance(r, list) else []
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-1500:]); raise SystemExit("film did not load")
    print(s.luau(CODE, "Client")[:300], flush=True); i, n = 0, 4
    while i < len(L):
        t1 = time.time(); R["through"] += ask(("return shared.own({%s})" if "own" in ARGV else "return shared.thru({%s})") % ",".join(map(str, L[i:i + n]))); i += n; R["done"] = L[min(i, len(L)) - 1]; save(); d = time.time() - t1; n = max(2, min(24, int(n * 6 / max(d, 1))))
        if i // 100 != (i - n) // 100: print(R["done"], len(R["through"]), "rows", round(time.time() - t0), "s", flush=True)
    if COP:
        for x, y in shots:
            if a <= x < b: R["cop"] += ask(f"return shared.cop({x + 2})"); save()
        print("cop", len(R["cop"]), round(time.time() - t0), "s", flush=True)
finally: stop(s); s.close()
print("checked", len(L), "pictures,", len(R["through"]), "rows,", len(R["cop"]), "in one plane,", round(time.time() - t0), "s")
