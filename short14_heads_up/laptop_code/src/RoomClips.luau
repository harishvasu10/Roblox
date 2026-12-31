-- Clips in the three small rooms: 39 (living room), 40 (the hero's bedroom), 73-74 and 75-76 (Sam's bedroom). return function(S, E). E.R = Rooms14. S.RoomX.T = first and last picture of every shot.
return function(S, E)
	local ST, KT, RM, C, GR, P, CO, R = E.ST, E.KT, E.RM, E.C, E.GR, E.P, E.CO, E.R local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos, pi, clamp = math.rad, math.sin, math.cos, math.pi, math.clamp
	local X = {T = {c39 = {1204, 1246}, c40 = {1246, 1287}, c73 = {2427, 2499}, c75 = {2499, 2565}}} S.RoomX = X
	local function ss(x, a, b) local k = clamp((x - a) / (b - a), 0, 1) return k * k * (3 - 2 * k) end local function lerp(a, b, k) return a + (b - a) * k end local function out(x, a, b, n) local k = clamp((x - a) / (b - a), 0, 1) return 1 - (1 - k) ^ (n or 3) end
	local ALL = {} for n in C.who do ALL[#ALL + 1] = n end local function only(L) for _, n in ALL do if not L[n] then C.hide(n) end end C.mitt("X") end
	local function begin(room, f, light) if RM.G.Parent then RM.G.Parent = nil end if P then P.show(false) end if CO then CO.hide() end GR.hide() if E.O then E.O.show(false) end if S.SamX then S.SamX.cube(nil) S.SamX.fly(nil) end ST.lampsBegin() R.use(room, f, light) end
	local function look(T, az, el, D, fov, px, py, roll) local a, e = rad(az), rad(el) ST.aimAt(T + V3(-sin(a) * cos(e), sin(e), -cos(a) * cos(e)) * D, T, px or 540, py or 640, fov, roll or 0) end
	local function arm(r, hp, ep, fd, td, kind) return {r * hp, r * ep, r:VectorToWorldSpace(fd), r:VectorToWorldSpace(td), kind or "flat"} end
	------------------------------------------------ 39: "And me? I peek at presents." two hands and his hair behind the present, he lifts a corner of the paper, looks in with one eye, the box barks
	function S.c39(f, u, a, b) begin("live", f) local bark = f >= 1236 and math.exp(-(f - 1236) * .22) or 0 local up = ss(f, 1216, 1225) local jump = out(f, 1236, 1240, 2) local op = 62 * ss(f, 1223, 1230) * (1 - .55 * jump) + 14 * bark * sin(f * 2.4)
		local gc = CF(-.5, 3.33 + .16 * bark * math.abs(sin(f * 1.7)), 12.1) * ANG(0, 0, rad(2.4 * bark * sin(f * 2.1))) R.gift(gc, op)
		local r = CF(-.5, lerp(.55, 2.25, up) - .10 * jump, 14.75 + .55 * jump) only{Hero = 1} local g = CF(-.5, 3.33, 12.1)
		local RH, LH = g * V3(1.25, 2.86, 1.05), g * V3(-1.25, 2.86, 1.05) RH = RH:Lerp(g * V3(1.35, 2.92, .9), up) local pull = ss(f, 1219, 1224) LH = LH:Lerp(g * V3(-1.35, 3.0 + .35 * ss(f, 1224, 1230), -.05), pull * (1 - jump)) if jump > 0 then RH = RH:Lerp(r * V3(1.7, 4.6, -.9), jump) LH = LH:Lerp(r * V3(-1.7, 4.6, -.9), jump) end
		local function own(H, s) return {H, (r * V3(s * 1.7, 2.9, -.35)):Lerp(r * V3(s * 1.95, 3.6, -.2), jump), jump > .5 and V3(0, 1, -.2) or V3(0, -.25, -1), V3(-s, 0, 0), "flat"} end
		C.stand("Hero", r, {Torso = {-10 - 4 * up + 20 * jump, 0, 0}, Head = {-14 + 20 * up + 2 * jump, 6 * sin(f * .16) * (1 - up) - 16 * up * (1 - jump), 7 * up * (1 - jump)}, ownR = own(RH, 1), ownL = own(LH, -1)}, f < 1222 and "nervgrin" or f < 1236 and "oneeye" or "startled") C.flush()
		look(V3(-.5, 6.2, 13.2), lerp(-24, -3, out(u, 0, .75, 2)), lerp(11, 16, u), lerp(19.5, 17.5, ss(u, 0, 1)), 36, 540, 740) end
	------------------------------------------------ 40: "I even sleep with one eye open." blanket up to the chin, one eye follows the moth
	function S.c40(f, u, a, b) begin("hero", f) only{Hero = 1} local br = .03 * sin(f * .21) local r = CF(2.2, 3.36 + br, 16.75) * ANG(rad(88), 0, 0) local k = ss(f, 1250, 1284) local m = V3(lerp(6.4, -1.6, k), 5.9 + .5 * sin(f * .19) + .9 * sin(k * pi), 19.6 + .5 * sin(f * .13))
		C.stand("Hero", r, {Torso = {-15, 0, 0}, Head = {-36, 0, lerp(3, -3, k)}, ownR = {V3(2.95, 3.45, 17.6), V3(3.45, 3.3, 18.7), V3(-.3, 0, -1), V3(-1, 0, 0), "flat"}, ownL = {V3(1.45, 3.45, 17.6), V3(.95, 3.3, 18.7), V3(.3, 0, -1), V3(1, 0, 0), "flat"}}, f < 1263 and "blink" or "oneeye") C.flush()
		local m2 = V3(lerp(6.4, -1.6, ss(f + 1, 1250, 1284)), 5.9 + .5 * sin((f + 1) * .19) + .9 * sin(ss(f + 1, 1250, 1284) * pi), 19.6 + .5 * sin((f + 1) * .13)) R.moth(CFrame.lookAt(m, m + (m2 - m) + V3(-.02, 0, 0)), f * 1.9) look(V3(2.2, 4.4, 21.2), lerp(-20, -10, u), lerp(37, 34, u), lerp(16.5, 12.8, ss(u, 0, 1)), 38, 540, 700) end
	------------------------------------------------ 73-76: Sam's bedroom. bags: hero x 1.3, Sam x -3.5, feet towards the camera, clock on a crate between them
	local HX, SX, BZ = .6, -3.1, 14.6 local FL = .13 local CLK = CF(-1.3, 1.63, 20.2)
	local function sit(name, x, q, face) local r = CF(x, FL + .12, BZ) q.off = V3(0, -1.5, 0) q.RL = q.RL or {90, 0, 0} q.LL = q.LL or {90, 0, 0} C.stand(name, r, q, face) return r end
	local function bags(sx) R.own.bagA(CF(HX, FL, BZ - 1.12)) R.own.bagB(CF(SX, FL, BZ + (sx or -1.12))) R.own.pillow1(CF(HX, FL, BZ + 2.4)) R.own.pillow2(CF(SX, FL, BZ + 2.4)) end
	-- the torch like a sword: both fists on it, straight up in front of him
	local function sword(r, t, lift) local p = r * V3(1.42, 2.75 + lift, -1.15) local c = CF(p) * ANG(rad(-6), 0, rad(-14 + 3 * sin(t))) R.own.torch(c * CF(0, .55, 0)) local up = c.YVector return {c * V3(.02, .18, .36), r * V3(2.0, 1.75, -.35), V3(-.1, 0, -1), up, "fist"}, {c * V3(-.38, -.36, .10), r * V3(-1.05, 1.45, -1.05), V3(1, 0, -.35), up, "fist"}, c end
	function S.c73(f, u, a, b) begin("sam", f) only{Hero = 1, SamP = 1} bags() R.clock(CLK, 21 * 60 + 14)
		local y = ss(f, 2430, 2440) * (1 - ss(f, 2455, 2463)) local tir = ss(f, 2458, 2474) local up = ss(f, 2458, 2468) local r = CF(HX, FL + .12, BZ)
		local oR, oL, tc = sword(r, f * .5, lerp(-.75, 0, up)) sit("Hero", HX, {Torso = {lerp(2, 0, up), 0, 0}, Head = {lerp(-6, 0, up), lerp(-20, 0, up) + 1.2 * sin(f * 1.7) * up, 0}, ownR = oR, ownL = oL}, f < 2460 and "curious" or "startled")
		local s = CF(SX, FL + .12, BZ) sit("SamP", SX, {Torso = {lerp(4, 9, y) - 9 * tir, 0, 0}, Head = {16 * y - 24 * tir, 8, 6 * tir}, ownR = arm(s, V3(.35, lerp(1.2, 3.0, y), lerp(-.95, -1.02, y)), V3(1.6, lerp(1.0, 1.9, y), -.6), V3(-1, lerp(-.1, .35, y), 0), V3(0, 1, 0)), LA = {lerp(18, 158, y), 0, -8 - 10 * y}}, y > .25 and "yell" or "blink") C.flush()
		if up > .1 then ST.spot("torch", tc * V3(0, 1.6, 0), tc * V3(0, 9, 0), C3(255, 236, 196), 1.6 * up, 26, 50) end
		local k = out(u, 0, .9, 2.4) look(V3(lerp(-1.1, HX + .15, k), 3.1, BZ), lerp(-20, 5, k), lerp(18, 10, k), lerp(20, 14.5, k), 38, 540, lerp(760, 720, k)) end
	-- the camera waits. Friday, morning light, Saturday: other pyjamas. The clock runs, he sits like a statue
	function S.c75(f, u, a, b) local d = f >= 2524 and f < 2537 local sat = f >= 2530 begin("sam", f, d and "dawn" or nil) local w = sat and "SamQ" or "SamP" only{Hero = 1, [w] = 1} bags(1.15)
		local t = not sat and lerp(22 * 60 + 5, 30 * 60 + 40, (f - 2499) / 31) or lerp(21 * 60 + 30, 30 * 60 + 20, (f - 2530) / 35) R.clock(CF(-2.25, 1.63, 20.2) * ANG(0, rad(-6), 0), t)
		local r = CF(HX, FL + .12, BZ) local lean = sat and 5 * ss(f, 2538, 2562) or 0 local oR, oL, tc = sword(r, 0, sat and -.35 * ss(f, 2538, 2558) or 0) sit("Hero", HX, {Torso = {0, 0, lean}, Head = {0, 0, lean * 1.6}, ownR = oR, ownL = oL}, sat and "scared" or "startled")
		-- Sam asleep on his back, one arm over the bag; he turns over with the whole bag
		local ro = sat and lerp(-16, 12, ss(f, 2543, 2553)) or lerp(14, -16, ss(f, 2509, 2519)) local c = CF(SX, FL + .02 + .012 * math.abs(ro), BZ) * ANG(0, 0, rad(ro)) R.own.bagB(c * CF(0, 0, 1.15)) local s = c * CF(0, .80, -2.4) * ANG(rad(90), 0, 0)
		local function ow(g, h, e) return {c * h, c * e, c:VectorToWorldSpace(V3(-g, 0, -.5)), c:VectorToWorldSpace(V3(0, 0, 1)), "flat"} end C.stand(w, s, {Torso = {-12, 0, 0}, Head = {-40, sat and 18 or -14, 0}, ownR = ow(1, V3(.55, 2.10, .55), V3(1.75, 1.75, 1.5)), ownL = ow(-1, V3(-.45, 2.12, .15), V3(-1.75, 1.75, 1.4))}, "blink") C.flush()
		look(V3(HX, 3.1, BZ), -1 + 1.5 * u, 17, 21.4 - .7 * u, 38, 465, 730) end
end
