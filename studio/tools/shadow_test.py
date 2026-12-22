"""why no shadow under the feet: clip 1 with different sun settings, side by side"""
import sys
from studio import Studio
from filmio import *
from PIL import Image
s = Studio(); load(s); P = []
def shot(code, w=3):
    print(s.luau(code + f' task.wait({w}) return "ok"', "Client")[:900]); s.shot("../f.jpg", None, None, "Client"); P.append(Image.open("../f.jpg").convert("RGB").rotate(90, expand=True).resize((400, 711)))
try:
    play(s); s.luau('''game:GetService("RunService"):BindToRenderStep("Film",3000,function() local F=shared.F if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end)''', "Client")
    t = CUT[0] + .5 * (CUT[1] - CUT[0]); shot(f"shared.F.at({t})", 8)
    print(s.luau('''local L=game:GetService("Lighting") local SL=shared.SL local d=L:GetSunDirection() local h=workspace.Cast.Hero.Head.Position local r=workspace:Raycast(h+d*3,d*400) local n,c=0,0 for _,p in workspace.Cast.Hero:GetDescendants() do if p:IsA("BasePart") then n+=1 if p.CastShadow then c+=1 end end end
    return table.concat({"global",tostring(L.GlobalShadows),tostring(L.LightingStyle),"clock",L.ClockTime,"lat",L.GeographicLatitude,"sun",tostring(d),"bright",L.Brightness,"now",SL.sunNow and SL.sunNow[1].." "..SL.sunNow[2].." "..tostring(SL.sunNow[3]) or "-","ray",r and r.Instance:GetFullName() or "clear","parts",n,c,"quality",tostring(settings().Rendering.QualityLevel),tostring(settings().Rendering.EditQualityLevel),"soft",tostring(L.ShadowSoftness),"diff",L.EnvironmentDiffuseScale,"cam",tostring(workspace.CurrentCamera.CFrame.LookVector)}," ")''', "Client"))
    shot('shared.SL.follow=function() end local L=game:GetService("Lighting") L.ClockTime=14.5 L.GeographicLatitude=10', 4)
    shot('local L=game:GetService("Lighting") L.ClockTime=9.5 L.GeographicLatitude=35 L.Ambient=Color3.new() L.OutdoorAmbient=Color3.fromRGB(40,40,50) L.EnvironmentDiffuseScale=0 for _,x in workspace.SensRig:GetDescendants() do if x:IsA("SpotLight") then x.Enabled=false end end', 4)
    shot('pcall(function() settings().Rendering.QualityLevel=Enum.QualityLevel.Level21 end) local L=game:GetService("Lighting") L.Brightness=4 L.ShadowSoftness=0', 6)
finally: stop(s); s.close()
o = Image.new("RGB", (400 * len(P), 711)); [o.paste(p, (i * 400, 0)) for i, p in enumerate(P)]; o.save("../shadow_test.jpg")
