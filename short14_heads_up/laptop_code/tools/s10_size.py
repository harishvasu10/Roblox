"""python s10_size.py 10,60,918 : real sizes of Inkjaw and the people in these pictures (studs), measured in the running scene. Films nothing."""
import sys, os, time, threading
F = sys.argv[1]; sys.argv = [sys.argv[0], "x"]
threading.Timer(100, lambda: (print("NO ANSWER", flush=True), os._exit(3))).start()
from s10_look import load
from studio import Studio
from filmio import play, stop
s = Studio(); load(s)
try:
    if not play(s): raise SystemExit("film did not load")
    print(s.luau('''local out={} local function box(parts,cf) local a,b=Vector3.one*1e9,Vector3.one*-1e9 for _,p in parts do local h=p.Size/2 for x=-1,1,2 do for y=-1,1,2 do for z=-1,1,2 do local q=cf:PointToObjectSpace(p.CFrame*Vector3.new(h.X*x,h.Y*y,h.Z*z)) a=a:Min(q) b=b:Max(q) end end end end return b-a,a,b end
local f1=function(v) return string.format("%.1f x %.1f x %.1f",v.X,v.Y,v.Z) end
for _,i in {''' + F + '''} do local ok,e=xpcall(shared.F.at,debug.traceback,i/30) if not ok then out[#out+1]=tostring(e):sub(1,300) else
 local m for _,d in workspace:GetDescendants() do if d:IsA("Model") and d.Name=="Inkjaw" then m=d break end end
 local head,ring,all,rs={}, {}, {}, {} for _,p in m:GetDescendants() do if p:IsA("BasePart") and p.Position.Y>-100 then all[#all+1]=p if p.Name:match("^h[lbc]") then head[#head+1]=p end if p.Name:match("^ring") then ring[#ring+1]=p rs[#rs+1]=math.max(p.Size.X,p.Size.Y,p.Size.Z) end end end
 out[#out+1]="PICTURE "..i if #head>0 then local case for _,p in head do if p.Name:match("^hcase") then case=p break end end out[#out+1]="head (own axes) "..f1((box(head,case.CFrame))) out[#out+1]="head (world) "..f1((box(head,CFrame.new()))) local _,a,b=box(head,CFrame.new()) out[#out+1]=string.format("head from y %.1f to %.1f",a.Y,b.Y) end
 table.sort(rs) if #rs>0 then out[#out+1]=string.format("rings %d widest %.1f middle %.1f",#rs,rs[#rs],rs[math.ceil(#rs/2)]) end if #all>0 then out[#out+1]="whole Inkjaw (world) "..f1((box(all,CFrame.new()))) end
 for _,n in {"Hero","Dad"} do local w for _,d in workspace:GetDescendants() do if d:IsA("Model") and d.Name==n and d:FindFirstChildWhichIsA("BasePart",true) and d:FindFirstChildWhichIsA("BasePart",true).Position.Y>-100 then w=d break end end if w then local P={} for _,p in w:GetDescendants() do if p:IsA("BasePart") and p.Position.Y>-100 and p.Transparency<1 then P[#P+1]=p end end local z,a,b=box(P,CFrame.new()) out[#out+1]=n.." "..f1(z)..string.format(" top %.1f",b.Y) end end end end return table.concat(out,"\\n")''', "Client")[:3500], flush=True)
finally: stop(s); s.close()
os._exit(0)
