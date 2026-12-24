local F, seen, o = shared.F, {}, {}
local ROOM = {hall = {-39, 39, -78, 14.5, 31}, morning = {-39, 39, -78, 14.5, 31}, hallway = {-11.8, 11.8, -29.8, 54, 15.2}, class = {-18.6, 18.6, -22.8, 20.6, 16}, doors = {-22.3, 22.3, -21.4, 19.4, 19.8}}
local function low(n, i, what, y) if y < -.09 then local k = what .. n if not seen[k] or y < seen[k][1] then if not seen[k] then seen[k] = {y, 0} o[#o + 1] = seen[k] end seen[k][1] = y seen[k][2] = "LOW clip " .. n .. " frame " .. i .. " " .. what .. string.format(" %.2f", y) end end end
local t0 = os.clock()
for i = FROM, LAST, STEP do
	local ok, e = xpcall(F.at, debug.traceback, i / 30)
	if not ok then local k = string.sub(e, 1, 160) if not seen[k] then seen[k] = true o[#o + 1] = "ERROR " .. i .. " " .. string.sub(e, 1, 420) end
	else local R = ROOM[F.C[e][1]] local p = F.K.PL.nowO:PointToObjectSpace(F.cf.Position)
		if R and (p.X < R[1] or p.X > R[2] or p.Z < R[3] or p.Z > R[4] or p.Y > R[5]) or p.Y < .3 then if not seen["cam" .. e] then seen["cam" .. e] = true o[#o + 1] = "CAMERA clip " .. e .. " frame " .. i .. " at " .. tostring(p) end end
		-- feet and bodies under the floor, claws under the floor
		for n, l in F.ST.parts do for _, q in l do local c = q[1] if c.Position.Y > -60 and c.Position.Y < 3 then local x, y, z = c.CFrame:ToEulerAnglesXYZ() local s, m = c.Size, c.CFrame local h = (math.abs(m.RightVector.Y) * s.X + math.abs(m.UpVector.Y) * s.Y + math.abs(m.LookVector.Y) * s.Z) / 2 low(e, i, n, c.Position.Y - h) end end end
		for _, c in F.ST.LM.F.chest and workspace.LockerMan:GetChildren() or {} do if c:IsA("BasePart") and c.Transparency < 1 and c.Position.Y > -60 and c.Position.Y < 4 then local s, m = c.Size, c.CFrame local h = (math.abs(m.RightVector.Y) * s.X + math.abs(m.UpVector.Y) * s.Y + math.abs(m.LookVector.Y) * s.Z) / 2 low(e, i, "monster" .. c.Name, c.Position.Y - h + .45) end end
	end
	if F.K.touchErr and math.abs(F.K.touchErr) > .15 and not seen["t" .. tostring(e)] then seen["t" .. tostring(e)] = true o[#o + 1] = "TOUCH misses clip " .. tostring(e) .. string.format(" %.2f", F.K.touchErr) end F.K.touchErr = nil
	if os.clock() - t0 > .5 then task.wait() t0 = os.clock() end
end
for i, x in o do if type(x) == "table" then o[i] = x[2] end end
return #o .. " notes\n" .. table.concat(o, "\n")
