local o = {} for _, c in workspace:GetChildren() do o[#o + 1] = c.Name .. "(" .. #c:GetDescendants() .. ")" end
local A = game:GetService("AssetService")
local function try(f) local ok, e = pcall(function() return A:CreateEditableImageAsync(Content.fromUri("rbxasset://bubbleboy/" .. f)) end) return f .. ": " .. (ok and tostring(e.Size) or tostring(e)) end
local ok, p = pcall(function() return A:CreateMeshPartAsync(Content.fromUri("rbxasset://bubbleboy/hair_mom.mesh")) end)
return table.concat(o, " ") .. "\n" .. try("hair_mom_blonde.png") .. "\n" .. try("hair_hero_glow2.png") .. "\nmesh " .. (ok and tostring(p.Size) or tostring(p)) .. "\nversion " .. version()
