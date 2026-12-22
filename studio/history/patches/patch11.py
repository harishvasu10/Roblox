# fixes after looking at all 122 stills
F = "../src/film2.luau"; s = open(F, encoding="utf-8").read(); open("../src/film2_v1.luau", "w", encoding="utf-8").write(s)
def rp(a, b, n=None):
    global s
    c = s.count(a); assert c >= 1 and (n is None or c == n), (c, a[:110]); s = s.replace(a, b)
def line(n, new): # replace a whole clip
    global s
    a = s.index(f"\nS[{n}] = ") + 1; e = s.index("\n", a)
    while not (s[e + 1:e + 3] in ("S[", "--", "lo") or s[e + 1:e + 4] == "end"): e = s.index("\n", e + 1)
    s = s[:a] + new.strip("\n") + s[e:]
# leftovers of clip 11, lava light only in lava clips
rp("function H.begin(i)\n", '''local party0, lavaL = {}, {} for _, p in World.Party:GetChildren() do if p.Name == "Spark" or p.Name:sub(1, 4) == "Glow" then party0[#party0 + 1] = p end end for _, p in Sets.Lava:GetChildren() do if p.Name == "LampPoint" then lavaL[#lavaL + 1] = p.PointLight end end
function H.begin(i)
	if i ~= 11 then for _, p in party0 do p.Transparency = 1 local l = p:FindFirstChild("PointLight") if l then l.Brightness = 0 end end end for _, l in lavaL do l.Brightness = 0 end
''')
rp("local function lava(t, drop) FLOORS = true BLK = true", "local function lava(t, drop) FLOORS = true BLK = true for _, l in lavaL do l.Brightness = .8 end")
rp("CROSS = {RA = {72, 0, -52}, LA = {66, 0, 52}}", "CROSS = {RA = {80, 0, -68}, LA = {56, 0, 62}}")
# bus: seen from the front, Mia under its nose
rp("local y = 4.32 + toss + hit place(World.Street.Bus, CF(600, y, 40)", "local y = 4.32 + toss + hit place(World.Street.Bus, CF(600, y, 47.5)")
rp("fly(u, {T = E(600, .1, 38), H = 21, y = 24, p = -3, f = .45, r = 2}, {H = 14.5, y = 8, p = -8, f = .44, r = 0})", "fly(u, {T = E(600, .1, 38), H = 27, y = 26, p = 3, f = .44, v = 34, r = 2}, {H = 21, y = 14, p = 0, f = .45, r = 0})")
rp("fly(u, {T = E(600, .1, 38), H = 11, y = -14, p = -7, f = .42}, {H = 9, y = -6, f = .4})", "fly(u, {T = E(600, .1, 38), H = 16, y = -20, p = -1, f = .43, v = 34}, {H = 13.5, y = -10, p = -2, f = .42})")
line(25, '''S[25] = function(t, u, f, a) room() pose("Hero", at(301.1, .05, HZ - 1, 44), {RA = {92, 0, -4}, LA = {20, 0, -5}, Head = {4, 0, 6}, Torso = {-6}}) face("Hero", "curious") local c = V3(298.9, 5.1 + .12 * sin(t * 4), HZ - 3.6) bub(c, .8)
	fly(u, {T = E(300, 0, HZ - 1), H = 13, y = 10, p = 3, f = .33, r = 2}, {H = 10.4, y = 2, r = 0}) end''')
line(27, '''S[27] = function(t, u, f, a) room() local pk = abs(sin(a * 9)) pose("Lily", at(301, .05, HZ - 1, 46), {RA = {84 + 10 * pk, 0, -2}, LA = {20, 0, -10}, Torso = {-8 * pk}, Head = {2, -6, 6}}) face("Lily", "nervgrin") bub(V3(298.9 - .15 * pk, 3.75, HZ - 3.5 - pk * .15), .95, 1, 1 - .16 * pk)
	fly(u, {T = E(300, 0, HZ - 1, .88), H = 12, y = 8, p = 2, f = .31}, {H = 9.8, y = 0}) end''')
rp('hundred(t, nil, look(10)) for r = 0, 9 do for c = 0, 0 do end end for', 'hundred(t, nil, look(10)) for'); rp(' pose("Host", at(-1.5, 3.7, -47, 180), {Head = {-6, mix(-28, 28, u), 0}, RA = {14, 0, 10}, LA = {-24, 0, -20}})', "")
rp('pose("Hero", at(0, .1, -28, 0), {Head = {16, 0, 0}, RA = {30 * p', 'pose("Hero", at(0, .1, -33, 0), {Head = {16, 0, 0}, RA = {30 * p'); rp("{T = V3(0, 9.6, -45), H = 24, y = 180, p = 0, f = .3, v = 44}, {H = 18, p = -1, f = .3}", "{T = V3(0, 9.6, -45), H = 24, y = 180, p = 7, f = .3, v = 44}, {H = 18.5, p = 6, f = .3}")
rp("LA = {118, 0, 34}", "LA = {88, 0, 26}")
rp("H = 58, y = 170, p = -4, f = .28, v = 48, r = 2}, {H = 46, y = 180, p = -3", "H = 74, y = 172, p = 2, f = .28, v = 48, r = 2}, {H = 63, y = 180, p = 1")
rp("H = 46, y = 186, p = -3, f = .28, v = 48, r = -2}, {H = 52, y = 180", "H = 62, y = 186, p = 1, f = .28, v = 48, r = -2}, {H = 68, y = 180")
rp("{T = V3(5, -7, 36), H = 15, y = 200, p = 26, f = .4, v = 46}, {T = V3(5, 3.5, 35), H = 19, y = 188, p = 14, f = .36}", "{T = V3(5, -3, 35), H = 19, y = 200, p = 24, f = .36, v = 46}, {T = V3(5, 5.7, 35), H = 22, y = 188, p = 14, f = .31}")
rp("T = c.Position + V3(0, 1.5, 0), H = 24, y = 196, p = 22, f = .4}, {H = 20, y = 188, p = 16, f = .4}", "T = c.Position + V3(0, 3.5, 0), H = 18, y = 200, p = 16, f = .36}, {H = 14, y = 190, p = 10, f = .35}")
rp("puff(V3(p.X, p.Y, p.Z + 2), .5, 4, a - .02, .5, 1.2)", "puff(V3(p.X, p.Y, p.Z + z - 1), .5, 3, a - .02, .32, .6)")
rp("H = 62, y = 180, p = 9, f = .28, v = 48}, {H = 52, p = 7}", "H = 72, y = 180, p = 12, f = .27, v = 48}, {H = 62, p = 11}")
rp("(r % 2) * 2 - 1, .1, -8 - r * 5, 180)", "(r % 2) * 2 - 1, .1, -20 - r * 3.2, 180)"); rp('pose("Hero", at(0, .1, -3, 180), {RA = {36, 0, -24}', 'pose("Hero", at(0, .1, -15, 180), {RA = {36, 0, -24}'); rp("H = 58, y = 180, p = 5, f = .27, v = 48}, {H = 63, p = 7}", "H = 62, y = 180, p = 9, f = .27, v = 48}, {H = 68, p = 11}")
rp("H = 50, y = 176, p = 6, f = .28, v = 48}, {H = 57, y = 180, p = 8}", "H = 62, y = 176, p = 11, f = .27, v = 48}, {H = 70, y = 180, p = 13}")
rp("at((i - 5) * 4.1, .1, -14 + abs(i - 5) * .8, 180)", "at((i - 5) * 3.5, .1, -28 + abs(i - 5) * .8, 180)"); rp("H = 54, y = 184, p = 3, f = .27, v = 48}, {H = 60, y = 180}", "H = 61, y = 184, p = 7, f = .27, v = 48}, {H = 66, y = 180}")
# maze
rp("local x = mix(-15, -1.2, ss(.0, .42, a))", "local x = mix(-17, -4.2, ss(.0, .4, a))"); rp("slide(1, x, -32.4, 0) pose", "slide(1, x, -30.2, 0) pose")
rp("mouthBubble(c, a - .26, .55, .5, .5) mouthBubble(c, a - .4, .4, .3, -.5)", "mouthBubble(c, a - .26, .5, .9, 1.7) mouthBubble(c, a - .4, .4, .7, -1.6)")
line(66, '''S[66] = function(t, u, f, a) maze(t) pose("Hero", at(MX, .02, HZ - 60, 0), {RA = {30 + 40 * ss(.5, .9, a), 0, 6}, LA = {20, 0, -6}, Head = {14, 0, 5 * sin(t * 2)}}) stream(t, -54, -100, 13, 9.6) fly(u, {T = V3(MX, 9.4, HZ - 60), H = 15, y = 176, p = 2, f = .26, v = 50}, {H = 13, y = 180, p = 0, f = .25}, "glide") end''')
line(67, '''S[67] = function(t, u, f, a) maze(t) stream(t * 2, -66, -112, 17, 6.6) fly(u, {T = V3(MX, 6.4, HZ - 84), H = 14, y = 172, p = 1, f = .33, v = 52}, {T = V3(MX, 6.4, HZ - 90), H = 14, y = 184, p = 0}, "lin") end''')
rp("stream(t * 1.4, -74, -124, 12, 6.2)", "stream(t * 1.4, -84, -125, 16, 5.6)")
# clicker close-up, sea wide, shove, beam from the right hand
rp("{T = V3(-1.9, 9.1, -44.5), H = 11, y = 196, p = 4, f = .32, v = 40, r = 2}, {T = V3(-1.9, 8.8, -44.8), H = 6.6, y = 190, p = 6, f = .34, r = 0}", "{T = V3(-1.6, 9.1, -40), H = 11, y = 168, p = 6, f = .33, v = 40, r = 2}, {T = V3(-1.6, 9.1, -40), H = 6.4, y = 172, p = 8, f = .35, r = 0}")
rp("{T = V3(0, -4, FZ), H = 44, y = 30, p = 26, f = .36, v = 50}, {H = 78, y = 14, p = 20, f = .34}", "{T = V3(0, 2, FZ), H = 34, y = 156, p = 22, f = .33, v = 50}, {H = 72, y = 170, p = 24, f = .31}")
rp("fly(u, {T = V3(1.4, 4.7, FZ), H = 11.5, y = 188, p = 3, f = .33}, {T = V3(-3.6, 4.2, FZ), H = 17, y = 174, p = 10, f = .33}, \"glide\")", "fly(u, {T = V3(mix(.4, x + 1.6, sh), 4.6 + y * .7, FZ), H = 14, y = 188, p = 3, f = .33}, {H = 16, y = 176, p = 8, f = .33}, \"glide\")")
rp("SRC = V3(1.9, 4.4, FZ - 41.5)", "SRC = V3(-1.9, 4.8, FZ - 41.5)"); rp("zap(V3(1.92, 4.4, FZ - 41.5)", "zap(V3(-1.92, 4.8, FZ - 41.2)"); rp("{T = V3(.8, 5.8, FZ - 44), H = 11, y = 172, p = -1, f = .33}", "{T = V3(-.6, 5.8, FZ - 44), H = 11.5, y = 186, p = -1, f = .33}"); rp("{T = V3(1.2, 5.6, FZ - 43), H = 9.4, y = 160, p = -2}, {H = 8.8, y = 156}", "{T = V3(-1, 5.7, FZ - 43), H = 10.5, y = 204, p = 0}, {H = 9.6, y = 208}")
rp("mouthBubble(at(0, y, FZ - 14, 180), h - .06, 1.3, .1, 0)", "mouthBubble(at(0, y, FZ - 14, 180), h - .06, 1.25, .2, -2)")
# last scene
line(117, '''S[117] = function(t, u, f, a) light("stars") place(TV, CF(0, -300, -64)) local k = ss(.15, .45, a) pose("Hero", at(-1.9, .1, 24, 180 + 8), {Head = {14, 0, 0}, RA = {6}, LA = {6}}) face("Hero", "smile") pose("Rex", at(1.9, .1, 24, 180 - 14 * k), {Head = {mix(10, -2, k), -26 * k, 0}, RA = {20 + 16 * k, 0, 6}, LA = {150 * k, 0, 12}, Torso = {-3}}) face("Rex", "shy") bub(V3(-3.6, 8 + .3 * sin(t * 2), 22), .5) fly(u, {T = E(0, .1, 24), H = 17, y = 186, p = 3, f = .33}, {H = 14, y = 181, p = 2}) end''')
line(118, '''S[118] = function(t, u, f, a) light("stars") place(TV, CF(0, -300, -64)) local l = ss(.1, .35, a) pose("Hero", at(-1.6, .1, 24, 180 + 6), {Head = {2, 26 * ss(.55, .75, a), 0}, RA = {8}, LA = {8}}) face("Hero", a < .5 and "curious" or "joy") pose("Rex", CF(1.9 - .3 * l, .1, 24) * ANG(0, rad(180 - 16 * l), 0), {Torso = {-3, 0, -7 * l}, Head = {2, -24 * l, -4}, RA = {16}, LA = {10}}) face("Rex", a < .75 and "sure" or "smile") bub(V3(-3.4, 7.6 + .3 * sin(t * 2), 22), .5) fly(u, {T = E(.1, .1, 24), H = 14, y = 174, p = 1, f = .33}, {H = 12.4, y = 178}) end''')
rp("mix(0, -34, ss(.35, .65, a)), 0}, RA = {6}, LA = {8 + 8 * tg, 0, -8}", "mix(0, 34, ss(.35, .65, a)), 0}, RA = {6}, LA = {8 + 8 * tg, 0, -8}"); rp("CF(-.6, .1, 24) * ANG(0, rad(180), 0)", "CF(-.4, .1, 24) * ANG(0, rad(180), 0)"); rp("fly(u, {T = E(.8, .1, 24), H = 13, y = 170, p = 5, f = .32}, {H = 10, y = 178, p = 4, f = .32})", "fly(u, {T = E(.9, .1, 24), H = 15, y = 172, p = 5, f = .32}, {H = 12.6, y = 178, p = 4, f = .32})")
line(121, '''S[121] = function(t, u, f, a, d) light("stars") place(TV, CF(0, -300, -64)) local h = d * .42 if a < h then pose("Hero", at(0, .1, 24, 180), {Head = {mix(4, 22, ss(0, .25, a)), 0, 0}, Torso = {3}, RA = {6}, LA = {6}}) face("Hero", "curious") fly(a / h, {T = E(0, .1, 24), H = 10.5, y = 186, p = 2}, {H = 9.4, y = 182, p = -4}) else sky(t, 0, 74 + 5 * u, -50, HR) for i, q in TOWN do pose(q[1], at(q[2] * .9, .1, q[3], 0), {Head = {30}, Torso = {6}}) end fly((a - h) / (d - h), {T = V3(0, 74 + 5 * u, -50), H = 46, y = 180, p = -24, f = .33, v = 52}, {H = 62, p = -27, f = .32}, "glide") end end''')
open(F, "w", encoding="utf-8").write(s)
F = "../src/film.luau"; s = open(F, encoding="utf-8").read()
rp("night = .5, stars = .38, maze = .3", "night = .42, stars = .24, maze = .3")
rp("L.Ambient = C3(132, 126, 150) L.OutdoorAmbient = C3(160, 150, 178) cc.TintColor = C3(252, 248, 255) L.ExposureCompensation = -.05", "L.Ambient = C3(134, 128, 130) L.OutdoorAmbient = C3(158, 150, 152) cc.TintColor = C3(255, 252, 250) L.ExposureCompensation = -.12")
rp("L.Ambient = C3(96, 104, 140) L.OutdoorAmbient = C3(104, 112, 150)", "L.Ambient = C3(112, 114, 130) L.OutdoorAmbient = C3(118, 120, 138)")
open(F, "w", encoding="utf-8").write(s)
F = "../src/world2.luau"; s = open(F, encoding="utf-8").read()
rp("C3(255, 224, 160), 60, 3) lamp(H, O * CF(0, 6, -100), C3(255, 224, 160), 40, 1.2)", "C3(255, 224, 160), 46, 1.1) lamp(H, O * CF(0, 6, -100), C3(255, 224, 160), 36, .5)"); rp("lamp(H, O * CF(0, 13, z), C3(130, 160, 255), 34, 1.5)", "lamp(H, O * CF(0, 13, z), C3(186, 200, 255), 34, .9)"); rp("C3(150, 176, 255), 60, 1.6)", "C3(190, 206, 255), 60, 2.6)")
rp("C3(150, 190, 255), 46, 1.5}, {0, 13, 10, C3(255, 236, 214), 34, 1}", "C3(200, 214, 255), 46, .9}, {0, 13, 10, C3(255, 236, 214), 34, .7}")
open(F, "w", encoding="utf-8").write(s)
F = "../src/world.luau"; s = open(F, encoding="utf-8").read()
rp('tv(V3(33, 25, .2), CF(-3.6, 24, 4.95)', 'tv(V3(33, 25, .2), CF(-3.6, 24, 5.08)'); open(F, "w", encoding="utf-8").write(s); print("ok")
