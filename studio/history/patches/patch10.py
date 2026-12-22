# film.luau: straight centred opening, new light moods, helpers handed to film2; world fixes; all clip times
import json
def edit(F, reps):
    s = open(F, encoding="utf-8").read()
    for a, b in reps:
        assert s.count(a) >= 1, a[:100]; s = s.replace(a, b)
    open(F, "w", encoding="utf-8").write(s)
def rp(x, a, b):
    assert a in x, a[:120]
    return x.replace(a, b)
T = json.load(open("../source/times.json"))["t"]; CUT = [0, 1.27, 2.95, 3.58, 4.78, 6.51, 7.23, 8.45, 9.63, 10.91, 12.05, 13.48, 14.9] + T[13:122] + [135.75]
assert len(CUT) == 123; json.dump(CUT, open("../source/cuts.json", "w"))
s = open("../src/film.luau", encoding="utf-8").read(); open("../src/film_before_full.luau", "w", encoding="utf-8").write(s)
a, b = s.index("local CUT = {"), s.index("Film.cuts = CUT"); s = s[:a] + "local CUT = {" + ", ".join(f"{x:g}" for x in CUT) + "}\n" + s[b:]
# clip 1: hero in the middle, camera goes straight to him; clip 2: straight behind him, TV drops in the middle
a, b = s.index("\tlocal k = settle(u) cam(V3(mix(1.6, 7, k)"), s.index("-- 2 \"a giant TV lands"); s = s[:a] + '''		H.fly(u, {T = V3(0, 4.6, 26), H = 24, y = 180, p = 9, f = .33, v = 46}, {H = 9.5, p = 3, f = .34}, "glide")
	end
''' + s[b:]
a, b = s.index("\tcam(V3(mix(5.5, 2.5, k)"), s.index("-- 3 + 4"); s = s[:a] + '''		cam(V3(sin(t * 71) * sh, mix(11, 12.4, k) + sin(t * 93) * sh, mix(47, 51, k)), V3(0, mix(26, 4, fall) + cos(t * 83) * sh, -64), 50, 0)
	end
''' + s[b:]
s = rp(s, "local fall = cl((t - 1.32) / (hit - 1.32)) local y = 46", "local fall = cl((t - 1.2) / (hit - 1.2)) local y = 40")
# light moods
s = rp(s, 'for _, x in lit do x.Material = ev and Enum.Material.Neon or Enum.Material.Glass x.Color = ev and C3(226, 160, 84) or C3(70, 92, 108) end', 'for _, x in lit do local d = x:FindFirstChildOfClass("Decal") if d then d.Texture = "rbxasset://bubbleboy/" .. (ev and "win_lit.png" or "win_day.png") d.Color3 = ev and Color3.new(1.5, 1.4, 1.3) or Color3.new(1, 1, 1) end end\n\t\tlocal cd = workspace.Terrain:FindFirstChildOfClass("Clouds") if cd then cd.Color = ({dusk = C3(255, 218, 200), lava = C3(255, 200, 176), night = C3(130, 138, 176), stars = C3(96, 104, 144), maze = C3(60, 70, 110), final = C3(196, 170, 220)})[m] or C3(255, 255, 255) cd.Cover = ({night = .5, stars = .38, maze = .3, final = .66})[m] or .62 end')
s = rp(s, 'local ev = m == "dusk" or m == "night"', 'local ev = m == "dusk" or m == "night" or m == "stars" or m == "lava"')
s = rp(s, '\telse L.ClockTime = 9.6', '''		elseif m == "lava" then L.ClockTime = 17.4 L.Brightness = 2.4 L.Ambient = C3(140, 112, 104) L.OutdoorAmbient = C3(176, 142, 130) cc.TintColor = C3(255, 244, 232) L.ExposureCompensation = -.05 atm.Color = C3(255, 190, 150) atm.Decay = C3(190, 110, 90) cc.Saturation = .08 cc.Contrast = .06
		elseif m == "stars" then L.ClockTime = 0 L.Brightness = 2 L.Ambient = C3(128, 132, 164) L.OutdoorAmbient = C3(136, 142, 178) cc.TintColor = C3(255, 255, 255) L.ExposureCompensation = 0 atm.Density = .1 cc.Saturation = .04 cc.Contrast = .04
		elseif m == "maze" then L.ClockTime = 0 L.Brightness = 1.4 L.Ambient = C3(96, 104, 140) L.OutdoorAmbient = C3(104, 112, 150) cc.TintColor = C3(255, 255, 255) L.ExposureCompensation = 0 atm.Density = .1 cc.Saturation = .02 cc.Contrast = .05
		elseif m == "final" then L.ClockTime = 17.55 L.Brightness = 2.4 L.Ambient = C3(132, 126, 150) L.OutdoorAmbient = C3(160, 150, 178) cc.TintColor = C3(252, 248, 255) L.ExposureCompensation = -.05 atm.Color = C3(214, 176, 220) atm.Decay = C3(140, 100, 170) cc.Saturation = .05 cc.Contrast = .05
		else L.ClockTime = 9.6''')
# helpers + second half
s = rp(s, "local S = {}\n", '''local S = {}
local H = {} -- shared with film2
function H.fly(u, a, b, ease) u = cl(u) local k = ease == "lin" and u or ease == "ramp" and ramp(u) or ease == "glide" and (.45 * u + .55 * u * u * (3 - 2 * u)) or settle(u) b = b or {}
	local function g(n, d) local x = a[n] if x == nil then x = d end local z = b[n] if z == nil then z = x end return typeof(x) == "Vector3" and x:Lerp(z, k) or mix(x, z, k) end
	local T0, HH, yaw, p, f, v, xo = g("T"), g("H"), rad(g("y", 0)), rad(g("p", 4)), g("f", .34), g("v", 42), g("x", 0)
	local F = -ANG(0, yaw, 0).LookVector * cos(p) - V3(0, sin(p), 0) local R = F:Cross(V3(0, 1, 0)).Unit local U = R:Cross(F)
	local D = HH / 2 / math.tan(rad(v) / 2) local C = T0 - F * D - U * ((.5 - f) * HH) - R * (xo * HH * 9 / 16) + (H.shake or V3())
	local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = 2 * math.deg(math.atan(math.tan(rad(v) / 2) * 9 / 16))
	Film.cf = CFrame.lookAt(C, C + F, U) * ANG(0, 0, rad(90 + g("r", 0))) c.CFrame = Film.cf c.Focus = CF(T0) end
''')
s = rp(s, "local TIP, tip = {9.5, 0,", "local TIP, tip = {0, 0,")
s = rp(s, "for n = 1, 12 do if t >= CUT[n] - 1e-4", "for n = 1, #CUT - 1 do if t >= CUT[n] - 1e-4")
s = rp(s, "table.clear(used) local f", "if t >= 900 then i = 900 end table.clear(used) H.begin(i) local f")
s = rp(s, "if i ~= 8 then for _, p in Cast.Static", "if i ~= 8 and not H.static[i] then for _, p in Cast.Static")
s = rp(s, "if i ~= 2 and i ~= 12 then for _, p in dust", "if i ~= 2 and i ~= 12 and not H.dust[i] then for _, p in dust")
s = rp(s, "if i ~= 12 then for _, p in streaks do", "if i ~= 12 and not H.fast[i] then for _, p in streaks do")
s = rp(s, "tip = TIP[i] S[i](t, (t - CUT[i]) / (CUT[i + 1] - CUT[i]), f) hideUnused() return i", "tip = TIP[i] or 0 local c0, c1 = CUT[i] or 900, CUT[i + 1] or 901 S[i](t, (t - c0) / (c1 - c0), f, t - c0, c1 - c0) H.finish() hideUnused() return i")
s = rp(s, "\nreturn Film", '''
for k, v in {cl = cl, ss = ss, mix = mix, settle = settle, ramp = ramp, pop = pop, pose = pose, face = face, at = at, idle = idle, walk = walk, place = place, screen = screen, light = light, puff = puff, crowd = crowd, stage = stage, party = party, cam = cam, TV = TV, gui = gui, parts = parts, heads = heads, cur = cur, streaks = streaks, Film = Film, CUT = CUT} do H[k] = v end
require(script.Parent:WaitForChild("Film2"))(H, S)
return Film''')
s = rp(s, 'if p.Name == "Head" and p:FindFirstChild("smile") then', 'if (p.Name == "Head" and p:FindFirstChild("smile")) or p.Name == "HostScreen" then')
s = rp(s, "local function screen(mode, f) -- title | noise | off\n", '''local WORDS = {"LAST", "KID", "STANDING"} local shown
local function words(w) if shown == w then return end shown = w local i = 0 for _, x in gui:GetChildren() do if x.Name == "Title" then i += 1 x.Text = w[i] end end end
local function screen(mode, f, w) -- title | noise | off
	words(w or WORDS)
''')
open("../src/film.luau", "w", encoding="utf-8").write(s)
# world: cloth and plaster keep their own colour, softer hallway light, cake clean, deeper stage, bright doorway behind the TV screen
w = open("../src/world.luau", encoding="utf-8").read()
w = rp(w, "t.StudsPerTileV = st t.Parent = p end\n\tcnt += 1", "t.StudsPerTileV = st if tex == \"fabric\" or tex == \"plaster\" then t.Transparency = .55 end t.Parent = p end\n\t\tif tex == \"fabric\" or tex == \"plaster\" then p.Material = M.SmoothPlastic end cnt += 1")
a, b = w.index("Cyl(Y, 4.8, .15, Q"), w.index("for i = 0, 9 do local a = i / 10"); w = w[:a] + w[a:b].replace("M.Plaster", "M.SmoothPlastic") + w[b:]
w = rp(w, 'sg.LightInfluence = 0 sg.Brightness = 1.6', 'tv(V3(33, 25, .2), CF(-3.6, 24, 4.95), C3(206, 232, 255), M.Neon).Name = "Portal" sg.LightInfluence = 0 sg.Brightness = 1.6')
w = rp(w, "for i = 0, 16 do local b = P(St", "P(St, V3(34, 3.4, 7), CF(0, 1.68, -56.5), C3(48, 40, 66), M.Metal) P(St, V3(34, .5, 7), CF(0, 3.44, -56.5), C3(120, 82, 60), M.WoodPlanks)\nfor i = 0, 16 do local b = P(St")
w = rp(w, "b(V3(.8, .8, 20), CF(-1.5, 1.1, 0)", "b(V3(.8, .8, 20), CF(1.5, 1.1, 0)")
open("../src/world.luau", "w", encoding="utf-8").write(w)
edit("../src/world2.luau", [("C3(255, 246, 228), 26, .75)", "C3(255, 246, 228), 26, .42)"), ("CF(0, -.5, 40), C3(255, 255, 255), nil, {Reflectance = .04})", "CF(0, -.5, 40), C3(196, 194, 188), nil, {Reflectance = .04})")])
print("ok", len(CUT))
