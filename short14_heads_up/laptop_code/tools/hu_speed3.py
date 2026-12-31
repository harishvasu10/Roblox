"""python hu_speed3.py : which things cost the frame time (each hidden for a moment, then put back), and what the capture tool can be told."""
import sys, json; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test
from studio import Studio
from filmio import awake
guard.start("hu_speed", minutes=2, mingb=1.0, minpc=6); eh_test.calm(45); s = Studio()
try:
    awake()
    try:
        r = s.c.rpc("tools/list", {}) if hasattr(s.c, "rpc") else None
        if r: print([json.dumps(t.get("inputSchema"))[:900] for t in r["result"]["tools"] if t["name"] == "screen_capture"])
        else: print([m for m in dir(s.c) if not m.startswith("__")])
    except Exception as e: print("tools", e)
    print(s.luau(r'''local R=game:GetService("RunService") local function ft(n) for i=1,5 do R.RenderStepped:Wait() end local t=os.clock() for i=1,n do R.RenderStepped:Wait() end return math.floor((os.clock()-t)/n*1000+.5) end
local o={"all "..ft(12)} local function off(name,L,fn) local h={} for _,p in L do h[p]=p.CFrame p.CFrame=CFrame.new(0,-900,0) end o[#o+1]=name.." ("..#L.." parts) away: "..ft(12) for p,c in h do p.CFrame=c end end
local function parts(m) local l={} for _,p in m:GetDescendants() do if p:IsA("BasePart") and p.Position.Y>-300 then l[#l+1]=p end end return l end
for _,m in workspace:GetChildren() do if m.Name~="Lights" and (m:IsA("Model") or m:IsA("Folder")) then local l=parts(m) if #l>0 then off(m.Name,l) end end end
local out={} for _,p in workspace.Room14:GetDescendants() do if p:IsA("BasePart") and p.Position.X<-24 and p.Position.Y>-300 then out[#out+1]=p end end off("street outside",out)
local sh={} for _,p in workspace.Cast:GetDescendants() do if p:IsA("BasePart") and p.CastShadow then sh[#sh+1]=p end end for _,p in sh do p.CastShadow=false end o[#o+1]="people cast no shadow ("..#sh.."): "..ft(12) for _,p in sh do p.CastShadow=true end
for _,l in workspace.Lights:GetDescendants() do if l:IsA("SpotLight") and l.Enabled then l.Enabled=false o[#o+1]=l.Parent.Name.." off (shadow "..tostring(l.Shadows).."): "..ft(8) l.Enabled=true end end
o[#o+1]="all again "..ft(12) return table.concat(o,"\n")''', timeout=80))
finally: s.close()
guard.report()
