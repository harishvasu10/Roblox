"""python eh_check.py first last step : what goes through what (people, baskets, Clutchmaw's legs, feet and house, everything standing in the place), only what the camera sees, sorted by how big it looks. Films nothing.
Also: camera inside or too close to something, ankle open, feet of people under the ground, eyes not on 25 %. -> look/check13.json"""
import sys, json, time
sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test, eh_film
from studio import Studio
R = eh_test.R
CODE = r'''
local F=shared.F local K=F.K local ST=K.ST local V3=Vector3.new
local LIMB={Torso=1,Head=1,RA=1,LA=1,RL=1,LL=1,RAx=1,LAx=1,RLx=1,LLx=1}
local function sat(c1,s1,c2,s2) local d=c2.Position-c1.Position if d.Magnitude>(s1.Magnitude+s2.Magnitude)/2 then return 0 end
 local A={c1.RightVector,c1.UpVector,c1.LookVector} local B={c2.RightVector,c2.UpVector,c2.LookVector} local h1={s1.X/2,s1.Y/2,s1.Z/2} local h2={s2.X/2,s2.Y/2,s2.Z/2} local m=1e9
 local function ax(v) if v.Magnitude<1e-3 then return true end v=v.Unit local q=-math.abs(d:Dot(v)) for i=1,3 do q+=h1[i]*math.abs(A[i]:Dot(v))+h2[i]*math.abs(B[i]:Dot(v)) end if q<=0 then return false end if q<m then m=q end return true end
 for i=1,3 do if not ax(A[i]) or not ax(B[i]) then return 0 end end
 for i=1,3 do for j=1,3 do if not ax(A[i]:Cross(B[j])) then return 0 end end end return m end
shared.chk=function(L) local out={} for _,f in ipairs(L) do
 local ok,e=xpcall(F.at,debug.traceback,f/30) if not ok then out[#out+1]={f,"ERROR",tostring(e):sub(1,160),0,0,0,0} continue end
 local cam=ST.cf*CFrame.Angles(0,0,-math.pi/2) local th=math.tan(math.rad(K.CM.fov)/2)
 local function see(p) local q=cam:PointToObjectSpace(p) if q.Z>-.05 then return nil end local y=.5-q.Y/(-q.Z*th*2) local x=.5+q.X/(-q.Z*th*2)*16/9 if x<0 or x>1 or y<0 or y>1 then return nil end return x,y,-q.Z end
 local own={} local G={} for n,ps in ST.parts do local best={} for _,p in ps do own[p[1]]=true local k=p[2] if LIMB[k] and p[1]:IsA("BasePart") and p[1].Position.Y>-150 and p[1].Transparency<.9 then local s=p[1].Size local v=s.X*s.Y*s.Z if not best[k] or v>best[k][3] then best[k]={p[1].CFrame,s,v} end end end if best.Torso then G[#G+1]={n,best} if not (K.posed[n] and n=="Girl0") then for _,k in {"RL","LL","RLx","LLx"} do local q=best[k] if q then local lo=q[1].Position.Y-(math.abs(q[1].UpVector.Y)*q[2].Y+math.abs(q[1].RightVector.Y)*q[2].X+math.abs(q[1].LookVector.Y)*q[2].Z)/2 if lo<-.12 then out[#out+1]={f,n.."."..k,"GROUND",math.floor(-lo*100)/100,3,.5,.5} end end end end end end table.sort(G,function(p,q) return p[1]<q[1] end)
 local C={} for _,p in workspace.Clutchmaw:GetDescendants() do if p:IsA("BasePart") then own[p]=true end end
 if K.F then for s,g in {R=1,L=-1} do local c=K.F["foot"..s] if c and c.Position.Y>-150 then C["palm"..s]={c*CFrame.new(0,-.3,0),V3(1.9,1.3,1.9)} local k=K.F["knee"..s] if k then C["shank"..s]={CFrame.lookAt((k+c.Position)/2,c.Position),V3(1.0,1.0,(k-c.Position).Magnitude)} end end end
  for _,p in workspace.Clutchmaw:GetChildren() do if p.Name:match("^cl[RL]") or p.Name:match("^t[ab][RL]") or p.Name:match("claw") or p.Name:match("toe") then if p.Position.Y>-150 then C[p.Name..#p.Name..math.floor(p.Position.X*7)]={p.CFrame,p.Size*.5} end end end
  C.HOUSE={K.F.house*CFrame.new(0,1.6,-.25),V3(8.2,6.2,7.0)} end
 local R={} for _,p in workspace:GetDescendants() do if p:IsA("BasePart") and p.Transparency<.6 and p.Position.Y>-150 and not p:IsA("Terrain") then
  local s=p.Size local q=p.CFrame:PointToObjectSpace(cam.Position) local dx,dy,dz=math.max(math.abs(q.X)-s.X/2,0),math.max(math.abs(q.Y)-s.Y/2,0),math.max(math.abs(q.Z)-s.Z/2,0) local dd=math.sqrt(dx*dx+dy*dy+dz*dz)
  if dd<.8 and s.Magnitude<40 then out[#out+1]={f,"CAMERA",p.Name,math.floor(dd*100)/100,99,.5,.5} end
  if not own[p] and not p.Name:match("tuft") and s.Magnitude>.5 and s.Magnitude<30 and s.Y>.35 then R[#R+1]={p.Name,p.CFrame,p:IsA("MeshPart") and s*.66 or s} end end end
 local function add(x,y,m,cx,sx,cy,sy) if m<.14 then return end local p=(sx.Magnitude<sy.Magnitude) and cx.Position or cy.Position local u,v,d=see(p) if not u then return end local pc=m/(d*th*2)*100 if pc>=.6 then out[#out+1]={f,x,y,math.floor(m*100)/100,math.floor(pc*10)/10,math.floor(u*100)/100,math.floor(v*100)/100} end end
 for i=1,#G do local n,bi=G[i][1],G[i][2]
  for j=i+1,#G do local q=G[j] if (bi.Torso[1].Position-q[2].Torso[1].Position).Magnitude<9 then for ka,x in bi do for kb,y in q[2] do add(n.."."..ka,q[1].."."..kb,sat(x[1],x[2],y[1],y[2]),x[1],x[2],y[1],y[2]) end end end end
  for ka,x in bi do for kb,y in C do add(n.."."..ka,"CLUTCH."..kb,sat(x[1],x[2],y[1],y[2]),x[1],x[2],y[1],y[2]) end
   for _,y in R do if (y[2].Position-x[1].Position).Magnitude<(y[3].Magnitude+x[2].Magnitude)/2 then add(n.."."..ka,y[1],sat(x[1],x[2],y[2],y[3]),x[1],x[2],y[2],y[3]) end end end end
 for kb,x in C do for _,y in R do if (y[2].Position-x[1].Position).Magnitude<(y[3].Magnitude+x[2].Magnitude)/2 then add("CLUTCH."..kb,y[1],sat(x[1],x[2],y[2],y[3]),x[1],x[2],y[2],y[3]) end end end
 if K.F then local op=math.max(K.F.reachR or 0,K.F.reachL or 0) if op>.05 then out[#out+1]={f,"CLUTCH","ANKLE OPEN",op,50,.5,.5} end local g1,g2=K.CK.gaps() if g1<-.05 then out[#out+1]={f,"CLUTCH","FOOT IN FOOT",-g1,20,.5,.5} end if g2<-.25 then out[#out+1]={f,"CLUTCH","FOOT IN HOUSE",-g2,20,.5,.5} end end
 for _,q in out do if q[1]==f and not q[8] then q[8]=K.c end end
 end return game:GetService("HttpService"):JSONEncode(out) end
return "ready"'''
def main():
    a, b, st = map(int, sys.argv[1:4]); L = list(range(a, b, st)); guard.start("eh_check", minutes=12, mingb=.8, minpc=5); s = Studio(); t0 = time.time(); rows = []; i = 0; n = 5
    try:
        EX = eh_film.EX
        if not eh_test.put(s, [m for m in eh_test.BASE if m not in EX] + EX, "Film13"): return
        print(s.luau(CODE)[:300])
        while i < len(L):
            r = s.luau("return shared.chk({%s})" % ",".join(map(str, L[i:i + n]))).strip()
            if r[:1] not in "[{": print("STOPPED at", L[i], r[:600]); break
            rows += json.loads(r) if r not in ("[]", "{}") else []; i += n
    finally: s.close()
    json.dump(rows, open(R + "look/check13.json", "w")); print("checked", min(i, len(L)), "of", len(L), "pictures,", len(rows), "rows,", round(time.time() - t0), "s"); G = {}
    grip = 0
    for f, x, y, m, pc, u, v, c in rows:
        if x.endswith((".RAx", ".LAx", ".RA", ".LA")) and (y.startswith("E_egg") and m < .34 or y.startswith("E_basket") and m < .50): grip += 1; continue  # a hand round its own handle or egg
        g = G.setdefault((c, x, y), [0, 0, 0, f, f, u, v]); g[0] += 1; g[4] = f
        if pc > g[2]: g[1:3] = [m, pc]; g[5:] = [u, v]
    for k, g in sorted(G.items(), key=lambda q: (q[0][0], -q[1][2])): print(f"c{k[0]} {k[1]} | {k[2]} | n{g[0]} deep {g[1]:.2f} = {g[2]}% f{g[3]}-{g[4]} at {g[5]},{g[6]}")
    print("hands on their own basket or egg (wanted contact: egg under 0.34, arm in the handle under 0.50):", grip); guard.report()
if __name__ == "__main__": main()
