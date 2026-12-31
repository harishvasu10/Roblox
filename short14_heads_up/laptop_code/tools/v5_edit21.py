"""answer to the small copy: nine repairs. One time only."""
T = "SHORT14_FOLDER\\tools\\"
def rd(n): return open(T + n, encoding="utf-8-sig").read()
def wr(n, t): open(T + n, "w", encoding="utf-8", newline="").write(t)
def rep(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:90]); return t.replace(a, b)
f = rd("v5_fix.py").rstrip() + r'''
    # ---- 28 Dec evening: nine repairs after the small copy
    KN = 'do local K1 = {} function K1.j(s, x) return V3((r1(x) - .5) * s, (r1(x + 9) - .5) * s * .4, (r1(x + 5) - .5) * s) end for i = 1, 14 do local s, q = .020 + r1(i) * .022, bt + V3((r1(i * 3) - .5) * 1.2, .325, (r1(i * 5) - .5) * .9) for k = 1, 4 do local z = i * 7 + k * 13 P(V3(s * (.9 + .7 * r1(z)), s * (.6 + .5 * r1(z + 2)), s * (.8 + .6 * r1(z + 4))), CF(q + K1.j(s * 1.5, z)) * ANG(r1(z + 1) * 3, r1(z + 3) * 3, r1(z + 6) * 3), C3(240, 212, 158):Lerp(C3(186, 126, 74), r1(z + 8) * .85), M.Sand) end end end'
    e("Places12", "for i = 1, 14 do Ba(.025 + r1(i) * .03, bt + V3((r1(i * 3) - .5) * 1.2, .34, (r1(i * 5) - .5) * .9), C3(236, 206, 150)) end", KN)
    e("Places12", "wall(V3(5.5, 6, .7), CF(8.45, 13, 14))", "wall(V3(5.5, 5.6, .7), CF(8.45, 13.2, 14))")
    HALL = 'do local g1 = #G:GetChildren() local WP, WQ = C3(186, 158, 138), C3(168, 136, 118) P(V3(14.4, 11.6, .3), CF(8.5, 5.8, 21.55), WP) for i = 0, 11 do Sh(V3(.55, 10.2, .04), CF(2.2 + i * 1.15, 6.2, 21.38), WQ) end for _, s in {-1, 1} do P(V3(.3, 11.6, 7.2), CF(8.5 + s * 7.05, 5.8, 17.95), WP) P(V3(.16, .9, 7.0), CF(8.5 + s * 6.82, .45, 17.9), W) end P(V3(14.2, .9, .16), CF(8.5, .45, 21.32), W) P(V3(14.2, .22, .20), CF(8.5, .98, 21.30), W) P(V3(14.4, .3, 7.4), CF(8.5, 11.7, 18.0), C3(226, 220, 210)) for i = 0, 6 do Sh(V3(14.0, .04, 1.0), CF(8.5, -.03, 14.9 + i * 1.04), C3(150, 104, 70):Lerp(C3(118, 78, 52), r1(i * 3 + 2)), M.WoodPlanks) end P(V3(2.6, 3.2, .16), CF(10.3, 6.9, 21.26), C3(110, 70, 44), M.Wood) Sh(V3(2.1, 2.7, .06), CF(10.3, 6.9, 21.16), C3(150, 196, 214)) Sh(V3(2.1, 1.0, .06), CF(10.3, 6.05, 21.13), C3(92, 140, 96)) El(V3(.6, .6, .05), CF(10.7, 7.6, 21.12), C3(255, 226, 150)) P(V3(.34, .5, .12), CF(6.7, 7.4, 21.30), C3(190, 150, 80), M.Metal) Cy(.05, .5, CF(6.7, 7.55, 21.08) * ANG(rad(90), 0, 0), C3(190, 150, 80), M.Metal) Cy(.42, .62, CF(6.7, 8.0, 20.86), C3(255, 224, 170), M.Neon) O.hallset = {} for i, p in G:GetChildren() do if i > g1 then O.hallset[#O.hallset + 1] = {p, p.CFrame} end end end'
    e("Places12", "P(V3(14, .4, 8), CF(8.5, -.26, 18), C3(176, 124, 84))", "P(V3(14, .4, 8), CF(8.5, -.26, 18), C3(176, 124, 84)) " + HALL)
    e("Places12", "q(V3(.05, .05, .04), CF(-.16, .52, -1.45), C3(250, 206, 90), M.Metal), q(V3(.07, .10, .04), CF(0, .60, -1.45), C3(250, 206, 90), M.Metal)} O.dcf = c", "Cy(.036, .014, c * CF(.155, .47, -1.446) * ANG(rad(90), 0, 0), C3(214, 168, 74), M.Metal), Cy(.012, .05, c * CF(.155, .47, -1.47) * ANG(rad(90), 0, 0), C3(214, 168, 74), M.Metal), Ba(.031, (c * CF(.155, .47, -1.502)).Position, C3(236, 190, 88), M.Metal), El(V3(.18, .056, .024), c * CF(0, .345, -1.442), C3(214, 168, 74), M.Metal), Sh(V3(.11, .014, .012), c * CF(0, .345, -1.454), C3(50, 36, 30))} O.dcf = c")
    e("Places12", "P(V3(2.6, .3, .2), CF(-8.6, 13, 10.4), RED)", "")
    VIEW = 'do local v = Sh(V3(67.5, 120, .4), CF(0, 5, -58), C3(150, 200, 230), M.SmoothPlastic) local sg = Instance.new("SurfaceGui") sg.Face = Enum.NormalId.Back sg.LightInfluence = 0 sg.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize sg.CanvasSize = Vector2.new(576, 1024) local im = Instance.new("ImageLabel") im.Size = UDim2.fromScale(1, 1) im.BorderSizePixel = 0 im.BackgroundTransparency = 1 im.Image = "rbxasset://bubbleboy/s12_q5_mouthview.png" im.Parent = sg sg.Adornee = v sg.Parent = v O.view = v end'
    e("Places12", "O.lips = {Sh(V3(80, 40, .5), HID, C3(70, 20, 42))", VIEW + " O.lips = {Sh(V3(80, 40, .5), HID, C3(70, 20, 42))")
    e("T12b", "if up > .5 then for i = 0, 2 do local v = (t * 2.4 + i / 3) % 1 local h = K.head(\"Coach\") K.ring(h + V3(-.7 - 1.6 * v, -.1 + .5 * v, -1.1), V3(-1, .35, -.3), .14 + .4 * v, .6) end end", "")
    # 135: he holds his belly, both forearms in front of him
    e("S12d", "h * (V3(1.75 + .1 * sin(t * 14), -1.7, -.6) * s), h * (V3(-1.75 - .1 * sin(t * 14), -1.7, -.6) * s)", "V3(x + (.95 + .06 * sin(t * 14)) * s, 5.9 * s, z - 2.15 * s), V3(x - (.95 + .06 * sin(t * 14)) * s, 5.3 * s, z - 2.25 * s)")
    e("S12d", "R = {at = a, look = V3(-.25, .9, -.2), palm = V3(-1, 0, 0), shape = \"flat\"}, L = {at = b, look = V3(.25, .9, -.2), palm = V3(1, 0, 0), shape = \"flat\"}", "R = {at = a, look = V3(-.95, -.1, -.1), palm = V3(0, 0, 1), shape = \"flat\"}, L = {at = b, look = V3(.95, .1, -.1), palm = V3(0, 0, 1), shape = \"flat\"}")
    # 121-125: he squats, one arm straight down beside him, the hand flat over the stone. h.Y = how far over it
    e("T12b", "K.whoAt(\"Hero\", TI, CF(HP) * ANG(0, rad(46), 0), {Torso = {-46, 0, 0}, RL = {40, 0, 8}, LL = {-60, 0, -6}, root = CF(0, -1.25, 0), LA = {60, 0, -34}, Head = {34, 0, 0}}, face) return K.arm(\"Hero\", \"RA\", h) end", "K.whoAt(\"Hero\", TI, CF(HP) * ANG(0, rad(16), 0), {Torso = {-24, 0, 7}, RL = {104, 0, 16}, LL = {104, 0, -16}, RLe = -104, LLe = -104, root = CF(0, -1.32, 0), LA = {50, 0, -10}, Head = {20, 8, 0}}, face) local f = K.posed.Hero.Torso local s = f * V3(1.62 * TI, .5 * TI, 0) return K.arm(\"Hero\", \"RA\", V3(s.X + .5 * TI, h.Y, s.Z - .75 * TI), V3(1, .2, .3)) end K.crouch = crouch")
'''
wr("v5_fix.py", f + "\n")
t = rd("v5_shots6.lua.txt")
t = rep(t, "K.ring(q, tn, lerp(.54, .15, v) * snap(v, 0, .12), 1.0)", "local _ = q")
t = rep(t, "do local s91 = S[91] S[91] = function(...) local c0, r0 = K.cam, K.ring", "do local s91 = S[91] S[91] = function(...) local c0, r0 = K.cam, K.ring K.ring = function() end")
t = rep(t, "s91(...) K.cam = c0 end end", "s91(...) K.cam, K.ring = c0, r0 end end")
t = rep(t, "K.whoAt(\"Hero\", TI, CF(1.6, 4.21, -.9) * ANG(0, rad(40), 0), {Torso = {-46, 0, 0}, RL = {40, 0, 8}, LL = {-60, 0, -6}, root = CF(0, -1.25, 0), LA = {60, 0, -34}, Head = {50, 0, 0}}, \"nervgrin\") K.arm(\"Hero\", \"RA\", V3(1.4, 4.27, -1.06))", "K.crouch(V3(0, 4.26, 0), \"nervgrin\")")
# 97: closed fist
t = t.rstrip() + '''
	-------------------------------- after the small copy
	do local s0 = S[69] S[69] = function(...) s0(...) PE.show("Hero", "Pinky", false) end end
	-- 47: real water drops: a clear dome, a light spot, a soft shadow
	do local W5 = {} for i = 1, 31 do local a = .86 + .10 * sin(i * 2.3) W5[i] = K.thing{{"cyl", V3(.47, .012, 0), CF(.05, .004, .05), C3(44, 62, 104), nil, {Transparency = .62}}, {"ell", V3(a, .40, .90), CF(0, .07, 0), C3(176, 218, 238), nil, {Transparency = .42, Reflectance = .12}}, {"ell", V3(a * .62, .30, .56), CF(.05, .08, .06), C3(222, 242, 252), nil, {Transparency = .55}}, {"ell", V3(.17, .05, .11), CF(-.17, .235, -.16), C3(255, 255, 255), M.Neon}} end
		local s0 = S[33] S[33] = function(...) s0(...) for i, d in PL.O.dots do local p = d.Position if W5[i] and p.Y > 0 and p.Y < 2 then K.put(W5[i], CF(p.X, .262, p.Z) * ANG(0, .5 * sin(i * 1.7), 0), d.Size.Y / .72) end d.CFrame = HID end end end
	-- the hall behind Mom: hidden only where the camera stands in it. A small lamp lights its wall
	do local w0 = K.world function K.world(...) w0(...) local O = PL.O if O.hallset then for _, q in O.hallset do q[1].CFrame = K.n == 64 and HID or q[2] end end end
		for _, n in {62, 63, 65} do local s0 = S[n] S[n] = function(t, ...) s0(t, ...) local k = n == 65 and 1 - snap(t, .30, .36) or 1 if k > 0 then ST.spot("hlamp", K.wp(V3(7.6, 9.6, 17.0)), K.wp(V3(8.6, 5.2, 21.5)), C3(255, 204, 146), .9 * k, math.min(16 * K.Z, 200), 120) end end end end
	-- far things on the empty sand in front, only in the long shots that look over it
	do local FS, TW = {}, {C3(240, 96, 84), C3(66, 150, 226), C3(250, 196, 66), C3(60, 190, 180), C3(236, 124, 170), C3(120, 190, 110)} local function r9(i, k) local v = sin(i * 12.9898 + k * 78.233) * 43758.5453 return v - math.floor(v) end
		local function tw(c, b) local l = {{"part", V3(3.4, .06, 6.3), CF(0, .035, 0), C3(252, 250, 244)}} for k = -1, 1 do l[#l + 1] = {"part", V3(3.42, .066, .9), CF(0, .036, k * 2.1), c} end if b then l[#l + 1] = {"part", V3(1.1, .16, 1.5), CF(.5, .15, 1.9) * ANG(0, .4, 0), C3(250, 246, 236)} l[#l + 1] = {"ell", V3(.44, .14, 1.0), CF(2.3, .08, -1.2) * ANG(0, .3, 0), c} l[#l + 1] = {"ell", V3(.44, .14, 1.0), CF(2.9, .08, -1.4) * ANG(0, .1, 0), c} end return l end
		local n = 0 for iz = 0, 10 do for ix = -8, 8 do n += 1 local x, z = ix * 9.4 + (iz % 2) * 4.7 + (r9(n, 1) - .5) * 3.0, -31 - iz * 8.8 + (r9(n, 2) - .5) * 2.4 local k, c, a = r9(n, 3), TW[n % 6 + 1], r9(n, 4) * 6.28 local l
			if k < .42 then l = tw(c, n % 2 == 0) a = (r9(n, 4) - .5) * 1.4 elseif k < .56 then l = {{"S5castle", .62 + .3 * r9(n, 5), CF()}} elseif k < .68 then l = {{"cyl", V3(.62, 1.1, 0), CF(0, .55, 0), c}, {"cyl", V3(.54, .04, 0), CF(0, 1.11, 0), C3(226, 196, 146)}, {"part", V3(.3, .08, 1.5), CF(1.5, .06, .3) * ANG(0, .6, 0), TW[(n + 2) % 6 + 1]}} elseif k < .76 then l = {{"ell", V3(1.7, 1.7, 1.7), CF(0, .85, 0), C3(252, 250, 244)}, {"ell", V3(1.74, .8, 1.74), CF(0, .85, 0), c}} elseif k < .90 then l = {} for j = 1, 6 do l[j] = {"ell", V3(.5 + .3 * r9(n, j), .22, .36), CF((r9(n, j + 9) - .5) * 5, .06, (r9(n, j + 19) - .5) * 4) * ANG(0, j, 0), ({C3(250, 226, 206), C3(238, 176, 160), C3(140, 134, 126)})[j % 3 + 1]} end else l = {} for j = 0, 9 do l[#l + 1] = {"ell", V3(.42, .03, .86), CF((j % 2 - .5) * .7, .012, (j - 4.5) * .8), C3(206, 178, 128), nil, {Transparency = .35}} end end
			FS[#FS + 1] = {K.thing(l), CF(x, 0, z) * ANG(0, a, 0)} end end
		for _, m in {1, 5, 7, 51, 84} do local s0 = S[m] S[m] = function(...) s0(...) local c = (ST.cf.Position / K.Z) for _, q in FS do if (q[2].Position - c).Magnitude > 7 then K.put(q[1], q[2]) end end end end end
	--TEMP
	S[106] = function(t) K.beach("sat", 1, false) K.free(V3(4, 6.5, -26), V3(4, 6.5, -26), V3(-4, 6.5, 40), V3(-4, 6.5, 40), {fov = 52, drift = 0}) end
	--TEMPEND
'''; wr("v5_shots6.lua.txt", t)
w = rd("v2_fix1.py"); print("texts written")
