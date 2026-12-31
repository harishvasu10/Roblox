"""which parts are at a place in the picture? python v5_what.py n:x,y[,r] ...   (x, y from the top left of the upright picture, 0..1)"""
import sys, time; sys.stdout.reconfigure(encoding="utf-8")
A = sys.argv[1:]; sys.argv = ["x", "x"]
from s12_look import load
from studio import Studio
from filmio import play, stop
s = Studio(); load(s)
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-1500:]); raise SystemExit("film did not load")
    for a in A:
        n, b = a.split(":"); v = list(map(float, b.split(","))); x, y, r = (v + [.012])[:3]
        print("==", a); print(s.luau("""local F=shared.F local cam=workspace.CurrentCamera F.eyes(%s) local cf=F.cf local vf=math.tan(math.rad(cam.FieldOfView)/2) local o={}
for _,sg in {1} do  local X,Y=(%f-.5)*2*sg*(16/9),(%f-.5)*2*sg*-1 local O={}
 -- lying picture: long side = up. try both turns
 local rx,ry=(.5-%f)*2*(16/9),-(%f-.5)*2
 for _,p in workspace:GetDescendants() do if p:IsA("BasePart") then local c=cf:PointToObjectSpace(p.Position) if c.Z<-.5 then local qx,qy=c.X/-c.Z/vf,c.Y/-c.Z/vf if math.abs(qx-rx)<%f*3.5 and math.abs(qy-ry)<%f*2 then O[#O+1]=string.format("%%d %%s t%%.2f size %%s pos %%s d%%.0f par %%s dec %%s",sg,p.Name..":"..p.ClassName,p.Transparency,tostring(p.Size),tostring(p.Position),-c.Z,p.Parent.Name,(p:FindFirstChildWhichIsA("Decal") and tostring(p:FindFirstChildWhichIsA("Decal").Texture)) or "") end end end end
 local dd=cf*Vector3.new(rx*vf,ry*vf,-1)-cf.Position for _,p in workspace:GetDescendants() do if p:IsA("BasePart") and p.Size.X*p.Size.Z>2 and p.Size.Y<p.Size.X/4 then local a,b=p.CFrame:PointToObjectSpace(cf.Position),p.CFrame:VectorToObjectSpace(dd) local k=-a.Y/b.Y if k>0 and math.abs(a.X+b.X*k)<p.Size.X/2 and math.abs(a.Z+b.Z*k)<p.Size.Z/2 then local h=cf.Position+dd*k O[#O+1]=string.format("FLAT k%%07.1f %%s t%%.2f size %%s y%%.3f col %%s %%s",k,p.Name..":"..p.ClassName,p.Transparency,tostring(p.Size),h.Y,tostring(p.Color),p:FindFirstChildWhichIsA("Decal") and p:FindFirstChildWhichIsA("Decal").Texture or "") end end end table.sort(O) for i=1,math.min(#O,14) do o[#o+1]=O[i] end
 local ray=workspace:Raycast(cf.Position,(cf*Vector3.new(rx*vf,ry*vf,-1)-cf.Position)*3000) o[#o+1]=sg.." RAY "..(ray and ray.Instance.Name.." "..tostring(ray.Instance.Size).." "..tostring(ray.Instance.Position).." "..tostring(ray.Position) or "nil") end return table.concat(o,"\\n")""" % (n, x, y, y, x, r, r), "Client"))
finally: stop(s); s.close()
