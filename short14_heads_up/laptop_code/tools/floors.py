"""floors.py: every pair of upward (floor-like) surfaces closer than 0.07 studs that overlap, any shape, in all sets. Read only."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
s = Studio()
print(s.luau('''
local out = {} local W = workspace.World
for _, set in W:GetChildren() do if set.Name ~= "Props" then
	local L = {} for _, p in set:GetDescendants() do if p:IsA("BasePart") and p.Transparency < .95 then local c, z = p.CFrame, p.Size / 2
		local ax = {{c.RightVector, z.X, z.Y, z.Z, c.UpVector, c.LookVector}, {c.UpVector, z.Y, z.X, z.Z, c.RightVector, c.LookVector}, {c.LookVector, z.Z, z.X, z.Y, c.RightVector, c.UpVector}}
		for _, a in ax do if math.abs(a[1].Y) > .999 then local hx = math.abs(a[5].X) * a[3] + math.abs(a[6].X) * a[4] local hz = math.abs(a[5].Z) * a[3] + math.abs(a[6].Z) * a[4] L[#L + 1] = {p = p, y = p.Position.Y + a[2], x = p.Position.X, z = p.Position.Z, hx = hx, hz = hz} end end end end
	table.sort(L, function(a, b) return a.y < b.y end) local seen, n = {}, 0
	for i = 1, #L do local a = L[i] for j = i + 1, #L do local b = L[j] if b.y - a.y > .07 then break end
		local ox = a.hx + b.hx - math.abs(a.x - b.x) local oz = a.hz + b.hz - math.abs(a.z - b.z)
		if ox > .15 and oz > .15 and (a.p.Color ~= b.p.Color or a.p.Material ~= b.p.Material or a.p:FindFirstChildOfClass("Texture") or a.p:FindFirstChildOfClass("Decal") or b.p:FindFirstChildOfClass("Decal")) then
			local k = string.format("%s: %s(%s) %.2f,%.2f,%.2f y=%.3f  under  %s(%s) %.2f,%.2f,%.2f y=%.3f", set.Name, a.p.Name, a.p.ClassName, a.p.Size.X, a.p.Size.Y, a.p.Size.Z, a.y, b.p.Name, b.p.ClassName, b.p.Size.X, b.p.Size.Y, b.p.Size.Z, b.y)
			if not seen[k] then seen[k] = true n += 1 if n <= 24 then out[#out + 1] = string.format("%s gap %.3f at %.0f,%.0f", k, b.y - a.y, b.x, b.z) end end end end end
	out[#out + 1] = set.Name .. " different pairs " .. n
end end
return table.concat(out, "\\n")'''))
s.close()
