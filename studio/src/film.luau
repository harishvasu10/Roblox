-- The film: Film.at(t) puts every character, prop, light and the camera where they belong at second t
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB
local Film = {fps = 30, len = 14.9}
local Cast, World, L = workspace:WaitForChild("Cast"), workspace:WaitForChild("World"), game:GetService("Lighting")
local rad, sin, cos, abs = math.rad, math.sin, math.cos, math.abs
local function cl(x) return math.clamp(x, 0, 1) end
local function ss(a, b, t) local x = cl((t - a) / (b - a)) return x * x * (3 - 2 * x) end
local function mix(a, b, k) return a + (b - a) * k end
local function settle(u) u = cl(u) return .86 * (1 - (1 - u) ^ 3.2) + .14 * u end -- fast, then drift
local function ramp(u) u = cl(u) return .35 * u + .65 * u * u end
local function pop(a, d, t) local x = cl((t - a) / d) return 1 + 2.2 * (x - 1) ^ 3 + 1.2 * (x - 1) ^ 2 end -- overshoot
-- characters
local parts, heads = {}, {}
for _, m in Cast:GetChildren() do if m.Name ~= "Static" then local l = {} for _, p in m:GetChildren() do if p:IsA("BasePart") then l[#l + 1] = {p, p:GetAttribute("Limb"), p:GetAttribute("Off")} if (p.Name == "Head" and p:FindFirstChild("smile")) or p.Name == "HostScreen" then heads[m.Name] = p end end end parts[m.Name] = l end end
local used = {}
local function e(v) return v and ANG(rad(v[1] or 0), rad(v[2] or 0), rad(v[3] or 0)) or CF() end
-- root = feet position + facing; q = angles for RA LA RL LL Head Torso
local function pose(n, root, q)
	used[n] = true q = q or {}
	local s = Cast[n]:GetAttribute("Scale") local tr = root * CF(0, 3 * s, 0) * CF((q.off or V3()) * s) * e(q.Torso)
	local F = {Torso = tr, Head = tr * CF(0, s, 0) * e(q.Head) * CF(0, .5 * s, 0), RA = tr * CF(1.5 * s, .5 * s, 0) * e(q.RA) * CF(0, -.5 * s, 0), LA = tr * CF(-1.5 * s, .5 * s, 0) * e(q.LA) * CF(0, -.5 * s, 0),
		RL = tr * CF(.5 * s, -s, 0) * e(q.RL) * CF(0, -s, 0), LL = tr * CF(-.5 * s, -s, 0) * e(q.LL) * CF(0, -s, 0)}
	for _, p in parts[n] do p[1].CFrame = F[p[2]] * p[3] end
	return F
end
local cur = {}
local function face(n, f) local h = heads[n] if h and cur[n] ~= f then for _, d in h:GetChildren() do if d:IsA("Decal") then d.Transparency = d.Name == f and 0 or 1 end end cur[n] = f end end
local function hideUnused() for n, l in parts do if not used[n] then for _, p in l do p[1].CFrame = CF(0, -300, 0) end end end end
local function at(x, y, z, deg) return CF(x, y, z) * ANG(0, rad(deg or 0), 0) end -- deg 0 looks at -Z (the TV), 180 looks at +Z
local function idle(t, k) k = k or 0 local a = sin(t * 3.1 + k) return {RA = {2 + a * 2, 0, 4}, LA = {2 - a * 2, 0, -4}, Head = {a * 2, sin(t * 1.7 + k) * 4, 0}, off = V3(0, 0, 0)} end
-- camera: portrait picture, recorded sideways
-- how far each clip tips the camera down, so eyes sit near 35% of the height and captions stay clear of faces
local TIP, tip = {0, 0, 4, 3, 4, 3, 0, 2, 6.5, 0, 3, 3}, 0
local function cam(pos, look, vfov, roll)
	local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable
	c.FieldOfView = 2 * math.deg(math.atan(math.tan(rad(vfov) / 2) * 9 / 16))
	Film.cf = CFrame.lookAt(pos, look) * ANG(rad(-tip), 0, 0) * ANG(0, 0, rad(90 + (roll or 0))) c.CFrame = Film.cf c.Focus = CF(look)
end
-- props
local TV, St, FX = World.TV, World.Stage, World.FX
local function place(m, cf) for _, p in m:GetChildren() do local o = p:GetAttribute("Off") if o then p.CFrame = cf * o end end end
local gui = TV.Screen.Gui.BG
local WORDS = {"LAST", "KID", "STANDING"} local shown
local function words(w) if shown == w then return end shown = w local i = 0 for _, x in gui:GetChildren() do if x.Name == "Title" then i += 1 x.Text = w[i] end end end
local function screen(mode, f, w) -- title | noise | off
	words(w or WORDS)
	for _, x in gui:GetChildren() do
		if x.Name == "Title" then x.Visible = mode == "title" elseif x.Name:sub(1, 5) == "Noise" then x.ImageTransparency = (mode == "noise" and tonumber(x.Name:sub(6)) == f % 4) and 0 or 1 elseif x.Name == "Ray" then x.Visible = mode == "title" or mode == "rays" end end
	gui.BackgroundColor3 = mode == "off" and C3(20, 22, 30) or C3(255, 255, 255)
end
for _, x in gui:GetChildren() do if x.Name == "Ray" then x:SetAttribute("R", x.Rotation) end end
local nights, bulbs, lit = {}, {}, {}
for _, d in World:GetDescendants() do if d.Name == "Night" then nights[#nights + 1] = d elseif d.Name == "Bulb" then bulbs[#bulbs + 1] = d elseif d.Name == "WinLit" then lit[#lit + 1] = d end end
local atm = L:FindFirstChildOfClass("Atmosphere") or Instance.new("Atmosphere", L)
local cc = L:FindFirstChild("Grade") or Instance.new("ColorCorrectionEffect", L) cc.Name = "Grade"
local look
local SL = require(script.Parent:WaitForChild("SensLight"))
local function light(m)
	if look == m then return end look = m SL.apply(m)
	L.LightingStyle = Enum.LightingStyle.Realistic L.GlobalShadows = true L.EnvironmentDiffuseScale = 1 L.EnvironmentSpecularScale = .6 L.GeographicLatitude = 35
	local ev = m == "dusk" or m == "night" or m == "stars" or m == "lava"
	for _, x in nights do x.Brightness = ev and 1.5 or 0 end for _, x in bulbs do x.Material = ev and Enum.Material.Neon or Enum.Material.Glass end
	for _, x in lit do local d = x:FindFirstChildOfClass("Decal") if d then d.Texture = "rbxasset://bubbleboy/" .. (ev and "win_lit.png" or "win_day.png") d.Color3 = ev and Color3.new(1.5, 1.4, 1.3) or Color3.new(1, 1, 1) end end
		local cd = workspace.Terrain:FindFirstChildOfClass("Clouds") if cd then cd.Color = ({dusk = C3(255, 218, 200), lava = C3(255, 200, 176), night = C3(130, 138, 176), stars = C3(96, 104, 144), maze = C3(60, 70, 110), final = C3(196, 170, 220)})[m] or C3(255, 255, 255) cd.Cover = ({night = .42, stars = .24, maze = .3, final = .66})[m] or .62 end
	atm.Density = .25 atm.Haze = 0 atm.Glare = 0 atm.Offset = .1
	if m == "dusk" then L.ClockTime = 17.1 L.Brightness = 3 L.Ambient = C3(120, 114, 128) L.OutdoorAmbient = C3(172, 154, 150) cc.TintColor = C3(255, 247, 238) L.ExposureCompensation = -.05 atm.Color = C3(255, 206, 176) atm.Decay = C3(190, 130, 130) cc.Saturation = .06 cc.Contrast = .05
	elseif m == "night" then L.ClockTime = 19.2 L.Brightness = 1.6 L.Ambient = C3(120, 126, 156) L.OutdoorAmbient = C3(130, 138, 172) cc.TintColor = C3(255, 255, 255) L.ExposureCompensation = -.15 cc.Saturation = .04 cc.Contrast = .05
	elseif m == "room" then L.ClockTime = 14 L.Brightness = 2 L.Ambient = C3(128, 122, 116) L.OutdoorAmbient = C3(130, 128, 124) L.ExposureCompensation = -.1 cc.Saturation = .05 cc.Contrast = .04
		elseif m == "lava" then L.ClockTime = 17.4 L.Brightness = 2.4 L.Ambient = C3(140, 112, 104) L.OutdoorAmbient = C3(176, 142, 130) cc.TintColor = C3(255, 244, 232) L.ExposureCompensation = -.05 atm.Color = C3(255, 190, 150) atm.Decay = C3(190, 110, 90) cc.Saturation = .08 cc.Contrast = .06
		elseif m == "stars" then L.ClockTime = 0 L.Brightness = 2 L.Ambient = C3(128, 132, 164) L.OutdoorAmbient = C3(136, 142, 178) cc.TintColor = C3(255, 255, 255) L.ExposureCompensation = 0 atm.Density = .1 cc.Saturation = .04 cc.Contrast = .04
		elseif m == "maze" or m == "mazetop" then L.ClockTime = 0 L.Brightness = 1.4 L.Ambient = C3(112, 114, 130) L.OutdoorAmbient = C3(118, 120, 138) cc.TintColor = C3(255, 255, 255) L.ExposureCompensation = m == "mazetop" and -1.35 or 0 atm.Density = .1 cc.Saturation = .02 cc.Contrast = .05
		elseif m == "final" then L.ClockTime = 17.55 L.Brightness = 2.4 L.Ambient = C3(134, 128, 130) L.OutdoorAmbient = C3(158, 150, 152) cc.TintColor = C3(255, 252, 250) L.ExposureCompensation = -.12 atm.Color = C3(214, 176, 220) atm.Decay = C3(140, 100, 170) cc.Saturation = .05 cc.Contrast = .05
		else L.ClockTime = 9.6 L.Brightness = 3 L.Ambient = C3(110, 114, 122) L.OutdoorAmbient = C3(160, 152, 148) cc.TintColor = C3(255, 249, 242) L.ExposureCompensation = 0 atm.Color = C3(200, 214, 230) atm.Decay = C3(140, 160, 190) cc.Saturation = .08 cc.Contrast = .05 end
end
local dust, streaks = {}, {} for _, p in FX:GetChildren() do if p.Name == "Dust" then dust[#dust + 1] = p else streaks[#streaks + 1] = p end end
local function puff(c, r0, r1, age, life, size) for i, p in dust do local u = cl(age / life) local a = i * 2.399 local k = .6 + (i * 37 % 10) / 14
	if age <= 0 or u >= 1 then p.Transparency = 1 else local r = mix(r0, r1 * k, 1 - (1 - u) ^ 3) p.CFrame = CF(c + V3(cos(a) * r, .4 + u * size * 1.1 * k, sin(a) * r * .55)) local z = size * k * (.5 + u) p.Size = V3(z, z, z) p.Transparency = .1 + .9 * u * u end end end
-- town crowd standing in rows facing the TV
local function crowd(t, skip, startled)
	local k = 0
	for i = 1, 20 do if not (skip and skip[i]) then local row = math.floor((i - 1) / 5) local col = (i - 1) % 5 local x = (col - 2) * 7.4 + (row % 2) * 3 - 1.5 local z = -16 + row * 9.5
		if abs(x) < 3.6 and z > 5 then x += x >= 0 and 4.5 or -4.5 end
		local q = idle(t, i) q.Head = {12, sin(t * 1.3 + i) * 5, 0} local j = 0
		if startled and t > startled then local a = t - startled local d = math.exp(-a * 3) j = abs(sin(a * 9)) * .5 * d q.RA = {60 * d, 0, 20 * d} q.LA = {60 * d, 0, -20 * d} q.Torso = {-7 * d, 0, 0} end
		pose("Kid" .. i, at(x, .1 + j, z, 0), q) face("Kid" .. i, "worried") end end
end
local function walk(ph, a) local s = sin(ph) return {RL = {s * a}, LL = {-s * a}, RA = {-s * a}, LA = {s * a}, off = V3(0, -2 * (1 - cos(rad(a * s))) * .85 + abs(cos(ph)) * .12, 0)} end

local CUT = {0, 1.27, 2.95, 3.58, 4.78, 6.51, 7.23, 8.45, 9.63, 10.91, 12.05, 13.48, 14.9, 16, 16.68, 17.75, 18.63, 19.76, 20.65, 21.77, 22.73, 23.24, 24.3, 25.55, 26.48, 27.55, 29.34, 30.18, 31.16, 32.13, 32.96, 33.66, 34.26, 35.11, 35.97, 36.74, 37.53, 39, 40.26, 41.62, 42.23, 43.49, 45.32, 46.51, 48.63, 49.74, 51.43, 52.39, 53.19, 53.91, 55.36, 56.28, 57.8, 58.71, 59.2, 60.74, 61.98, 63.24, 64.34, 65.67, 67.02, 68.08, 69, 70.11, 70.53, 71.31, 72.86, 73.85, 75.01, 76.57, 78.57, 79.61, 80.27, 81.34, 82.07, 83.69, 84.67, 85.04, 86.05, 88.13, 88.9, 89.76, 91.27, 92.35, 93.43, 94.87, 96.71, 97.69, 98.89, 100.32, 101.05, 103.08, 104.17, 104.77, 105.99, 106.98, 108, 108.75, 110.02, 111.23, 112.26, 112.69, 113.98, 115, 115.72, 117.42, 118.59, 120.52, 121.77, 122.61, 124.11, 124.96, 125.7, 127.25, 128.14, 129.27, 130.36, 131.25, 132.23, 133.31, 134.22, 135.19, 135.75}
Film.cuts = CUT
local S = {}
local H = {} -- shared with film2
function H.fly(u, a, b, ease) u = cl(u) local k = ease == "lin" and u or ease == "ramp" and ramp(u) or ease == "glide" and (.45 * u + .55 * u * u * (3 - 2 * u)) or settle(u) b = b or {}
	local function g(n, d) local x = a[n] if x == nil then x = d end local z = b[n] if z == nil then z = x end return typeof(x) == "Vector3" and x:Lerp(z, k) or mix(x, z, k) end
	local T0, HH, yaw, p, f, v, xo = g("T"), g("H"), rad(g("y", 0)), rad(g("p", 4)), g("f", .34), g("v", 42), g("x", 0)
	local F = -ANG(0, yaw, 0).LookVector * cos(p) - V3(0, sin(p), 0) local R = F:Cross(V3(0, 1, 0)).Unit local U = R:Cross(F)
	local D = HH / 2 / math.tan(rad(v) / 2) local C = T0 - F * D - U * ((.5 - f) * HH) - R * (xo * HH * 9 / 16) + (H.shake or V3())
	local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = 2 * math.deg(math.atan(math.tan(rad(v) / 2) * 9 / 16))
	Film.cf = CFrame.lookAt(C, C + F, U) * ANG(0, 0, rad(90 + g("r", 0))) c.CFrame = Film.cf c.Focus = CF(T0) end
-- 1 "In this world, once a year,"  launch back
S[1] = function(t, u, f)
	light("dusk") screen("off", f) place(TV, CF(0, 400, -64)) crowd(t)
	local q = idle(t) q.Head = {mix(0, 22, ss(.45, .8, t)), mix(0, -14, ss(.4, .8, t)), 0} q.RA = {mix(4, 24, ss(.4, .9, t)), 0, 8} pose("Hero", at(0, .1, 26, 172), q) face("Hero", t < .5 and "smile" or "curious")
		H.fly(u, {T = V3(0, 4.6, 26), H = 24, y = 180, p = 9, f = .33, v = 46}, {H = 9.5, p = 3, f = .34}, "glide")
	end
-- 2 "a giant TV lands in town,"  over the hero's shoulder, TV drops on "lands"
S[2] = function(t, u, f)
	light("dusk") local hit = 2.12 local fall = cl((t - 1.2) / (hit - 1.2)) local y = 40 * (1 - fall * fall) local a = t - hit
	if a > 0 then y = abs(sin(a * 11)) * 1.6 * math.exp(-a * 7) end
	screen(a > .3 and "title" or "noise", f) place(TV, CF(0, y, -64) * ANG(0, 0, rad(a > 0 and sin(a * 20) * 2.4 * math.exp(-a * 6) or 3 * (1 - fall))))
	crowd(t, nil, hit) puff(V3(0, 0, -58), 14, 44, a, 1.0, 4)
	local d = a > 0 and math.exp(-a * 3) or 0 pose("Hero", at(0, .1 + (a > 0 and abs(sin(a * 9)) * .6 * d or 0), 26, 0), {Head = {mix(34, 14, fall), 0, 0}, RA = {10 + 80 * d, 0, 8 + 25 * d}, LA = {10 + 80 * d, 0, -8 - 25 * d}, Torso = {-10 * d, 0, 0}})
	face("Hero", "startled") local k = settle(u) local sh = a > 0 and math.exp(-a * 5) * .7 or 0
		cam(V3(sin(t * 71) * sh, mix(11, 12.4, k) + sin(t * 93) * sh, mix(47, 51, k)), V3(0, mix(31, 9.5, fall) + cos(t * 83) * sh, -64), 50, 0)
	end
-- 3 + 4 "and every kid / has to play its game show."  one slide along the faces, landing on hero and Lily
local ROW = {"Kid3", "Kid7", "Kid1", "Kid14", "Kid10", "Kid6", "Hero", "Lily", "Kid9", "Kid5"}
local function row(t)
	light("dusk") screen("title", 0) place(TV, CF(0, 0, -64)) puff(V3(), 0, 0, 0, 1, 1)
	for i, n in ROW do local q = idle(t, i) local up = ss(2.95 + i * .1, 3.25 + i * .1, t) q.Head = {mix(-14, 13, up), 0, 0}
		if n == "Hero" then local w = ss(3.7, 4.0, t) q.RA = {mix(5, 24, w), 0, -10 * w} q.LA = {mix(5, 24, w), 0, 10 * w} end
		if n == "Lily" then local w = ss(3.9, 4.2, t) q.LA = {28 * w, 0, -22 * w} q.Head = {13, 26 * w, 0} end
		pose(n, at((i - 6) * 4.5, .1, -8, 0), q) face(n, n == "Hero" and (t < 3.95 and "worried" or "nervgrin") or n == "Lily" and "scared" or ({"curious", "worried", "startled"})[i % 3 + 1]) end
	for i, k in {2, 4, 8, 11, 12, 13, 15, 16, 17, 18} do pose("Kid" .. k, at((i - 5.7) * 5.2, .1, 2.5 + (i % 2) * 2, 0), idle(t, k)) face("Kid" .. k, "worried") end
end
S[3] = function(t) row(t) local k = (t - 2.95) / .63 cam(V3(mix(-19, -11, k), 5.2, -21.5), V3(mix(-17.5, -9.5, k), 4, -8), 44, 1.5) end
S[4] = function(t, u) row(t) local k = settle(u) cam(V3(mix(-5, 6.2, k), mix(5.4, 5, k), mix(-22, -25, k)), V3(mix(-3, 5.7, k), 3.75, -8), mix(44, 47, k), mix(-1.5, 1, k)) end
-- 5 "It's called Last Kid Standing."  from the ground, looking up at the giant screen
S[5] = function(t, u, f)
	light("dusk") screen("title", f) local b = 1 + .025 * sin(t * 8) for i, x in gui:GetChildren() do if x.Name == "Ray" then x.Rotation = x:GetAttribute("R") + (t - 4.78) * 22 end end
	place(TV, CF(0, 0, -64) * CF(0, .2 * abs(sin(t * 6)), 0))
	for i, n in {"Kid2", "Kid12", "Kid8", "Kid4", "Kid13"} do local q = idle(t, i) q.Head = {26, 0, 0} local h = ss(5.2 + i * .06, 5.5 + i * .06, t) q.RA = {160 * h * (i % 2), 0, 6} q.LA = {150 * h * ((i + 1) % 2), 0, -6} pose(n, at((i - 3) * 5.2, .1, -30.5, 0), q) end
	local k = settle(u) cam(V3(mix(-7, 1.5, k), mix(1.8, 2.6, k), mix(24, 13, k)), V3(-2.6, mix(20, 18.6, k), -58), 50, mix(-3, -1, k))
end
-- 6 "Lose a round,"  the kid trips on the stage
local function stage(t, f) light("dusk") screen("rays", f) place(TV, CF(0, 0, -64)) end
S[6] = function(t, u, f)
	stage(t, f) local a = ss(6.55, 6.85, t) local g = ss(6.75, 7.1, t)
	pose("Loser", at(mix(-6.5, -4, a), 3.7, -45, 180 + 8 * a), {Torso = {-26 * a + 12 * g, 0, 10 * a}, RA = {60 + 70 * a, 0, 40 * a}, LA = {40 + 60 * a, 0, -50 * a}, RL = {34 * a}, LL = {-30 * a}, Head = {-4, 6, 0}, off = V3(0, -.2 * a, 0)}) face("Loser", t < 6.7 and "startled" or "scared")
	pose("Host", at(6, 3.7, -47, 200), idle(t)) local k = settle(u) cam(V3(mix(-10, -5.5, k), mix(6, 7, k), mix(-22, -29, k)), V3(-4.2, 6.9, -45), 40, mix(3, -1, k))
end
-- 7 "and the host clicks his clicker,"
S[7] = function(t, u, f)
	stage(t, f) local up = ss(7.25, 7.55, t) local press = ss(7.62, 7.68, t) - ss(7.8, 7.95, t)
	pose("Host", at(4.5, 3.7, -46, 196), {RA = {mix(10, 104, up) + press * 9, 0, 34 * up}, LA = {-24 * up, 0, -26 * up}, Torso = {-5 * up + 4 * press, 0, 0}, Head = {-4 + 7 * press, 0, sin(t * 7) * 4}})
	for _, p in Cast.Host:GetChildren() do if p.Name == "Button" then p.Color = press > .5 and C3(255, 240, 120) or C3(255, 40, 50) end end
	local k = settle(u) cam(V3(mix(-6, 1.2, k), mix(6.5, 7.4, k), mix(-22, -28.5, k)), V3(4, 8, -46), 43, mix(-3, 1, k))
end
-- 8 "and you turn into static."
S[8] = function(t, u, f)
	stage(t, f) local st, go = 8.82, 9.12 local cf = at(-4, 3.7, -45, 180) local k = settle(u * 1.35)
	if t < st then local z = ss(8.5, 8.8, t) local j = sin(t * 90) * .06 pose("Loser", cf * CF(j, 0, 0), {RA = {150 * z, 0, 30 * z}, LA = {150 * z, 0, -30 * z}, Head = {8 * z, 0, 0}, RL = {0, 0, 6}, LL = {0, 0, -6}}) face("Loser", "yell") end
	pose("Host", at(6.4, 3.7, -48, 196), {RA = {98, 0, 0}, LA = {10, 0, -8}})
	for i, p in Cast.Static:GetChildren() do local h = p:GetAttribute("Home") local n = (i * 7919 + f * 104729) % 997 / 997 local m = (i * 31 % 17) / 17
		local on = t >= st or (t > 8.55 and n < (t - 8.55) * 2.2)
		if on then local a = math.max(0, t - go - h.Y * -.03 - m * .12) local y = math.max(.25, h.Y - 26 * a * a) local gone = y <= .26
			p.CFrame = cf * CF(h.X * (1 + a * 1.3) + (n - .5) * .16, y, h.Z * (1 + a * 1.6) + (m - .5) * a * 5) * ANG(a * 7 * m, a * 5, 0) local g = 35 + n * 215 p.Color = C3(g, g, g + 4) p.Size = V3(1, 1, 1) * (.5 * (gone and math.max(.12, 1 - (t - go - .4) * 1.6) or 1)) else p.CFrame = CF(0, -300, 0) end end
	cam(V3(mix(-1, -4.6, k), mix(9.5, 7.2, k), mix(-14, -29.5, k)), V3(-4, mix(7, 6.6, k), -45), 41, mix(4, 0, k) + sin(t * 60) * .5 * (t > st and math.exp(-(t - st) * 6) or 0))
end
-- 9 "Tonight, it's my turn."
S[9] = function(t, u, f)
	light("night") local B = World.Bedroom B.TVGlow.PointLight.Brightness = .7 B.TVGlow.PointLight.Color = C3(170, 180, 255)
	local g = ss(10.1, 10.35, t) local blink = t > 9.86 and t < 9.96
	pose("HeroWindow", CF(0, 5.2, 603.0) * ANG(0, 0, 0), {RA = {mix(16, 40, g), 0, mix(5, -14, g)}, LA = {mix(16, 40, g), 0, mix(-5, 14, g)}, Head = {mix(3, -6, g), sin(t * 2) * 5, 0}, Torso = {-3, 0, 0}, off = V3(0, .06 * sin(t * 5), 0)}) face("HeroWindow", blink and "blink" or t < 10.1 and "worried" or "gulp")
	local k = settle(u) cam(V3(mix(-4.4, -1.2, k), mix(10.6, 10.9, k), mix(575, 579.5, k)), V3(0, 10.6, 603), 38, mix(2, -.5, k))
end
-- 10 "You see, every kid here gets"   11 "a power on their tenth birthday."
local Q = V3(-600, 0, 0)
local function party(t, f)
	light("room") local n = 0 for _, x in World.Party:GetChildren() do if x.Name == "Flame" then n += 1 local h = x:GetAttribute("Home") x.CFrame = CF(h + V3(sin(t * 17 + n) * .02, .03 * sin(t * 23 + n * 2), 0)) x.Size = V3(.62, .86 + .1 * sin(t * 29 + n * 3), .02) end end
	World.Party.CakeLight.PointLight.Brightness = .8 + .15 * sin(t * 19)
end
local function guests(t) for i, g in {{"Kid7", -7.6, 6.4, -24}, {"Kid10", 7.4, 6.6, 26}, {"Kid4", -4.6, 9, -10}, {"Kid9", 4.4, 9.2, 12}} do local a = abs(sin(t * 9 + i)) pose(g[1], CF(Q + V3(g[2], a * .25, g[3])) * ANG(0, rad(g[4]), 0), {RA = {80 + 14 * a, 0, -24 + 20 * a}, LA = {80 + 14 * a, 0, 24 - 20 * a}, Head = {-6, 0, sin(t * 6 + i) * 6}}) face(g[1], "joy") end end
S[10] = function(t, u, f)
	party(t, f) guests(t) local a = ss(10.95, 11.4, t) pose("Birthday", CF(Q + V3(0, 2.7, 5.6 - .6 * a)), {Torso = {-9 * a, 0, 0}, Head = {-9 * a, 0, 5 * sin(t * 5)}, RA = {52, 0, -8}, LA = {52, 0, 8}}) face("Birthday", "amazed")
	local k = settle(u) cam(Q + V3(mix(-5.5, -1.4, k), mix(10, 7.6, k), mix(-15, -12, k)), Q + V3(0, mix(5, 5.7, k), 2), 42, mix(-3.5, -1, k))
end
S[11] = function(t, u, f)
	party(t, f) guests(t) local z = ss(12.1, 12.45, t) local on = ss(12.2, 12.5, t)
	local F = pose("Birthday", CF(Q + V3(0, 2.7 + .6 * on + .1 * sin(t * 6), 5)), {RA = {mix(40, 148, z), 0, 26 * z}, LA = {mix(40, 148, z), 0, -26 * z}, Head = {8 * z, 0, 0}, RL = {-6 * on, 0, 5 * on}, LL = {6 * on, 0, -5 * on}}) face("Birthday", t < 12.25 and "startled" or t < 13.0 and "amazed" or "joy")
		local hp = {} for n, h in {{"R", F.RA}, {"L", F.LA}} do local c = (h[2] * CF(0, -1.75, 0)).Position hp[n] = c local o = World.Party["Orb" .. h[1]] local r = 3.1 * on * (1 + .05 * sin(t * 19 + n)) o.CFrame = CF(c + V3(0, 0, -.7)) o.Size = V3(1, 1, .02) * V3(math.max(.05, r), math.max(.05, r), 1) for q = 1, 3 do local im = o.SurfaceGui["I" .. q] im.ImageTransparency = on > .02 and ({.15, 0, .1})[q] or 1 im.Rotation = ({40, -170, 260})[q] * t + n * 60 end
			o.PointLight.Brightness = .55 * on end
		local n = 0 for _, x in World.Party:GetChildren() do if x.Name == "Star" then n += 1 local tw = .6 + .4 * sin(t * 21 + n * 2.1) local pos, z
			if n <= 18 then local k = ((n / 18 + t * .55) % 1) local w = sin(k * math.pi) pos = hp[1]:Lerp(hp[2], k) + V3(0, 2.1 * w + .22 * sin(k * 18 + t * 9), -.5 - .5 * w) z = (.34 + .3 * w) * tw else local h = (n * 13 % 22) / 22 local a = n * 2.4 + t * 2.4 local up = (h + t * .5) % 1 pos = Q + V3(cos(a) * (2.5 - up), 3.4 + up * 6, 5 + sin(a) * 1.6) z = .42 * tw * (1 - up) end
			x.CFrame = CF(pos) x.Size = V3(math.max(.05, z * on), math.max(.05, z * on), .02) x.SurfaceGui.I.ImageTransparency = on > .05 and .05 or 1 x.SurfaceGui.I.Rotation = t * 60 + n * 30 end end
	local k = cl(u) k = .55 * settle(k) + .45 * k cam(Q + V3(mix(3.6, .4, k), mix(7.6, 7.2, k), mix(-14.5, -10.5, k)), Q + V3(0, mix(5.9, 6.7, k), 5), 42, mix(2.5, 0, k))
end
-- 12 "Rex can run faster than a car."
S[12] = function(t, u, f)
	light("day") local a = t - 13.48 local carZ = 26 - 46 * a local rz = 33 - 46 * a - 20 * ss(13.62, 14.5, t) - 5 * a
	place(World.Street.RaceCar, CF(605.5, .02 * sin(t * 40), carZ)) for _, p in World.Street.RaceCar:GetChildren() do if p.Name == "Wheel" then p.CFrame = CF(605.5, 0, carZ) * p:GetAttribute("Off") * ANG(-a * 34, 0, 0) end end
	local ph = t * 27 local q = walk(ph, 62) q.Torso = {-16, 0, 0} q.RA = {-sin(ph) * 70 + 14, 0, 6} q.LA = {sin(ph) * 70 + 14, 0, -6} q.Head = {12, t > 14.1 and -38 * ss(14.1, 14.3, t) or 0, 0} pose("Rex", CF(596.5, .15, rz), q) face("Rex", t < 14.1 and "smile" or "proud")
	pose("Kid3", at(605.5 - 1.2, .3, carZ + .4, 0), {RA = {80}, LA = {80}, Torso = {0, 0, 0}, Head = {0, t > 14 and 50 or 0, 0}, off = V3(0, -1.0, 0)}) for _, p in parts.Kid3 do if p[2] ~= "Head" and p[2] ~= "Torso" then p[1].CFrame = CF(0, -300, 0) end end face("Kid3", t > 14 and "startled" or "smile")
	puff(V3(596.5, 0, rz + 2.6), .2, 2.6, (t * 5 % 1) * .3 + .01, .3, 1.1)
	for i, p in streaks do local h = (i * 37 % 14) / 14 p.CFrame = CF(596.5 + ((i * 5 % 7) - 3) * .5, 1 + h * 4.6, rz + 5 + (i % 4) * 2.4 + (t * 40 + i * 3) % 4) p.Size = V3(.07, .07, 4.5) p.Transparency = .55 end
	local k = settle(u) local p = ss(.84, 1.42, a) p = p * p * .35 + p * .65 cam(V3(mix(585, 592, k), mix(3.4, 4.6, k), rz - mix(13, 15, k)):Lerp(V3(597, 17, rz - 46), p), V3(mix(597.6, 597.2, k), 3.6, mix(rz + 1, rz + 3, k)):Lerp(V3(599.5, 4.5, rz + 12), p), mix(46, 50, p), mix(-3.5, 1.5, k) * (1 - p)) if p > .5 then tip = 0 end
end
function Film.at(t)
	local i = 1 for n = 1, #CUT - 1 do if t >= CUT[n] - 1e-4 then i = n end end
	if t >= 900 then i = 900 end table.clear(used) H.begin(i) local f = math.floor(t * 30 + .5)
	if i ~= 8 and not H.static[i] then for _, p in Cast.Static:GetChildren() do p.CFrame = CF(0, -300, 0) end end
	if i ~= 2 and i ~= 12 and not H.dust[i] then for _, p in dust do p.Transparency = 1 end end if i ~= 12 and not H.fast[i] then for _, p in streaks do p.Transparency = 1 end end
	tip = TIP[i] or 0 local c0, c1 = CUT[i] or 900, CUT[i + 1] or 901 S[i](t, (t - c0) / (c1 - c0), f, t - c0, c1 - c0) H.finish() hideUnused() if Film.cf then local c = workspace.CurrentCamera SL.follow(Film.cf, c.Focus.Position, c.FieldOfView, i) end return i
end
for k, v in {cl = cl, ss = ss, mix = mix, settle = settle, ramp = ramp, pop = pop, pose = pose, face = face, at = at, idle = idle, walk = walk, place = place, screen = screen, light = light, puff = puff, crowd = crowd, stage = stage, party = party, cam = cam, TV = TV, gui = gui, parts = parts, heads = heads, cur = cur, streaks = streaks, Film = Film, CUT = CUT} do H[k] = v end
require(script.Parent:WaitForChild("Film2"))(H, S)
return Film
