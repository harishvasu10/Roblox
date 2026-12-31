"""zfight.py: lists visible surfaces that lie in the same plane and overlap (they flicker), in the show set, other sets and every character."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
s = Studio()
print(s.luau('''
local out = {} local W = workspace.World
local function faces(p) local c, z = p:GetAttribute("Off") or p.CFrame, p.Size / 2 return {{c.RightVector, z.X, c.UpVector, z.Y, c.LookVector, z.Z}, {-c.RightVector, z.X, c.UpVector, z.Y, c.LookVector, z.Z}, {c.UpVector, z.Y, c.RightVector, z.X, c.LookVector, z.Z}, {-c.UpVector, z.Y, c.RightVector, z.X, c.LookVector, z.Z}, {c.LookVector, z.Z, c.RightVector, z.X, c.UpVector, z.Y}, {-c.LookVector, z.Z, c.RightVector, z.X, c.UpVector, z.Y}} end
local cast = false
local function scan(name, root, maxn, tol)
	local L = {} for _, p in root:GetDescendants() do if p:IsA("Part") and p.Transparency < .95 and p.Shape == Enum.PartType.Block and not p:FindFirstChildOfClass("SpecialMesh") and (cast or p.Position.Y > -150) and p.Name ~= "Bib" then L[#L + 1] = p end end
	local B, n = {}, 0
	for _, p in L do for _, f in faces(p) do local d = ((p:GetAttribute("Off") or p.CFrame).Position + f[1] * f[2]):Dot(f[1]) local k = tostring(p:GetAttribute("Limb")) .. string.format("%d %d %d %d", math.round(f[1].X * 50), math.round(f[1].Y * 50), math.round(f[1].Z * 50), math.floor(d / .05)) B[k] = B[k] or {} table.insert(B[k], {p, f, d}) end end
	for k, l in B do if #l < 400 then for i = 1, #l do for j = i + 1, #l do local a, b = l[i], l[j] if a[1] ~= b[1] and math.abs(a[3] - b[3]) < tol and (a[1].Color ~= b[1].Color or a[1].Material ~= b[1].Material or a[1]:FindFirstChildOfClass("Texture") or b[1]:FindFirstChildOfClass("Texture")) then
		local f, g = a[2], b[2] local pa, pb = (a[1]:GetAttribute("Off") or a[1].CFrame).Position, (b[1]:GetAttribute("Off") or b[1].CFrame).Position local dv = pb - pa local function ov(ax, half) local r = math.abs(ax:Dot(g[3])) * g[4] + math.abs(ax:Dot(g[5])) * g[6] return half + r - math.abs(dv:Dot(ax)) end local o1, o2 = ov(f[3], f[4]), ov(f[5], f[6])
		if o1 > .04 and o2 > .04 then n += 1 if n <= maxn then out[#out + 1] = string.format("%s: %s/%s & %s/%s at %.2f %.2f %.2f normal %.1f %.1f %.1f gap %.4f sizes %.2f %.2f %.2f | %.2f %.2f %.2f", name, a[1].Parent.Name, a[1].Name, b[1].Parent.Name, b[1].Name, pa.X, pa.Y, pa.Z, f[1].X, f[1].Y, f[1].Z, a[3] - b[3], a[1].Size.X, a[1].Size.Y, a[1].Size.Z, b[1].Size.X, b[1].Size.Y, b[1].Size.Z) end end end end end end end
	out[#out + 1] = name .. " TOTAL " .. n .. " of " .. #L .. " parts"
end
cast = true for _, n in {"Miss", "HeroShow", "HeroSun", "Hero", "Lily", "LilyShow", "Jake", "Dad", "Kid1", "Kid2", "Kid9"} do local m = workspace.Cast:FindFirstChild(n) if m then scan(n, m, 14, .006) end end
cast = false for _, m in W:GetChildren() do scan(m.Name, m, 16, .012) end
return table.concat(out, "\\n")'''))
s.close()
