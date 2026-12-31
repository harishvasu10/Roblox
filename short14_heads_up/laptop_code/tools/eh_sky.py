"""python eh_sky.py frame x0 y0 x1 y1 : which things stand in this part of the picture (shares of the upright picture)?"""
import sys
from studio import Studio
sys.stdout.reconfigure(encoding="utf-8"); s = Studio(); f = int(sys.argv[1]); b = [float(x) for x in sys.argv[2:6]]
print(s.luau(f'''local F=shared.F F.at({f}/30) local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf c.FieldOfView=c.FieldOfView task.wait(.2) local V=c.ViewportSize local o={{}}
o[1]="selected "..#game:GetService("Selection"):Get().." fov "..c.FieldOfView.." view "..tostring(V)
for _,p in workspace:GetDescendants() do if p:IsA("BasePart") and p.Transparency<1 then local v=c:WorldToViewportPoint(p.Position) if v.Z>0 then
 for k,q in {{{{v.X/V.X,v.Y/V.Y}},{{v.Y/V.Y,1-v.X/V.X}},{{1-v.Y/V.Y,v.X/V.X}}}} do if k~=1 and q[1]>{b[0]} and q[1]<{b[2]} and q[2]>{b[1]} and q[2]<{b[3]} then o[#o+1]="turn"..k.." "..p:GetFullName():sub(11).." at "..tostring(p.Position).." size "..tostring(p.Size) end end end end end
local n={{}} for _,g in {{game:GetService("CoreGui"),workspace}} do for _,d in g:GetDescendants() do if d:IsA("GuiBase3d") or d:IsA("Highlight") or d:IsA("Beam") then n[d.ClassName.." "..d:GetFullName()]=true end end end for k in n do o[#o+1]="3D MARK "..k end
return table.concat(o,"\\n")''')[:5000]); s.close()
