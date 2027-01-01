-- (*16*) Tilt: the three starting hooks, pictures 0..104 each. S.hA(f) = clips 1-3 as they are, S.hB(f) = the town tips, S.hC(f) = straight at the mouth. Load AFTER TiltClipsC.
return function(S, E)
	local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos, abs, clamp = math.rad, math.sin, math.cos, math.abs, math.clamp
	local A, T, U, DT, X, KT = E.A, E.T, E.U, E.DT, E.X, E.KT local ss, key, lin, acc = A.ss, A.key, A.lin, A.acc local M = Enum.Material local W, RT, cart, flo, soft = U.W, U.RT, U.cart, U.flo, U.soft
	local a1, a2, a3 = S.c1, S.c2, S.c3 S.hA = function(f) (f < 29 and a1 or f < 68 and a2 or a3)(f) end
	local function hook(id, n, ang, fn) DT.shots[n] = {0, 105, move = "wide_drift", sizeMul = 1, mirror = false, c = {1, 3}} local t0, s0 = {}, {} for c = 1, 3 do t0[c], s0[c] = X.T["c" .. c], X.shotOf[c] end U.street(n, ang, fn) S[id] = S.c1 S.c1, S.c2, S.c3 = a1, a2, a3 for c = 1, 3 do X.T["c" .. c], X.shotOf[c] = t0[c], s0[c] end end
	-- camera on a circle round p: yaw 0 = from the low end (-Z), 90 = from the left houses, 180 = from the hill; V = studs that fit in the picture height, all measured on the tipped road
	local function orb(p, yaw, el, V, fov, px, py) local d = V / (2 * math.tan(rad(fov) / 2)) local a, e = rad(yaw), rad(el) local c = p + T.R() * (V3(-sin(a) * cos(e), sin(e), -cos(a) * cos(e)) * d) E.look(c, p, fov, px, py) return c end
	------------------------------------------------ B: the town tips from 18 to 45 degrees
	hook("hB", 91, 45, function(f, u, t) T.notree = true local a = 18 + 27 * ss(-12, 40, f) + 1.6 * sin((f - 40) * .3) * ss(36, 44, f) * math.exp(-math.max(0, f - 40) * .07) E.ang = a T.side(-1, true) T.tilt(a)
		flo{t = t, open = f < 90 and .82 + .18 * ss(0, 16, f) or f < 100 and 1 - ss(88, 97, f) or 0, tongue = .4 + .4 * ss(50, 80, f) - .5 * ss(88, 96, f)}
		local roll = {{"s6", "binB", 4, 104, -8, 58}, {"s1", "sofa", 9.5, 104, -4, 60}, {"s5", "tub", 2, 132, 24, 88}, {"s3", "binA", 6, 134, 26, 92}, {"s4", "bikeA", -3, 122, 34, 92}} for i, r in roll do local k = acc(r[5], r[6], f) local z = r[4] - (r[4] - 8) * k if z > 9 then cart(r[1], r[2], r[3], z, i * 31 + 150 * k, .25 * abs(sin(t * 9 + i)) * math.min(1, k * 9)) end end
		for i = 1, 3 do local k = acc(6 + i * 7, 74 + i * 5, f) if k < 1 then cart("g" .. i, "gnome" .. i % 3, 11.5 - i * 1.7, 98 + i * 5 - 98 * k, 180) end end
		local g = U.lampgrip(13, 8.4, .5) local sw = 16 * sin(t * 3.1 + .3) * math.exp(-t * .35) local lift = ss(2, 26, f) local q = {Head = {16 - 34 * ss(70, 82, f) * 0 - 30 * ss(30, 42, f) + 40 * ss(72, 84, f), 0, 0}, RL = {(8 + 20 * lift) * sin(t * 8), 0, 6 + 5 * lift}, LL = {-(8 + 20 * lift) * sin(t * 8 + .5), 0, -6 - 5 * lift}}
		q.R = {g - V3(0, 1.0, 0) + V3(-.12, 0, -.1), V3(.25, .9, .2), V3(0, .2, 1), "fist", soft = true}
		local face = key(f, {{0, 208}, {40, 200}, {104, 190}}) A.hang("Hero", "L", g, ANG(0, rad(face), 0) * ANG(rad(sw * .5), 0, rad(sw)), q, f < 34 and "panic_yell" or f < 86 and "scared" or "gulp") soft("h", g - V3(0, 3, 0), 1.1)
		local yaw = key(f, {{0, 104, A.lin}, {105, 190, A.lin}}) local e = 1 - (1 - clamp(f / 105, 0, 1)) ^ 3 orb(g - V3(1.6, 3.6, 0), 194.5 - 7.5 * e, -2 - 7 * e, 29 - 8 * e, 58, 540, 880) end)
	------------------------------------------------ C: looking out of the mouth, he comes sliding towards us
	local E_ = E.ownpart local TOOTH, PET = C3(255, 224, 162), C3(86, 12, 46) for i = 1, 14 do E_("fang" .. i, V3(.34, 1.25, .34), CF(), TOOTH, M.SmoothPlastic, {Shape = Enum.PartType.Ball, CastShadow = false}) end
	for i = 1, 14 do local p = KT.ell(workspace.TiltOwn, V3(.36, 1.5, .36), CF(0, -900, 0), TOOTH, nil, {CastShadow = false}) E.fangs = E.fangs or {} E.fangs[i] = p end E.lips = {} for i = 1, 2 do E.lips[i] = KT.ell(workspace.TiltOwn, V3(5.6, 1.5, .7), CF(0, -900, 0), PET, nil, {CastShadow = false}) end
	local HID = CF(0, -900, 0) local function jaws(open) local c = E.ST.cf if not c then return end c = CFrame.lookAt(c.Position, c.Position + c.LookVector, V3(0, 1, 0)) local fov = rad(50) local h = math.tan(fov / 2) * 3.2 for i = 1, 2 do local s = i == 1 and 1 or -1 E.lips[i].CFrame = c * CF(0, s * (h * (.30 + .66 * open) + .55), -3.2) end for i = 1, 14 do local s = i <= 7 and 1 or -1 local j = (i - 1) % 7 - 3 E.fangs[i].CFrame = c * CF(j * .36 + (s < 0 and .18 or 0), s * (h * (.30 + .66 * open) + .05 - .02 * j * j), -3.1) * ANG(0, 0, rad(j * 3 * s)) end end
	------------------------------------------------ B first part: from far, the giant tips the whole town over into its open flower; then the boy on the lamp post
	local CUT = 58 local near = S.hB
	hook("hBfar", 93, 55, function(f, u, t) local ang = 27 + 28 * ss(-6, 44, f) + 1.8 * sin((f - 44) * .6) * ss(42, 46, f) * math.exp(-math.max(0, f - 44) * .07) E.ang = ang T.tilt(ang) flo{t = t, open = 1, tongue = .5 + .4 * abs(sin(t * 3)), gripAll = {1, 1}, turn = 38} local e = 1 - (1 - clamp(f / 60, 0, 1)) ^ 2.4 E.farcam = {rad(-34 + 30 * e), 1.42 - .24 * e} E.farfn(ang, f, .3 + .4 * e, t) E.farcam = nil end)
	S.hB = function(f) if f < CUT then S.hBfar(f) else if E.skyset then E.skyset(V3(0, 0, 0)) end near(f) end end
	local base = S.hB for _, k in {"hA", "hB"} do local h = S[k] S[k] = function(f) for _, p in E.fangs do p.CFrame = HID end for _, p in E.lips do p.CFrame = HID end h(f) end end
	-- earth heaped over the end of the giant's near arm (only seen from the side, clip 3)
	local MO = {{V3(16, 15, 13), V3(-24.5, -5, -8.5)}, {V3(14, 9, 12), V3(-31, -6.5, -6)}, {V3(13, 9, 11), V3(-18, -6.5, -15)}, {V3(10, 6, 9), V3(-30, -7, -14)}} for _, q in MO do q[3] = KT.ell(workspace.TiltOwn, q[1], CF(0, -900, 0), C3(66, 74, 66), M.Ground) end
	E.mounds = function(on) for i, q in MO do local c = on and CF(q[2]) * ANG(.1 * i, i, .08) or HID if q[3].CFrame ~= c then q[3].CFrame = c end end end
	E.nojaws = function() E.mounds(false) for _, p in E.fangs do p.CFrame = HID end for _, p in E.lips do p.CFrame = HID end end
	hook("hC", 92, 45, function(f, u, t) flo{hide = true, open = 0, up = -60} E.ang = 45 local gz = 6 * 5.6 local g = U.lampgrip(6, 7.6, .5) local hit = 44
		local z = key(f, {{0, 66, A.lin}, {hit, gz + 7.6, A.lin}}) local x = 6 + 9.2 * ss(0, 40, f) local face = f < 40 and "panic_yell" or f < 62 and "straining" or f < 88 and "scared" or "gulp" local at
		-- he slides on his seat, leaning back, then his right hand catches the post and he swings upright
		local z0 = E.C.who.Hero.z local function slide(zz) return RT(x, .72 * z0, zz, 7 * sin(t * 5) * (1 - ss(30, hit, f))) * ANG(rad(46), 0, 0) * CF(0, -2.0 * z0, 0) end local k = ss(hit - 6, hit + 12, f) local sw = 24 * sin((f - hit) * .17) * math.exp(-math.max(0, f - hit) * .03) * ss(hit, hit + 8, f)
		local q = {Head = {-14 * (1 - k) + 2 - 24 * ss(82, 92, f), 6 * sin(t * 8) * (1 - k), 0}, RL = {(50 + 14 * sin(t * 11)) * (1 - k) + 20 * k * sin(t * 8), 0, 9}, LL = {(46 - 14 * sin(t * 11)) * (1 - k) - 20 * k * sin(t * 8 + .5), 0, -9}, LA = {(120 + 30 * sin(t * 12)) * (1 - k) + k * (90 + 40 * sin(t * 7)), 0, -40 - 20 * k}, RA = {130 - 30 * sin(t * 12), 0, 40}, fly = true}
		local turn = ANG(0, rad(8), 0) * ANG(rad(-4), 0, rad(sw)) local F = A.frame("Hero", turn, q) local root = turn + (g - turn.UpVector * 1.93 * z0 - F.Torso * V3(1.30 * z0, .70 * z0, 0)) root = slide(z):Lerp(root, k)
		if f > hit - 8 then local r = ss(hit - 8, hit - 1, f) local Fr = A.frame("Hero", root, q) local free = Fr.Torso * V3(1.8 * z0, 1.8 * z0, -.9 * z0) q.R = {free:Lerp(g, r), root.UpVector, V3(0, 0, -1), r > .8 and "fist" or "flat", soft = true} end
		local Fr = A.pose("Hero", root, q, face) at = Fr.Torso * V3(0, -.2, 0)
		soft("h", at, 1.2, nil, V3(-4, 6, -9)) local zs = key(f, {{0, 74, A.lin}, {46, 44, A.lin}, {86, -2, A.lin}}) if f < 84 then cart("s1", "sofa", -5.5, zs, 90 + 26 * sin(t * 3), .3 * abs(sin(t * 9))) end cart("s3", "binA", 1.5, 112 - 88 * lin(0, 96, f), 60 * t) cart("s5", "tub", -9, 128 - 92 * lin(0, 104, f), 40 * t) cart("s2", "car", -4, 160 - 78 * lin(0, 104, f), 180 + 8 * sin(t * 3))
		local cz = key(f, {{0, 37, A.lin}, {104, 9}}) cz = 40 - 31 * ss(-24, 84, f) local cx = 5 + 5 * ss(-20, 90, f) local c = W(cx, 10.5 - 2.5 * ss(0, 60, f), cz) E.look(c, at, 50, 540, 860) do local e = E.ST.cf soft("j", e * V3(0, 0, -.6), 1.0, C3(255, 226, 190), -e.LookVector * 4 + V3(0, 1, 0)) end jaws(1 - .92 * acc(84, 95, f)) end)
	-- every other clip: the jaws are away
	for c = 1, 134 do local h = S["c" .. c] if h then S["c" .. c] = function(f) E.nojaws() if c ~= 115 and c ~= 116 and c ~= 87 and c ~= 88 and E.skyset then E.skyset(V3(0, 0, 0)) end h(f) end end end
end
