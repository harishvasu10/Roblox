-- clips 73 and 74: distance from hand to hand and to the post, and who is inside whom
local E, C, o = shared.FE, shared.FE.C, {}
local function hand(name, s) for _, k in {"fist", "flat"} do local l = (C.AR[name] or {})[s] local p = l and l[k] and l[k][1] if p and p.Position.Y > -300 and p.Transparency < .9 then return p end end end
local function road(p) if not p then return "-" end local q = E.T.R():PointToObjectSpace(p.Position) return string.format("%.1f/%.1f/%.1f", q.X, q.Y, q.Z) end
for _, f in {2450, 2465, 2478, 2481, 2484, 2486, 2488, 2490, 2492, 2494, 2500, 2520, 2529, 2532, 2536, 2540, 2544} do E.show(f)
	local hl, hr, ll, lr = hand("Hero", "L"), hand("Hero", "R"), hand("Lily", "L"), hand("Lily", "R") local m = 99 for _, a in {hl, hr} do for _, b in {ll, lr} do m = math.min(m, (a.Position - b.Position).Magnitude) end end
	local B, hit = E.bodies(), {} local op = OverlapParams.new() op.MaxParts = 60 local own = {} for n, v in B do for p in v[2] do own[p] = n end end
	for p in (B.Hero or {0, {}})[2] do if p.Transparency < .9 then local ok, l = pcall(function() return workspace:GetPartsInPart(p, op) end) if ok then for _, q in l do if own[q] == "Lily" and q.Transparency < .9 then hit[p.Name .. ">" .. q.Name] = true end end end end end
	local t = {} for k in hit do table.insert(t, k) end
	table.insert(o, string.format("%d boy L %s R %s | Lily L %s R %s | nearest hands %.2f | touch %s", f, road(hl), road(hr), road(ll), road(lr), m, table.concat(t, " "))) end
return table.concat(o, "\n")
