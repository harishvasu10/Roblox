import sys, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from PIL import Image
s = Studio()
t = s.text(s.tool("get_roblox_skill", {"skill_name": "rbx-device-simulator-lua"}))
import re
for m in re.finditer(r"CreateDeviceAsync|SetDevice\w*|StopSim\w*|API_spec", t):
    print(m.start(), t[max(0, m.start()-150):m.start()+350].replace("\n", " | ")); print("--")
print(s.luau('''
local Players=game:GetService("Players")
local d=Instance.new("HumanoidDescription")
d.HairAccessory="295456068"
local ok,m=pcall(function() return Players:CreateHumanoidModelFromDescription(d,Enum.HumanoidRigType.R6) end)
if not ok then return tostring(m) end
m.Name="TestHero" m:PivotTo(CFrame.new(0,3,0)) m.Parent=workspace
local o={}
for _,x in m:GetDescendants() do
  local e=""
  if x:IsA("SpecialMesh") then e=x.MeshId.."|"..x.TextureId.."|"..tostring(x.Scale) end
  if x:IsA("MeshPart") then e=x.MeshId.."|"..x.TextureID.."|"..tostring(x.Size) end
  table.insert(o,x.ClassName..":"..x.Name.." "..e)
end
return table.concat(o,"\\n")
'''))
print(s.shot("../cap_hero.png", [3, 5, -8], [0, 4, 0]))
s.close()
