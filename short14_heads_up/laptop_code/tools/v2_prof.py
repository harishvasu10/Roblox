"""what costs drawing time: pictures a second with parts of the scene taken away (nothing is saved)"""
import sys; sys.argv = ["s12_rec.py"]
import s12_rec as r
s = r.Studio(); r.load(s)
try:
    assert r.play(s)
    print(s.luau('''local F=shared.F local R=game:GetService("RunService") local L=game:GetService("Lighting") local o={} local function fps(n) local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf for i=1,3 do R.RenderStepped:Wait() end local t,k=os.clock(),0 while os.clock()-t<1.6 do R.RenderStepped:Wait() k+=1 end o[#o+1]=n.."="..math.floor(k/1.6*10)/10 end
local function count() local l={} for _,c in workspace:GetChildren() do l[#l+1]={c.Name,#c:GetDescendants()} end table.sort(l,function(a,b) return a[2]>b[2] end) local m="" for i=1,10 do if l[i] then m=m..l[i][1]..":"..l[i][2].." " end end return m end
for _,f in {1990,1100} do F.at(f/30) o[#o+1]="\\nPICTURE "..f.." "..count() fps("base") local g=L.GlobalShadows L.GlobalShadows=false fps("no sun shadow") L.GlobalShadows=g local sp={} for _,d in workspace:GetDescendants() do if d:IsA("SpotLight") and d.Enabled and d.Shadows then d.Shadows=false sp[#sp+1]=d end end fps("no lamp shadows "..#sp) for _,d in sp do d.Shadows=true end
local hid={} for _,c in workspace:GetDescendants() do if c:IsA("BasePart") and c.Position.Y<-140 and c.Transparency<1 then hid[#hid+1]={c,c.Transparency} c.Transparency=1 end end fps("hidden parts invisible "..#hid) for _,q in hid do q[1].Transparency=q[2] end
local M=F.K.CK.M local p=M.Parent M.Parent=nil fps("no Crookfinger "..#M:GetDescendants()) M.Parent=p local cl=workspace.Terrain:FindFirstChildOfClass("Clouds") if cl then local e=cl.Enabled cl.Enabled=false fps("no clouds "..tostring(e)) cl.Enabled=e end fps("base again") end
return table.concat(o,", ")''', "Client"))
finally: r.stop(s); s.close()
