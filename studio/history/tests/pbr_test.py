import os, glob, time
from PIL import Image
from studio import Studio
O = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy")
for f in glob.glob(os.path.join(os.environ["TEMP"], "pbr_*.raw")):
    Image.frombytes("RGBA", (1024, 1024), open(f, "rb").read()).convert("RGB").save(os.path.join(O, os.path.basename(f)[:-4] + ".png"))
print(len(glob.glob(O + "/pbr_*.png")))
s = Studio()
print(s.luau('''local MS=game:GetService("MaterialService") local o={}
for _,n in {"brick","siding","cobble","wood"} do local v=MS:FindFirstChild("BB_"..n) if v then v:Destroy() end v=Instance.new("MaterialVariant") v.Name="BB_"..n v.BaseMaterial=n=="brick" and Enum.Material.Brick or n=="cobble" and Enum.Material.Cobblestone or Enum.Material.WoodPlanks v.StudsPerTile=6
local ok,e=pcall(function() v.ColorMap="rbxasset://bubbleboy/pbr_"..n.."_c.png" v.NormalMap="rbxasset://bubbleboy/pbr_"..n.."_n.png" v.RoughnessMap="rbxasset://bubbleboy/pbr_"..n.."_r.png" end) o[#o+1]=tostring(ok)..tostring(e) v.Parent=MS end
local f=workspace:FindFirstChild("PbrTest") if f then f:Destroy() end f=Instance.new("Folder") f.Name="PbrTest" f.Parent=workspace
for i,n in {"brick","siding","cobble","wood"} do local p=Instance.new("Part") p.Anchored=true p.Size=Vector3.new(10,10,1) p.CFrame=CFrame.new(i*11-27,60,0) p.Color=Color3.fromRGB(168,96,78) p.Material=MS["BB_"..n].BaseMaterial p.MaterialVariant="BB_"..n p.Parent=f end return table.concat(o,"; ")'''))
for i in range(3): s.shot("../p.jpg", [-3, 64, -26], [0, 60, 0]); time.sleep(4)
s.close()
