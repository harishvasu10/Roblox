"""python s12_clip.py [first last step] -> who goes into whom, how deep (set units) and in which pictures. Films nothing.
Boxes: every body part of the people, the table top and legs, the pieces of Crookfinger (made smaller, because fur and fingers do not fill their box)."""
import sys, json, time
from collections import defaultdict
ARGV = sys.argv[:]; sys.argv = [sys.argv[0], "x"]
from s12_look import cut, load
sys.argv = ARGV
from filmio import play, stop
from studio import Studio
sys.stdout.reconfigure(encoding="utf-8")
a, b, st = [int(x) for x in ARGV[1:4]] if len(ARGV) > 3 else (0, 911, 3)
clip = lambda f: next(k for k in range(len(cut) - 1) if cut[k] <= f < cut[k + 1]) + 1
CODE = r'''
local F=shared.F local K=F.K local ST=K.ST local V3=Vector3.new
local LIMB={Torso=1,Head=1,RA=1,LA=1,RL=1,LL=1,RAx=1,LAx=1,RLx=1,LLx=1}
local function boxes(n) local best={} for _,p in ST.parts[n] do local k=p[2] if LIMB[k] and p[1]:IsA("BasePart") and p[1].Position.Y>-150 and p[1].Transparency<.9 then local s=p[1].Size local v=s.X*s.Y*s.Z if not best[k] or v>best[k][3] then best[k]={p[1].CFrame,s,v} end end end return best end
local function sat(c1,s1,c2,s2) local d=c2.Position-c1.Position if d.Magnitude>(s1.Magnitude+s2.Magnitude)/2 then return 0 end
 local A={c1.RightVector,c1.UpVector,c1.LookVector} local B={c2.RightVector,c2.UpVector,c2.LookVector} local h1={s1.X/2,s1.Y/2,s1.Z/2} local h2={s2.X/2,s2.Y/2,s2.Z/2} local m=1e9
 local function ax(v) if v.Magnitude<1e-3 then return true end v=v.Unit local q=-math.abs(d:Dot(v)) for i=1,3 do q+=h1[i]*math.abs(A[i]:Dot(v))+h2[i]*math.abs(B[i]:Dot(v)) end if q<=0 then return false end if q<m then m=q end return true end
 for i=1,3 do if not ax(A[i]) or not ax(B[i]) then return 0 end end
 for i=1,3 do for j=1,3 do if not ax(A[i]:Cross(B[j])) then return 0 end end end return m end
shared.clip=function(L) local out={} for _,f in ipairs(L) do
 local ok,e=xpcall(F.at,debug.traceback,f/30) if not ok then return "ERROR "..f.." "..tostring(e) end
 local Z=K.Z or 1 local G={} for n in ST.parts do local x=boxes(n) if x.Torso then G[#G+1]={n,x} end end table.sort(G,function(p,q) return p[1]<q[1] end)
 local C={} for _,p in K.CK.M:GetChildren() do if p:IsA("BasePart") and p.Position.Y>-150 then local k=p.Name local w=k:match("^hand") and .72 or k:match("^flat") and .6 or k:match("^headH") and .74 or k:match("^jawF") and .7 or k:match("^arm") and .55 or k:match("^leg") and .55 or k:match("^torsoF") and .8 or k:match("^foot") and .6 if w then C[k]={p.CFrame,p.Size*w} end end end
 local T={} local tb=K.PL.O and K.PL.O.tb if tb and tb.Position.Y>-150 then T.top={K.wc(CFrame.new(0,3.80,0)),V3(4.2,.66,5.2)*Z} T.legL={K.wc(CFrame.new(1.47,1.7,0)),V3(.8,3.2,4)*Z} T.legR={K.wc(CFrame.new(-1.47,1.7,0)),V3(.8,3.2,4)*Z} end
 local function add(x,y,m) if m/Z>.10 then out[#out+1]={f,x,y,math.floor(m/Z*100)/100} end end
 for i=1,#G do for j=i+1,#G do local p,q=G[i],G[j] if (p[2].Torso[1].Position-q[2].Torso[1].Position).Magnitude<9*Z then for ka,x in p[2] do for kb,y in q[2] do add(p[1].."."..ka,q[1].."."..kb,sat(x[1],x[2],y[1],y[2])) end end end end
  for ka,x in G[i][2] do for kb,y in T do add(G[i][1].."."..ka,"table."..kb,sat(x[1],x[2],y[1],y[2])) end for kb,y in C do add(G[i][1].."."..ka,"crook."..kb,sat(x[1],x[2],y[1],y[2])) end end end
 for kb,y in C do for t,q in T do add("crook."..kb,"table."..t,sat(y[1],y[2],q[1],q[2])) end end end
 return game:GetService("HttpService"):JSONEncode(out) end
return "clip ready"'''
s = Studio(); load(s); t0 = time.time(); L = list(range(a, b + 1, st)); rows, done = [], 0
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-1500:]); raise SystemExit("film did not load")
    print(s.luau(CODE, "Client")[:300], flush=True)
    for i in range(0, len(L), 12):
        r = s.luau("return shared.clip({%s})" % ",".join(map(str, L[i:i + 12])), "Client").strip()
        if r[:1] != "[": print("STOPPED:", r[:700]); break
        rows += json.loads(r); done += len(L[i:i + 12])
        if time.time() - t0 > 240: print("stopped by time after picture", L[min(i + 11, len(L) - 1)]); break
finally: stop(s); s.close()
json.dump(rows, open("../source/clip_v2.json", "w")); D = defaultdict(list)
for f, x, y, m in rows: D[(clip(f), x, y)].append((m, f))
for (c, x, y), v in sorted(D.items(), key=lambda q: (q[0][0], -max(q[1])[0])):
    m, f = max(v); n = [q[1] for q in v]; print(f"c{c:<3}{x:14}{y:14}{m:5.2f} deepest at {f}, {len(v)} pictures {min(n)}-{max(n)}")
print("checked", done, "of", len(L), "pictures", round(time.time() - t0), "s")
