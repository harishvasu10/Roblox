"""python hu_speed.py : what one picture costs. Frame time of Studio with everything, then with single things switched off (put back afterwards), and the time of one capture."""
import sys, time, os; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test
from studio import Studio
from filmio import awake
guard.start("hu_speed", minutes=3, mingb=1.0, minpc=6); eh_test.calm(45); s = Studio()
FT = 'local function ft(n) local R=game:GetService("RunService") for i=1,4 do R.RenderStepped:Wait() end local t=os.clock() for i=1,n do R.RenderStepped:Wait() end return math.floor((os.clock()-t)/n*1000+.5) end '
try:
    awake()
    print(s.luau(FT + r'''local o={} local L=game.Lighting local n,sh,tr,sa=0,0,0,0 for _,p in workspace:GetDescendants() do if p:IsA("BasePart") then n+=1 if p.CastShadow then sh+=1 end if p:FindFirstChildOfClass("SurfaceAppearance") then sa+=1 end end end
o[#o+1]="parts "..n.." shadow "..sh.." with skin "..sa o[#o+1]="view "..tostring(workspace.CurrentCamera.ViewportSize).." all "..ft(8).." ms"
local li={} for _,l in workspace.Lights:GetDescendants() do if l:IsA("SpotLight") and l.Enabled then li[#li+1]=l end end o[#o+1]="lights on "..#li
local S={} for _,l in li do S[l]=l.Shadows l.Shadows=false end o[#o+1]="spot shadows off "..ft(8) for l,v in S do l.Shadows=v end
for _,l in li do l.Enabled=false end o[#o+1]="spots off "..ft(8) for _,l in li do l.Enabled=true end
L.GlobalShadows=false o[#o+1]="sun shadow off "..ft(8) L.GlobalShadows=true
local r=settings().Rendering o[#o+1]="quality "..tostring(r.EditQualityLevel).." "..tostring(r.QualityLevel).." fps cap "..tostring(pcall(function() return r.FrameRateManager end) and r.FrameRateManager or "?") return table.concat(o,"\n")''', timeout=60))
    for k in range(3): t = time.time(); s.shot("../look/speed.raw", dm="Edit"); print("capture %.2f s" % (time.time() - t), os.path.getsize("../look/speed.raw") // 1024, "KB")
    os.remove("../look/speed.raw")
finally: s.close()
guard.report()
