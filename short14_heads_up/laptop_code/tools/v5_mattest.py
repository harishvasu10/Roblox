"""what does Studio accept: built-in sand, own material with own pictures and no repeating pattern. Makes nothing that stays in the place."""
import sys; sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
s = Studio()
try:
    print(s.luau('''
local MS=game:GetService("MaterialService") local out={"start"}
for _,v in MS:GetChildren() do out[#out+1]=v.ClassName..":"..v.Name end
local v=Instance.new("MaterialVariant") v.Name="T5test" v.BaseMaterial=Enum.Material.Sand
for _,k in {"ColorMap","NormalMap","RoughnessMap","MetalnessMap"} do local ok,e=pcall(function() v[k]="rbxasset://bubbleboy/s12_p2_sand.png" end) out[#out+1]=k.." "..tostring(ok).." "..tostring(e) end
for _,k in {"ColorMapContent","NormalMapContent"} do local ok,e=pcall(function() v[k]=Content.fromUri("rbxasset://bubbleboy/s12_p2_sand.png") end) out[#out+1]=k.." "..tostring(ok).." "..tostring(e) end
local ok,e=pcall(function() v.MaterialPattern=Enum.MaterialPattern.Organic v.StudsPerTile=15 end) out[#out+1]="pattern "..tostring(ok).." "..tostring(e) v:Destroy()
return table.concat(out,"\\n")'''))
finally: s.close()

