"""python studio_view.py record   -> set Studio up for recording (landscape 1920x1080 device, top quality)
   python studio_view.py normal   -> put Studio back to normal and save the place"""
import sys
from studio import Studio
s = Studio(); rec = sys.argv[1] == "record"
if rec:
    print(s.luau('''local r=settings().Rendering r.EditQualityLevel=Enum.QualityLevel.Level21 r.QualityLevel=Enum.QualityLevel.Level21
local v=game:GetService("StudioDeviceSimulatorService") local ok,e=pcall(function() v:SetDeviceAsync("Shorts_1080x1920") task.wait(.4) v:SetOrientationAsync(Enum.ScreenOrientation.LandscapeLeft) task.wait(.8) end) return tostring(ok).." "..tostring(e).." "..tostring(workspace.CurrentCamera.ViewportSize)'''))
else:
    print(s.luau('''local r=settings().Rendering r.EditQualityLevel=Enum.QualityLevel.Automatic r.QualityLevel=Enum.QualityLevel.Automatic
return tostring(r.EditQualityLevel).." "..tostring(r.QualityLevel)'''))
    print(s.luau('''local v for _,n in {"StudioDeviceSimulatorService","DeviceSimulatorService"} do local ok,x=pcall(game.GetService,game,n) if ok and x then v=x end end
if not v then return "no simulator service" end local ok,e=pcall(function() v:StopSimulationAsync() end) return v.ClassName.." "..tostring(ok).." "..tostring(e)'''))
    print(s.text(s.tool("save_place", {}))[:200])
s.close()
