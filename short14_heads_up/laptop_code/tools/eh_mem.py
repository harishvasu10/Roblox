"""python eh_mem.py : memory of Studio step by step while the film is loaded (guard stops it at 15 % free)"""
import time, sys, os, subprocess, guard, eh_test, eh_film
from studio import Studio
sys.stdout.reconfigure(encoding="utf-8"); guard.start("eh_mem", minutes=3); s = Studio(); PID = open(eh_test.R + "look/studio_pid.txt").read().strip()
def priv():
    r = subprocess.run(["powershell", "-NoProfile", "-Command", f"(Get-Process -Id {PID}).PrivateMemorySize64"], capture_output=True, text=True).stdout.strip(); return round(int(r) / 2**30, 2)
def show(n): time.sleep(1.5); print(f"{n:34s} Studio {priv()} GB   free {guard.memory()[0]:.2f} GB", flush=True)
show("now")
s.luau('if shared.hold then shared.hold:Disconnect() shared.hold=nil end shared.F=nil shared.Fkey=nil shared.chk=nil for _,o in workspace:GetChildren() do if not o:IsA("Terrain") and not o:IsA("Camera") then o:Destroy() end end task.wait(4) return 1'); show("scene empty")
print(s.luau('local v=game:GetService("StudioDeviceSimulatorService") local ok,e=pcall(function() v:SetDeviceAsync("Shorts_1080x1920") v:SetPixelDensityAsync(165) v:SetOrientationAsync(Enum.ScreenOrientation.LandscapeLeft) end) task.wait(1) return tostring(ok).." "..tostring(e)')); show("device 1080x1920")
MODS = [m for m in eh_test.BASE if m not in eh_film.EX] + eh_film.EX
if eh_test.put(s, MODS, "Film13"):
    show("film modules loaded")
    for f in (0, 215, 300, 390, 600, 760): print(f, s.luau(f'local ok,e=xpcall(shared.F.at,debug.traceback,{f}/30) if ok then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=shared.F.cf end task.wait(2) return tostring(ok).." "..tostring(e)')[:200]); show(f"picture {f}")
s.close(); guard.report()
