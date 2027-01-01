-- Driver "recorder": turns the acting into plain data, one JSON line for each picture, and measures faults. Same data for the preview and for Studio.
-- needs mock (Vector3, CFrame). REC(list of pictures or {hook="hook2", n=..}) prints lines.
return function(Film, DT, A1, A2, ...)
	local V3, CF, ANG = Vector3.new, CFrame.new, CFrame.Angles local rad, abs, max, min = math.rad, math.abs, math.max, math.min
	local D, ST = {}, {} local fr local W = {}
	D.SCALE = setmetatable({Hero = 1, Dad = 1.16, Mayor = 1.12, Lady = .98, Baker = 1.12, Barber = 1.08, Bride = 1.04, Groom = 1.1, Painter = 1.06, Teacher = .94, Captain = 1.1}, {__index = function(_, n) return n:match("^K") and .9 or 1 + ((string.byte(n, #n) * 7) % 5) * .03 end})
	D.MAP = {}
	local FLOOR = 0
	-- which arm takes which exact hand point: decided once for a whole shot (sum over 9 pictures), so it never jumps
	local SIDE, probe = {}, nil
	local function mir(t) return t and {t[1], -(t[2] or 0), -(t[3] or 0)} end
	local function sides(name, q, inv) local key = tostring(fr.over or fr.shot) .. name if probe then local s = SIDE[key] or {R = 0, L = 0} SIDE[key] = s for _, k in {"R", "L"} do if q[k] and q[k].at then s[k] += inv:PointToObjectSpace(q[k].at).X s[k .. "n"] = true end end return false end
		local s = SIDE[key] if not s then return false end if s.Rn and s.Ln then return s.R < s.L elseif s.Rn then return s.R / 9 < .25 elseif s.Ln then return s.L / 9 > -.25 end return false end
	local function warn(k, s) fr.w[#fr.w + 1] = k .. ": " .. s end
	local function e(t) t = t or {0, 0, 0} return ANG(rad(t[1] or 0), rad(t[2] or 0), rad(t[3] or 0)) end
	local GB = {Torso = V3(2.1, 2.1, 1.1), RL = V3(1.1, 2.02, 1.30), LL = V3(1.1, 2.02, 1.30)}
	function D.begin(f, n) fr = {f = f, shot = n, over = D.over, act = {}, prop = {}, mesh = {}, rope = {}, w = {}} D.fr = fr end
	function D.scene(p, light, o) fr.place = {p, light, o or {}} FLOOR = 0 end
	function D.act(name, root, q, face, o)
		local z = D.SCALE[name] if fr.act[name] then warn("TWICE", name) end local function S(x, y, w) return CF(x * z, y * z, w * z) end local off = q.off or V3(0, 0, 0)
		if sides(name, q, root) then q = {Torso = q.Torso, Head = q.Head, off = q.off, RL = q.RL, LL = q.LL, R = q.L, L = q.R, RA = (q.R and q.LA) and mir(q.LA) or q.RA, LA = (q.L and q.RA) and mir(q.RA) or q.LA} end
		-- a hand point too far away: the person steps nearer (standing), else the hand stops at the end of the arm
		local LIM = 2.0 * z local rq = q if not probe and (q.R or q.L) then
			if off.Y > -.5 and root.Position.Y < 1 and not o.fixed then local tot = V3(0, 0, 0) for _ = 1, 4 do local mv = V3(0, 0, 0) for s, g in {R = 1, L = -1} do local w = q[s] if w then local sh = root * S(off.X, 3 + off.Y, off.Z) * e(q.Torso) * V3(g * 1.34 * z, .70 * z, 0) local d = w.at - sh local fl2 = V3(d.X, 0, d.Z) local h2 = fl2.Magnitude local rest = LIM * LIM - d.Y * d.Y local want = rest > .04 and math.sqrt(rest) or .2 if d.Magnitude > LIM and h2 > want then mv = mv + fl2.Unit * (h2 - want) end end end if mv.Magnitude < .01 then break end tot = tot + mv * .8 if tot.Magnitude > 1.6 then tot = tot.Unit * 1.6 end root = CF(tot) * (o.root0 or root) if not o.root0 then o.root0 = CF(-tot) * root end end o.root0 = nil if tot.Magnitude > .9 then warn("STEP", string.format("%s %.2f", name, tot.Magnitude)) end end end
		local tr = root * S(off.X, 3 + off.Y, off.Z) * e(q.Torso)
		local F = {Torso = tr, Head = tr * S(0, 1, 0) * e(q.Head) * S(0, .5, 0), RA = tr * S(1.5, .5, 0) * e(q.RA) * S(0, -.5, 0), LA = tr * S(-1.5, .5, 0) * e(q.LA) * S(0, -.5, 0), RL = tr * S(.5, -1, 0) * e(q.RL) * S(0, -1, 0), LL = tr * S(-.5, -1, 0) * e(q.LL) * S(0, -1, 0)}
		local fl = root.Position.Y if o.fly then fl = -999 elseif fl < .05 then fl = FLOOR end local m = 0 for n, s in GB do local c = F[n] local h = (abs(c.RightVector.Y) * s.X + abs(c.UpVector.Y) * s.Y + abs(c.LookVector.Y) * s.Z) / 2 * z m = min(m, c.Position.Y - h - fl) end if m < -.005 then local up = V3(0, -m, 0) for n, c in F do F[n] = c + up end end if o.snap then local g = 9 for _, n in {"RL", "LL", "Torso"} do local s, c = GB[n], F[n] g = min(g, c.Position.Y - (abs(c.RightVector.Y) * s.X + abs(c.UpVector.Y) * s.Y + abs(c.LookVector.Y) * s.Z) / 2 * z - fl) end if g + o.snap > 0 and g < 1.6 then for n, c in F do F[n] = c - V3(0, g + o.snap, 0) end end end
		tr = F.Torso local arm = {}
		for s, g in {R = 1, L = -1} do local a = F[s .. "A"] local own = q[s] local sh, el, wr, fd, th, k if own then sh = tr * V3(g * 1.34 * z, .70 * z, 0) wr = own.at local d = wr - sh local L = d.Magnitude if L > LIM * 1.02 then if L > LIM * 1.15 then warn("REACH", string.format("%s %s %.2f of %.2f", name, s, L, LIM)) end wr = sh + d.Unit * LIM d = wr - sh L = LIM end
				local half = max(.80 * z, L / 2 + .01) local pole = tr:VectorToWorldSpace(V3(g * .55, -1, .30)) local u = d.Unit pole = pole - u * pole:Dot(u) pole = pole.Magnitude > .01 and pole.Unit or V3(0, -1, 0) el = sh + d / 2 + pole * math.sqrt(max(0, half * half - L * L / 4)) fd, th, k = own.f.Unit, own.t or V3(0, 1, 0), own.k
			else local x = -g * .14 * z sh, el, wr = a * V3(x, .74 * z, 0), a * V3(x, 0, .06 * z), a * V3(x, -.66 * z, -.10 * z) fd, th, k = a:VectorToWorldSpace(V3(0, -1, -.06)), a:VectorToWorldSpace(V3(-g * .25, 0, -1)), "flat" end
			if wr.Y - .3 < fl then warn("HANDLOW", name .. " " .. s) end arm[s] = {sh, el, wr, fd, th, k, own and own.th or 0} end
		fr.act[name] = {F = F, arm = arm, face = face, o = o, z = z, root = root, own = {R = q.R ~= nil, L = q.L ~= nil}} fr.last = name end
	-- any ready mesh: name in assets, frame, size (1 = as made; {x, y, z} also possible), look
	function D.mesh(id, name, cf, s, o) if s == 0 then return end fr.mesh[id] = {name, cf, s or 1, o} end
	function D.clouds(d, o) fr.cloud = {d, o or {}} end
	-- ropes and lines: smooth tube through points
	function D.rope(id, p, w, look) fr.rope[id] = {p, w, look or "rope"} end
	local GS = 44.8 local function flip(v, g) return V3(v.X * g, v.Y, v.Z) end
	local SH, EL, WR = V3(-1.95, .80, -.75), V3(-3.05, -.55, -.15), V3(-3.0, -1.55, .75)
	local FIN = {{V3(-3.52, -1.72, .98), V3(-3.98, -1.72, 1.28), V3(-4.18, -2.02, 1.52)}, {V3(-3.38, -1.72, 1.35), V3(-3.62, -1.62, 1.86), V3(-3.70, -1.98, 2.18)}, {V3(-3.0, -1.70, 1.45), V3(-3.02, -1.55, 2.02), V3(-3.02, -1.95, 2.38)}, {V3(-2.62, -1.72, 1.35), V3(-2.38, -1.62, 1.86), V3(-2.28, -1.98, 2.18)}, {V3(-2.48, -1.76, 1.0), V3(-2.02, -1.74, 1.28), V3(-1.82, -2.02, 1.52)}}
	local function frame(d, p) local x = d.Unit local y = (p - x * p:Dot(x)) y = y.Magnitude > 1e-4 and y.Unit or V3(0, 1, 0) return CFrame.fromMatrix(V3(0, 0, 0), x, y, x:Cross(y)) end
	function D.giant(o) fr.giant = o local k = (o.gs or 1) * GS local root = CF(o.at) * ANG(0, rad(o.yaw or 0), 0) * ANG(rad(o.pitch or 0), 0, rad(o.side or 0)) o.root = root local L = {tex = o.pale and "gpalk" or nil}
		D.mesh("g_t", "g_torso", root, k * (1 + .06 * (o.breath or 0)), L) D.mesh("g_lg", "g_leg", root, k, L) D.mesh("g_s", o.healed and "g_spotok" or "g_spot", root, k * (1 + .06 * (o.breath or 0)), L)
		local h = o.head or {0, 0, 0} local hc = root * CF((o.hoff or V3(0, 0, 0)) * k) * CF(0, -.35 * k, -.55 * k) * ANG(rad(h[1]), rad(h[2]), rad(h[3])) * CF(0, .35 * k, .55 * k) o.hc = hc local m = math.floor((o.m or 0) * (o.kind and 2 or 5) + .5)
		D.mesh("g_h", (o.kind and "g_kind" or "g_head") .. m, hc, k, L) if o.kind then D.mesh("g_e", "g_eyesk", hc, k) else if m > 0 then D.mesh("g_th", "g_teeth" .. m, hc, k) end D.mesh("g_e", o.shut and "g_lids" or "g_eyes", hc, k, L) end
		o.wr = {} for s, g in {L = 1, R = -1} do local q = o[s] if q then local sh, el, wr = flip(SH, g), flip(EL, g), flip(WR, g) local tw = root:PointToObjectSpace(q.at) / k local d = tw - sh local a, b = (el - sh).Magnitude, (wr - el).Magnitude local mx = (a + b) * .97 local dl = d.Magnitude if dl > mx then sh = sh + d.Unit * math.min(dl - mx, .9) d = tw - sh dl = d.Magnitude end local st = math.max(1, dl / mx) if st > 1.12 then warn("GREACH", string.format("%s %.2f", s, st)) end a *= st b *= st dl = max(dl, abs(a - b) + .02)
				local u = d.Unit local x = (a * a - b * b + dl * dl) / (2 * dl) local y = math.sqrt(max(0, a * a - x * x)) local pole = q.pole or V3(-g * .9, .25, -.35) pole = pole - u * pole:Dot(u) pole = pole.Unit local e2 = sh + u * x + pole * y local rp = flip(V3(-1, .6, 0), g)
				local cu = CF(sh) * frame(e2 - sh, pole) * frame(flip(EL, g) - flip(SH, g), rp):Inverse() local cf = CF(e2) * frame(tw - e2, pole) * frame(flip(WR, g) - flip(EL, g), rp):Inverse()
				D.mesh("g_u" .. s, "g_uarm" .. s, root * CF(cu.Position * k) * (cu - cu.Position), k * st, L) D.mesh("g_f" .. s, "g_farm" .. s, root * CF(cf.Position * k) * (cf - cf.Position), k * st, L)
				local r = q.r or {0, 0, 0} local hr = CF(q.at) * (root - root.Position) * ANG(0, rad(r[2] * g), 0) * ANG(rad(r[1]), 0, rad(r[3] * g)) o.wr[s] = hr D.mesh("g_p" .. s, "g_palm" .. s, hr, k, L)
				for i, F_ in FIN do local c = type(q.c) == "table" and q.c[i] or q.c or 0 local A = c < 0 and {9 * c, 46 * c, 26 * c} or {46 * c, 52 * c, 44 * c} local p0 = flip(F_[1], g) - flip(WR, g) local d0 = flip(F_[2], g) - flip(F_[1], g) local ax = V3(d0.X, 0, d0.Z).Unit:Cross(V3(0, -1, 0)).Unit local c0 = hr * CF(p0 * k)
					for j = 1, 3 do c0 = c0 * CFrame.fromAxisAngle(ax, rad(A[j])) D.mesh("g_" .. s .. i .. j, "g_f" .. (i - 1) .. (j - 1) .. s, c0, k, L) if j < 3 then c0 = c0 * CF((flip(F_[j + 1], g) - flip(F_[j], g)) * k) end end end end end end
	function D.prop(n, cf, o) if cf or (o and o.from) then fr.prop[n] = {cf, o or {}} end end
	function D.stream(id, p, a, b, w, ph) if b > a + .001 then fr.stream[id] = {p, a, b, w, ph or 0} end end
	function D.shadow(k, p, s) fr.shadow = {k, p, s} end
	function D.headPoint(n, v) local a = fr.act[n] return a.F.Head * (v * a.z) end function D.torsoPoint(n, v) local a = fr.act[n] return a.F.Torso * (v * a.z) end function D.maskPoint(v) return fr.rc.face * v end
	function ST.aimAt(C, P, px, py, v, r) local h = math.tan(rad(v / 2)) local x, y = (px - 540) / 960 * h, (960 - py) / 960 * h local d = (P - C) local flat = math.sqrt(d.X ^ 2 + d.Z ^ 2) local f = CFrame.lookAt(C, P) for _ = 1, 4 do local q = f:PointToObjectSpace(P) local ex, ey = q.X / -q.Z - x, q.Y / -q.Z - y f = f * ANG(0, -math.atan(ex), 0) local _, yw = f:ToEulerAnglesYXZ() local pt = select(1, f:ToEulerAnglesYXZ()) f = CF(C) * ANG(0, yw, 0) * ANG(pt + math.atan(ey), 0, 0) end fr.cam = {C = C, cf = f, fov = v, roll = r or 0, P = P} end
	function ST.lookAt(C, T, v, r) ST.aimAt(C, T, 540, 960, v, r) end
	local function proj(p) local c = fr.cam local q = c.cf:PointToObjectSpace(p) if q.Z > -.3 then return nil end local h = math.tan(rad(c.fov / 2)) return 50 + 50 * (q.X / -q.Z) / (h * 9 / 16), 50 - 50 * (q.Y / -q.Z) / h, -q.Z end D.proj = proj
	local MAIN = {Hero = true, Dad = true}
	function D.done(f, n) if not fr.cam then warn("NOCAM", "") return end
		local L = {} for nm, a in fr.act do L[#L + 1] = {nm, a.F.Torso.Position, a.z} local hp = a.F.Head.Position local x, y, d = proj(hp) if x then a.sx, a.sy = x, y local hh = 1.25 * a.z / (2 * d * math.tan(rad(fr.cam.fov / 2))) * 100 if x > 2 and x < 98 and hh > 2.2 then if y - hh * .62 < 24.5 then warn("HIGH", string.format("%s top %.0f", nm, y - hh * .62)) end if y + hh / 2 > 64 and y < 100 then warn("LOWFACE", string.format("%s chin %.0f", nm, y + hh / 2)) end end if MAIN[nm] and (x < 8 or x > 92) and x > -10 and x < 110 then warn("EDGE", string.format("%s x %.0f", nm, x)) end end
			if d and d < 2.2 and x and x > -20 and x < 120 then warn("INLENS", nm) end end
		for i = 1, #L do for j = i + 1, #L do local a, b = L[i], L[j] local v = a[2] - b[2] local h = math.sqrt(v.X ^ 2 + v.Z ^ 2) if h < 1.5 and abs(v.Y) < 2.6 then warn("BODY", string.format("%s-%s %.2f", a[1], b[1], h)) end end end
	end
	-- JSON
	local function js(v) local t = typeof(v) if t == "number" then if v ~= v or abs(v) > 1e6 then return "0" end return (string.format("%.3f", v):gsub("%.?0+$", "")) elseif t == "string" then return '"' .. v .. '"' elseif t == "boolean" then return tostring(v) elseif t == "Vector3" then return "[" .. js(v.X) .. "," .. js(v.Y) .. "," .. js(v.Z) .. "]" elseif t == "CFrame" then local c = {v:GetComponents()} for i = 1, 12 do c[i] = i < 4 and js(c[i]) or (string.format("%.4f", c[i])) end return "[" .. table.concat(c, ",") .. "]" elseif t == "table" then if #v > 0 then local o = {} for i, x in v do o[i] = js(x) end return "[" .. table.concat(o, ",") .. "]" end local o = {} local ks = {} for k in v do if type(k) == "string" then ks[#ks + 1] = k end end table.sort(ks) for _, k in ks do o[#o + 1] = '"' .. k .. '":' .. js(v[k]) end return "{" .. table.concat(o, ",") .. "}" end return "null" end D.js = js
	local F = Film(D, ST, DT) for _, a in {A1, A2, ...} do a(F.E) end D.F = F local seen = {}
	function D.at(f, over) D.over = over local n = over for i, q in DT.shots do if not over and f >= q[1] and f < q[2] then n = i end end if not seen[n] then seen[n] = true local a, b = 0, 102 if not over then a, b = DT.shots[n][1], DT.shots[n][2] end probe = true for i = 0, 8 do F.at(math.floor(a + (b - 1 - a) * i / 8), over) end probe = nil end return F.at(f, over) end
	function D.emit(tag) local a = {} for n, x in fr.act do a[n] = {F = x.F, R = x.arm.R, L = x.arm.L, face = x.face, o = x.o, z = x.z, s = {x.sx or -99, x.sy or -99}} end print("@" .. js({tag = tag, f = fr.f, shot = fr.shot, cam = fr.cam, act = a, mesh = fr.mesh, rope = fr.rope, cloud = fr.cloud, place = fr.place, w = fr.w})) end
	return D
end
