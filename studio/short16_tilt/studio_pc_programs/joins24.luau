-- at every clip start 1743..3566: does the camera go on smoothly, and does anybody in view vanish, appear or jump?
local E, C, o = shared.FE, shared.FE.C, {}
local cam = workspace.CurrentCamera
local function snap(f)
	E.show(f) local r, s = E.T.R(), {}
	for n, v in E.bodies() do local k = 0 for p in v[2] do if p.Transparency < .9 then local _, on = cam:WorldToViewportPoint(p.Position) if on then k += 1 end end end s[n] = {v[1], k} end
	return r:ToObjectSpace(cam.CFrame), cam.FieldOfView, s
end
for k = 51, #E.F - 1 do local f = E.F[k] if f >= 4680 then break end
	local c0, v0, a = snap(f - 1) local c1, v1, b = snap(f)
	local d = (c0.Position - c1.Position).Magnitude local g = math.deg(math.acos(math.clamp(c0.LookVector:Dot(c1.LookVector), -1, 1)))
	if d < 6 and g < 12 then
		local t = {}
		for n, x in a do if not b[n] then if x[2] > 0 then table.insert(t, n .. " VANISHES (" .. x[2] .. " in view)") end else local j = (x[1].Position - b[n][1].Position).Magnitude local q = math.deg(select(2, x[1].Rotation:ToObjectSpace(b[n][1].Rotation):ToAxisAngle())) if (x[2] > 0 or b[n][2] > 0) and (j > 1.5 or math.abs(q) > 25) then table.insert(t, string.format("%s jumps %.1f, turns %.0f", n, j, q)) end end end
		for n, x in b do if not a[n] and x[2] > 0 then table.insert(t, n .. " APPEARS (" .. x[2] .. ")") end end
		table.insert(o, string.format("%d same camera (%.2f studs, %.1f deg) %s", f, d, g, #t > 0 and table.concat(t, "; ") or "ok"))
	else table.insert(o, string.format("%d cut (%.0f studs, %.0f deg)", f, d, g)) end
end
return table.concat(o, "\n")
