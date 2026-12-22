import sys, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from PIL import Image
s = Studio()
print(s.luau('''
local cam=workspace.CurrentCamera
local ok,h=pcall(function() local m=game:GetService("InsertService"):LoadAsset(295456068); local d={} for _,x in m:GetDescendants() do table.insert(d,x.ClassName..":"..x.Name) end m:Destroy() return table.concat(d,", ") end)
local ok2,q=pcall(function() return tostring(settings().Rendering.QualityLevel).." edit "..tostring(settings().Rendering.EditQualityLevel) end)
return {view=tostring(cam.ViewportSize), hair=h, quality=q, tech=(pcall(function() return tostring(game.Lighting.Technology) end))}
'''))
t = time.time()
for i in range(3): print(s.shot(f"../cap{i}.png", [20, 15, 30], [0, 0, 0]), round(time.time() - t, 2))
im = Image.open("../cap0.png"); print(im.size, im.format)
print(s.text(s.tool("get_roblox_skill", {"skill_name": "rbx-device-simulator-lua"}))[:9000])
s.close()
