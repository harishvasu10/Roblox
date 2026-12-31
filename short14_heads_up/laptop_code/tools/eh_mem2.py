"""python eh_mem2.py : which Studio setting gives memory back? (empty scene, one setting after the other)"""
import time, sys, subprocess, guard, eh_test
from studio import Studio
sys.stdout.reconfigure(encoding="utf-8"); s = Studio(); PID = open(eh_test.R + "look/studio_pid.txt").read().strip()
def show(n):
    time.sleep(2); r = subprocess.run(["powershell", "-NoProfile", "-Command", f"$p=Get-Process -Id {PID}; $p.PrivateMemorySize64; $p.WorkingSet64"], capture_output=True, text=True).stdout.split()
    print(f"{n:30s} private {int(r[0]) / 2**30:.2f}  in memory {int(r[1]) / 2**30:.2f}  free {guard.memory()[0]:.2f} GB ({guard.memory()})", flush=True)
show("now")
STEPS = [
 ("scene empty", 'shared.F=nil shared.Fkey=nil shared.chk=nil for _,o in workspace:GetChildren() do if not o:IsA("Terrain") and not o:IsA("Camera") then o:Destroy() end end task.wait(2) return "ok"'),
 ("undo list off and emptied", 'local h=game:GetService("ChangeHistoryService") h:SetEnabled(false) h:ResetWaypoints() task.wait(2) return tostring(h:GetCanUndo())'),
 ("quality 1", 'local r=settings().Rendering r.EditQualityLevel=Enum.QualityLevel.Level01 r.QualityLevel=Enum.QualityLevel.Level01 task.wait(3) return "mesh cache "..tostring(r.MeshCacheSize)'),
 ("no device", 'pcall(function() game:GetService("StudioDeviceSimulatorService"):StopSimulationAsync() end) task.wait(3) return tostring(workspace.CurrentCamera.ViewportSize)'),
 ("what is in the place", 'local o={} for _,x in game:GetChildren() do local ok,n=pcall(function() return #x:GetDescendants() end) if ok and n>20 then o[#o+1]=x.Name.." "..n end end return table.concat(o,", ").." | terrain cells "..workspace.Terrain:CountCells().." | Lua "..math.floor(gcinfo()/1024)'),
]
for n, c in STEPS: print("  ->", s.luau(c)[:400]); show(n)
s.close()
