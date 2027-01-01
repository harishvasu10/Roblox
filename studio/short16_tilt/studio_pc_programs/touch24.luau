-- touch test in all handover pictures: people against each other and against lamps, trees, houses, walls (real part shapes)
local E, C, o = shared.FE, shared.FE.C, {}
local r = (E.T or shared.T).R()
local cam = workspace.CurrentCamera
local function run(tag, a, b)
	local hit = {}
	for f = a, b do
		E.show(f)
		local B = E.bodies()
		local owner = {} for n, v in B do for p in v[2] do owner[p] = n end end
		local op = OverlapParams.new() op.MaxParts = 40
		for p, n in owner do
			if p.Transparency < .9 then
				local ok, l = pcall(function() return workspace:GetPartsInPart(p, op) end)
				if ok then for _, q in l do
					local m = owner[q]
					local other = m and m ~= n and (n < m and m) or (not m and q:IsDescendantOf(workspace) and q:FindFirstAncestor("Street16") and q.Parent.Parent.Name .. "." .. q.Parent.Name .. "." .. q.Name)
					if other then local k = n .. " x " .. other local h = hit[k] or {0, f, f, {}} hit[k] = h if h[3] ~= f or h[1] == 0 then h[1] += 1 end h[3] = f h[4][p.Name] = true end
				end end
			end
		end
	end
	for k, h in hit do local t = {} for n in h[4] do table.insert(t, n) end table.insert(o, string.format("%s %s: %d pictures, %d..%d (%s)", tag, k, h[1], h[2], h[3], table.concat(t, ","))) end
end
for _, x in {{2334, 2364}, {2444, 2456}, {2481, 2497}, {2529, 2543}, {3204, 3214}, {3294, 3312}, {3381, 3388}, {2121, 2130}, {2392, 2414}, {2490, 2568}, {3156, 3168}, {3345, 3380}, {4163, 4176}, {4307, 4320}} do run(x[1] .. "-" .. x[2], x[1], x[2]) end
for _, f in {2356, 2360, 2362, 2363} do E.show(f) local n = 0 for p in (E.bodies().Lily or {0, {}})[2] do local _, on = cam:WorldToViewportPoint(p.Position) if on then n += 1 end end table.insert(o, f .. " Lily parts in view " .. n) end
return table.concat(o, "\n"):sub(1, 9000)
