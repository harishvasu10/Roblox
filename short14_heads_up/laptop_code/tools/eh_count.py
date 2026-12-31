"""python eh_count.py frame,frame,... : how many people stand in the picture?"""
import sys
from studio import Studio
s = Studio(); print(s.luau('''local F=shared.F local o={} for _,f in {''' + sys.argv[1] + '''} do F.at(f/30) local c=workspace.CurrentCamera local cf=F.cf local t=math.tan(math.rad(c.FieldOfView)/2) local n=0 for _,m in workspace.Cast:GetChildren() do local p=m:FindFirstChild("Head",true) if p and p:IsA("BasePart") then local q=cf:PointToObjectSpace(p.Position) if q.Z<-1 then local v,w=q.Y/(-q.Z*t),q.X/(-q.Z*t*16/9) if math.abs(v)<1 and math.abs(w)<1 then n+=1 end end end end o[#o+1]=f..": "..n.." people" end return table.concat(o," | ")''')); s.close()
