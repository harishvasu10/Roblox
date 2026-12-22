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
	day = {clock = {8, 11}, from = {.8, .6}, up = 42, sun = 2.4, amb = C(44, 47, 54), out = C(96, 103, 118), exp = -.25, soft = .15, tint = C(255, 251, 245), sat = -.08, con = .1,
		key = {C(255, 244, 228), 1.1, up = 35}, rim = {C(214, 230, 255), 1.2}},
	dusk = {clock = {16.4, 17.6}, from = {.95, .3}, up = 24, sun = 2.6, amb = C(42, 38, 48), out = C(88, 78, 96), exp = -.3, soft = .25, tint = C(255, 244, 232), sat = -.06, con = .12,
		key = {C(255, 208, 164), 1.3, up = 30}, rim = {C(255, 186, 130), 1.8}},
	night = {clock = {18.6, 20.6}, moon = true, from = {-.7, -.7}, up = 35, sun = 1.3, amb = C(26, 28, 44), out = C(46, 50, 76), exp = -.1, soft = .3, tint = C(250, 250, 255), sat = -.06, con = .12,
		key = {C(255, 206, 150), 2.4, up = 38}, rim = {C(150, 180, 255), 2}},
	stars = {clock = {22, 26}, moon = true, from = {-.7, -.7}, up = 38, sun = 1.7, amb = C(28, 32, 50), out = C(50, 58, 88), exp = 0, soft = .25, tint = C(246, 249, 255), sat = -.04, con = .12,
		key = {C(255, 208, 156), 2.2, up = 32}, rim = {C(160, 192, 255), 2.2}},
	lava = {clock = {17, 17.8}, from = {-.9, -.45}, up = 16, sun = 1.6, amb = C(34, 26, 28), out = C(64, 48, 52), exp = -.2, soft = .3, tint = C(255, 244, 236), sat = -.1, con = .14,
		key = {C(255, 224, 200), 2, up = 38}, rim = {C(255, 108, 40), 3.2, up = -20}},
	final = {clock = {17.3, 17.9}, from = {-.85, .5}, up = 26, sun = 1.9, amb = C(36, 34, 50), out = C(70, 64, 90), exp = -.25, soft = .25, tint = C(252, 249, 255), sat = -.08, con = .12,
		key = {C(255, 232, 210), 1.7, up = 38}, rim = {C(176, 150, 255), 2.2}},
	booths = {like = "final", key = {C(170, 214, 255), 1.6, up = 30, max = 9}, rim = {C(120, 190, 255), 1.6}},
	maze = {clock = {23, 25}, moon = true, from = {-.4, .9}, up = 62, sun = 1.2, amb = C(26, 29, 42), out = C(44, 50, 72), exp = 0, soft = .3, tint = C(246, 249, 255), sat = -.1, con = .14,
		key = {C(206, 222, 255), 2.4, up = 60, max = 13}, rim = {C(255, 226, 176), 2}},
	mazetop = {clock = {23, 25}, moon = true, from = {-.6, .7}, up = 40, sun = 1.6, amb = C(26, 29, 42), out = C(44, 50, 72), exp = -.6, soft = .2, tint = C(246, 249, 255), sat = -.1, con = .14},
	room = {clock = {13, 15}, from = {-.8, -.6}, up = 38, sun = 1.6, amb = C(74, 68, 64), out = C(78, 76, 78), exp = -.2, soft = .35, tint = C(255, 250, 243), sat = -.12, con = .1,
		key = {C(255, 240, 218), 2.6, up = 42, max = 13}, rim = {C(220, 232, 255), 1.4}},
	party = {like = "room", amb = C(66, 56, 48), key = {C(255, 226, 184), 2.6, up = 42, max = 13}},
	hall = {like = "room", amb = C(78, 80, 84), key = {C(255, 250, 240), 2.4, up = 55, max = 12}},
	lily = {like = "room", amb = C(74, 62, 64), key = {C(255, 238, 214), 2.6, up = 42, max = 13}},
	bedroom = {like = "night", exp = 0, key = {C(255, 206, 150), 2, up = 35, max = 10}},
}
--TUNED (light_tune.py writes this table)
SL.T = {}
--END

for _, p in SL.P do if p.like then for k, v in SL.P[p.like] do if p[k] == nil then p[k] = v end end end end

-- which room a clip is in, from where the camera is looking: {name, only under this light(m), centre X, centre Z, half size}
SL.ROOMS = {{"party", "room", -600, 0, 60}, {"hall", "room", 0, -1460, 110}, {"lily", "room", 300, -1500, 60}, {"bedroom", "night", 0, 595, 70}, {"booths", "final", 500, 2000, 80}}

SL.BASE = {} for n in SL.P do SL.BASE[n] = n end for _, r in SL.ROOMS do SL.BASE[r[1]] = r[2] end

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
	rigs.key.Parent = f rigs.rim.Parent = f f.Parent = workspace
end

-- turn the sky until the sun (or moon) really comes from the wanted side
local aimed = {}
local function aim(n, p)
	local a = aimed[n]
	if not a then
		local u = rad(p.up) local d = V3(p.from[1], 0, p.from[2]).Unit * math.cos(u) + V3(0, math.sin(u), 0) a = {-2, 12, 0}
		for t = p.clock[1], p.clock[2], .2 do for lat = -80, 80, 4 do
			L.ClockTime = t % 24 L.GeographicLatitude = lat
			local s = (p.moon and L:GetMoonDirection() or L:GetSunDirection()):Dot(d) if p.moon and L:GetSunDirection().Y > -.1 then s = -3 end -- the moon only lights the set once the sun is down
			if s > a[1] then a = {s, t % 24, lat} end
		end end
		aimed[n] = a
	end
	L.ClockTime = a[2] L.GeographicLatitude = a[3]
end
SL.aimed = aimed

local function scale(c, k) return Color3.new(math.min(1, c.R * k), math.min(1, c.G * k), math.min(1, c.B * k)) end
local base, now, clip, side
local function set(n)
	local p, t = SL.P[n], SL.T[n] or {} now = n
	L.LightingStyle = Enum.LightingStyle.Realistic L.GlobalShadows = true pcall(function() L.PrioritizeLightingQuality = true end)
	L.EnvironmentDiffuseScale = .6 L.EnvironmentSpecularScale = .7 pcall(function() L.ShadowSoftness = p.soft end)
	aim(n, p)
	L.Brightness = p.sun L.Ambient = scale(p.amb, t.fill or 1) L.OutdoorAmbient = scale(p.out, t.fill or 1) L.ExposureCompensation = p.exp + (t.exp or 0)
	cc.TintColor = p.tint cc.Saturation = p.sat + (t.sat or 0) cc.Contrast = p.con cc.Brightness = 0 cc.Enabled = true
	for _, e in L:GetChildren() do if e:IsA("BloomEffect") or e:IsA("DepthOfFieldEffect") then e.Enabled = false end end
end
function SL.apply(m) if SL.P[m] then base = m now = nil else warn("SensLight: no light called " .. tostring(m)) end end

local function ss(a, b, x) x = math.clamp((x - a) / (b - a), 0, 1) return x * x * (3 - 2 * x) end
-- cf = camera, focus = the point it looks at, fov = workspace camera FieldOfView (picture is recorded sideways), i = clip number
function SL.follow(cf, focus, fov, i)
	if not base then return end if not rigs then build() end
	local n = base for _, r in SL.ROOMS do if r[2] == base and math.abs(focus.X - r[3]) < r[5] and math.abs(focus.Z - r[4]) < r[5] then n = r[1] end end
	if n ~= now then set(n) end
	local p, F = SL.P[n], cf.LookVector local flat = V3(F.X, 0, F.Z)
	-- small light rig only for shots of people; a wide or a top view is lit by the sun, the moon and the lamps in the set
	local tall = 2 * (focus - cf.Position).Magnitude * math.tan(rad(fov) / 2) * 16 / 9 local k = 1 - ss(20, 40, tall)
	if not p.key or k <= 0 or flat.Magnitude < .4 then rigs.keyL.Brightness = 0 rigs.rimL.Brightness = 0 return end
	flat = flat.Unit local R = flat:Cross(V3(0, 1, 0)) if clip ~= i then clip = i side = R:Dot(V3(p.from[1], 0, p.from[2])) >= 0 and 1 or -1 end
	local d = math.clamp(tall * .95, 7, p.key.max or 17)
	local function put(part, l, q, back, turn, s)
		local u = rad(q.up or 35) local dir = (flat * (back and 1 or -1) * math.cos(rad(turn)) + R * s * math.sin(rad(turn))) * math.cos(u) + V3(0, math.sin(u), 0)
		part.CFrame = CFrame.lookAt(focus + dir * d, focus) l.Color = q[1] l.Brightness = q[2] * k * ((SL.T[n] or {}).key or 1) l.Range = math.min(60, d * 2.6)
	end
	put(rigs.key, rigs.keyL, p.key, false, 50, side) put(rigs.rim, rigs.rimL, p.rim, true, 40, -side)
end
return SL
