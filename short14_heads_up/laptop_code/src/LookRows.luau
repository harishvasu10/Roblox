-- One row per shot of the hall: {first clip, last clip, colour, action, turn of the whole action in the hall (degrees), camera, options}
-- action = a template of Look, "take" = the scene as it is (only camera, light, haze), or a function(q, u, s). turn / yaw = where the camera looks: 0 = to the back of the hall. The moon window is at 18, keep away from -8..44 except where a row says MOON
-- camera: yaw, d (distance), y (height), P = point {x, y, z}, x / py = its pixel, v = angle, roll, slide (degrees in the shot), push (part of the distance), rise; or C, C2, P, P2 = places in the hall
-- options: f = {first picture, last + 1}, m = -1 mirrored, at = where the person stands, who, w = {x, y, distance} for the word of the scene, word = {text, x, y, distance, height, start}
return function(K, V3) local L = nil local CF, ANG, C3 = CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos, pi, abs = math.rad, math.sin, math.cos, math.pi, math.abs local lerp, over, snap = K.lerp, K.over, K.snap local IK, ST = K.IK, K.ST local H = K.LH
local function hall(a, f) return {act = a, face = f or "scared"} end
local SP = {{1.86, V3(.2, 5.6, -3)}, {2.27, V3(.3, 6.0, -3.4)}, {2.5, V3(-2.4, 7.4, -5.5)}, {2.8, V3(-8.6, 9.0, -4.5)}, {3.1, V3(-15.0, 11.0, -.5)}, {3.6, V3(-20.5, 10.6, 4.0)}, {4.1, V3(-27.0, 8.6, 9.0)}} local function shark() return K.val(SP, 2, K.now - 104 / 30) end
local SQ = {{0, V3(-17.0, 10.0, 5.5)}, {.40, V3(-17.2, 10.2, 5.5)}, {.72, V3(-13.6, 9.4, -1.0)}, {1.05, V3(-4.6, 7.8, -4.4)}, {1.3, V3(.6, 6.2, -2)}, {1.56, V3(.6, 6.2, -1.6)}} local function back() return K.val(SQ, 2, math.min(K.now - 7.5, 1.56)) end
------------------------------------------------ shots with an action of their own (world places)
local function wc(at, look, palm, curl, arm) return H.hand(at, look, palm, curl, arm) end
-- 1: he gallops in beside the lens and is already coming up at the cut
local function gallop(q, u) local e = 1 - (1 - u) ^ 1.5 local x = lerp(8.6, -.5, e) local root = CF(x, 0, 1.0 - 2.5 * e) * ANG(0, rad(90), 0) local gx = -7.4 - .8 * u local up = snap(u, .7, 1) local hd = root * V3(0, 5.0 + .5 * sin(q * 26) * (1 - up) + 1.4 * up, -4.6) local s = sin(q * 24)
	H.ink(root, hd, V3(gx, 4.0, -8.5), {lean = 3.6, low = 4.4 - 1.6 * up, walk = q * 5.2, roll = 7 * sin(q * 20) * (1 - up), jaw = {.55 + .45 * abs(sin(q * 12)), .5, .4}}, wc(root * V3(1.9, 2.0 + 1.5 * s, -5.6), root:VectorToWorldSpace(V3(0, -.5, -1)), V3(0, -1, 0), {20, 26, 14}), wc(root * V3(-1.9, 2.0 - 1.5 * s, -5.6), root:VectorToWorldSpace(V3(0, -.5, -1)), V3(0, -1, 0), {20, 26, 14}))
	K.whoAt("Pip", CFrame.lookAt(V3(gx, 0, -3.6), V3(10, 0, 0)), {Head = {-4, 0, 0}, Torso = {-10, 0, 0}, RA = {110, 0, -24}, LA = {104, 0, 24}, RL = {24 * sin(q * 15), 0, 0}, LL = {-24 * sin(q * 15), 0, 0}}, "scared") K.hall(hall("scream")) end
-- 2: from exactly that pose up over her, in one move. The word hangs beside him
local function over1(q, u) local e = over(q, 0, .75, 2) local g = V3(-8.2 - .4 * u, 0, -3.8) local r0 = CF(-.5, 0, -1.5) * ANG(0, rad(90), 0) local r1 = CFrame.lookAt(V3(-3.6, 0, -.6), V3(g.X, 0, g.Z)) local root = r0:Lerp(r1, e) local hp = V3(lerp(-5.1, -6.2, e), lerp(6.4, 9.7, e), lerp(-1.5, -3.0, e)) local function w(v) return root:VectorToWorldSpace(v) end
	H.ink(root, hp, g + V3(-1.4, 2.0, -2.6), {lean = lerp(3.6, 2, e), low = lerp(2.8, 0, e), walk = q, roll = -9 * e + 6 * u, jaw = {lerp(.6, 1, e), lerp(.4, .9, e), .7}, eye = g + V3(0, 4, 0)}, wc(root * V3(3.6, 5.6 + .8 * e, -4.6), w(V3(-.35, -.6, -.7)), w(V3(-.6, -.4, 0)), {16, 26, 18}, 1.6), wc(root * V3(-3.6, 5.6 + .8 * e, -4.6), w(V3(.35, -.6, -.7)), w(V3(.6, -.4, 0)), {16, 26, 18}, 1.6))
	K.whoAt("Pip", CFrame.lookAt(V3(g.X, 0, g.Z), V3(-12, 0, -14)) * ANG(0, rad(12), 0), {Head = {26, 0, 0}, Torso = {-6, 0, 0}, RA = {120, 0, -10}, LA = {112, 0, 10}}, "yell") K.hall(hall("scream")) end
-- the wolf comes out of the dark and jumps right over them, past the lens
local function wolfrun(q, u, b) IK.begin() local e = b == 0 and .10 + u * .16 or .26 + .74 * u local p = V3(lerp(11, -13.5, e), 0, lerp(8, -14.5, e)) K.WS = p local j = b == 1 and sin(pi * math.clamp((u - .12) / .8, 0, 1)) or 0 IK.wolf(CFrame.lookAt(p, V3(-14.5, 0, -15.4)), {s = b == 1 and 1.0 or .86, up = .3 + 5.2 * j, pitch = b == 1 and 20 * cos(pi * u) * (u > .1 and 1 or 0) or 0, roll = 4 * sin(q * 9), neck = 4, head = -6, headY = 5 * sin(q * 7), jaw = b == 1 and lerp(.5, 1, u) or .4, legs = j > .1 and {{62, -30}, {70, -36}, {-46, -20}, {-54, -14}} or IK.run(q * 2.2, 9, .8), tail = 20 * sin(q * 9)}) for i = 0, 2 do IK.spray(p + V3(0, 6 + 4 * j, 0), q + .1 - i * .12, 16, 1.4, "black", 10 + i, 5, 10) end
	local d = b == 1 and over(q, .1, .4) or 0 local s = 36 * sin(q * 15) * (1 - d) local B = V3(-5.4 - 1.0 * u * b, 0, -6.6 - 1.2 * u * b) K.two(CFrame.lookAt(B, B + V3(-6, 0, -7)), {off = V3(0, -1.2 * d, 0), Head = {-6, 0, 0}, Torso = {-26, 0, 0}, RL = {s - 50 * d, 0, 0}, LL = {-s - 30 * d, 0, 0}, RA = {168, 0, 10}, LA = {162, 0, -10}}, "yell", {off = V3(0, -1.2 * d, 0), Head = {-4, 0, 0}, Torso = {-20, 0, 0}, RL = {-s - 30 * d, 0, 0}, LL = {s - 50 * d, 0, 0}, RA = {150, 0, 26}, LA = {150, 0, -10}}, "scared", {dw = V3(3.0, 0, .5), hand = false})
	H.ink(CF(8, 0, 9) * ANG(0, rad(40), 0), V3(5.6, 10.4, 6.6), p + V3(0, 4, 0), {jaw = {1, .9, .8}, lean = 1.4}) K.hall(hall("scream")) H.nobook() end
-- hero and Dad at their waiting place in shots that show another person
local function wait() K.two(CF(K.WAIT) * ANG(0, rad(-42), 0), {Head = {6, 0, 0}}, "worried", {}, "scared", {dw = K.DW}) end
-- the whole library screams: he stays on his place and throws a claw over the families
local function library(q, u) local h = K.HOME local e = over(q, 0, .5, 2) IK.begin() for _, n in K.NAMES do if K.posed[n] and n ~= "Hero" and n ~= "Dad" then ST.hide(n) K.posed[n] = nil end end
	H.ink(CF(h) * ANG(0, rad(lerp(-10, 135, e)), 0), h + V3(.2, 9.4, -2.0):Lerp(V3(-1.8, 9.4, 1.4), e), V3(.6, 3.6, -13):Lerp(V3(-14, 5, 22), e), {lean = 2, roll = 9 * sin(q * 4), walk = q, jaw = {1, .95, .85}}, wc(h + V3(lerp(-3.4, -4.6, e), lerp(9.4, 7.0, e), lerp(-1, 3.4, e)), V3(-.2, -.4, .9), V3(0, -1, 0), {14, 24, 16}, 1.8), wc(h + V3(lerp(3.6, .4, e), lerp(7, 8.0, e), lerp(-2, 5.0, e)), V3(-.3, -.2, .9), V3(0, -1, 0), {14, 24, 16}, 1.8)) K.floorBook(K.now, {chain = .3}, K.PB) K.hall(hall("scream", "yell")) end
-- the book rips in his hands: gold, pages fly at the lens
local function rip(q, u) local h0 = K.posed.Hero.Torso.Position local tr = over(q, .85, 2.0, 1.5) local bc = V3(-1.0, 8.9, -.4) local h = V3(h0.X, 0, h0.Z) local C = K.C IK.begin()
	K.floorBook(K.t, {s = .5, chain = 1, bulge = 1.2, cover = 0, snap = {1, 1}, rip = tr}, CF(bc + V3((1 - tr) * .10 * sin(q * 47), 0, 0)) * ANG(rad(4), 0, rad(3 * sin(q * 33) * (1 - tr)))) K.whoAt("Hero", CF(h) * ANG(0, pi, 0), {Head = {12, 0, 0}, Torso = {-6 * tr, 0, 0}, RA = {lerp(30, 160, tr), 0, 18}, LA = {lerp(30, 160, tr), 0, -18}}, tr > .3 and "joy" or "amazed")
	H.ink(CF(2.6, 0, 5.4), V3(1.5, 12.1 + .6 * tr, 3.2), bc + V3(-.4, -1, -5), {lean = 1.6, roll = 10 * sin(q * 5), pitch = 18 * tr, jaw = {1, .9, .8}}, wc(bc + V3(2.0 + 2.4 * tr, .4 + 1.4 * tr, .5), V3(-.6, 0, -.8), V3(-1, 0, 0), {24, 34, 20}, 1.9), wc(bc + V3(-2.0 - 2.4 * tr, .4 + 1.4 * tr, .5), V3(.6, 0, -.8), V3(1, 0, 0), {24, 34, 20}, 1.9)) K.hall(hall("cheer", "amazed"))
	if tr > 0 then local F = ST.Fw local Rr = F:Cross(V3(0, 1, 0)).Unit for i = 1, 20 do local k = q - .85 - K.r(i, 1) * .7 if k > 0 then local sd = i % 2 == 0 and 1 or -1 local d = (C - bc) + Rr * sd * (6.5 + 6 * K.r(i, 2)) + V3(0, (K.r(i, 3) - .1) * 11, 0) K.sheet(i, CF(bc + d * math.min(k * (.75 + .5 * K.r(i, 5)), 1.3)) * ANG(k * 7 + i, k * 5, i), 1.0) end end for i = 0, 3 do IK.spray(bc, q - .87 - i * .1, 18, 1.5, "cream", 70 + i, 9, 8) end end end
local function gb(q, u, C) local tr = over(q, .85, 2.0, 1.5) local bc = V3(-1.0, 8.9, -.4) ST.spot("gb", bc + V3(0, 0, 1), V3(1, 3, -5.4), C3(255, 210, 120), 1.6 * (.3 + tr), 34, 100) ST.spot("gc", bc + V3(0, 0, -2), C, C3(255, 206, 120), 1.2 * tr, 30, 100) end
local BP = V3(0, 37, 15) local function star(q, u, C) ST.spot("gst", BP + V3(4, -2, -14), BP, C3(255, 226, 150), 3.0, 40, 80) ST.spot("gdown", BP + V3(0, 4, -4), V3(0, 0, -2), C3(255, 200, 96), 2.6, 80, 110, true) ST.spot("gb1", BP, V3(-26, 22, 34), C3(255, 200, 96), 2.2, 70, 110) ST.spot("gb2", BP, V3(26, 22, 34), C3(255, 200, 96), 2.2, 70, 110) end local function ball(q, u, C) ST.spot("ball", V3(12, 16, -10), BP, C3(180, 200, 255), 3.0, 70, 50) end
local function up1(q, u, C) ST.spot("wall", C + V3(0, 3, 0), C + ST.Fw * 40, C3(190, 210, 255), 2.4, 80, 90) end
local function up2(q, u, C) ST.spot("wall", C + V3(0, 3, 0), C + ST.Fw * 40, C3(190, 210, 255), 1.0, 80, 90) end
local function part(j) return function(q) return {over(q, j[1], j[1] + .35), over(q, j[2], j[2] + .35), over(q, j[3], j[3] + .35)} end end
local function shutj(q) local function j(a, o) return q < a and o or .02 + .1 * math.exp(-(q - a) * 9) end return {j(.15, .95), j(.52, .85), j(.88, .8)} end
local FI = {Head = {4, 0, 0}, RA = {120, 0, 30}, LA = {120, 0, -30}} local SURE = {Head = {6, 0, 0}, RA = {40, 0, 14}, LA = {40, 0, -14}, Torso = {-4, 0, 0}}
return {
------------------------------------------------ 1-10 the rule of the game: warm
	{1, 1, "warm", gallop, 0, {C = {9.5, 1.3, -12.0}, C2 = {-5.4, 1.7, -12.0}, P = {3.0, 5.2, -1}, P2 = {-5.4, 5.6, -2}, x = 520, x2 = 420, py = 760, py2 = 660, v = 74, roll = 4}},
	{2, 3, "warm", over1, 0, {C = {-11.8, 1.3, -13.2}, C2 = {-13.8, 1.1, -12.2}, P = {-5.9, 7.6, -2.0}, P2 = {-6.2, 9.4, -3.0}, x = 430, py = 620, py2 = 560, v = 68, roll = -4}, {word = {"SHARK", 330, 1130, 8.4, .62, .5, {[3] = true}}}},
	{4, 4, "warm", "take", 0, {yaw = 6, d = 16.0, y = 2.2, P = {-.8, 6.0, -3.0}, x = 540, py = 760, v = 64, slide = -8}, {hall = hall("scream")}},
	{5, 5, "warm", "take", 0, {yaw = -4, d = 17.6, y = 3.4, P = {-.5, 6.4, -.6}, x = 540, py = 700, v = 62, slide = 10}},
	{6, 6, "warm", "take", 0, {yaw = 20, d = 11.5, y = 2.2, P = {-1.3, 5.4, -4.0}, x = 540, py = 800, v = 64, slide = -8}},
	{7, 8, "warm", "take", 0, {C = {-1.0, 2.0, -19.4}, C2 = {-13.4, 2.4, -16.0}, P = shark, x = 540, py = 720, v = 68, roll = 3}, {f = {160, 207}, hall = hall("scream")}},
	{8, 8, "warm", "take", 0, {C = {-18.6, 1.4, 13.0}, C2 = {-19.4, 1.4, 12.2}, P = {-20.5, 8.6, 4.0}, P2 = {-25.6, 8.0, 6.8}, x = 540, py = 660, v = 70, roll = -3}, {f = {207, 225}, ik = false}},
	{9, 9, "warm", "take", 0, {C = {-9.4, 1.8, -12.4}, C2 = {-10.4, 2.0, -11.6}, P = {-14.7, 4.9, -4.6}, x = 540, py = 820, v = 58}, {ik = false}},
	{10, 10, "gold", "take", 0, {C = {1.0, 5.4, -18.8}, C2 = {-1.6, 4.4, -18.0}, P = back, x = 540, x2 = 540, py = 700, py2 = 800, v = 66, roll = 3, lit = {-3, 4, -3}}},
------------------------------------------------ 32-38 Dad behind him: warm
	{32, 32, "warm", "take", 0, {C = {-24.0, 26.5, 27.0}, C2 = {-15.0, 17.0, 17.0}, P = {0, 3.5, -2}, x = 540, py = 760, v = 62, roll = -4}},
	{33, 33, "warm", "take", 0, {yaw = 72, d = 12.2, y = 1.0, P = {-.4, 3.8, -2}, x = 540, py = 800, v = 58, slide = 14}},
	{34, 34, "warm", "take", 0, {yaw = -16, d = 10.8, y = 1.6, P = {-.4, 3.4, -2}, x = 540, py = 820, v = 60, slide = -16}},
	{35, 35, "warm", "take", 0, {yaw = -128, d = 12.0, y = 9.5, P = {-.6, 3.0, -1.6}, x = 540, py = 860, v = 58, slide = 12}, {ik = false}},
	{36, 36, "warm", "take", 0, {yaw = 12, d = 9.6, y = 3.6, P = {-.8, 4.4, -2}, x = 540, py = 820, v = 56, slide = 12}}, -- MOON
	{37, 37, "warm", "take", 0, {yaw = -52, d = 8.8, y = 4.2, P = {-.6, 4.4, -2}, x = 540, py = 820, v = 56, slide = -10}},
	{38, 38, "warm", "take", 0, {yaw = 60, d = 8.8, y = 3.8, P = {-.9, 4.4, -2.3}, x = 540, py = 860, v = 56, slide = 14}},
------------------------------------------------ 39-66 he comes: cold
	{39, 39, "cold", "take", 0, {C = {-19.0, 2.2, -13.0}, C2 = {-15.4, 2.2, -14.6}, P = {-26, 4.4, 4}, P2 = {-23.0, 4.4, 8}, x = 540, py = 860, v = 58, roll = 3}, {hall = hall("scream")}},
	{40, 40, "cold", "take", 0, {yaw = -98, d = 9.4, y = 2.0, P = {0, 4.9, -2.6}, x = 540, py = 800, v = 58, slide = 12}},
	{41, 41, "cold", "take", 0, {C = {2.0, 1.4, -13.0}, C2 = {4.0, 1.4, -10.0}, P = {-14, 15, 28}, P2 = {-18, 27, 38}, x = 540, py = 700, v = 70, roll = -4}, {lamp = up1}},
	{42, 42, "cold", "take", 0, {C = {14.5, 1.4, 3.0}, C2 = {10.0, 1.4, 6.5}, P = {.4, 9.4, 25}, x = 540, py = 640, v = 66}, {lamp = up1}},
	{43, 43, "cold", "take", 0, {C = {-13.0, 9.6, 6.0}, C2 = {-9.4, 11.0, 6.6}, P = {0, 9.8, 25}, x = 540, py = 700, v = 64, roll = -2}, {lamp = up2, k = .4}},
	{44, 44, "cold", "take", 0, {C = {9.4, 1.1, 10.0}, C2 = {7.4, 1.1, 5.0}, P = {-.3, 11.5, 22}, P2 = {-4.6, 13.0, 14}, x = 540, py = 560, v = 70, roll = 4}, {lamp = up2, k = .4}},
	{45, 45, "cold", "take", 0, {C = {-17.0, 14.0, -2.0}, C2 = {-14.0, 9.0, -8.4}, P = {-1, 8.4, 9}, P2 = {-1.8, 7.6, 1.6}, x = 540, py = 620, v = 66, roll = -4}},
	{46, 46, "cold", "lean", -62, {slide = 12}, {at = V3(1, 0, -3)}},
	{47, 47, "cold", "nibs", 112, {slide = -14}, {at = V3(0, 0, -2)}},
	{48, 48, "cold", "mouth", -118, {slide = 10, x = 800, d = 11.4}, {jaw = part{0, 9, 9}, m = -1}},
	{49, 50, "cold", "mouth", -118, {yaw = 16, y = 1.5, d = 10.4, x = 650, slide = -14, push = .3}, {jaw = function(q) return {1, .1 + .9 * over(q, .1, .5), .05 + .95 * over(q, .85, 1.3)} end, m = -1}},
	{51, 51, "cold", "take", 0, {yaw = -6, d = 19.6, y = 2.0, P = {-1.0, 6.8, -.6}, x = 540, py = 720, v = 62, slide = 12}},
	{52, 52, "cold", "take", 0, {yaw = -50, d = 18.4, y = 2.4, P = {.2, 6.2, -2.6}, x = 540, py = 760, v = 62, slide = -8}, {k = .5}},
	{53, 53, "cold", "take", 0, {yaw = 4, d = 17.6, y = 7.0, P = {-1.0, 7.0, -.6}, x = 540, py = 720, v = 64, slide = 16}},
	{54, 54, "cold", "face", 96, {slide = 12, x = 650}, {hf = "curious", ha = {Head = {8, 0, 0}, RA = {92, 0, 0}, LA = {10, 0, 0}}, jaw = function() return {.5, .4, .3} end}},
	{55, 56, "grey", "shoulder", -4, {slide = -8}, {at = V3(0, 0, -5)}},
	{57, 57, "grey", "whisper", 206, {slide = 12}, {hf = "dizzy", ha = {Head = {4, 6, 0}}, keep = false}},
	{58, 58, "cold", "take", 0, {yaw = 8, d = 16.5, y = 2.0, P = {2.4, 5.0, -5}, P2 = {-1.4, 5.0, -5}, x = 540, py = 800, v = 62, slide = -8}},
	{59, 59, "cold", "take", 0, {yaw = -12, d = 14.6, y = 3.0, P = {-1.5, 5.4, -4.6}, x = 540, py = 780, v = 62, slide = 10}, {hall = hall("cheer", "joy")}},
	{60, 60, "cold", "rise", -40, {slide = -14}, {who = "Jake", at = V3(0, 0, -6.4), keep = true, w = {520, 1100, 4.6, 0.42}, book = true, after = wait}},
	{61, 61, "cold", "take", 0, {yaw = 24, d = 10.8, y = 2.4, P = {0, 5.2, -5.8}, x = 540, py = 800, v = 60, slide = 12}, {w = {540, 1130, 4.6, .383}}},
	{62, 62, "cold", "take", 0, {yaw = -4, d = 15.4, y = 2.2, P = {-1.5, 4.6, -4.8}, x = 540, py = 800, v = 62, slide = 10}, {w = {600, 470, 7.6, .60}, hall = hall("scream")}},
	{63, 63, "cold", "take", 0, {yaw = -10, d = 14.6, y = 1.4, P = {-1.9, 5.2, -4.4}, x = 540, py = 780, v = 62, slide = 12}},
	{64, 64, "cold", "take", 0, {yaw = 12, d = 13.4, y = 2.0, P = {-3.2, 5.4, -3.2}, P2 = {-1.9, 5.4, -3.8}, x = 540, py = 790, v = 62, slide = -10}},
	{65, 65, "cold", "take", 0, {yaw = -14, d = 11.0, y = 15, P = {-1.0, 3.4, -4}, x = 540, py = 860, v = 58, slide = 12}, {hall = hall("scared")}},
	{66, 66, "cold", "take", 0, {yaw = 16, d = 10.4, y = 3.0, P = {-.5, 5.0, -4.6}, x = 540, py = 840, v = 60, slide = -12}},
------------------------------------------------ 67-104 the contest: strong blue, gold when a word turns
	{67, 67, "fight", "take", 0, {yaw = 6, d = 17.6, y = 3.4, P = {1.2, 6.2, -1}, x = 540, py = 800, v = 62, slide = 8}, {w = {540, 330, 8.6, .66}}},
	{68, 68, "fight", "take", 0, {yaw = -4, d = 15.0, y = 2.0, P = {2.4, 5.4, -1.4}, x = 540, py = 800, v = 62, slide = 8}, {w = {420, 330, 7.5, .60}}},
	{69, 69, "fight", "take", 0, {yaw = 0, d = 12.0, y = 1.6, P = {2.2, 5.0, -3.0}, x = 540, py = 820, v = 62, slide = 8}},
	{70, 70, "fight", "take", 0, {yaw = -18, d = 13.0, y = 1.2, P = {1.3, 5.2, -3.2}, x = 540, py = 820, v = 66, slide = -14}},
	{71, 71, "fight", "take", 0, {yaw = -14, d = 10.4, y = 3.0, P = {.4, 4.9, -4.4}, x = 540, py = 860, v = 60, slide = 12}, {w = {540, 330, 9, .61}}},
	{72, 73, "fight", "take", 0, {yaw = 12, d = 11.0, y = 2.2, P = {.2, 5.0, -4.4}, x = 540, py = 880, v = 60, slide = 14}, {w = {540, 400, 9.4, .67}}},
	{74, 75, "fight", "take", 0, {yaw = -16, d = 10.0, y = 1.6, P = {.1, 4.6, -4.6}, x = 540, py = 880, v = 60, slide = 10}, {w = {540, 350, 8.6, .59}}},
	{76, 76, "fight", "take", 0, {yaw = 24, d = 11.0, y = 2.6, P = {0, 4.8, -4.4}, x = 540, py = 860, v = 60, slide = 8}, {w = {540, 340, 8.8, .58}}},
	{77, 77, "gold", "take", 0, {yaw = -8, d = 13.0, y = 1.2, P = {.3, 5.4, -3.8}, x = 540, py = 860, v = 64, slide = -10}, {w = {540, 320, 8.8, .64}}},
	{78, 78, "fight", function(q, u) library(q, u) end, 0, {C = {-6.9, 2.6, -6.6}, C2 = {-6.5, 2.8, -4.6}, P = {-7, 6.5, 23}, x = 540, py = 1230, v = 58, roll = 3, free = 3.4}, {lamp = function(q, u, C) ST.spot("lib", C + V3(-3, 5, -3), K.HOME + V3(-2.4, 8.4, 2.5), C3(255, 226, 190), 1.5, 40, 60) end}},
	{79, 79, "fight", "take", 0, {yaw = -20, d = 15.0, y = 1.0, P = {.6, 6.8, -3.4}, x = 540, py = 840, v = 66, slide = -12}, {hall = hall("scream")}},
	{80, 80, "fight", "take", 0, {yaw = 14, d = 13.4, y = 2.2, P = {-.3, 5.6, -4.6}, x = 540, py = 800, v = 62, slide = 14}},
	{81, 82, "gold", "take", 0, {yaw = 5, d = 13.4, y = 4.0, P = {-.2, 4.4, -5.4}, x = 540, py = 900, v = 62, slide = 14}, {w = {540, 340, 8.6, .61}}},
	{83, 83, "gold", "take", 0, {yaw = -16, d = 13.0, y = 2.2, P = {.4, 4.2, -5.8}, x = 540, py = 860, v = 62, slide = -12}, {w = {540, 330, 8.6, .61}}},
	{84, 85, "fight", "take", 0, {yaw = -20, d = 10.0, y = 3.0, P = {.2, 5.0, -5}, x = 540, py = 800, v = 58, slide = 14}},
	{86, 86, "gold", "take", 0, {yaw = 30, d = 10.6, y = 3.0, P = {.2, 5.0, -5.4}, x = 540, py = 840, v = 58, slide = -14}, {ik = {850, 20}}},
	{87, 87, "fight", "mouth", -96, {yaw = -14, slide = 10}, {jaw = shutj, who = "none"}},
	{88, 88, "fight", "rise", 128, {slide = -10}, {word = {"RATS", 540, 1110, 7.4, .72, -.3}}},
	{89, 89, "fight", "take", 0, {C = {-6.0, 3.0, -8.0}, C2 = {-3.0, 4.0, -5.0}, P = {15, 17, 39}, P2 = {22, 19, 37}, x = 540, py = 960, v = 70, roll = 3}, {lamp = up1}}, -- MOON
	{90, 90, "fight", "take", 0, {C = {4.0, 14.0, -4.0}, C2 = {-3.0, 8.0, -2.0}, P = {14, 21, 37}, P2 = {27, 18, 31}, x = 540, py = 780, v = 70, roll = -4}, {lamp = up1, hall = hall("scream")}},
	{91, 92, "fight", "take", 0, {yaw = -16, d = 11.6, y = 1.2, P = {-.4, 4.0, -4.6}, x = 540, py = 880, v = 60, slide = 12}, {w = {540, 340, 8.6, 0.74}, ik = {240, 21}}},
	{93, 93, "fight", "take", 0, {yaw = 26, d = 12.4, y = 1.4, P = {-.4, 5.4, -4.8}, x = 540, py = 860, v = 62, slide = 10}, {w = {540, 330, 8.6, 0.74}, ik = false}},
	{94, 94, "gold", "take", 0, {yaw = -22, d = 13.4, y = 1.8, P = {-.2, 5.8, -4.6}, x = 540, py = 860, v = 62, slide = -10}, {w = {540, 320, 8.6, 0.77}, ik = {850, 23}}},
	{95, 95, "fight", "take", 0, {C = {12.0, 1.6, -11.0}, C2 = {9.6, 1.6, -8.4}, P = {-8, 13, 36}, P2 = {-8, 25, 36}, x = 540, py = 920, v = 70, roll = 4}, {lamp = up1, ik = false}},
	{96, 96, "fight", "take", 0, {C = {15.0, 1.6, -8.0}, C2 = {12.6, 1.6, -5.4}, P = {0, 28, 14}, P2 = {0, 34, 15}, x = 540, py = 620, v = 74, roll = -4}, {lamp = ball, ik = false}},
	{97, 98, "gold", "take", 0, {C = {-14.0, 1.6, -8.0}, C2 = {-11.0, 1.6, -4.6}, P = {0, 35, 15}, x = 540, py = 640, v = 72, roll = 3}, {lamp = star, ik = false}}, -- MOON
	{99, 99, "gold", "take", 0, {C = {12.0, 18.0, -13.0}, C2 = {7.4, 12.0, -13.6}, P = {-1.8, 7.2, .6}, x = 540, py = 640, v = 58, roll = -3}, {lamp = star, hall = hall("cheer", "joy")}},
	{100, 100, "gold", "take", 0, {C = {17.0, 2.4, 9.0}, C2 = {12.0, 2.4, 12.0}, P = {15, 6.4, 27}, P2 = {9, 6.4, 27}, x = 540, py = 800, v = 64, roll = 3, free = 9}},
	{101, 101, "gold", "take", 0, {C = {13.0, 2.6, 4.6}, C2 = {12.4, 2.4, 5.4}, P = {7.4, 8.6, 25.6}, x = 540, py = 700, v = 68, roll = -4, free = 7}},
	{102, 102, "gold", "take", 0, {yaw = 8, d = 9.6, y = 3.4, P = {-.6, 4.6, 1.4}, x = 540, py = 800, v = 58, slide = -12}, {hall = hall("cheer", "joy")}},
	{103, 103, "grey", "take", 0, {yaw = -8, d = 18.8, y = 2.8, P = {-.9, 6.6, -.8}, x = 540, py = 720, v = 62, slide = 10}},
	{104, 104, "grey", "take", 0, {yaw = 2, d = 18.4, y = 10.0, P = {-.4, 6.2, -1.6}, x = 540, py = 760, v = 62, slide = -14}, {hall = hall("idle", "worried")}},
	{105, 105, "grey", "whisper", -84, {slide = -12}, {jaw = part{0, .25, .5}, hf = "worried"}},
------------------------------------------------ 106-119 DAD: dark red
	{106, 106, "red", "nibs", 64, {slide = 12, x = 440}, {three = true, who = "two", at = V3(0, 0, -2)}},
	{107, 108, "red", "jaws", -24, {slide = 14}, {word = {"DAD", 540, 1120, 6.2, .56, 0}, hf = "joy", df = "proud"}},
	{109, 109, "red", "take", 0, {yaw = 24, d = 10.8, y = 2.8, P = {-.2, 4.8, -4.6}, x = 540, py = 860, v = 58, slide = -12}, {w = {540, 330, 9}, ik = {240, 20}}},
	{110, 111, "red", "take", 0, {yaw = -14, d = 10.6, y = 2.6, P = {-.6, 4.7, -4.4}, x = 540, py = 900, v = 58, slide = 14}, {w = {540, 400, 9}, ik = {850, 22}}},
	{112, 113, "red", "take", 0, {yaw = 26, d = 10.6, y = 1.4, P = {-.5, 4.6, -4.4}, x = 540, py = 900, v = 58, slide = 8}, {w = {540, 360, 9}, ik = false}},
	{114, 114, "red", "take", 0, {yaw = -20, d = 11.6, y = 3.4, P = {-.6, 4.6, -4.4}, x = 540, py = 900, v = 58, slide = -8}, {w = {540, 360, 9}, ik = {860, 21}}},
	{115, 115, "red", "take", 0, {yaw = 10, d = 13.6, y = 1.1, P = {-.8, 6.0, -2.6}, x = 540, py = 840, v = 64, slide = -14}, {w = {540, 370, 9}, ik = {250, 21, 1}}},
	{116, 116, "red", "chase", 140, {slide = 10}, {at = V3(0, 0, 0)}},
	{117, 117, "red", "duck", -70, {slide = -14}, {after = function(q) IK.ring(V3(0, 0, -4.6), 5.2, 1, 1, .45, q) end}},
	{118, 118, "red", "tug", 78, {slide = 8, x = 560, d = 17}, {dad = true}},
	{119, 119, "red", "take", 0, {yaw = -12, d = 13.6, y = 3.4, P = {-2.2, 6.6, .4}, x = 540, py = 720, v = 62, slide = -10}, {ik = {840, 20}}},
------------------------------------------------ 120-128 Dad goes: pale gold, then cold and empty
	{120, 120, "pale", "take", 0, {yaw = -14, d = 9.8, y = 3.0, P = {-.1, 4.0, -4.9}, x = 540, py = 860, v = 56, slide = 12}, {clr = true, ik = {250, 21, 0, {.2, .1, 0}}}},
	{121, 121, "pale", "take", 0, {yaw = 28, d = 10.4, y = 5.0, P = {-.2, 3.9, -4.9}, x = 540, py = 860, v = 56, slide = -10}, {clr = true, ik = false}},
	{122, 122, "pale", "take", 0, {yaw = -12, d = 11.4, y = 1.0, P = {-.2, 4.2, -5}, x = 540, py = 900, v = 58, slide = 10}, {w = {540, 360, 9}, ik = false}},
	{123, 124, "gold", "take", 0, {yaw = 22, d = 11.4, y = 2.4, P = {-.1, 4.2, -5}, x = 540, py = 900, v = 58, slide = -10}, {w = {540, 360, 9}, ik = false}},
	{125, 125, "gold", "take", 0, {yaw = -18, d = 12.6, y = 3.4, P = {-.1, 4.6, -5}, x = 540, py = 900, v = 60, slide = -10}, {w = {540, 360, 9}, ik = {850, 23, 0, {.4, .3, .2}}}},
	{126, 126, "grey", "take", 0, {yaw = 24, d = 13.0, y = 17.0, P = {-.1, 3.4, -4.6}, x = 540, py = 860, v = 54, slide = 14}, {w = {540, 330, 9}, ik = false}},
	{127, 127, "grey", "take", 0, {yaw = -8, d = 9.8, y = 3.8, P = {.1, 4.2, -5}, x = 540, py = 860, v = 56, slide = -10}, {ik = false, k = .7}},
	{128, 128, "grey", "take", 0, {yaw = 32, d = 9.6, y = 9.0, P = {-.4, 2.8, -5}, x = 540, py = 820, v = 58, slide = 12}, {ik = false}},
------------------------------------------------ 129-151 the drawing and the trap: cold violet with red
	{129, 129, "trap", "take", 0, {yaw = -34, d = 13.6, y = 3.6, P = {1.4, 7.0, 1.0}, x = 540, py = 720, v = 60, slide = 10}},
	{130, 130, "trap", "take", 0, {yaw = -8, d = 10.4, y = 6.4, P = {2.4, 5.4, .8}, x = 540, py = 760, v = 58, slide = -10}, {ik = false, k = .75}},
	{131, 131, "trap", "take", 0, {yaw = -66, d = 15.4, y = 1.4, P = {.8, 7.4, -.2}, x = 540, py = 680, v = 66, slide = 14}},
	{132, 132, "trap", "lean", 74, {slide = 12, push = .2}, {who = "Hero"}},
	{133, 133, "trap", "take", 0, {yaw = 24, d = 14.6, y = 1.0, P = {-.8, 5.8, -4.4}, x = 540, py = 780, v = 64, slide = 10}, {w = {540, 330, 9, 0.66}, ik = {270, 22, 0, {1, .9, .8}}}},
	{134, 134, "trap", "take", 0, {yaw = -18, d = 11.0, y = .8, P = {0, 4.2, -5}, x = 540, py = 900, v = 62, slide = -14}, {ik = {260, 21}}},
	{135, 135, "trap", "take", 0, {yaw = 10, d = 14.6, y = 1.0, P = {0, 5.4, -4.4}, x = 540, py = 820, v = 66, slide = 10}, {ik = {840, 24}}},
	{136, 136, "trap", "take", 0, {yaw = 30, d = 12.6, y = 15.0, P = {-.2, 4.0, -4.6}, x = 540, py = 820, v = 58, slide = 16}, {ik = false}},
	{137, 137, "trap", "take", 0, {yaw = -10, d = 11.0, y = 1.0, P = {0, 5.4, -4.6}, x = 540, py = 840, v = 66, slide = 10, push = .3}, {ik = {540, 20, .6, {1, .95, .9}}}}, -- MOON
	{138, 138, "trap", "take", 0, {C = {20.0, 2.2, 7.0}, C2 = {18.0, 2.2, 9.0}, P = {17, 5.6, 27}, x = 540, py = 860, v = 62, free = 7}, {w = {540, 420, 9, 0.66}, hall = hall("scream", "yell"), ik = false}},
	{139, 139, "trap", "take", 0, {C = {-20.0, 2.0, 7.0}, C2 = {-19.0, 2.0, 9.4}, P = {-20, 5.6, 27}, x = 540, py = 860, v = 62, roll = -4, free = 7}, {w = {540, 420, 9, 0.66}, hall = hall("scream", "yell"), ik = false}},
	{140, 141, "trap", "take", 0, {yaw = -26, d = 14.6, y = 2.0, P = {0, 5.4, -4.6}, x = 540, py = 860, v = 62, slide = 12}, {w = {540, 330, 9, 0.66}, hall = hall("hand", "yell")}},
	{142, 142, "trap", "take", 0, {C = {-15.0, 2.2, -14.0}, C2 = {-12.0, 2.2, -17.0}, P = {-27, 6.0, -1}, P2 = {-26, 6.4, 4}, x = 540, py = 800, v = 64, roll = -3}, {hall = hall("hand", "yell")}},
	{143, 143, "trap", "take", 0, {yaw = 34, d = 10.6, y = 11.0, P = {0, 4.4, -5}, x = 540, py = 860, v = 58, slide = -12}, {ik = false}},
	{144, 144, "trap", "take", 0, {yaw = -40, d = 14.4, y = 3.0, P = {1.2, 6.8, .8}, x = 540, py = 720, v = 62, slide = 12}},
	{145, 145, "trap", "take", 0, {yaw = -4, d = 11.4, y = 7.4, P = {2.4, 5.8, .8}, x = 540, py = 780, v = 58, slide = -10}, {ik = false, k = .75}},
	{146, 146, "trap", "take", 0, {yaw = -52, d = 11.6, y = 7.6, P = {2.0, 6.0, .8}, x = 540, py = 780, v = 60, slide = 10}, {ik = false}},
	{147, 147, "trap", "take", 0, {yaw = -62, d = 14.0, y = 2.0, P = {-.4, 6.8, .8}, x = 540, py = 720, v = 60, slide = 10}},
	{148, 148, "trap", "take", 0, {yaw = 58, d = 12.6, y = 1.4, P = {-.4, 6.8, .8}, x = 540, py = 640, v = 64, slide = -14}},
	{149, 149, "trap", "take", 0, {yaw = -14, d = 14.0, y = 3.4, P = {-.4, 7.0, .8}, x = 540, py = 720, v = 60, slide = 10, push = .3}},
	{150, 150, "trap", "take", 0, {yaw = 14, d = 9.6, y = 3.6, P = {-.2, 4.8, -4.4}, x = 540, py = 820, v = 58, slide = -10}},
	{151, 151, "trap", "take", 0, {yaw = 22, d = 11.4, y = 1.2, P = {-.2, 5.2, -4}, x = 540, py = 860, v = 62, slide = 12}, {ik = {260, 21}}}, -- MOON
------------------------------------------------ 152-170 PART: gold wins
	{152, 152, "gold", "take", 0, {yaw = -18, d = 11.6, y = 1.4, P = {.2, 5.4, -4.4}, x = 540, py = 820, v = 62, slide = 12}, {w = {540, 320, 7.4, 0.79}}},
	{153, 153, "gold", "take", 0, {yaw = 28, d = 10.4, y = 1.6, P = {1.0, 4.6, -5.2}, x = 540, py = 880, v = 60, slide = -10}, {w = {540, 320, 7.4, 0.79}, ik = false}},
	{154, 154, "gold", "recoil", 118, {slide = 10, x = 620}, {who = "Hero", word = {"PA", 620, 850, 7, .62, -9, nil, true}, hf = "yell"}},
	{155, 155, "gold", "recoil", -96, {yaw = 24, y = 1.4, d = 9.8, slide = -12}, {}},
	{156, 156, "gold", "take", 0, {yaw = -14, d = 12.4, y = 1.0, P = {.6, 5.2, -4.6}, x = 540, py = 880, v = 62, slide = 8}, {w = {540, 320, 7.4, 0.79}}},
	{157, 157, "gold", "take", 0, {yaw = -30, d = 15.0, y = 10.0, P = {-1.0, 6.0, -.8}, x = 540, py = 720, v = 60, slide = 12}, {w = {540, 1800, 60}}},
	{158, 159, "gold", "take", 0, {yaw = -28, d = 12.6, y = 1.0, P = {.6, 5.4, -4.4}, x = 540, py = 880, v = 62, slide = -12}, {w = {540, 320, 7.4, 0.79}}},
	{160, 160, "gold", "take", 0, {yaw = 12, d = 12.0, y = 16.0, P = {-1.0, 3.0, -2.8}, x = 540, py = 820, v = 58, slide = 16}, {w = {540, 1800, 60}, hall = hall("cheer", "amazed"), ik = false}},
	{161, 161, "gold", "take", 0, {yaw = -22, d = 15.6, y = 1.4, P = {.6, 5.4, -4}, x = 540, py = 820, v = 64, slide = -12}, {hall = hall("cheer", "joy")}},
	{162, 162, "gold", "take", 0, {yaw = 50, d = 15.4, y = 3.0, P = {-2.2, 7.4, 1.8}, x = 540, py = 720, v = 62, slide = 14}},
	{163, 164, "gold", rip, 0, {C = {-7.6, 3.0, -11.0}, C2 = {-4.6, 2.6, -12.4}, P = {-.2, 9.0, .6}, x = 540, py = 660, v = 60, roll = -4}, {book = true, lamp = gb}},
	{165, 165, "gold", "take", 0, {C = {-15.0, 17.0, -14.0}, C2 = {-10.0, 11.0, -17.0}, P = {0, 5.0, -2}, x = 540, py = 800, v = 62, roll = 4}, {ik = {760, 27}}},
	{166, 166, "gold", "take", 0, {yaw = 50, d = 12.0, y = 1.4, P = {-1.5, 5.0, -5.4}, x = 540, py = 860, v = 62, slide = 12}, {ik = {850, 23}}},
	{167, 167, "gold", "take", 0, {yaw = -20, d = 13.2, y = 2.8, P = {-2.0, 4.6, -6}, x = 560, py = 860, v = 60, slide = -12}, {clean = V3(-1.8, 6.9, -6), ik = false}},
	{168, 168, "gold", "take", 0, {yaw = -44, d = 15.4, y = 1.1, P = {.4, 7.2, -.8}, x = 540, py = 680, v = 66, slide = 16}},
	{169, 169, "gold", "take", 0, {yaw = 58, d = 15.4, y = 2.4, P = {.2, 7.4, -.8}, x = 580, py = 660, v = 66, slide = -8}},
	{170, 170, "gold", "take", 0, {yaw = -126, d = 13.6, y = 8.0, P = {.6, 4.8, -5}, x = 540, py = 800, v = 60, slide = 14}},
------------------------------------------------ 171-179 morning
	{171, 171, "sun", "take", 0, {yaw = 42, d = 11.6, y = 5.0, P = {-.4, 4.6, -4.8}, x = 540, py = 840, v = 58, slide = 6}},
	{172, 172, "sun", "take", 0, {yaw = -92, d = 10.4, y = 3.2, P = {-.2, 4.6, -5.0}, x = 540, py = 840, v = 56, slide = -10}},
	{173, 173, "sun", "take", 0, {yaw = 22, d = 10.8, y = 2.8, P = {-.4, 4.6, -4.9}, x = 540, py = 840, v = 56, slide = 12}},
	{174, 174, "sun", "take", 0, {yaw = -38, d = 10.6, y = 1.4, P = {-.5, 4.6, -4.9}, x = 540, py = 860, v = 58, slide = -14}},
	{175, 175, "sun", "take", 0, {yaw = -4, d = 10.8, y = 4.0, P = {0, 4.4, -5.2}, x = 540, py = 840, v = 54, slide = 10}},
	{176, 176, "sun", "take", 0, {yaw = -34, d = 10.6, y = 3.6, P = {.4, 4.4, -5.2}, x = 540, py = 840, v = 55, slide = 10}},
	{177, 177, "sun", "take", 0, {yaw = 6, d = 10.2, y = 4.0, P = {.3, 4.5, -5.2}, x = 540, py = 780, v = 54, slide = -10}},
	{178, 178, "sun", "take", 0, {yaw = 34, d = 10.0, y = 3.4, P = {.1, 4.3, -5}, x = 540, py = 780, v = 56, slide = 10}},
	{179, 179, "sun", "take", 0, {yaw = -14, d = 12.6, y = 2.4, P = {.1, 4.6, -5}, x = 540, py = 800, v = 58, slide = -14, push = -.25}},
} end
