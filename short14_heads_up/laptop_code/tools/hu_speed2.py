"""python hu_speed2.py : does the capture time follow the frame time? Everything is put back at the end."""
import sys, time, os; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test
from studio import Studio
from filmio import awake
guard.start("hu_speed", minutes=3, mingb=1.0, minpc=6); eh_test.calm(45); s = Studio()
FT = 'local function ft(n) local R=game:GetService("RunService") for i=1,4 do R.RenderStepped:Wait() end local t=os.clock() for i=1,n do R.RenderStepped:Wait() end return math.floor((os.clock()-t)/n*1000+.5) end '
def cap(n):
    L = []
    for k in range(2): t = time.time(); s.shot("../look/speed.raw", dm="Edit"); L.append(round(time.time() - t, 2))
    t = time.time(); s.luau("return 1"); print(n, "capture", L, "| plain call", round(time.time() - t, 2), flush=True)
try:
    awake(); cap("as it is")
    print(s.luau(FT + 'shared.sp={} for _,m in workspace:GetChildren() do if m:IsA("Model") or m:IsA("Folder") then shared.sp[#shared.sp+1]=m end end for _,m in shared.sp do m.Parent=game.ServerStorage end return "empty: "..ft(8).." ms"', timeout=40)); cap("empty place")
    print(s.luau(FT + 'for _,m in shared.sp do m.Parent=workspace end shared.sp=nil task.wait(1) return "back: "..ft(8).." ms"', timeout=40))
    print(s.luau(FT + 'local v=game:GetService("StudioDeviceSimulatorService") v:SetPixelDensityAsync(80) task.wait(1) return tostring(workspace.CurrentCamera.ViewportSize).." "..ft(8).." ms"', timeout=40)); cap("density 80")
    print(s.luau('game:GetService("StudioDeviceSimulatorService"):SetPixelDensityAsync(165) task.wait(1) return "density back"', timeout=40))
finally:
    try: s.luau('if shared.sp then for _,m in shared.sp do m.Parent=workspace end shared.sp=nil end game:GetService("StudioDeviceSimulatorService"):SetPixelDensityAsync(165) return 1')
    except Exception: pass
    s.close()
os.remove("../look/speed.raw"); guard.report()
