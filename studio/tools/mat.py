import sys, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from PIL import Image
s = Studio()
print(s.luau('''local M=game:GetService("MaterialService") local o={}
table.insert(o,"use2022 "..tostring(select(2,pcall(function() return M.Use2022Materials end))))
table.insert(o,"set "..tostring(select(2,pcall(function() M.Use2022Materials=true end))))
table.insert(o,"q "..tostring(settings().Rendering.QualityLevel).." "..tostring(settings().Rendering.EditQualityLevel))
local n={} for _,p in workspace.World.Square:GetDescendants() do if p:IsA("BasePart") then n[p.Material.Name]=(n[p.Material.Name] or 0)+1 end end
for k,v in n do table.insert(o,k.."="..v) end return table.concat(o,"; ")'''))
o = Image.new("RGB", (1920, 1080))
for i, (p, l) in enumerate([([-44, 7, 6], [-56, 6, 6]), ([0, 5, 10], [0, 0, 2]), ([600, 5, 10], [606, 0, 0]), ([-30, 8, 20], [-66, 6, 6])]):
    s.shot("../p.jpg", p, l); time.sleep(4); s.shot("../p.jpg", p, l); o.paste(Image.open("../p.jpg").resize((960, 540)), ((i % 2) * 960, (i // 2) * 540))
o.save("../peek.jpg"); s.close()
