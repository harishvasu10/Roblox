-- Kit16: loads our own meshes and painted pictures, places prototypes, tips the street, sets the light.
-- Pictures with normal and roughness maps are not stored in the place file: call K.skin() after opening it.
local K = {} local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad = math.rad
local AS, L = game:GetService("AssetService"), game:GetService("Lighting") local D = require(script.Parent:WaitForChild("Data16")) K.D = D
local B = "rbxasset://tilt16/" K.B = B K.H = 5.6
-- surface = {picture set, tint, extra}
local W = C3(255, 255, 255)
K.S = {
	wall = {"plaster"}, brickwall = {"brick", C3(255, 236, 226)}, stone = {"stone"}, slate = {"slate"}, brick = {"brick"}, web = {"web"}, rope = {"rope"}, net = {"net"}, steel = {"steel"}, bolts = {"steel"}, bloomA = {"cloth", C3(255, 120, 150)}, bloomB = {"cloth", C3(255, 214, 90)}, rim = {"steel", C3(196, 190, 182)}, brass = {"copper", C3(255, 214, 120)}, copper = {"copper"}, iron = {"iron"},
	door = {"door"}, frame = {"paint", C3(96, 62, 40)}, bench = {"bench"}, bark = {"bench", C3(150, 140, 130)}, leaf = {"leaf"}, clay = {"clay"}, room = {"room", nil, {glow = 1.9, g = C3(255, 214, 160)}}, curtain = {"cloth", C3(250, 226, 184), {glow = .35, g = C3(255, 190, 110)}}, asphalt = {"asphalt", C3(122, 122, 124)}, line = {"paint", C3(158, 118, 50)}, scr = {"paint", C3(150, 148, 146)}, grip = {"stone", C3(150, 166, 188)},
	sofa = {"cloth", C3(176, 30, 40)}, cushion = {"cloth", C3(214, 196, 160)}, enamel = {"paint", C3(246, 244, 238)}, paint = {"paint", C3(236, 234, 228)}, carpaint = {"paint", C3(240, 186, 60)}, green = {"paint", C3(44, 82, 58)}, blue = {"paint", C3(36, 84, 160)}, red = {"paint", C3(196, 40, 36)}, rubber = {"iron", C3(190, 190, 190)}, tin = {"paint", C3(150, 156, 164)}, treefar = {"leaf", C3(120, 140, 110)}, skin = {"paint", C3(240, 186, 150)}, beard = {"cloth", C3(240, 238, 232)}, tar = {"asphalt", C3(66, 66, 70)}, lawn = {"stone", C3(98, 128, 78)}, hallwall = {"plaster", C3(238, 200, 150)}, carpet = {"cloth", C3(128, 40, 40)}, towerwall = {"stone", C3(214, 200, 178)}, clockface = {"paint", C3(255, 240, 206), {glow = .9, g = C3(255, 214, 150)}}, mwA = {"plaster", C3(236, 224, 200)}, mwB = {"plaster", C3(186, 100, 74)}, mwC = {"plaster", C3(212, 172, 122)}, mwD = {"plaster", C3(74, 104, 132)}, mwE = {"plaster", C3(126, 146, 124)}, soil = {"stone", C3(116, 84, 58)}, rockd = {"stone", C3(124, 112, 102)}, land = {"stone", C3(112, 122, 108)}, water = {"water", C3(30, 48, 78)}, glow = {"paint", C3(255, 190, 110), {glow = 2.2, g = C3(255, 150, 62)}}, bulb = {"paint", C3(255, 226, 170), {glow = 3, g = C3(255, 196, 120)}},
	-- the flower
	petalin = {"petalin", nil, {glow = .05, g = C3(255, 40, 90)}}, lime = {"lime"}, limerim = {"lime", C3(236, 255, 150)}, gum = {"petalin", C3(255, 150, 190), {glow = .04, g = C3(255, 40, 90)}}, tooth = {"tooth", C3(255, 240, 208), {glow = .05, g = C3(255, 226, 170)}}, gold = {"tongue", C3(255, 214, 110), {glow = .25, g = C3(255, 170, 50)}}, throat = {"throat", nil, {glow = .03, g = C3(255, 50, 90)}}, ring = {"tongue", C3(214, 150, 70)}, petaldark = {"petalin", C3(150, 90, 110)}, tongue = {"tongue", nil, {glow = .06, g = C3(255, 170, 50)}}, root = {"root"}, claw = {"root", C3(226, 190, 160)},
}
K.PLAIN = {dark = {C3(18, 18, 20), "SmoothPlastic"}, black = {C3(8, 8, 9), "SmoothPlastic"}, glassd = {C3(22, 30, 42), "Glass"}, eye = {C3(12, 6, 10), "Glass"}, spark = {C3(255, 250, 236), "Neon"}}
-- every load makes fresh pictures (a picture that was off the screen once stays grey) and keeps the old ones alive for parts that still wear them
shared.tiltKeep = shared.tiltKeep or {} if shared.tiltImg then table.insert(shared.tiltKeep, shared.tiltImg) end shared.tiltImg = {}
local img, sa, tm = shared.tiltImg, {}, {} K.note = {}
local function image(f) if not img[f] then img[f] = AS:CreateEditableImageAsync(Content.fromUri(B .. "p/" .. f)) if not img[f] then error("no memory left for picture " .. f) end end return Content.fromObject(img[f]) end
local function look(set, ex)
	local q = D.X[set] local key = q.c .. (q.n or "") .. (ex and ex.glow and "g" or "") if sa[key] then return sa[key] end
	local o = {ColorMap = image(q.c)} if q.n then o.NormalMap = image(q.n) o.RoughnessMap = image(q.r) end if q.m then o.MetalnessMap = image(q.m) end
	if ex and ex.glow then o.EmissiveMask = image(q.e or q.c) end
	local ok, s = pcall(function() return AS:CreateSurfaceAppearanceAsync(o) end)
	if not ok then K.note[#K.note + 1] = key .. ": " .. tostring(s) o.EmissiveMask = nil s = AS:CreateSurfaceAppearanceAsync(o) end
	if q.alpha then s.AlphaMode = Enum.AlphaMode.Transparency end sa[key] = s return s
end
local function dress(p, mat, tint)
	local z = K.PLAIN[mat] if z then p.Color = tint or z[1] p.Material = Enum.Material[z[2]] return end
	local q = K.S[mat] or K.X and K.X[mat] if not q then error("no surface " .. mat) end local o = p:FindFirstChildOfClass("SurfaceAppearance") if o then o:Destroy() end
	local s = look(q[1], q[3]):Clone() s.Color = tint or q[2] or W if q[3] and q[3].glow then pcall(function() s.EmissiveStrength = q[3].glow * ((workspace:GetAttribute("light") == "day" and (mat == "glow" or mat == "bulb" or mat == "room" or mat == "curtain")) and .12 or 1) s.EmissiveTint = q[3].g or W end) end s.Parent = p
end
K.dress = dress
-- Studio quirk: a picture made while its part was off the screen can stay grey. K.fresh("root", "claw") makes new pictures for these surfaces and dresses every part again
function K.fresh(...) local l = {...} for _, m in l do local q = K.S[m] q = q and D.X[q[1]] if q then for _, k in {q.c, q.n, q.r, q.m, q.e} do if img[k] then table.insert(shared.tiltKeep, {img[k]}) img[k] = nil end end for k in sa do if k:sub(1, #q.c) == q.c then sa[k] = nil end end end end local n = 0 for _, p in workspace:GetDescendants() do if p:IsA("MeshPart") and table.find(l, p:GetAttribute("mat")) then dress(p, p:GetAttribute("mat"), p:GetAttribute("tint")) n += 1 end end return n end
local function template(n) if not tm[n] then local q = D.M[n] local p = AS:CreateMeshPartAsync(Content.fromUri(B .. "m/" .. q[1])) p.Anchored = true p.CanCollide = false p.CanTouch = false p.CanQuery = false p.Name = n p.Material = Enum.Material.SmoothPlastic if D.X[(K.S[q[5]] or {})[1] or ""] then p.TextureID = B .. "p/" .. D.X[K.S[q[5]][1]].c end if q[5] == "leaf" then p.DoubleSided = true end p:SetAttribute("mat", q[5]) tm[n] = p end return tm[n] end
K.tris = 0
-- one mesh; the frame is the one it was drawn in
K.template = template
-- meshes that are first needed in the middle of a move (21 closing shapes of the petals) are loaded before, or the picture is drawn half finished while they load
function K.preload(pattern) local l = {} for n in D.M do if n:match(pattern) and not tm[n] then l[#l + 1] = n end end local at, done, bad = 0, 0, 0 for _ = 1, 10 do task.spawn(function() while at < #l do at += 1 local n = l[at] if not pcall(template, n) then bad += 1 end done += 1 end end) end local t = os.clock() while done < #l and os.clock() - t < 80 do task.wait() end return string.format("%d of %d meshes loaded before, %d failed, %.1f s", done, #l, bad, os.clock() - t) end
function K.mesh(n, cf, par, tint, shadow) local q = D.M[n] local p = template(n):Clone() p.CFrame = cf * CF(q[2], q[3], q[4]) if tint then p:SetAttribute("tint", tint) end dress(p, q[5], tint) p.CastShadow = shadow ~= false p.Parent = par K.tris += q[6] return p end
-- all meshes of a prototype; tints = {surface = colour}; skip = {surface = true}
local kits for n in D.M do kits = kits or {} local a, b = n:match("^(.-)__(.+)$") kits[a] = kits[a] or {} kits[a][b] = n end
local NOSH = {net = true, room = true, curtain = true, glow = true, bulb = true, frame = true, line = true, scr = true, dark = true, asphalt = true, land = true, water = true}
function K.put(kit, cf, par, tints, skip, shadow) local m = Instance.new("Model") m.Name = kit for b, n in kits[kit] or error("no kit " .. kit) do if not (skip and skip[b]) then K.mesh(n, cf, m, tints and tints[b], shadow ~= false and not NOSH[b]) end end m.Parent = par return m end
function K.skin(root, all) for _, p in (root or workspace):GetDescendants() do if p:IsA("MeshPart") and p:GetAttribute("mat") and (all or not p:FindFirstChildOfClass("SurfaceAppearance")) then dress(p, p:GetAttribute("mat"), p:GetAttribute("tint")) end end end
function K.point(part, col, br, range, sh, off) local a = Instance.new("Attachment") a.Position = off or V3() a.Parent = part local l = Instance.new("PointLight") l.Color = col l.Brightness = br l.Range = range l.Shadows = sh == true l.Parent = a return l end
-- a figure in the dark carries its own small soft light (flower, later our boy): no shadow, no halo, short range
function K.ownLight(part, off, col, br, range) local l = K.point(part, col or C3(255, 226, 200), br or .6, range or 9, false, off) l.Name = "OwnLight" return l end
-- dress everything new, then let the old pictures go
function K.skinAll() K.skin(workspace, true) task.wait(.5) table.clear(shared.tiltKeep) end
-- the whole street turns about its low end line (x 0, y 0, z 0); the hill end goes up
local flat, now = {}, 0
function K.flat(model) flat = {} for _, p in model:GetDescendants() do if p:IsA("BasePart") then flat[#flat + 1] = {p, p.CFrame} end end end
function K.tiltCF(a) return ANG(-rad(a), 0, 0) end
function K.tilt(a) local r = K.tiltCF(a) local P, C = table.create(#flat), table.create(#flat) for i, q in flat do P[i] = q[1] C[i] = r * q[2] end workspace:BulkMoveTo(P, C, Enum.BulkMoveMode.FireCFrameChanged) now = a return r end
function K.angle() return now end
-- light: the sun is used for the moon too, because Studio paints a night sky black
local function aim(d) d = d.Unit local b, bt, bl = -2, 12, 0 for t = 6.2, 17.8, .1 do for lat = -80, 80, 4 do L.ClockTime = t L.GeographicLatitude = lat local s = L:GetSunDirection():Dot(d) if s > b then b, bt, bl = s, t, lat end end end return bt, bl end
K.LIGHT = {
	midnight = {sky = "night", from = V3(-.42, .84, -.45), sea = C3(40, 74, 92), sun = 1.1, top = C3(160, 190, 255), amb = C3(86, 96, 128), out = C3(132, 148, 190), exp = .3, soft = .35, diff = .45, spec = .8, tint = C3(250, 250, 255), con = .08, sat = -.04, lamps = true, yaw = -61},
	day = {sea = C3(40, 128, 170), sky = "day", from = V3(.34, .84, .42), sun = 3.1, top = C3(255, 232, 196), amb = C3(104, 100, 98), out = C3(168, 164, 162), exp = .16, soft = .1, diff = .5, spec = .7, tint = C3(255, 252, 246), con = .08, sat = .06, yaw = 130},
	evening = {sea = C3(150, 104, 96), sky = "sunset", from = V3(.72, .34, -.42), sun = 3.0, top = C3(255, 176, 96), amb = C3(108, 88, 92), out = C3(160, 132, 136), exp = .16, soft = .2, diff = .5, spec = .7, tint = C3(255, 246, 236), con = .06, sat = .02, lamps = true, yaw = 130},
	sunrise = {sea = C3(150, 120, 124), sky = "morning", from = V3(-.70, .36, -.45), sun = 2.7, top = C3(255, 204, 176), amb = C3(108, 98, 106), out = C3(158, 144, 154), exp = .18, soft = .2, diff = .5, spec = .7, tint = C3(255, 249, 246), con = .06, sat = .02, yaw = 130},
}
function K.light(n)
	local q = K.LIGHT[n] for _, e in L:GetChildren() do if e:IsA("PostEffect") or e:IsA("Atmosphere") or e:IsA("Sky") then e:Destroy() end end
	if not q.t then q.t, q.lat = aim(q.from) end L.LightingStyle = Enum.LightingStyle.Realistic pcall(function() L.PrioritizeLightingQuality = true end) L.GlobalShadows = true L.ClockTime = q.t L.GeographicLatitude = q.lat L.Brightness = q.sun L.ColorShift_Top = q.top L.ColorShift_Bottom = C3(0, 0, 0) L.Ambient = q.amb L.OutdoorAmbient = q.out L.ExposureCompensation = q.exp L.ShadowSoftness = q.soft L.EnvironmentDiffuseScale = q.diff L.EnvironmentSpecularScale = q.spec L.FogEnd = 100000
	local s = Instance.new("Sky") for f, k in {Ft = "ft", Bk = "bk", Rt = "lf", Lf = "rt", Up = "up", Dn = "dn"} do s["Skybox" .. f] = B .. "sk/" .. D.SKY[q.sky .. "_" .. k] end s.SkyboxOrientation = V3(0, q.yaw or 0, 0) s.CelestialBodiesShown = false s.StarCount = 0 s.Parent = L
	local c = Instance.new("ColorCorrectionEffect") c.TintColor = q.tint c.Contrast = q.con c.Saturation = q.sat c.Parent = L
	for _, l in workspace:GetDescendants() do if l:IsA("PointLight") or l:IsA("SpotLight") then l.Enabled = q.lamps == true end end for _, p in workspace:GetDescendants() do if p.Name == "sea__water" then p:SetAttribute("tint", q.sea) local s = p:FindFirstChildOfClass("SurfaceAppearance") if s then s.Color = q.sea end end end for _, p in workspace:GetDescendants() do local m = p:GetAttribute("mat") if m == "glow" or m == "bulb" or m == "room" or m == "curtain" then local s = p:FindFirstChildOfClass("SurfaceAppearance") if s then s.EmissiveStrength = K.S[m][3].glow * (q.lamps and 1 or .12) end end end -- the road is painted light; at night it wears a dark tint
	local rt = n ~= "midnight" and C3(222, 222, 224) or C3(122, 122, 124) K.S.asphalt[2] = rt for _, p in workspace:GetDescendants() do if p:IsA("MeshPart") and p:GetAttribute("mat") == "asphalt" then local s = p:FindFirstChildOfClass("SurfaceAppearance") if s then s.Color = rt end end end
	K.lightNow = n workspace:SetAttribute("light", n)
end
-- where a point lands in the upright picture: x, y from 0 to 1 (0, 0 = top left), and its distance
function K.where(p) local q = K.view[1]:PointToObjectSpace(p) local t = math.tan(rad(K.view[2]) / 2) return .5 + q.X / -q.Z / (2 * t * 9 / 16), .5 - q.Y / -q.Z / (2 * t), -q.Z end
function K.box(root) local a, b, c, d = 9, 9, -9, -9 for _, p in root:GetDescendants() do if p:IsA("BasePart") and p.Transparency < 1 then for i = 0, 7 do local x, y, z = K.where((p.CFrame * CF(p.Size * V3(i % 2 - .5, math.floor(i / 2) % 2 - .5, math.floor(i / 4) - .5))).Position) if z > 0 then a = math.min(a, x) b = math.min(b, y) c = math.max(c, x) d = math.max(d, y) end end end end return a, b, c, d end
function K.horizon() local o = K.view[1].Position local l = K.view[1].LookVector local _, y = K.where(o + V3(l.X, 0, l.Z).Unit * 1e5) return y end
-- upright 9:16 camera: the window is filmed sideways, so the camera is rolled and the picture is turned back afterwards
function K.cam(at, to, fov, roll) local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable local v = CFrame.lookAt(at, to) * ANG(0, 0, rad(roll or 0)) c.FieldOfViewMode = Enum.FieldOfViewMode.Vertical c.FieldOfView = 2 * math.deg(math.atan(math.tan(rad(fov) / 2) * 9 / 16)) K.view = {v, fov} K.held = {v * ANG(0, 0, rad(K.side or 90)), c.FieldOfView, CF(to)} if shared.tiltHold then shared.tiltHold:Disconnect() end shared.tiltHold = game:GetService("RunService").RenderStepped:Connect(function() c.CameraType = Enum.CameraType.Scriptable c.CFrame = K.held[1] c.FieldOfView = K.held[2] c.Focus = K.held[3] end) end
return K
