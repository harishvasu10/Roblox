-- where is the lamp post by the boy's hand in clip 74, and from where does the camera look (all in road coordinates)
local E, C, o = shared.FE, shared.FE.C, {}
for _, f in {2500, 2520} do E.show(f)
	local R = E.T.R() local cam = workspace.CurrentCamera.CFrame
	local function q(p) local a = R:PointToObjectSpace(p) return string.format("%.2f/%.2f/%.2f", a.X, a.Y, a.Z) end
	local function px(p) local a = cam:PointToObjectSpace(p) return string.format("[%.3f %.3f d%.1f]", a.X / -a.Z, a.Y / -a.Z, -a.Z) end
	table.insert(o, f .. " camera " .. q(cam.Position) .. " fov " .. workspace.CurrentCamera.FieldOfView)
	local B = E.bodies() local own = {} for n, v in B do for p in v[2] do own[p] = n end end
	for p in B.Hero[2] do if p.Transparency < .9 and (p.Name:find("arm") or p.Name:find("fist") or p.Name:find("flat") or p.Name == "Head" or p.Name == "Torso") then table.insert(o, "  boy " .. p.Name .. " " .. q(p.Position) .. " " .. px(p.Position) .. " size " .. tostring(p.Size)) end end
	for _, y in {2, 3, 4, 5} do local at = R:PointToWorldSpace(Vector3.new(15.6, y, 33.3)) local op = OverlapParams.new() op.MaxParts = 40
		for _, p in workspace:GetPartBoundsInRadius(at, 1.2, op) do if not own[p] and p.Transparency < .9 and p.Size.Magnitude < 40 then table.insert(o, "  y" .. y .. " " .. p.Name .. " " .. q(p.Position) .. " " .. px(p.Position) .. " size " .. tostring(p.Size)) end end end
end
return table.concat(o, "\n")
