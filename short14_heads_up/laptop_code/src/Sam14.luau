-- Sam's hall on the rainy night (clips 77-79, 82-83, 88-103, 105-106, 112-137) and the front garden (80-81, 84-85). "Blue house".
-- Studs, H = 5.6. Camera side = -Z, back wall with door and window at Z = 39.2. Left of the picture = +X.
-- P.init(ST, KT, RM) once. Every picture: P.use("A" lamps | "B" dark | "C" window broken | "out" garden, f), P.door(a), P.flap(a), P.rain(f), P.see(camera place)
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos, pi, clamp = math.rad, math.sin, math.cos, math.pi, math.clamp local M = Enum.Material local L = game:GetService("Lighting") local A = game:GetService("AssetService")
local H, HID = 5.6, CF(0, -900, 0) local P = {H = H} local ST, KT, RM, G
P.XW, P.ZB, P.ZF, P.YC = 18.2, 39.2, -12, 20.16
P.DOOR = V3(6.16, 0, 39.2) P.WIN = V3(-8.96, 9.52, 39.2) P.HINGE = CF(9.24, 0, 39.65) P.TABLE = V3(-16.55, 5.08, 17.5)
function P.at(x, y, z) return V3(-x * H, y * H, z * H) end
local list, on, hidden = {}, true, {} -- {part, CFrame, wall}
local function reg(p, wall) list[#list + 1] = {p, p.CFrame, wall} return p end
local function put(q, c) if q[2] ~= c then q[2] = c if on and not hidden[q[3]] then q[1].CFrame = c end end end P.put = put
local function home(n, c) return c and c * CF(KT.MF[n][2]) or HID end P.home = home
local function rec(p, wall) reg(p, wall) return list[#list] end
------------------------------------------------ surfaces
local imgs, app = {}, {} local function img(f) if not imgs[f] then local ei for _ = 1, 4 do ei = A:CreateEditableImageAsync(Content.fromUri(KT.B .. f)) if ei then break end task.wait(.3) end if not ei then local n = 0 for _ in imgs do n += 1 end error("no picture " .. f .. " after " .. n) end imgs[f] = Content.fromObject(ei) end return imgs[f] end
function P.skin(p, set, tint) p.TextureID = KT.B .. set .. "_c.png" if set == "sh_pal" then return p end local s = app[set] if not s then s = Instance.new("SurfaceAppearance") s.ColorMapContent = img(set .. "_cs.png") s.NormalMapContent = img(set .. "_ns.png") s.RoughnessMapContent = img(set .. "_rs.png") app[set] = s end s = s:Clone() if tint then s.Color = tint end s.Parent = p return p end
function P.mesh(par, n, c, ex) local p = KT.mesh(par, n, c, 1, C3(255, 255, 255), nil, ex) return P.skin(p, KT.MF[n][3]) end
local function part(s, c, col, mat, ex, wall) return rec(KT.part(G, s, c, col, mat, ex), wall) end
local function pic(p, file, face, u, v, tr, col) local t = Instance.new(u and "Texture" or "Decal") t.Texture = file t.Face = face if u then t.StudsPerTileU = u t.StudsPerTileV = v or u end t.Transparency = tr or 0 if col then t.Color3 = col end t.Parent = p return t end
------------------------------------------------ building
local NF, NB = Enum.NormalId.Front, Enum.NormalId.Back
local function house()
	for n, q in KT.MF do if type(n) == "string" and n:match("^SH_") and not n:match("^SH_own") and not n:match("^SH_c_") then local w = n:match("^SH_(%a+)_") local r = rec(P.mesh(G, n, CF()), w ~= "mid" and w or nil) P[n] = r end end
	for _, q in require(script.Parent:WaitForChild("SamProps"))._frames do local p = part(V3(q[3], q[4], .04), q[2], C3(226, 218, 200), nil, {CastShadow = false}, q[1]) pic(p[1], KT.B .. (RM and RM.WP or "") .. q[5] .. ".png", NB) end
	-- outer shell: keeps the moon out, is never seen
	for _, q in {{V3(1, 28, 53), CF(19.7, 13, 13.6), "left"}, {V3(1, 28, 53), CF(-19.7, 13, 13.6), "right"}, {V3(40, 1, 53), CF(0, 28, 13.6)}} do part(q[1], q[2], C3(40, 44, 54), nil, nil, q[3]) end
	-- the door: leaf, brass, frosted glass, flap of the mail slot
	P.leaf = {P.mesh(G, "SH_own_door", HID), P.mesh(G, "SH_own_doorB", HID), KT.part(G, V3(3.84, 4.3, .10), HID, C3(150, 172, 204), M.SmoothPlastic, {Transparency = .10}), P.mesh(G, "SH_own_flap", HID), KT.part(G, V3(2.5, 3.6, .02), HID, C3(12, 16, 28), nil, {Transparency = 1, CastShadow = false})} pic(P.leaf[3], KT.B .. "sh_frost.png", NF, 3.84, 4.3) pic(P.leaf[3], KT.B .. "sh_run.png", NF, 5, 5, .55) pic(P.leaf[3], KT.B .. "sh_frost.png", NB, 3.84, 4.3) pic(P.leaf[3], KT.B .. "sh_run.png", NB, 5, 5, .45)
	P.umb = rec(P.mesh(G, "SH_own_umb", HID)) P.UMB = CF(11.7, 2.85, 37.05) * ANG(rad(6), 0, rad(2)) P.umb[2] = home("SH_own_umb", P.UMB) function P.umbrella(c) put(P.umb, home("SH_own_umb", c or P.UMB)) end
	-- window glass with running drops
	P.pane = part(V3(12.3, 13.5, .06), CF(-8.96, 9.52, 39.80), C3(120, 150, 186), M.Glass, {Transparency = .86, CastShadow = false}) P.run = {pic(P.pane[1], KT.B .. "sh_run.png", NF, 6.2, 9), pic(P.pane[1], KT.B .. "sh_run.png", NF, 4.1, 6.2, .25), pic(P.pane[1], KT.B .. "sh_drop.png", NF, 4.4)}
	-- lamps
	P.candle = {} for k = 0, 2 do local a = k * 2 * pi / 3 + .4 P.candle[k + 1] = part(V3(.16, .42, .16), CF(-1 + .42 * cos(a), 15.62, 20 + .42 * sin(a)), C3(255, 214, 140), M.Neon, {CastShadow = false}) end P.lglass = part(V3(1.9, 2.8, 1.9), CF(-1, 15.15, 20), C3(255, 236, 200), M.Glass, {Transparency = .9, CastShadow = false}) P.kbulb = part(V3(3, .3, 1.2), CF(-24.5, 13.6, 4), C3(255, 226, 170), M.Neon, {CastShadow = false}, "right")
	-- wet boot prints from the door to the coat's place, each made of sole and heel
	P.print = {} for i, q in {{6.55, 36.2, 6}, {5.55, 34.7, -5}, {6.0, 33.1, 4}, {4.75, 32.0, -6}} do local c = CF(q[1], .012, q[2]) * ANG(0, rad(q[3]), 0) P.print[i] = {} for j, z in {{V3(.02, .92, 1.0), 0, -.28}, {V3(.02, .72, .66), 0, .62}} do local p = KT.part(G, z[1], HID, C3(34, 42, 58), M.SmoothPlastic, {Shape = Enum.PartType.Cylinder, CastShadow = false, Reflectance = .22, Transparency = .22}) local r = rec(p) r[2] = HID P.print[i][j] = {r, c * CF(0, 0, z[3]) * ANG(0, 0, rad(90))} end end
	-- pieces of the window: fly in on the crash, lie by the wall afterwards
	P.bit = {} local r = RM.r for i = 1, 46 do local s = .35 + 1.15 * r(i, 1) ^ 2 local w = KT.wedge(G, V3(.05, s, s * (.5 + .6 * r(i, 2))), HID, C3(170, 200, 224), M.Glass) w.Transparency = .35 w.CastShadow = false w.Reflectance = .12 local q = rec(w) q[2] = HID local x, y = -3.4 - 11.2 * r(i, 3), 3 + 13 * r(i, 4) local lx, lz = -2.6 - 13 * r(i, 5), 38.3 - 5.2 * r(i, 6) ^ 1.5 P.bit[i] = {q, V3(x, y, 39), V3(lx, .06, lz), 6 + 9 * r(i, 7), r(i, 8) * 6.28, r(i, 9)} end
end
local function garden()
	for _, q in {{2.13 - 3.42, 2.13, -1, 20}, {10.19, 19.6, -1, 20}, {2.13, 10.19, 11.59, 20}} do part(V3(q[2] - q[1], q[4] - q[3], .24), CF((q[1] + q[2]) / 2, (q[3] + q[4]) / 2, 40.22), C3(104, 66, 58), M.Brick) end
	for _, x in {2.60, 9.72} do part(V3(.70, 11.5, .30), CF(x, 5.80, 40.30), C3(206, 204, 198), M.SmoothPlastic) end part(V3(8.5, .80, .34), CF(6.16, 11.05, 40.31), C3(206, 204, 198), M.SmoothPlastic) part(V3(6.2, .20, 1.2), CF(6.16, .04, 40.35), C3(120, 122, 130), M.Slate)
	local g = CF(0, -.45, 0) local dk = C3(150, 160, 190) -- the day meshes, tinted for the night
	local function E(n, x, y, z, yaw, s, col) return rec(KT.mesh(G, "E_" .. n, CF(x, y, z) * ANG(0, rad(yaw or 0), 0), s or 1, col or dk, nil, {CastShadow = false}))[1] end
	part(V3(160, .5, 130), CF(0, -.95, 105.5), C3(34, 50, 38), M.Grass) part(V3(9, .55, 5.2), CF(6.16, -.32, 42.8), C3(104, 106, 112), M.Slate) part(V3(8.2, .40, 1.8), CF(6.16, -.50, 46.2), C3(92, 94, 102), M.Slate) for k = 0, 8 do part(V3(5.8, .16, 3.3), CF(6.16 + .25 * sin(k * 1.7), -.64, 49.2 + k * 3.55), k % 2 == 0 and C3(82, 88, 100) or C3(74, 80, 92), M.Slate) end
	-- porch: two posts and a small roof
	for _, s in {-1, 1} do part(V3(.8, 11.6, .8), CF(6.16 + s * 4.2, 5.4, 44.7), C3(196, 192, 184), M.WoodPlanks) part(V3(1.1, .5, 1.1), CF(6.16 + s * 4.2, .1, 44.7), C3(206, 202, 194)) end part(V3(10.4, .6, 6.4), CF(6.16, 11.5, 42.6), C3(66, 74, 92), M.Slate) P.porch = part(V3(1.0, .9, 1.0), CF(6.16, 10.7, 42.4), C3(255, 218, 150), M.Neon, {CastShadow = false})
	-- hedges, gate posts, trees, street lamp, wet street, two houses
	for i, x in {-34, -26.5, -19, -11.5, -4, 16.5, 24, 31.5} do E("hedge", x, -.7, 77.5, 0, 1.55, C3(96, 116, 118)) end for _, x in {2.0, 10.3} do part(V3(1.5, 5.2, 1.5), CF(x, 1.9, 77.4), C3(96, 74, 70), M.Brick) part(V3(1.9, .4, 1.9), CF(x, 4.7, 77.4), C3(130, 130, 136), M.Slate) end
	part(V3(160, .3, 8), CF(0, -.72, 84), C3(86, 92, 106), M.Slate) part(V3(160, .2, 22), CF(0, -.80, 99), C3(38, 44, 58), M.Asphalt, {Reflectance = .06}) part(V3(160, .3, 8), CF(0, -.72, 114), C3(80, 86, 100), M.Slate) for k = -8, 8 do part(V3(3.6, .03, .35), CF(k * 9, -.68, 99), C3(140, 146, 158)) end
	local function tree(x, z, k, n) E(n % 2 == 0 and "trunk" or "trunkB", x, -.7, z, n * 60, V3(k, k * 1.05, k), C3(110, 116, 134)) for i, q in {{0, 8.0, 0, 1.75}, {2.1, 6.9, .5, 1.3}, {-2.1, 7.1, -.3, 1.35}, {.4, 6.8, 2.0, 1.25}, {-.3, 6.7, -2.0, 1.3}, {1.0, 9.4, -.4, 1.2}} do E("leaves", x + q[1] * k, q[2] * k * 1.05 - .7, z + q[3] * k, i * 97 + n * 40, q[4] * k, C3(84, 108, 112)) end end
	for i, q in {{-27, 66, 1.4}, {-3.5, 88, 1.3}, {25, 70, 1.5}, {41, 90, 1.7}, {-44, 88, 1.6}, {14, 118, 1.5}, {-20, 119, 1.6}} do tree(q[1], q[2], q[3], i) end
	E("h_home0", -16, -.7, 126.2, 0, 1.3, C3(120, 130, 160)) E("h_home2", 14, -.7, 126.8, 0, 1.35, C3(116, 126, 156)) E("h_home1", 44, -.7, 126.2, 0, 1.3, C3(112, 122, 152)) E("h_home3", -46, -.7, 126.2, 0, 1.3, C3(112, 122, 152)) for _, q in {{-19, 6, 126.05}, {11.5, 6.5, 126.65}, {17.6, 6.5, 126.65}} do part(V3(2, 2.8, .1), CF(q[1], q[2], q[3]), C3(255, 206, 128), M.Neon, {CastShadow = false}) end
	-- street lamp to the right behind the window, seen beside Grimthumb
	P.slamp = {} for _, q in {{V3(.45, 13, .45), 5.8, C3(30, 34, 42)}, {V3(1.4, .35, 1.4), 12.6, C3(30, 34, 42)}, {V3(1.0, 1.5, 1.0), 13.5, C3(255, 214, 140)}, {V3(1.6, .4, 1.6), 14.45, C3(30, 34, 42)}, {V3(1.0, .8, 1.0), -.2, C3(30, 34, 42)}} do P.slamp[#P.slamp + 1] = part(q[1], CF(-19.5, q[2], 80.5), q[3], q[3].R > .8 and M.Neon or M.Metal, {CastShadow = false}) end
	-- falling rain: three curtains, the near ones thin
	P.rains = {} for i, z in {46.6, 54, 68} do local p = part(V3(120, 60, .05), CF(0, 28, z), C3(0, 0, 0), nil, {Transparency = 1, CastShadow = false}) P.rains[i] = {p, pic(p[1], KT.B .. "sh_rain.png", NF, 7 + 4 * i, 10 + 6 * i, .12), pic(p[1], KT.B .. "sh_rain.png", NF, 5 + 3 * i, 8 + 5 * i, .35)} end
end
------------------------------------------------ movable things, all from the picture number
function P.door(a) P.da = a local c = P.HINGE * ANG(0, rad(a or 0), 0) P.doorC = c local l = P.leaf local h = on and not hidden.back KT.at(l[1], h and c or HID, 1) KT.at(l[2], h and c or HID, 1) l[3].CFrame = h and c * CF(-3.05, 7.37, 0) or HID l[5].CFrame = HID P.flap(P.fl or 0) end
-- mail slot: a = degrees the flap is lifted into the hall. Middle of the slot: P.slot()
function P.flap(a) P.fl = a KT.at(P.leaf[4], on and not hidden.back and P.doorC * CF(-3.05, 4.43, -.20) * ANG(rad(a), 0, 0) or HID, 1) end
function P.slot() return P.doorC * V3(-3.05, 4.22, 0) end
-- a small shadow with a hood on the frosted glass: k = 0..1
P.shade = {} function P.shadow(k) if #P.shade == 0 then for i = 1, 4 do P.shade[i] = KT.part(G, V3(1, 1, 1), HID, C3(20, 24, 40), nil, {CastShadow = false, Transparency = .3}) if i < 3 then local q = Instance.new("SpecialMesh") q.MeshType = Enum.MeshType.Sphere q.Parent = P.shade[i] end end end local D = {{V3(1.5, 1.75, .04), V3(-3.05, 6.55, -.075)}, {V3(2.3, 1.5, .04), V3(-3.05, 5.35, -.078)}} for i, p in P.shade do local d = D[i] p.CFrame = d and k > .01 and on and P.doorC * CF(d[2]) or HID if d then p.Size = d[1] p.Transparency = 1 - .72 * k end end end
function P.steps(n) for i, q in P.print do for _, z in q do put(z[1], n >= i and z[2] or HID) end end end
function P.rain(f) local t = f / 30 P.run[1].OffsetStudsV = -(t * 3.1) % 9 P.run[2].OffsetStudsV = -(t * 4.7 + 1.3) % 6.2 for i, q in P.rains do local sv, sw = 10 + 6 * i, 8 + 5 * i q[2].OffsetStudsV = -(t * 74) % sv q[3].OffsetStudsV = -(t * 61 + 3) % sw q[2].OffsetStudsU = (math.floor(t * 74 / sv) * 2.7) % (7 + 4 * i) q[3].OffsetStudsU = (math.floor((t * 61 + 3) / sw) * 1.9) % (5 + 3 * i) end end
-- the window. t = seconds after the crash (nil = whole). Pieces fly in, fall, slide, lie by the wall
function P.crash(t) local b = t ~= nil put(P.SH_mid_munt, home("SH_mid_munt", not b and CF())) put(P.SH_mid_bars, home("SH_mid_bars", not b and CF())) put(P.SH_mid_muntB, home("SH_mid_muntB", b and CF())) put(P.SH_mid_barsB, home("SH_mid_barsB", b and CF())) put(P.SH_mid_teeth, home("SH_mid_teeth", b and CF())) put(P.pane, b and HID or CF(-8.96, 9.52, 39.80))
	for i, q in P.bit do local c = HID if b then local a, e, v = q[2], q[3], q[4] local T = math.sqrt(2 * (a.Y - .06) / 32) + .10 * q[6] local k = clamp(t / T, 0, 1) local x, z = a.X + (e.X - a.X) * k, a.Z + (e.Z - a.Z) * (1 - (1 - k) ^ 1.3) local y = math.max(.05 + .012 * (i % 5), a.Y + 1.6 * math.max(0, 1) * k - (a.Y - .06 + 1.6) * k * k) if k < 1 then c = CF(x, y, z) * ANG(v * t + q[5], v * t * .7, q[5]) else local s = clamp((t - T) / .25, 0, 1) c = CF(e.X, .05 + .012 * (i % 5), e.Z) * ANG(0, q[5] + .3 * (1 - s), 0) * ANG(0, 0, rad(90)) end end put(q[1], c) end end
------------------------------------------------ light
local D = {}
D.A = {dir = V3(-.20, .44, .87), sun = 0, top = C3(150, 180, 255), amb = C3(112, 98, 92), tint = C3(255, 246, 234), con = .14, sat = -.02, exp = .10, lamp = 1, sky = "bf5_night_", fog = C3(36, 46, 74)}
D.B = {dir = V3(-.16, .46, .87), sun = 1.7, top = C3(150, 190, 255), amb = C3(74, 88, 122), tint = C3(236, 244, 255), con = .14, sat = .06, exp = .16, lamp = 0, sky = "bf5_night_", fog = C3(36, 46, 74)}
D.C = {dir = V3(-.16, .46, .87), sun = 2.6, top = C3(156, 196, 255), amb = C3(80, 94, 128), tint = C3(236, 244, 255), con = .14, sat = .06, exp = .18, lamp = 0, sky = "bf5_night_", fog = C3(36, 46, 74)}
D.out = {dir = V3(.40, .62, -.60), sun = .5, top = C3(150, 184, 255), amb = C3(70, 86, 122), tint = C3(240, 246, 255), con = .14, sat = .04, exp = .22, lamp = 1, sky = "bf5_night_", fog = C3(36, 46, 74)} P.D = D
local function sundir(d) d = d.Unit local best, bl, bc = -2, 0, 12 for lat = -80, 80, 4 do for h = 6.2, 17.8, .1 do L.GeographicLatitude = lat L.ClockTime = h local s = L:GetSunDirection():Dot(d) if s > best then best, bl, bc = s, lat, h end end end return bl, bc end
local curD function P.reset() curD = nil end
-- lamp = 0..1 overrides the hall lamp (clip 88: it goes out), kit = the same for the kitchen
function P.use(n, f, lamp, kit) local q = D[n] if not q.lat then q.lat, q.clock = sundir(q.dir) curD = nil end if curD ~= n then curD = n ST.light{lat = q.lat, clock = q.clock, amb = q.amb, out = q.amb, tint = q.tint, con = q.con, sat = q.sat, sun = q.sun, top = q.top, exp = q.exp, dif = .12, spec = .5} if RM.sky then RM.sky(P.SKY or q.sky) end L.FogColor = q.fog L.FogStart = 70 L.FogEnd = 260 end
	P.light = n lamp = lamp or q.lamp kit = kit or q.lamp for _, p in P.candle do p[1].Material = lamp > .5 and M.Neon or M.SmoothPlastic p[1].Color = lamp > .5 and C3(255, 214, 140) or C3(196, 190, 170) end P.kbulb[1].Material = kit > .5 and M.Neon or M.SmoothPlastic P.kbulb[1].Color = kit > .5 and C3(255, 226, 170) or C3(120, 120, 120)
	if lamp > .02 then ST.spot("hall", V3(-1, 13.4, 20), V3(-1, 0, 20.01), C3(255, 206, 140), 1.35 * lamp, 40, 150, true) ST.spot("hallup", V3(-1, 16.6, 20), V3(-1, 30, 20.01), C3(255, 206, 140), .7 * lamp, 20, 150) ST.spot("hallf", V3(2, 13, 4), V3(-1, 4, 34), C3(255, 214, 160), .7 * lamp, 50, 80) end
	if kit > .02 then ST.spot("kit", V3(-24, 12.6, 4), V3(-16, 2, 5), C3(255, 220, 160), 1.3 * kit, 30, 110) end if lamp > .02 then ST.spot("tlamp", V3(-16.5, 8.4, 20.6), V3(-14.5, 5, 19.5), C3(255, 200, 130), 1.1 * lamp, 14, 160) end
	if n ~= "out" then ST.spot("winblue", V3(-9, 16, 47), V3(-4, 2, 24), C3(120, 164, 255), n == "A" and .8 or 1.5, 46, 60, n ~= "A") if n ~= "A" then ST.spot("rest", V3(12, 13, 2), V3(-1, 3, 24), C3(255, 206, 160), .85, 46, 66) ST.spot("cool", V3(-13, 11, 0), V3(0, 4, 26), C3(150, 184, 236), .6, 46, 70) end end
	P.rain(f or 0) end
------------------------------------------------ show and hide
function P.see(C) local h = {left = C.X > P.XW - .6, right = C.X < -P.XW + .6, front = C.Z < P.ZF + 1, back = C.Z > P.ZB - .3 and not P.keepback} for _, n in {"left", "right", "front", "back"} do if hidden[n] ~= h[n] then hidden[n] = h[n] or nil for _, q in list do if q[3] == n then q[1].CFrame = (h[n] or not on) and HID or q[2] end end if n == "back" then P.door(P.da or 0) end end end end
function P.show(v) if on == v then return end on = v for _, q in list do q[1].CFrame = v and not hidden[q[3]] and q[2] or HID end P.door(0) if not v then P.shadow(0) end end
function P.init(a, b, c) ST, KT, RM = a, b, c for k, v in require(script.Parent:WaitForChild("SamProps")) do if k ~= "_frames" then KT.MF[k] = v end end local o = workspace:FindFirstChild("Sam14") if o then o:Destroy() end G = Instance.new("Folder") G.Name = "Sam14" G.Parent = workspace P.G = G house() garden() P.door(0) P.crash(nil) P.steps(0) P.shadow(0) for _, q in list do if on then q[1].CFrame = q[2] end end return P end
return P
