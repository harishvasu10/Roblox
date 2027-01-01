-- hooks 2 "the hand over the street" and 3 "the rope": only pictures 0 to 138 differ. Clip 4 joins as it is
return function(E)
	local D, ST, M, S, F, V3, CF, ANG, ss, lin, lerp, out, bump, pop, r, P, c, A, run, walk, idle, sit, with, shiver, cam, look, path, G, GS, yawCF, PANIC = E.D, E.ST, E.M, E.S, E.F, E.V3, E.CF, E.ANG, E.ss, E.lin, E.lerp, E.out, E.bump, E.pop, E.r, E.P, E.c, E.A, E.run, E.walk, E.idle, E.sit, E.with, E.shiver, E.cam, E.look, E.path, E.G, E.GS, E.yawCF, E.PANIC
	local sin, cos, pi, abs, clamp, rad = math.sin, math.cos, math.pi, math.abs, math.clamp, math.rad local UP, DN = V3(0, 1, 0), V3(0, -1, 0) local ship, rope, crowd, PL = E.ship, E.rope, E.crowd, E.PL
	-- hook 2: his open hand comes down over the main street, our boy runs out from under it, the face screams behind
	S.hook2 = function(f, u, a, b) D.scene("ship", "sunset") local t = f / 30
		local m = ss(t, 1.7, 2.25) * (1 - .3 * ss(t, 3.8, 4.4)) local snap = ss(t, 3.5, 3.75) local gone = 60 * ss(t, 3.6, 4.7) local dn = ss(t, -.3, 1.3) local gr = ss(t, .75, 1.35)
		ship(f, {k = lerp(.62, 1, snap), full = lerp(.5, 1.15, pop(t, 3.5, .5)), k2 = lerp(.6, 1, snap)})
		local gz = -92 - gone local w = V3(lerp(26, 17, dn) + 26 * ss(t, 1.4, 2.4) + .5 * sin(f * 1.9) * m, lerp(44, 21, dn) - 6 * ss(t, 1.5, 2.6), lerp(-20, 6, dn) + 8 * ss(t, 1.5, 2.8) - gone)
		G({gs = .5, at = V3(-4, 32, gz + 40), yaw = 0, pitch = 6, head = {lerp(12, -2, m), 0, 3 * sin(t * 2)}, m = m, breath = m * .5, R = {at = w, r = {lerp(10, 24, gr), 0, 0}, c = lerp(-.1, .8, gr)}, L = {at = V3(-56, 12, gz + 92), r = {-16, 0, 0}, c = .2}})
		local z = 46 + 21 * t - 1.6 * math.max(0, t - 2) ^ 2 local ph = 11.5 * t local lb = ss(t, 1.4, 1.7) * (1 - ss(t, 2.4, 2.8)) local w3 = ss(t, 3.5, 3.8)
		local q = run(ph, 1, 13) q.Head = {6, 56 * lb, 0} q.RA = {lerp(q.RA[1], 155, w3), 0, 12} q.LA = {lerp(q.LA[1], 155, w3), 0, -12}
		A("Hero", 0, 0, z, 180, q, t < 1.4 and "startled" or t < 2.6 and "scared" or t < 3.5 and "yell" or "joy", {wind = 1})
		for i, x in {-8.4, 8.2, -13.2, 12.8, -5.6, 6.2} do local q2 = run(ph * (.94 + .1 * r(i, 1)) + i * 1.9, 1, 10 + 6 * r(i, 4)) if i % 3 == 0 then q2.RA = {155, 0, 10} q2.LA = {150, 0, -10} end A("M" .. i, x, 0, z - 5.5 - 6 * r(i, 6) - (i > 4 and 6.5 or 0), 180, q2, PANIC[i % 6 + 1], {wind = 1}) end
		path(ss(t, -.4, 4.9), {{0, V3(-9, 4.2, 74), V3(0, 7.0, 46), 56}, {.35, V3(-7, 4.4, 100), V3(0, 7.2, 74), 54}, {.7, V3(3, 4.8, 138), V3(0, 7.6, 108), 50}, {1, V3(6, 5.0, 156), V3(0, 7.6, 126), 48}}) end
	-- hook 3: our boy hangs on the tight sock rope behind the flying town and pulls himself in, the open hand behind him
	S.hook3 = function(f, u, a, b) D.scene("ship", "sunset") local t = f / 30
		local m = ss(t, 1.7, 2.25) * (1 - .3 * ss(t, 3.8, 4.4)) local snap = ss(t, 3.5, 3.75) local gone = 60 * ss(t, 3.6, 4.7)
		ship(f, {k = lerp(.62, 1, snap), full = lerp(.5, 1.15, pop(t, 3.5, .5)), k2 = lerp(.6, 1, snap)})
		local gz = -176 - gone G({at = V3(0, 34, gz), yaw = 0, pitch = 5, head = {lerp(8, -2, m), 0, 3 * sin(t * 2)}, m = m, breath = m * .5, R = {at = V3(lerp(94, 88, m) + .8 * sin(f * 1.7) * m, lerp(-14, 6, m), gz - 14 + lerp(100, 116, ss(t, -.2, 2.6))), r = {-8, 0, 0}, c = lerp(.02, .7, ss(t, 3.2, 3.7))}, L = {at = V3(-96, 10, gz + 92), r = {-16, 0, 0}, c = .2}})
		local to = V3(10, -34, -190) local hum = .05 + .3 * m local p = rope(f, to, 3, {n = 30, hum = hum, socks = 0})
		local function on(k) local j = clamp(k, 0, .999) * 30 local i = math.floor(j) return p[i + 1]:Lerp(p[i + 2], j - i) end
		local over = ss(t, 3.3, 3.8) local k = lerp(.185, .055, clamp(t / 3.4, 0, 1)) + .008 * sin(t * 9) local h1, h2 = on(k), on(k + .004 + .003 * sin(t * 9))
		for i = 1, 8 do local ks = .03 + i * .034 local tr = (i * .42 - .3) local fl = i < 6 and math.max(0, t - tr) or 0 local v = on(ks) + V3(0, -.5, 0) if ks > k + .03 or ks < k - .012 then D.mesh("sk" .. i, "sockpin" .. ({1, 3, 2, 5, 4, 6, 7, 8})[i], CF(v) * ANG(0, pi / 2, 0) * ANG(0, 0, rad(7 * sin(f * .3 + i * 1.7) - 16)), 1) end end
		local tilt = lerp(-28, 0, over) local fr = ANG(0, pi, 0) * ANG(rad(tilt), 0, 8 * pi / 180 * sin(t * 4.5) * (1 - over)) local up = fr.UpVector
		local hang = h1:Lerp(h2, .5) - V3(0, 1.5, 0) - up * 4.2 local pos = hang:Lerp(V3(-3, 0, 12 + 4 * ss(t, 3.8, 4.6)), over) + V3(0, 5.0 * bump(over, .1, .9), 0)
		local ki = 26 * sin(t * 9) * (1 - over) local lb = ss(t, 1.4, 1.7) * (1 - ss(t, 2.5, 2.9))
		D.act("Hero", CF(pos) * fr, {R = over < .03 and {at = h1 + V3(.1, 0, 0), f = V3(-.6, .6, .3), t = UP, k = "fist"} or nil, L = over < .03 and {at = h2 + V3(-.1, 0, 0), f = V3(.6, .6, .3), t = UP, k = "fist"} or nil, RA = {150, 0, 14}, LA = {150, 0, -14}, RL = {ki, 0, 7}, LL = {-ki, 0, -7}, Head = {lerp(30, 0, over), 60 * lb, 0}}, t < 1.4 and "strain" or t < 2.6 and "scared" or t < 3.7 and "yell" or "joy", {fixed = true, wind = 1, fly = over < .97})
		path(ss(t, -.4, 4.9), {{0, V3(-11, 1.5, -8), V3(2.4, -5.0, -34), 56}, {.35, V3(-9.5, 6.4, -1), V3(1.6, -2.6, -26), 54}, {.7, V3(-8, 11, 13), V3(-1, 2.6, -13), 52}, {1, V3(-6, 8, 38), V3(-3, 4.4, 8), 50}}) end
end
