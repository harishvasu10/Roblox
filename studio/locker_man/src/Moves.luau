-- The Locker Man in motion. MV[name] = {seconds, function(t) -> root, pose}. MV.at(name, t) puts him there.
local MV = {} local V3, CF, ANG = Vector3.new, CFrame.new, CFrame.Angles local rad, sin, cos, pi = math.rad, math.sin, math.cos, math.pi
local ST, LM, AR, P, mix, with
local function ss(a, b, x) x = math.clamp((x - a) / (b - a), 0, 1) return x * x * (3 - 2 * x) end MV.ss = ss
local O = CF()
function MV.init(st) ST = st LM = st.LM AR = st.Arms P = LM.POSES mix = LM.mix with = LM.with
	-- crawl: hand, far foot, other hand, other foot. A planted claw stays on its spot
	local STR, T, DUTY = 2.6, 1.25, .64
	MV.crawl = {2.5, function(t) local sp = STR / (DUTY * T) local p = table.clone(P.crawl) local ph = t / T
		local function step(at, o) local f = (ph + o) % 1 if f < DUTY then return at + V3(0, 0, STR * (f / DUTY - .5)), 1 end local u = (f - DUTY) / (1 - DUTY) local e = u * u * (3 - 2 * u) return at + V3(0, 1.25 * sin(u * pi), STR * (.5 - e)), math.max(0, 1 - 4 * u * (1 - u) * 1.6) end
		for s, o in {R = 0, L = .5} do local h = table.clone(P.crawl[s]) h.base = 24 local a, f = step(h.at, o) h.at = a h.floor = f p[s] = h end for s, o in {footR = .55, footL = .05} do local h = table.clone(P.crawl[s]) h.at = step(h.at, o) p[s] = h end
		p.chest = CF(.12 * sin(ph * 2 * pi), .10 * sin(ph * 4 * pi), 0) * P.crawl.chest * ANG(rad(2 * sin(ph * 4 * pi)), rad(5 * sin(ph * 2 * pi)), rad(4 * cos(ph * 2 * pi))) p.head = {-3 + 3 * sin(ph * 4 * pi), 14 + 8 * sin(ph * 2 * pi), 19} p.jaw = 30 + 5 * sin(ph * 4 * pi) p.t = t p.swing = 2.2 return CF(0, 0, 8 - sp * t * LM.SCALE), p end}
	MV.rise = {2.0, function(t) local k = ss(.15, 1.75, t) local p = mix(P.crawl, P.stand, k) p.t = t p.swing = 2 p.jaw = 34 - 6 * k return O, p end}
	MV.clap = {1.6, function(t) local k = ss(.55, .80, t) * (1 - ss(1.05, 1.45, t)) local a = mix(P.stand, P.clap_open, ss(0, .5, t)) local p = mix(a, P.clap_shut, k) p.t = t return O, p end}
	local function hop(h, len) return function(t) local c = ss(0, .28, t) * (1 - ss(.30, .42, t)) + ss(.36 + len, .46 + len, t) * (1 - ss(.55 + len, .85 + len, t)) local u = math.clamp((t - .40) / len, 0, 1) local p = mix(P.stand, P.crouch, math.min(1, c)) p.air = h * 4 * u * (1 - u) p.t = t p.swing = 2.5 return O, p end end
	MV.hop = {1.7, hop(2.2, .42)} MV.jump = {1.9, hop(5.5, .62)}
	MV.sit = {1.8, function(t) local p = mix(P.stand, P.sit, ss(.1, 1.5, t)) p.t = t p.swing = 1.6 return O, p end}
	MV.lean = {1.8, function(t) local p = mix(P.crawl, P.lean, ss(.1, 1.2, t)) p.jaw = 22 + 26 * ss(1.0, 1.7, t) p.t = t return O, p end}
	MV.laugh = {2.2, function(t) local p = mix(P.stand, P.laugh, ss(0, .4, t)) local a = ss(.2, .5, t) p.jaw = p.jaw + 9 * a * sin(t * 24) p.chest = p.chest * ANG(rad(2.6 * a * sin(t * 24 + 1)), 0, rad(1.5 * a * sin(t * 12))) p.door = 9 + 16 * a + 5 * a * sin(t * 24) p.t = t * 2 p.swing = 3 return O, p end}
	MV.freeze = {2.0, function(t) local p = mix(P.stand, P.point, ss(0, .7, t)) p.t = math.min(t, .8) p.swing = 1 return O, p end}
	MV.hold = {2.0, function(t) local k = ss(.2, .8, t) local p = mix(P.stand, P.knees, k) local a = k * ss(.7, 1.6, t) p.chest = p.chest * ANG(rad(1.2 * a * sin(t * 46)), 0, rad(1.6 * a * sin(t * 39))) p.jaw = 3 + 3 * a * math.abs(sin(t * 40)) p.t = t * (1 + a) p.swing = 1 + 3 * a return O, p end}
	MV.bow = {1.6, function(t) local b = with(P.stand, {chest = CF(0, 8.9, 1.2) * ANG(rad(-38), 0, rad(3)), neck = {{10, 0, 0}, {8, 0, 0}, {6, 0, 0}, {6, 0, 0}}, head = {-20, 0, 6}, jaw = 14, R = {at = V3(1.2, 7.6, -5.2), look = V3(-.9, .1, .15), palm = V3(0, .3, 1), pole = V3(1, -.3, -.4), curl = {20, 20}, base = 10, splay = .9}}) local p = mix(P.stand, b, ss(.1, .8, t) * (1 - ss(1.25, 1.6, t) * .4)) p.t = t return O, p end}
	MV.sideways = {1.6, function(t) local p = mix(P.stand, P.sideways, ss(.1, 1.0, t)) p.jaw = 6 + 40 * ss(.75, 1.25, t) p.t = t return O, p end}
	-- knocks from inside: the chest door bumps out five times
	MV.knock = {2.4, function(t) local f = (t % .46) / .46 local b = t < 2.3 and (f < .09 and 2 or f < .20 and 3 or f < .30 and 2 or f < .40 and 1 or 0) or 0 local p = with(P.box, {bulge = b, t = t, swing = .4 + b * .5, door = b * .4}) return O, p end}
	-- pulled into his own chest: black arms grab him, legs and head fold in, the locker drops and shuts
	MV.pulled = {3.2, function(t) local a = with(P.stand, {leaf = 150, door = 40, jaw = 58, swing = 3}) local p = mix(P.stand, a, ss(0, .4, t)) local f = {RL = ss(.9, 1.9, t), LL = ss(1.1, 2.0, t), head = ss(1.35, 2.35, t), L = ss(1.5, 2.5, t), R = ss(1.75, 2.75, t)} p.fold = f local d = ss(.95, 2.05, t) local y = 9.55 + (3.27 - 9.55) * d + .13 * ss(.9, 1.2, t) * (1 - ss(2.5, 2.8, t)) p.chest = CF(0, y, .2) * ANG(rad(-5 * (1 - d)), rad(8 * (1 - d)), rad(6 * (1 - d) + 5 * sin(t * 17) * ss(.9, 1.2, t) * (1 - ss(2.5, 2.8, t)))) local up = V3(0, 2.6 * (1 - d) * 0, 0)
		for s, sg in {R = 1, L = -1} do local h = table.clone(p[s]) h.at = h.at:Lerp(V3(4.6 * sg, 2.6, -5.2), ss(.5, 1.2, t)) h.look = h.look:Lerp(V3(.2 * sg, -.7, -.65), ss(.5, 1.1, t)) h.palm = h.palm:Lerp(V3(0, -.62, .75), ss(.5, 1.1, t)) h.floor = ss(.8, 1.2, t) p[s] = h end
		local sh = ss(2.72, 2.92, t) p.leaf = 150 * (1 - sh) p.door = 40 * (1 - sh) p.t = t * 2 return O, p, {k = 1 - ss(2.5, 2.8, t), target = V3(0, 0, -8.5)} end}
	-- the arms take somebody
	MV.take = {2.4, function(t) local p = with(P.crawl, {leaf = 148, door = 38, t = t, swing = 1.5}) return O, p, {k = ss(.1, 1.3, t), wrap = ss(1.0, 1.9, t), target = V3(-1.5, 0, -17)} end}
end
function MV.at(name, t) local m = MV[name] local r, p, a = m[2](t) LM.pose(r, p) if AR then if a and a.k > .01 then for i = 1, 6 do AR.go(i, math.clamp(a.k * 1.12 - (i % 3) * .06, 0, 1), t, a.target, a.wrap) end else AR.hide() end end return r, p, a end
-- walk through a move in small steps and look for trouble: claws or feet under the floor, sudden jumps of a joint
function MV.check(name) local m = MV[name] local out = {} local prev, worst, wn, lowest, ln = nil, 0, "", 9, "" AR.LOW = 9 local n = math.floor(m[1] * 60)
	for i = 0, n do local t = i / 60 local r, p = MV.at(name, t) for b, c in LM.F do if prev and prev[b] and not (p.fold and i > 0) then local d = (c.Position - prev[b]).Magnitude if d > worst then worst = d wn = b .. string.format("@%.2f", t) end end end prev = {} for b, c in LM.F do prev[b] = c.Position end
		if not p.fold then for _, s in LM.INFO do local v = tonumber(s:match("(%-?[%d%.]+)$")) if v < lowest then lowest = v ln = s .. string.format("@%.2f", t) end end end
		for _, q in workspace.LockerMan:GetChildren() do if q:IsA("BasePart") and q.Transparency < 1 and q.Position.Y > -300 and (q.Name == "lock" or q.Name == "body" or q.Name == "hips" or q.Name == "fore" or q.Name == "shin") then local c, z = q.CFrame, q.Size / 2 local y = c.Position.Y - math.abs(c.RightVector.Y) * z.X - math.abs(c.UpVector.Y) * z.Y - math.abs(c.LookVector.Y) * z.Z if y < -.12 and (not out[q.Name] or y < out[q.Name]) then out[q.Name] = y end end end end
	local s = "" for k, v in out do s ..= string.format(" %s %.2f under", k, v) end return string.format("%s: fastest joint %.2f studs/frame (%s), lowest claw or foot %.2f (%s), floor arms %.2f%s", name, worst, wn, lowest, ln, AR.LOW, s) end
return MV
