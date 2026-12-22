-- SensLight: SensBlox-style light and shadows for a film made in Roblox Studio.
-- apply(place) is called when a clip changes place, follow(...) once per picture after the camera is set.
-- Per place: a sun or moon that comes from the side and casts real shadows, a low cool fill, and a small key + back light that follow the shot.
-- "from" = which way the light comes from (world X, Z), "up" = its height in degrees. T holds the numbers written by light_tune.py.
local L = game:GetService("Lighting")
local C, V3, CF = Color3.fromRGB, Vector3.new, CFrame.new
local rad = math.rad
local SL = {}
shared.SL = SL -- so light_tune.py talks to the same copy the film uses

SL.P = {
	day = {free = true, clock = {8, 11}, from = {.8, .6}, up = 42, sun = 2.4, amb = C(44, 47, 54), out = C(96, 103, 118), exp = -.25, soft = .15, tint = C(255, 251, 245), sat = -.08, con = .1,
		key = {C(255, 244, 228), .25, up = 35}, rim = {C(214, 230, 255), .5}},
	dusk = {free = true, clock = {16.8, 17.9}, from = {.95, .3}, up = 20, air = {C(255, 176, 128), C(236, 112, 84), .34, 2.4}, sun = 3.2, amb = C(42, 38, 48), out = C(88, 78, 96), exp = -.3, soft = .25, tint = C(255, 236, 218), sat = -.04, con = .12,
		key = {C(255, 208, 164), .3, up = 30}, rim = {C(255, 186, 130), .9}},
	night = {diff = .3, free = true, clock = {18.6, 20.6}, moon = true, from = {-.7, -.7}, up = 35, sun = 1.3, amb = C(26, 28, 44), out = C(46, 50, 76), exp = -.1, soft = .3, tint = C(250, 250, 255), sat = -.06, con = .12,
		key = {C(255, 206, 150), 2.4, up = 38}, rim = {C(150, 180, 255), 2}},
	stars = {diff = .3, free = true, clock = {22, 26}, moon = true, from = {-.7, -.7}, up = 38, sun = 1.7, amb = C(28, 32, 50), out = C(50, 58, 88), exp = 0, soft = .25, tint = C(246, 249, 255), sat = -.04, con = .12,
		key = {C(255, 208, 156), 2.2, up = 32}, rim = {C(160, 192, 255), 2.2}},
	lava = {free = true, clock = {17, 17.8}, from = {-.9, -.45}, up = 16, sun = 1.6, amb = C(34, 26, 28), out = C(64, 48, 52), exp = -.2, soft = .3, tint = C(255, 244, 236), sat = -.1, con = .14,
		key = {C(255, 224, 200), .5, up = 38}, rim = {C(255, 108, 40), 3.2, up = -20}},
	final = {free = true, clock = {17.3, 17.9}, from = {-.85, .5}, up = 26, sun = 1.9, amb = C(36, 34, 50), out = C(70, 64, 90), exp = -.25, soft = .25, tint = C(252, 249, 255), sat = -.08, con = .12,
		key = {C(255, 232, 210), .5, up = 38}, rim = {C(176, 150, 255), 2.2}},
	booths = {like = "final", free = false, key = {C(170, 214, 255), 1.6, up = 30, max = 9}, rim = {C(120, 190, 255), 1.6}},
	maze = {diff = .35, clock = {23, 25}, moon = true, from = {-.4, .9}, up = 62, sun = 1.2, amb = C(26, 29, 42), out = C(44, 50, 72), exp = 0, soft = .3, tint = C(246, 249, 255), sat = -.1, con = .14,
		key = {C(206, 222, 255), 2.4, up = 60, max = 13}, rim = {C(255, 226, 176), 2}},
	mazetop = {clock = {23, 25}, moon = true, from = {-.6, .7}, up = 40, sun = 1.6, amb = C(26, 29, 42), out = C(44, 50, 72), exp = -.6, soft = .2, tint = C(246, 249, 255), sat = -.1, con = .14},
	room = {diff = .5, clock = {13, 15}, from = {-.8, -.6}, up = 38, sun = 1.6, amb = C(74, 68, 64), out = C(78, 76, 78), exp = -.2, soft = .35, tint = C(255, 250, 243), sat = -.12, con = .1,
		key = {C(255, 240, 218), 2.6, up = 42, max = 13}, rim = {C(220, 232, 255), 1.4}},
	party = {like = "room", amb = C(66, 56, 48), key = {C(255, 226, 184), 2.6, up = 42, max = 13}},
	hall = {like = "room", amb = C(104, 100, 94), exp = .3, tint = C(255, 249, 240), key = {C(255, 250, 240), 2.4, up = 55, max = 12}},
	lily = {like = "room", amb = C(74, 62, 64), key = {C(255, 238, 214), 2.6, up = 42, max = 13}},
	bedroom = {like = "night", free = false, exp = 0, key = {C(255, 206, 150), 2, up = 35, max = 10}},
}
-- dark places: a small light that reaches only the hero, so he is a little brighter than everyone else (the owner, 2026-12-22)
for n, h in {night = 1.3, stars = 1.3, maze = 1.3, bedroom = 1.1, lava = .9, final = .8, booths = .8} do SL.P[n].hero = h end
--TUNED (light_tune.py writes this table)
SL.T = {
	dusk = {exp = -1.095, fill = 1.000, up = 1.497, key = 0.800},
	party = {exp = -1.316, fill = 3.000, up = 1.000, key = 0.800},
	day = {exp = -0.300, fill = 1.000, up = 1.310, key = 0.800},
	hall = {exp = -1.286, fill = 3.000, up = 1.000, key = 1.000},
	lily = {exp = 0.000, fill = 1.000, up = 1.000, key = 1.000},
	night = {exp = -1.140, fill = 3.000, up = 1.000, key = 1.000},
	lava = {exp = -1.153, fill = 1.000, up = 1.341, key = 1.000},
	maze = {exp = -1.452, fill = 2.884, up = 1.000, key = 0.800},
	final = {exp = -1.296, fill = 1.000, up = 1.319, key = 1.000},
	stars = {exp = -1.001, fill = 3.000, up = 1.000, key = 0.410},
}
--END

for _, p in SL.P do if p.like then for k, v in SL.P[p.like] do if p[k] == nil then p[k] = v end end end end

-- which room a clip is in, from where the camera is looking: {name, only under this light(m), centre X, centre Z, half size}
SL.ROOMS = {{"party", "room", -600, 0, 60}, {"hall", "room", 0, -1460, 110}, {"lily", "room", 300, -1500, 60}, {"bedroom", "night", 0, 595, 70}, {"booths", "final", 500, 2000, 80}}

SL.BASE = {} for n in SL.P do SL.BASE[n] = n end for _, r in SL.ROOMS do SL.BASE[r[1]] = r[2] end

local sky = L:FindFirstChildOfClass("Sky") local ownSky = not sky
if ownSky then sky = Instance.new("Sky") sky.Name = "SensSky" sky.StarCount = 4000 sky.MoonAngularSize = 14 end
local cc = L:FindFirstChild("Grade") or Instance.new("ColorCorrectionEffect") cc.Name = "Grade" cc.Parent = L
local rigs
local function lamp(name, shadows)
	local p = Instance.new("Part") p.Name = name p.Anchored = true p.CanCollide = false p.CanQuery = false p.CastShadow = false p.Transparency = 1 p.Size = V3(.2, .2, .2) p.CFrame = CF(0, -500, 0)
	local s = Instance.new("SpotLight") s.Face = Enum.NormalId.Front s.Angle = 75 s.Brightness = 0 s.Shadows = shadows s.Parent = p
	return p, s
end
local function build()
	local f = workspace:FindFirstChild("SensRig") if f then f:Destroy() end
	f = Instance.new("Folder") f.Name = "SensRig" rigs = {}
	rigs.key, rigs.keyL = lamp("Key", true) rigs.rim, rigs.rimL = lamp("Rim", false)
	rigs.hero, rigs.heroL = lamp("HeroLight", false) rigs.heroL.Angle = 50 rigs.hero.Parent = f
	rigs.key.Parent = f rigs.rim.Parent = f f.Parent = workspace
end

-- turn the sky until the sun (or moon) really comes from direction d
local aimed = {}
local function aim(id, p, d)
	local a = aimed[id]
	if not a then
		a = {-2, 12, 0} local t0, t1 = p.clock[1], p.clock[2] if d then if p.moon then t0, t1 = 18.4, 29.6 else t0, t1 = 6.2, 17.8 end end
		if not d then local u = rad(p.up) d = V3(p.from[1], 0, p.from[2]).Unit * math.cos(u) + V3(0, math.sin(u), 0) end
		for t = t0, t1, .2 do for lat = -80, 80, 5 do
			L.ClockTime = t % 24 L.GeographicLatitude = lat
			local s = (p.moon and L:GetMoonDirection() or L:GetSunDirection()):Dot(d) if p.moon and L:GetSunDirection().Y > -.1 then s = -3 end -- the moon only lights the set once the sun is down
			if s > a[1] then a = {s, t % 24, lat} end
		end end
		aimed[id] = a
	end
	L.ClockTime = a[2] L.GeographicLatitude = a[3]
end

-- outdoors: find a side for the sun where nothing stands between it and the hero, so he is in real sunlight and throws a real shadow
local trees, sunSide
local function clear(from, d)
	if not trees then trees = {} for _, m in workspace:GetDescendants() do if m:IsA("SpecialMesh") and string.find(m.MeshId, "tree") and m.Parent:IsA("BasePart") then trees[#trees + 1] = {m.Parent.Position, m.Scale.X} end end end
	if workspace:Raycast(from + d * 5, d * 300) then return false end
	for _, q in trees do local c = q[1] + V3(0, 13 * q[2], 0) - from local along = c:Dot(d) if along > 0 and (c - d * along).Magnitude < 9 * q[2] then return false end end
	return true
end
local function findSun(n, p, focus, flat)
	local u = rad(p.up) local back = -flat
	local function dir(deg) return V3(math.sin(rad(deg)), 0, math.cos(rad(deg))) * math.cos(u) + V3(0, math.sin(u), 0) end
	local best, bestS for deg = 0, 345, 15 do
		local d = dir(deg) local h = V3(d.X, 0, d.Z).Unit local a = math.deg(math.acos(math.clamp(h:Dot(back), -1, 1))) -- 0 = behind the camera, 90 = from the side, 180 = into the lens
		local s = -math.abs(a - 75) / 90 if sunSide and sunSide[1] == n and sunSide[2] == deg and a > 30 and a < 130 then s += .8 end -- keep the sun where it was
		if not clear(focus, d) then s -= 3 end
		if not bestS or s > bestS then best, bestS = deg, s end
	end
	sunSide = {n, best} aim(n .. best, p, dir(best)) SL.sunNow = {n, best, bestS > -2}
end
SL.aimed = aimed

local function scale(c, k) return Color3.new(math.min(1, c.R * k), math.min(1, c.G * k), math.min(1, c.B * k)) end
local base, now, clip, side, sunClip
local function set(n)
	local p, t = SL.P[n], SL.T[n] or {} now = n
	L.LightingStyle = Enum.LightingStyle.Realistic L.GlobalShadows = true pcall(function() L.PrioritizeLightingQuality = true end)
	L.EnvironmentDiffuseScale = p.diff or .15 L.EnvironmentSpecularScale = .7 pcall(function() L.ShadowSoftness = p.soft end)
	if not p.free then aim(n, p) end
	L.Brightness = p.sun L.Ambient = scale(p.amb, t.fill or 1) L.OutdoorAmbient = scale(p.out, t.fill or 1) L.ExposureCompensation = p.exp + (t.exp or 0)
	cc.TintColor = p.tint cc.Saturation = p.sat + (t.sat or 0) cc.Contrast = p.con cc.Brightness = 0 cc.Enabled = true
	if ownSky then sky.Parent = p.moon and L or nil end -- stars and a moon, at night only
	local atm = L:FindFirstChildOfClass("Atmosphere") if atm and p.air then atm.Color = p.air[1] atm.Decay = p.air[2] atm.Density = p.air[3] atm.Haze = p.air[4] end
	for _, e in L:GetChildren() do if e:IsA("BloomEffect") or e:IsA("DepthOfFieldEffect") then e.Enabled = false end end
end
function SL.apply(m) if SL.P[m] then base = m now = nil else warn("SensLight: no light called " .. tostring(m)) end end

local function ss(a, b, x) x = math.clamp((x - a) / (b - a), 0, 1) return x * x * (3 - 2 * x) end
-- cf = camera, focus = the point it looks at, fov = workspace camera FieldOfView (picture is recorded sideways), i = clip number
function SL.follow(cf, focus, fov, i)
	if not base then return end if not rigs then build() end
	local n = base for _, r in SL.ROOMS do if r[2] == base and math.abs(focus.X - r[3]) < r[5] and math.abs(focus.Z - r[4]) < r[5] then n = r[1] end end
	local new = n ~= now if new then set(n) end
	local p, F = SL.P[n], cf.LookVector local flat = V3(F.X, 0, F.Z)
	if p.free and (new or sunClip ~= i) then sunClip = i findSun(n, p, focus, flat.Magnitude > .05 and flat.Unit or V3(0, 0, -1)) end
	-- the hero's own light: close to him, narrow and short, so the people behind him stay darker
	local cast = workspace:FindFirstChild("Cast") local hero = cast and cast:FindFirstChild("Hero") local head = hero and hero:FindFirstChild("Head") local solo = 0
	if p.hero and head and flat.Magnitude > .05 then
		local at = head.Position - V3(0, head.Size.Y * .7, 0) local v = cf:PointToObjectSpace(at) local far = (at - cf.Position).Magnitude
		if v.Z < 0 and (at - focus).Magnitude < 16 then solo = 1 - ss(30, 60, far) end
		if solo > 0 then
			local b = -flat.Unit local dir = (b + b:Cross(V3(0, 1, 0)) * .5 + V3(0, .55, 0)).Unit
			rigs.hero.CFrame = CFrame.lookAt(at + dir * 7, at) rigs.heroL.Color = p.key and p.key[1] or C(255, 240, 220) rigs.heroL.Range = 11
		end
	end
	rigs.heroL.Brightness = (p.hero or 0) * solo * ((SL.T[n] or {}).key or 1)
	-- small light rig only for shots of people; a wide or a top view is lit by the sun, the moon and the lamps in the set
	local tall = 2 * (focus - cf.Position).Magnitude * math.tan(rad(fov) / 2) * 16 / 9 local k = 1 - ss(20, 40, tall)
	if not p.key or k <= 0 or flat.Magnitude < .4 then rigs.keyL.Brightness = 0 rigs.rimL.Brightness = 0 return end
	flat = flat.Unit local R = flat:Cross(V3(0, 1, 0)) if clip ~= i then clip = i local w = V3(p.from[1], 0, p.from[2]) if p.free then local q = rad(sunSide[2]) w = V3(math.sin(q), 0, math.cos(q)) end side = R:Dot(w) >= 0 and 1 or -1 end
	local d = math.clamp(tall * .95, 7, p.key.max or 17)
	local function put(part, l, q, back, turn, s)
		local u = rad(q.up or 35) local dir = (flat * (back and 1 or -1) * math.cos(rad(turn)) + R * s * math.sin(rad(turn))) * math.cos(u) + V3(0, math.sin(u), 0)
		part.CFrame = CFrame.lookAt(focus + dir * d, focus) l.Color = q[1] l.Brightness = q[2] * k * ((SL.T[n] or {}).key or 1) l.Range = math.min(60, d * 2.6)
	end
	k *= 1 - .35 * solo -- the shared light steps back a little when the hero has his own
	-- in sunlight the shared light only softens faces and bodies (the owner: shadows on the ground, not too much on the face and body):
	-- it comes flat from the shaded side, so it lights people and hardly touches the ground, where it would wash the shadow out
	local sunny = p.free and not p.moon rigs.keyL.Shadows = not sunny
	if sunny then put(rigs.key, rigs.keyL, {p.key[1], (SL.T[n] or {}).up or p.fillup or 1, up = 4}, false, 35, -side) else put(rigs.key, rigs.keyL, p.key, false, 50, side) end put(rigs.rim, rigs.rimL, p.rim, true, 40, -side)
end
return SL
