"""python eh_near.py first last step [reach] : where is the camera, and which people or things stand close before it?"""
import sys
from studio import Studio
sys.stdout.reconfigure(encoding="utf-8"); s = Studio(); a, b, st = map(int, sys.argv[1:4]); R = float(sys.argv[4]) if len(sys.argv) > 4 else 9
print(s.luau(f'''local F=shared.F local o={{}} for f={a},{b},{st} do F.at(f/30) local c=F.cf local h=F.K.CM.fov local L={{}}
for _,m in workspace.Cast:GetChildren() do local p=m:FindFirstChild("Torso",true) or m:FindFirstChildWhichIsA("BasePart",true) if p and p.Position.Y>-50 then local q=c:PointToObjectSpace(p.Position) if q.Z<2 and q.Z>-{R} and math.abs(q.Y)<-q.Z*.36+2 then L[#L+1]=string.format("%s dist %.1f side %.1f at (%.1f, %.1f)",m.Name,-q.Z,q.Y,p.Position.X,p.Position.Z) end end end
o[#o+1]=string.format("%d cam (%.1f, %.1f, %.1f) fov %.0f : ",f,c.X,c.Y,c.Z,h)..table.concat(L," ; ") end return table.concat(o,"\\n")''')); s.close()
