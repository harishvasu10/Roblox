import sys, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from PIL import Image
s = Studio()
print(s.luau('''
local svc=game:GetService("StudioDeviceSimulatorService")
svc:SetDeviceAsync("Shorts_1080x1920") task.wait(.3) svc:SetOrientationAsync(Enum.ScreenOrientation.LandscapeLeft) task.wait(.6)
local lib=workspace:FindFirstChild("Lib") or Instance.new("Folder",workspace) lib.Name="Lib" lib:ClearAllChildren()
for i,v in {{"167549828","295014681"},{"387239435","387239582"}} do
 local p=Instance.new("Part") p.Anchored=true p.Size=Vector3.new(2,2,2) p.Position=Vector3.new((i-1)*4-2,3,0) p.Name="H"..i
 local m=Instance.new("SpecialMesh",p) m.MeshType=Enum.MeshType.FileMesh m.MeshId="rbxassetid://"..v[1] m.TextureId="rbxassetid://"..v[2] p.Parent=lib end
workspace.CurrentCamera.CameraType=Enum.CameraType.Scriptable
task.wait(3)
workspace.CurrentCamera.CFrame=CFrame.lookAt(Vector3.new(1,4,-9),Vector3.new(0,3,0))*CFrame.Angles(0,0,math.rad(90))
return tostring(workspace.CurrentCamera.ViewportSize)'''))
for i in range(2):
    t = time.time(); print(s.shot("../cap_land.jpg"), time.time() - t)
im = Image.open("../cap_land.jpg"); print(im.size); im.rotate(-90, expand=True).resize((540, 960)).save("../cap_rot.jpg")
s.close()
