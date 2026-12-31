"""side by side: ways to load the sand material (0 built-in, 1 by file, 2 by picture object, 3 mesh with surface pictures, 4 sea). Test pieces are taken away at the end."""
import sys; sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
s = Studio()
print(s.luau("""
local MS=game:GetService("MaterialService") local A=game:GetService("AssetService") local B="rbxasset://bubbleboy/s12_q5_" local f=Instance.new("Folder") f.Name="T5" f.Parent=workspace local out={}
local function im(n) return Content.fromObject(A:CreateEditableImageAsync(Content.fromUri(B..n..".png"))) end
local function P(i,m,v,c) local p=Instance.new("Part") p.Anchored=true p.Size=Vector3.new(18,1,18) p.CFrame=CFrame.new(3000+i*19,500,0) p.Material=m p.Color=c if v then p.MaterialVariant=v end p.Parent=f return p end
P(0,Enum.Material.Sand,nil,Color3.fromRGB(246,226,180)) P(1,Enum.Material.Sand,"S5Sand",Color3.fromRGB(255,246,224))
local v=Instance.new("MaterialVariant") v.Name="T5b" v.BaseMaterial=Enum.Material.Sand v.StudsPerTile=24 v.MaterialPattern=Enum.MaterialPattern.Organic
for k,n in {ColorMapContent="sand_c",NormalMapContent="sand_n",RoughnessMapContent="sand_r"} do local ok,e=pcall(function() v[k]=im(n) end) out[#out+1]=k..tostring(ok)..tostring(e) end v.Parent=MS P(2,Enum.Material.Sand,"T5b",Color3.fromRGB(255,246,224))
local ok,e=pcall(function() local m=A:CreateMeshPartAsync(Content.fromUri("rbxasset://bubbleboy/s12_p2_coco.mesh")) m.Anchored=true m.Size=Vector3.new(16,2,16) m.CFrame=CFrame.new(3000+3*19,502,0) m.Parent=f local a=Instance.new("SurfaceAppearance") a.ColorMapContent=im("sand_c") a.NormalMapContent=im("sand_n") a.RoughnessMapContent=im("sand_r") a.Parent=m end) out[#out+1]="SA "..tostring(ok)..tostring(e)
P(4,Enum.Material.Ice,"S5Sea",Color3.fromRGB(30,150,180))
task.wait(4) return table.concat(out,"\\n")"""))
print(s.shot(r"SHORT14_FOLDER\look\t5.png", [3038, 530, -34], [3038, 498, 2])); print(s.luau('workspace.T5:Destroy() game:GetService("MaterialService").T5b:Destroy() return "clean"')); s.close()
