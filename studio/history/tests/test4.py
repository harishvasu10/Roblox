import sys, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from PIL import Image
s = Studio()
s.luau('local f=workspace:FindFirstChild("Lib") or Instance.new("Folder",workspace) f.Name="Lib" local t=workspace:FindFirstChild("TestHero") if t then t:Destroy() end')
for i, n in [(295456068, "HairHero"), (387255459, "HairLily"), (62745990, "HairMom"), (12270145, "HairDad")]:
    print(n, s.text(s.tool("insert_asset", {"assetId": str(i), "assetName": n, "datamodel_type": "Edit", "parentPath": "game.Workspace.Lib"}))[:400])
print(s.luau('''
local o={}
for _,x in workspace.Lib:GetDescendants() do local e=""
 if x:IsA("SpecialMesh") then e=x.MeshId.."|"..x.TextureId.."|"..tostring(x.Scale).."|off "..tostring(x.Offset) end
 if x:IsA("MeshPart") then e=x.MeshId.."|"..x.TextureID.."|"..tostring(x.Size) end
 if x:IsA("Attachment") then e=tostring(x.CFrame) end
 table.insert(o,x:GetFullName().." ["..x.ClassName.."] "..e) end
return table.concat(o,"\\n")'''))
print(s.luau('''
local svc=game:GetService("StudioDeviceSimulatorService")
local before=svc:GetDeviceAsync()
local id
for _,d in svc:GetDeviceListAsync() do if svc:GetDeviceInfoAsync(d).Name=="Shorts_1080x1920" then id=d end end
id=id or svc:CreateDeviceAsync({Name="Shorts_1080x1920",Width=1920,Height=1080,PixelDensity=96,DeviceForm=Enum.DeviceForm.Phone})
svc:SetDeviceAsync(id) task.wait(.4)
svc:SetOrientationAsync(Enum.ScreenOrientation.Portrait) task.wait(.6)
return {before=before,id=id,view=tostring(workspace.CurrentCamera.ViewportSize)}'''))
t = time.time(); print(s.shot("../cap_v.jpg", [3, 5, -8], [0, 4, 0]), time.time() - t)
print(Image.open("../cap_v.jpg").size)
s.close()
