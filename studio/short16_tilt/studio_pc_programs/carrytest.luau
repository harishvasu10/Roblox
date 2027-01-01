-- carrytest.luau : at every E.CARRY picture: same result directly and in order? how far does a figure part move from picture to picture, and are its joints torn (distance of parts to the torso)?
local E, T = shared.FE, shared.FE.T or shared.T
local o = {}
local ks = {} for f0 in E.CARRY do ks[#ks + 1] = f0 end table.sort(ks)
local function snap() local s = {} E.figs(function(p, r) s[p] = r:ToObjectSpace(p.CFrame) end) return s end
local function diff(a, b) local m, who, gone, new = 0, "", 0, 0 for p, c in a do local d = b[p] if d then local x = (d.Position - c.Position).Magnitude if x > m then m, who = x, p:GetFullName() end else gone += 1 end end for p in b do if not a[p] then new += 1 end end return m, who, gone, new end
for _, f0 in ks do
	local N = E.CARRY[f0]
	E.show(100) E.show(f0) local direct = snap() E.show(f0 - 1) E.show(f0) local after = snap()
	local m, who, g, n = diff(direct, after)
	o[#o + 1] = string.format("%d (%d pictures): direct against in order %.4f studs, gone %d new %d %s", f0, N, m, g, n, m > .01 and who or "")
	E.nocarry = true E.show(f0 - 1) local a = snap() E.show(f0) local b = snap() E.nocarry = nil local m0, w0 = diff(a, b)
	local line = {string.format("   without carry it would jump %.2f (%s); steps with carry:", m0, w0:match("[^.]+%.[^.]+$") or "")}
	E.show(f0 - 2) local prev = snap()
	for f = f0 - 1, f0 + N + 2 do E.show(f) local s = snap() local d, w, g2, n2 = diff(prev, s) line[#line + 1] = string.format("%d:%.2f%s", f, d, (g2 + n2 > 0) and string.format("(-%d+%d)", g2, n2) or "") prev = s end
	o[#o + 1] = table.concat(line, " ")
end
return table.concat(o, "\n")
