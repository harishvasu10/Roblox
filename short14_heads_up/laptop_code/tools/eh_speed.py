"""python eh_speed.py : what makes one picture slow? Takes parts of the scene away one after the other and puts them back"""
import time, sys, guard
from studio import Studio
sys.stdout.reconfigure(encoding="utf-8"); s = Studio()
print(s.luau('''local o={} for _,c in workspace:GetChildren() do local n,m=0,0 for _,d in c:GetDescendants() do n+=1 if d:IsA("MeshPart") then m+=1 end end o[#o+1]={n,c.Name.." "..n.." ("..m.." meshes)"} end table.sort(o,function(a,b) return a[1]>b[1] end) local t={} for i=1,math.min(14,#o) do t[i]=o[i][2] end
local k={} for _,m in workspace.Cast:GetChildren() do local g=m.Name:match("^Kid") and "Kids" or "Named" k[g]=(k[g] or 0)+#m:GetDescendants() end return table.concat(t," | ").." || kids "..tostring(k.Kids).." named "..tostring(k.Named).." || Lua "..math.floor(gcinfo()/1024).." MB"'''))
def shot(n):
    t = time.time(); s.shot("../look/speed.raw", dm="Edit"); print(n, round(time.time() - t, 2), "s, free", round(guard.memory()[0], 2), flush=True)
shot("all")
for n in ("Cast", "Place_square", "Clutchmaw", "Film13", "Crowd"):
    r = s.luau(f'local o=workspace:FindFirstChild("{n}") if not o then return "none" end shared.away=o o.Parent=game:GetService("ServerStorage") task.wait(.3) return "away"')
    if "none" in r: print(n, "not there"); continue
    shot("without " + n); s.luau('shared.away.Parent=workspace task.wait(.3) return 1')
s.close()
