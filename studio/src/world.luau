-- Builds the four sets into Workspace.World (only replaces what this script made before)
local C3, V3, CF, ANG, M = Color3.fromRGB, Vector3.new, CFrame.new, CFrame.Angles, Enum.Material
local TEX = "rbxasset://bubbleboy/"
for _, n in {"World", "Lib", "Ground", "Part"} do local o = workspace:FindFirstChild(n) if o and not o:IsA("Terrain") then o:Destroy() end end
local World = Instance.new("Folder") World.Name = "World" World.Parent = workspace
local R = Random.new(7)
local function P(par, size, cf, col, mat, ex)
	local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 p.Size = size p.CFrame = cf p.Color = col p.Material = mat or M.SmoothPlastic
	if ex then for k, v in ex do p[k] = v end end p.Parent = par return p end
local function Wedge(par, size, cf, col, mat) local p = Instance.new("WedgePart") p.Anchored = true p.CanCollide = false p.Size = size p.CFrame = cf p.Color = col p.Material = mat p.Parent = par return p end
local function Mesh(par, file, tex, cf, scale, col, ex)
	local p = P(par, V3(1, 1, 1), cf, col or C3(255, 255, 255), M.SmoothPlastic, ex) local m = Instance.new("SpecialMesh") m.MeshType = Enum.MeshType.FileMesh m.MeshId = TEX .. file if tex then m.TextureId = TEX .. tex end m.Scale = V3(scale, scale, scale) m.Parent = p return p end
local function Cyl(par, d, h, cf, col, mat, ex) return P(par, V3(h, d, d), cf * ANG(0, 0, math.pi / 2), col, mat, (function() local e = {Shape = Enum.PartType.Cylinder} if ex then for k, v in ex do e[k] = v end end return e end)()) end
local function Tree(par, x, z, s, k) Mesh(par, "tree" .. (k or R:NextInteger(0, 2)) .. ".mesh", R:NextNumber() < .5 and "leaf_green.png" or "leaf_dark.png", CF(x, 0, z) * ANG(0, R:NextNumber(0, 6), 0), s or R:NextNumber(.9, 1.35)).Material = M.Fabric end
local function Bush(par, x, z, s, t) Mesh(par, "bush.mesh", t or (R:NextNumber() < .3 and "leaf_pink.png" or "leaf_green.png"), CF(x, -.1, z) * ANG(0, R:NextNumber(0, 6), 0), s or R:NextNumber(.9, 1.5)).Material = M.Fabric end
local function MeshV(par, file, tex, cf, size, col, ex) local p = Mesh(par, file, tex, cf, 1, col, ex) p.Mesh.Scale = size return p end
local function Ov(p, file, faces, z) for _, f in faces do local d = Instance.new("Decal") d.Texture = TEX .. file d.Face = Enum.NormalId[f] d.ZIndex = z or 6 d.Parent = p end return p end
local function Spr(par, name, files, size, cf) local p = P(par, V3(size, size, .02), cf, C3(255, 255, 255), nil, {Transparency = 1, CastShadow = false}) p.Name = name local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Front g.CanvasSize = Vector2.new(384, 384) g.LightInfluence = 0 g.Brightness = 1.6 g.Parent = p for i, f in files do local im = Instance.new("ImageLabel") im.Name = #files > 1 and "I" .. i or "I" im.Size = UDim2.fromScale(1, 1) im.BackgroundTransparency = 1 im.Image = TEX .. f im.ZIndex = i im.Parent = g end return p end
local function Spot(par, w, d, cf) return Ov(P(par, V3(w, .02, d), cf, C3(0, 0, 0), nil, {Transparency = 1, CastShadow = false}), "ao_floor.png", {"Top"}) end
local function Pic(par, w, h, cf, file, wood) for _, s in {-1, 1} do P(par, V3(.35, h + .7, .4), cf * CF(s * (w / 2 + .17), 0, 0), wood, M.Wood) P(par, V3(w, .35, .4), cf * CF(0, s * (h / 2 + .17), 0), wood, M.Wood) end P(par, V3(w, h, .12), cf * CF(0, 0, .1), C3(246, 242, 232)) local p = P(par, V3(w - .5, h - .5, .14), cf * CF(0, 0, .06), C3(255, 255, 255)) Ov(p, file, {"Front"}, 1) return p end
local function group(n, par) local f = Instance.new("Folder") f.Name = n f.Parent = par or World return f end

local WALLS = {{M.Brick, C3(168, 96, 78)}, {M.WoodPlanks, C3(226, 222, 208)}, {M.Brick, C3(196, 168, 140)}, {M.WoodPlanks, C3(142, 172, 190)}, {M.WoodPlanks, C3(200, 204, 176)}, {M.Brick, C3(150, 112, 96)}}
local ROOFS = {C3(84, 74, 72), C3(110, 72, 60), C3(70, 78, 88)}
-- house front faces -Z of its frame
local function House(par, cf, w, d, h, i)
	local g = group("House", par) local wl = WALLS[(i - 1) % #WALLS + 1] local rc = ROOFS[(i - 1) % 3 + 1] local tr = C3(240, 238, 230)
	P(g, V3(w + .6, 1.2, d + .6), cf * CF(0, .6, 0), C3(150, 146, 140), M.Concrete)
	Ov(P(g, V3(w, h, d), cf * CF(0, 1.2 + h / 2, 0), wl[2], wl[1]), "ao_wall.png", {"Front", "Back", "Left", "Right"}) P(g, V3(w + .9, 1, d + .9), cf * CF(0, .4, 0), C3(138, 130, 120), M.Cobblestone)
	for _, sx in {-1, 1} do for _, sz in {-1, 1} do P(g, V3(.6, h, .6), cf * CF(sx * w / 2, 1.2 + h / 2, sz * d / 2), tr, M.WoodPlanks) end end
	P(g, V3(w + .5, .7, d + .5), cf * CF(0, 1.2 + h, 0), tr, M.Wood)
	local rh = w * .36 local sl = math.sqrt((w / 2) ^ 2 + rh ^ 2) local a = math.atan2(rh, w / 2)
	for _, s in {-1, 1} do P(g, V3(sl + 1.8, .55, d + 3), cf * CF(s * (w / 4 + .35), 1.5 + h + rh / 2 - .1, 0) * ANG(0, 0, -s * a), rc, M.RoofShingles)
		for _, z in {-1, 1} do Wedge(g, V3(.5, rh, w / 2), cf * CF(s * w / 4, 1.4 + h + rh / 2, z * (d / 2 - .3)) * ANG(0, -s * math.pi / 2, 0), wl[2], wl[1]) end end
	P(g, V3(2, 6, 2), cf * CF(w * .28, h + rh * .8 + 2, d * .15), C3(140, 86, 72), M.Brick)
	local shc = ({C3(58, 82, 104), C3(70, 92, 74), C3(120, 58, 52), C3(60, 60, 68)})[i % 4 + 1]
	local function win(x, y, ww, wh, lit, box)
		P(g, V3(ww + .7, wh + .7, .3), cf * CF(x, y, -d / 2 - .1), tr, M.Wood)
		local gl = P(g, V3(ww, wh, .2), cf * CF(x, y, -d / 2 - .2), C3(255, 255, 255), M.SmoothPlastic) gl.Name = lit and "WinLit" or "Win"
		local de = Instance.new("Decal") de.Face = Enum.NormalId.Front de.Texture = TEX .. "win_day.png" de.Parent = gl
		P(g, V3(.16, wh, .2), cf * CF(x, y, -d / 2 - .28), tr, M.Wood) P(g, V3(ww, .16, .2), cf * CF(x, y, -d / 2 - .28), tr, M.Wood) P(g, V3(ww + 1.1, .3, .8), cf * CF(x, y - wh / 2 - .45, -d / 2 - .3), tr, M.Wood) P(g, V3(ww + 1.1, .35, .55), cf * CF(x, y + wh / 2 + .5, -d / 2 - .22), tr, M.Wood)
		for _, q in {-1, 1} do local sx = x + q * (ww / 2 + 1.05) P(g, V3(1.3, wh + .4, .22), cf * CF(sx, y, -d / 2 - .16), shc, M.SmoothPlastic) for k = 0, 6 do P(g, V3(1.02, .14, .12), cf * CF(sx, y - wh * .42 + k * wh * .14, -d / 2 - .3) * ANG(.5, 0, 0), shc:Lerp(C3(255, 255, 255), .16), M.SmoothPlastic) end end
		if box then P(g, V3(ww + .4, .9, 1.1), cf * CF(x, y - wh / 2 - 1.05, -d / 2 - .75), C3(120, 82, 56), M.WoodPlanks) for k = -1, 1 do Mesh(g, "bush.mesh", k == 0 and "leaf_pink.png" or "leaf_green.png", cf * CF(x + k * 1.1, y - wh / 2 - .95, -d / 2 - .75), .34).Material = M.Fabric end end
	end
	win(-w * .3, 5.8, 3.6, 4.2, true, true) win(w * .3, 5.8, 3.6, 4.2, R:NextNumber() < .7, true)
	if h > 13 then win(-w * .3, 13, 3.2, 3.8, R:NextNumber() < .6) win(0, 13, 3.2, 3.8, R:NextNumber() < .5) win(w * .3, 13, 3.2, 3.8, true) end
	P(g, V3(4.2, 7.6, .3), cf * CF(0, 5, -d / 2 - .12), tr, M.Wood) P(g, V3(3.4, 7, .3), cf * CF(0, 4.8, -d / 2 - .25), ({C3(150, 48, 44), C3(44, 82, 74), C3(58, 74, 116)})[i % 3 + 1], M.Wood)
	P(g, V3(.3, .3, .3), cf * CF(1.2, 4.6, -d / 2 - .5), C3(214, 178, 90), M.Metal, {Shape = Enum.PartType.Ball})
	P(g, V3(9, .7, 5), cf * CF(0, .95, -d / 2 - 2.6), C3(170, 166, 158), M.Concrete) P(g, V3(6, .5, 2), cf * CF(0, .35, -d / 2 - 6), C3(170, 166, 158), M.Concrete)
	P(g, V3(9.6, .4, 5.8), cf * CF(0, 9.6, -d / 2 - 2.6), rc, M.RoofShingles) for _, s in {-1, 1} do P(g, V3(.5, 8.2, .5), cf * CF(s * 4, 5.4, -d / 2 - 4.8), tr, M.Wood) end
	local dc = ({C3(150, 48, 44), C3(44, 82, 74), C3(58, 74, 116)})[i % 3 + 1]:Lerp(C3(0, 0, 0), .22) for _, q in {{-.8, 3.3, 2.4}, {.8, 3.3, 2.4}} do P(g, V3(1.2, q[3], .12), cf * CF(q[1], q[2], -d / 2 - .42), dc, M.Wood) end
	local dg = P(g, V3(2.5, 1.9, .1), cf * CF(0, 6.7, -d / 2 - .42), C3(255, 255, 255)) dg.Name = "WinLit" local dd = Instance.new("Decal") dd.Face = Enum.NormalId.Front dd.Texture = TEX .. "win_day.png" dd.Parent = dg P(g, V3(.12, 1.9, .12), cf * CF(0, 6.7, -d / 2 - .48), tr, M.Wood)
	for _, q in {-1, 1} do local lb = P(g, V3(.42, .7, .42), cf * CF(q * 2.75, 6.6, -d / 2 - .5), C3(255, 226, 170), M.Glass) lb.Name = "Bulb" P(g, V3(.6, .14, .6), cf * CF(q * 2.75, 7.02, -d / 2 - .5), C3(34, 36, 40), M.Metal) P(g, V3(.6, .14, .6), cf * CF(q * 2.75, 6.2, -d / 2 - .5), C3(34, 36, 40), M.Metal)
		P(g, V3(.18, .18, 4.4), cf * CF(q * 4, 4, -d / 2 - 2.6), tr, M.Wood) for k = 0, 5 do P(g, V3(.16, 2.5, .16), cf * CF(q * 4, 2.6, -d / 2 - .8 - k * .75), tr, M.Wood) end
		P(g, V3(.5, .45, d + 3), cf * CF(q * (w / 2 + 1), h + .95, 0), C3(236, 236, 230), M.Metal) P(g, V3(.34, h - .5, .34), cf * CF(q * (w / 2 + .45), h / 2 + .7, -d / 2 - .35), C3(236, 236, 230), M.Metal) end
	P(g, V3(2.6, 2.6, .3), cf * CF(0, h + 4.2, -d / 2 - .1), tr, M.Wood) local at = P(g, V3(2, 2, .2), cf * CF(0, h + 4.2, -d / 2 - .22), C3(255, 255, 255)) at.Name = "WinLit" local ad = Instance.new("Decal") ad.Face = Enum.NormalId.Front ad.Texture = TEX .. "win_day.png" ad.Parent = at P(g, V3(.14, 2, .2), cf * CF(0, h + 4.2, -d / 2 - .3), tr, M.Wood) P(g, V3(2, .14, .2), cf * CF(0, h + 4.2, -d / 2 - .3), tr, M.Wood)
	P(g, V3(2.6, .5, 2.6), cf * CF(w * .28, h + rh * .8 + 5.1, d * .15), C3(176, 170, 160), M.Concrete) for _, q in {-.5, .5} do Cyl(g, .7, .9, cf * CF(w * .28 + q, h + rh * .8 + 5.7, d * .15), C3(150, 84, 64), M.Brick) end
	P(g, V3(w + .7, .5, .3), cf * CF(0, 9.4, -d / 2 - .1), tr, M.Wood) P(g, V3(.3, 3.4, .3), cf * CF(5.6, 1.7, -d / 2 - 7.4), C3(120, 86, 60), M.Wood) P(g, V3(.8, .8, 1.3), cf * CF(5.6, 3.7, -d / 2 - 7.4), shc, M.Metal) P(g, V3(4.6, .22, 3), cf * CF(0, .1, -d / 2 - 8.4), C3(186, 182, 174), M.Concrete)
	for _, x in {-w * .42, -w * .27, w * .27, w * .42} do local q = cf * CF(x, 0, -d / 2 - 2) Bush(g, q.X, q.Z, .95) end
	-- roof trim, gable timber, side windows, porch things
	for _, s in {-1, 1} do for _, z in {-1, 1} do P(g, V3(sl + 1.7, .75, .28), cf * CF(s * (w / 4 + .35), 1.15 + h + rh / 2 - .1, z * (d / 2 + 1.42)) * ANG(0, 0, -s * a), tr, M.Wood) end
		P(g, V3(.32, rh * .62, .3), cf * CF(s * w * .15, h + 1.5 + rh * .3, -d / 2 - .16) * ANG(0, 0, -s * .75), tr, M.Wood)
		for _, z in {-d * .26, d * .2} do for _, y in (h > 13 and {5.8, 13} or {5.8}) do P(g, V3(.3, 4.5, 3.7), cf * CF(s * (w / 2 + .08), y, z), tr, M.Wood) local gl = P(g, V3(.2, 3.8, 3), cf * CF(s * (w / 2 + .2), y, z), C3(255, 255, 255)) gl.Name = "WinLit" local de = Instance.new("Decal") de.Face = s == 1 and Enum.NormalId.Right or Enum.NormalId.Left de.Texture = TEX .. "win_day.png" de.Parent = gl P(g, V3(.2, 3.8, .15), cf * CF(s * (w / 2 + .28), y, z), tr, M.Wood) P(g, V3(.2, .15, 3), cf * CF(s * (w / 2 + .28), y, z), tr, M.Wood) P(g, V3(.7, .3, 4.3), cf * CF(s * (w / 2 + .3), y - 2.4, z), tr, M.Wood) for _, q in {-1, 1} do P(g, V3(.2, 4.1, 1.1), cf * CF(s * (w / 2 + .14), y, z + q * 2.45), shc) end end end
		Cyl(g, 1.3, 1.2, cf * CF(s * 3, 1.9, -d / 2 - 1.1), C3(186, 104, 74), M.CeramicTiles) Mesh(g, "bush.mesh", s == 1 and "leaf_pink.png" or "leaf_green.png", cf * CF(s * 3, 2.3, -d / 2 - 1.1), .46).Material = M.Fabric
		P(g, V3(.8, .5, .8), cf * CF(s * 4, 1.5, -d / 2 - 4.8), tr, M.Wood) P(g, V3(.8, .35, .8), cf * CF(s * 4, 9.2, -d / 2 - 4.8), tr, M.Wood) end
	P(g, V3(.36, rh * .8, .3), cf * CF(0, h + 1.4 + rh * .42, -d / 2 - .16), tr, M.Wood) P(g, V3(.9, .5, d + 3.1), cf * CF(0, 1.75 + h + rh, 0), rc:Lerp(C3(0, 0, 0), .2), M.Concrete)
	P(g, V3(2.8, .1, 1.5), cf * CF(0, 1.36, -d / 2 - 1.4), C3(120, 88, 58), M.Fabric) Mesh(g, "bush.mesh", "leaf_green.png", cf * CF(0, 5.55, -d / 2 - .52), .24).Material = M.Fabric P(g, V3(1.5, .5, .12), cf * CF(-2.95, 7.9, -d / 2 - .3), C3(34, 36, 40), M.Metal)
	if i % 3 == 1 then for k = 0, 6 do local b = Mesh(g, "bush.mesh", "leaf_dark.png", cf * CF(w / 2 - 1 - (k % 2) * .9 - k * .12, 1 + k * 1.5, -d / 2 - .1), 1) b.Mesh.Scale = V3(.72 - k * .05, .75, .22) b.Material = M.Fabric end end
	return g
end
local function Lamp(par, x, z)
	local g = group("Lamp", par) Cyl(g, 1.3, 1, CF(x, .5, z), C3(34, 36, 40), M.Metal) Cyl(g, .42, 13, CF(x, 7, z), C3(34, 36, 40), M.Metal) P(g, V3(1.9, .3, 1.9), CF(x, 13.5, z), C3(34, 36, 40), M.Metal)
	local b = P(g, V3(1.2, 1.7, 1.2), CF(x, 14.5, z), C3(255, 226, 170), M.Glass) b.Name = "Bulb" P(g, V3(2, .5, 2), CF(x, 15.6, z), C3(34, 36, 40), M.Metal)
	for _, a in {-1, 1} do for _, c in {-1, 1} do P(g, V3(.12, 1.8, .12), CF(x + a * .66, 14.5, z + c * .66), C3(34, 36, 40), M.Metal) end end
	local l = Instance.new("PointLight") l.Name = "Night" l.Color = C3(255, 206, 140) l.Range = 34 l.Brightness = 0 l.Shadows = false l.Parent = b
end
local function Car(par, name, col)
	local g = Instance.new("Model") g.Name = name
	local function put(p, off) p:SetAttribute("Off", off) p.Parent = g end
	put(Mesh(nil, "car_body.mesh", nil, CF(), 1, col, {Reflectance = .12}), CF()) put(Mesh(nil, "car_glass.mesh", nil, CF(), 1, C3(24, 30, 38), {Reflectance = .3}), CF())
	for _, sx in {-1, 1} do for _, z in {-5.2, 5.2} do
		put(P(nil, V3(1.1, 2.7, 2.7), CF(), C3(22, 22, 24), M.Rubber, {Shape = Enum.PartType.Cylinder, Name = "Wheel"}), CF(sx * 2.85, 1.35, z)) put(P(nil, V3(1.16, 1.65, 1.65), CF(), C3(196, 200, 206), M.Metal, {Shape = Enum.PartType.Cylinder, Name = "Wheel"}), CF(sx * 2.86, 1.35, z))
		put(P(nil, V3(1.19, .3, 1.5), CF(), C3(90, 94, 100), M.Metal, {Name = "Wheel"}), CF(sx * 2.86, 1.35, z)) end
		put(P(nil, V3(1.1, .5, .3), CF(), C3(250, 248, 236), M.Glass, {Reflectance = .1}), CF(sx * 1.95, 2.15, -8.2)) put(P(nil, V3(1.2, .5, .3), CF(), C3(200, 26, 30), M.Glass), CF(sx * 1.95, 2.6, 8.2))
		put(P(nil, V3(.7, .5, .5), CF(), col), CF(sx * 3.35, 3.7, -2.4)) put(P(nil, V3(.08, .14, .8), CF(), C3(210, 212, 216), M.Metal), CF(sx * 3.33, 2.8, .2)) end
	put(P(nil, V3(2.6, .5, .3), CF(), C3(26, 27, 30), M.Metal), CF(0, 2.05, -8.25)) put(P(nil, V3(5.9, .45, .5), CF(), C3(40, 41, 45)), CF(0, 1.25, -8.15)) put(P(nil, V3(5.9, .45, .5), CF(), C3(40, 41, 45)), CF(0, 1.25, 8.2))
	put(P(nil, V3(1.7, .8, .1), CF(), C3(240, 240, 235)), CF(0, 1.9, 8.36)) g.Parent = par return g
end
local function place(m, cf) for _, p in m:GetChildren() do p.CFrame = cf * p:GetAttribute("Off") end end

---------------------------------------------------------------- town square
local T = workspace.Terrain T:Clear() T.Decoration = true
T:FillBlock(CF(0, -4, 20), V3(420, 8, 420), M.Grass) task.wait()
T:FillBlock(CF(600, -4, 0), V3(360, 8, 420), M.Grass) task.wait()
T:FillBlock(CF(0, -14, 20), V3(420, 20, 420), M.Ground) task.wait() T:FillBlock(CF(0, -12, -5), V3(80, 28, 152), M.Air) task.wait()
T:FillBlock(CF(600, -4, 0), V3(56, 12, 420), M.Air) T:FillBlock(CF(600, -8, 0), V3(56, 8, 420), M.Concrete)
for _, z in {-62, -28, 6, 40, 74} do for _, s in {-1, 1} do T:FillBlock(CF(s * 66, -2, z), V3(24, 8, 28), M.Concrete) end end
T:SetMaterialColor(M.Grass, C3(104, 138, 66)) pcall(function() T.GrassLength = .2 end)
local S = group("Square")
for _, q in {{V3(9, 5, 156), CF(37.6, -2.62, -5)}, {V3(9, 5, 156), CF(-37.6, -2.62, -5)}, {V3(66, 5, 46), CF(0, -2.62, -59.2)}, {V3(66, 5, 10), CF(0, -2.62, 68.2)}} do P(S, q[1], q[2], C3(120, 112, 100), M.Concrete) end
local cob = C3(172, 164, 152) for _, q in {{V3(5, 1, 150), CF(35.5, -.4, -5)}, {V3(5, 1, 150), CF(-35.5, -.4, -5)}, {V3(66, 1, 44), CF(0, -.4, -58)}, {V3(66, 1, 7), CF(0, -.4, 66.5)}} do P(S, q[1], q[2], cob, M.Cobblestone) end
local FL = group("Floor") for ix = 0, 5 do for iz = 0, 8 do local p = P(FL, V3(11, 1, 11), CF(-27.5 + ix * 11, -.4, -30.5 + iz * 11), cob, M.Cobblestone) p:SetAttribute("Home", p.Position) end end
for _, q in {{V3(1, 20, 101), CF(33.4, -10.5, 13.5)}, {V3(1, 20, 101), CF(-33.4, -10.5, 13.5)}, {V3(67, 20, 1), CF(0, -10.5, -36.4)}, {V3(67, 20, 1), CF(0, -10.5, 63.4)}} do P(S, q[1], q[2], C3(120, 96, 84), M.Brick) end
for _, s in {-1, 1} do P(S, V3(2, 1.3, 150), CF(s * 39, -.3, -5), C3(196, 192, 184), M.Concrete) P(S, V3(80, 1.3, 2), CF(0, -.3, -5 + s * 76), C3(196, 192, 184), M.Concrete) end
local n = 0
for _, z in {-62, -28, 6, 40, 74} do for _, s in {-1, 1} do n += 1 House(S, CF(s * 66, 0, z) * ANG(0, s * math.pi / 2, 0), 24, 20, n % 3 == 0 and 10 or 16, n) task.wait() end end
for i, x in {-46, -15, 16, 47} do House(S, CF(x, 0, 118), 25, 20, i % 2 == 0 and 16 or 10, i + 3) task.wait() end
for i, x in {-60, -28, 28, 60} do House(S, CF(x, 0, -128) * ANG(0, math.pi, 0), 25, 20, 16, i) end
for _, z in {-68, -45, -11, 23, 57, 90} do for _, s in {-1, 1} do Tree(S, s * 50, z, .85) Tree(S, s * 94, z + 6, 1.4) end end
for x = -100, 100, 20 do Tree(S, x, -98 + R:NextNumber(-5, 5), 1.35) Tree(S, x, 146, 1.4) end task.wait()
for _, z in {-50, -22, 6, 34, 62} do for _, s in {-1, 1} do Lamp(S, s * 35, z) Bush(S, s * 42.5, z + 9, 1.1) Bush(S, s * 42.5, z - 8, 1.2) end end
for _, z in {-30, 2, 34} do for _, s in {-1, 1} do local c = CF(s * 34, 0, z + 12) * ANG(0, s * math.pi / 2, 0) for k = -1, 1 do P(S, V3(6, .2, .55), c * CF(0, 1.9, k * .62), C3(142, 98, 62), M.WoodPlanks) end for k = 0, 1 do P(S, V3(6, .55, .2), c * CF(0, 2.8 + k * .75, 1.1), C3(142, 98, 62), M.WoodPlanks) end for _, x in {-2.4, 2.4} do P(S, V3(.25, 3.8, 1.9), c * CF(x, 1.6, .3), C3(40, 42, 46), M.Metal) end end end
for _, z in {-36, -8, 20, 48} do for _, s in {-1, 1} do P(S, V3(2.6, 1.7, 5), CF(s * 36.2, .85, z), C3(150, 96, 66), M.Brick) P(S, V3(2.9, .25, 5.3), CF(s * 36.2, 1.75, z), C3(196, 192, 184), M.Concrete) for k = -1, 1 do Mesh(S, "bush.mesh", k == 0 and "leaf_pink.png" or "leaf_green.png", CF(s * 36.2, 1.7, z + k * 1.4) * ANG(0, k + z, 0), .62).Material = M.Fabric end end end
for _, z in {-16, 44} do for _, s in {-1, 1} do Cyl(S, 1.7, 2.8, CF(s * 34.6, 1.4, z), C3(52, 74, 62), M.Metal) Cyl(S, 1.9, .3, CF(s * 34.6, 2.9, z), C3(38, 54, 46), M.Metal) end end
-- string lights over the square
for _, z in {82, 97} do for i = 0, 24 do local u = i / 24 local x = -35 + 70 * u local y = 13 - 14 * u * (1 - u) + 2.5 local b = P(S, V3(.5, .5, .5), CF(x, y, z), C3(255, 214, 140), M.Neon, {Shape = Enum.PartType.Ball}) b.Name = "Str"
	if i < 24 then local u2 = (i + 1) / 24 local q = V3(-35 + 70 * u2, 13 - 14 * u2 * (1 - u2) + 2.9, z) local p = V3(x, y + .4, z) P(S, V3(.09, .09, (q - p).Magnitude), CFrame.lookAt((p + q) / 2, q), C3(30, 30, 32)) end end end
-- the giant TV (moves as one model, base point on the ground)
local TV = Instance.new("Model") TV.Name = "TV"
local function tv(size, off, col, mat, ex) local p = P(TV, size, CF(), col, mat, ex) p:SetAttribute("Off", off) return p end
tv(V3(46, 32, 9), CF(0, 24, 0), C3(92, 58, 38), M.Wood) tv(V3(47, 1.4, 9.6), CF(0, 40.2, 0), C3(66, 42, 30), M.Wood) tv(V3(47, 1.4, 9.6), CF(0, 7.6, 0), C3(66, 42, 30), M.Wood)
tv(V3(36, 28, .8), CF(-3.6, 24, 4.7), C3(30, 30, 34), M.Metal)
local scr = tv(V3(33, 25, .5), CF(-3.6, 24, 5.1), C3(10, 14, 26), M.SmoothPlastic) scr.Name = "Screen"
tv(V3(6.6, 28, .8), CF(18.6, 24, 4.7), C3(58, 56, 60), M.Metal)
for i, y in {33, 26} do Cyl(TV, 4, .9, CF(), C3(206, 180, 120), M.Metal):SetAttribute("Off", CF(18.6, y, 5.5) * ANG(math.pi / 2, 0, 0) * ANG(0, 0, math.pi / 2)) tv(V3(.5, 3.2, .4), CF(18.6, y, 6.1) * ANG(0, 0, i * .7), C3(70, 58, 40), M.Metal) end
for k = 0, 7 do tv(V3(5, .4, .4), CF(18.6, 13 + k * 1.1, 5.2), C3(24, 24, 27), M.Metal) end
for _, sx in {-1, 1} do for _, sz in {-1, 1} do tv(V3(2.2, 9, 2.2), CF(sx * 18, 4, sz * 3) * ANG(0, 0, sx * .12), C3(66, 42, 30), M.Wood) end tv(V3(.6, 20, .6), CF(sx * 7, 49, 0) * ANG(0, 0, -sx * .55), C3(200, 202, 208), M.Metal) tv(V3(1.8, 1.8, 1.8), CF(sx * 12.2, 57.6, 0), C3(220, 60, 60), nil, {Shape = Enum.PartType.Ball}) end
local sg = Instance.new("SurfaceGui") sg.Name = "Gui" sg.Face = Enum.NormalId.Back sg.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud sg.PixelsPerStud = 13 local TVPORTAL = tv(V3(33, 25, .2), CF(-3.6, 24, 5.08), C3(40, 24, 80), M.SmoothPlastic) TVPORTAL.Name = "Portal" do local pg = Instance.new("SurfaceGui") pg.Face = Enum.NormalId.Back pg.LightInfluence = 0 pg.Brightness = 1.1 pg.CanvasSize = Vector2.new(1320, 1000) pg.Parent = TVPORTAL local il = Instance.new("ImageLabel") il.Size = UDim2.fromScale(1, 1) il.BorderSizePixel = 0 il.BackgroundColor3 = C3(40, 24, 80) il.Image = TEX .. "stage.png" il.Parent = pg end sg.LightInfluence = 0 sg.Brightness = 1.6 sg.Parent = scr
local bg = Instance.new("Frame") bg.Size = UDim2.fromScale(1, 1) bg.BackgroundColor3 = C3(255, 255, 255) bg.BorderSizePixel = 0 bg.Name = "BG" bg.Parent = sg local gr = Instance.new("UIGradient") gr.Rotation = 90 gr.Color = ColorSequence.new(C3(24, 70, 170), C3(92, 28, 128)) gr.Parent = bg
for i = 0, 11 do local ray = Instance.new("Frame") ray.Name = "Ray" ray.AnchorPoint = Vector2.new(.5, .5) ray.Position = UDim2.fromScale(.5, .5) ray.Size = UDim2.fromScale(2, .055) ray.Rotation = i * 15 ray.BackgroundColor3 = C3(255, 255, 255) ray.BackgroundTransparency = .9 ray.BorderSizePixel = 0 ray.Parent = bg end bg.ClipsDescendants = true
for i, w in {"LAST", "KID", "STANDING"} do local t = Instance.new("TextLabel") t.Name = "Title" t.BackgroundTransparency = 1 t.Size = UDim2.fromScale(.94, .31) t.Position = UDim2.fromScale(.03, .03 + (i - 1) * .315) t.Font = Enum.Font.LuckiestGuy t.TextScaled = true t.Text = w t.TextColor3 = ({C3(255, 238, 120), C3(255, 255, 255), C3(255, 112, 104)})[i] t.ZIndex = 3 t.Parent = bg local us = Instance.new("UIStroke") us.Thickness = 6 us.Color = C3(18, 16, 40) us.Parent = t end
for i = 0, 3 do local im = Instance.new("ImageLabel") im.Name = "Noise" .. i im.Size = UDim2.fromScale(1, 1) im.Image = TEX .. "static" .. i .. ".png" im.ScaleType = Enum.ScaleType.Crop im.BorderSizePixel = 0 im.ZIndex = 6 im.ImageTransparency = 1 im.BackgroundTransparency = 1 im.Parent = bg end
local sl = Instance.new("SurfaceLight") sl.Face = Enum.NormalId.Back sl.Color = C3(130, 170, 255) sl.Range = 60 sl.Angle = 110 sl.Brightness = .7 sl.Shadows = false sl.Parent = scr
TV.Parent = World place(TV, CF(0, 0, -64))
-- stage in front of the TV
local St = group("Stage") P(St, V3(34, 3.4, 15), CF(0, 1.7, -46), C3(48, 40, 66), M.Metal) P(St, V3(34.6, .5, 15.6), CF(0, 3.45, -46), C3(120, 82, 60), M.WoodPlanks)
P(St, V3(34, 3.4, 7), CF(0, 1.68, -56.5), C3(48, 40, 66), M.Metal) P(St, V3(34, .5, 7), CF(0, 3.44, -56.5), C3(120, 82, 60), M.WoodPlanks)
for i = 0, 16 do local b = P(St, V3(.7, .7, .4), CF(-16 + i * 2, 2, -38.4), C3(255, 214, 120), M.Neon, {Shape = Enum.PartType.Ball}) b.Name = "Str" end
for _, s in {-1, 1} do P(St, V3(6, 1.1, 3), CF(s * 12, .5, -37), C3(48, 40, 66), M.Metal) P(St, V3(6, 2.2, 1.6), CF(s * 12, 1.1, -37.9), C3(48, 40, 66), M.Metal) end
local cd = T:FindFirstChildOfClass("Clouds") or Instance.new("Clouds") cd.Cover = .62 cd.Density = .55 cd.Color = C3(255, 255, 255) cd.Enabled = true cd.Parent = T
---------------------------------------------------------------- day street
local D = group("Street") local X = 600
P(D, V3(60, 5, 420), CF(X, -2.75, 0), C3(120, 132, 84), M.LeafyGrass) P(D, V3(34, .6, 420), CF(X, -.25, 0), C3(74, 75, 78), M.Asphalt)
for _, s in {-1, 1} do P(D, V3(1, 1, 420), CF(X + s * 17.4, -.1, 0), C3(188, 186, 180), M.Concrete) P(D, V3(8, .8, 420), CF(X + s * 21.8, -.1, 0), C3(202, 198, 190), M.Concrete) P(D, V3(.35, .1, 420), CF(X + s * 15.6, .06, 0), C3(236, 236, 230)) end
for z = -200, 200, 5 do P(D, V3(8, .06, .12), CF(X - 21.8, .31, z), C3(140, 138, 132), M.Concrete) P(D, V3(8, .06, .12), CF(X + 21.8, .31, z), C3(140, 138, 132), M.Concrete) end
for z = -200, 200, 14 do P(D, V3(.5, .1, 7), CF(X, .07, z), C3(240, 206, 84)) end task.wait()
n = 0 for z = -170, 170, 34 do for _, s in {-1, 1} do n += 1 House(D, CF(X + s * 50, 0, z) * ANG(0, s * math.pi / 2, 0), 24, 20, n % 3 == 0 and 10 or 16, n + 2)
	P(D, V3(14, .3, 4), CF(X + s * 33, 0, z), C3(186, 182, 174), M.Concrete) Tree(D, X + s * 30, z + 17, .8) Tree(D, X + s * 76, z + 8, 1.4) Bush(D, X + s * 28, z + 8) Bush(D, X + s * 28, z - 9)
	for k = -7, 7 do if math.abs(k) > 1 then P(D, V3(.2, 2.6, 1), CF(X + s * 27, 1.4, z + k * 1.35), C3(244, 243, 238), M.WoodPlanks) end end for _, q in {-1, 1} do for _, y in {.9, 2} do P(D, V3(.15, .3, 8.4), CF(X + s * 27.15, y, z + q * 6.2), C3(236, 235, 230), M.WoodPlanks) end end end task.wait() end
for z = -190, 190, 38 do local px = X + 26 Cyl(D, .8, 30, CF(px, 15, z), C3(104, 80, 60), M.Wood) P(D, V3(7, .5, .4), CF(px, 27.5, z), C3(92, 70, 52), M.Wood) P(D, V3(5, .4, .4), CF(px, 24.8, z), C3(92, 70, 52), M.Wood) Cyl(D, 1.3, 2.2, CF(px - 1, 22.6, z), C3(120, 124, 130), M.Metal)
	for _, q in {-3.2, -1.2, 1.2, 3.2} do Cyl(D, .25, .5, CF(px + q, 28, z), C3(70, 110, 120), M.Glass) for k = 0, 3 do local u, u2 = k / 4, (k + 1) / 4 local p1, p2 = V3(px + q, 28 - 9 * u * (1 - u), z + 38 * u), V3(px + q, 28 - 9 * u2 * (1 - u2), z + 38 * u2) P(D, V3(.09, .09, (p2 - p1).Magnitude), CFrame.lookAt((p1 + p2) / 2, p2), C3(24, 24, 26)) end end end
for _, z in {-104, -36, 32, 100} do local hx = X - 19.4 Cyl(D, .9, 2, CF(hx, 1.2, z), C3(196, 44, 40), M.Metal) P(D, V3(1, 1, 1), CF(hx, 2.3, z), C3(196, 44, 40), M.Metal, {Shape = Enum.PartType.Ball}) Cyl(D, .5, 1.6, CF(hx, 1.5, z) * ANG(0, 0, math.pi / 2), C3(176, 38, 36), M.Metal) Cyl(D, 3, .06, CF(X + 5, .06, z + 14), C3(58, 58, 62), M.Metal) P(D, V3(1.4, .08, 4), CF(X - 16.1, .06, z + 7), C3(36, 36, 40), M.Metal) Cyl(D, 1.7, 2.8, CF(X + 20, 1.6, z + 9), C3(52, 74, 62), M.Metal) end
place(Car(D, "RaceCar", C3(52, 96, 164)), CF(X + 6, 0, 0)) for i, z in {-150, -96, -30, 44, 98, 160} do place(Car(D, "Parked", ({C3(170, 38, 40), C3(222, 222, 218), C3(56, 60, 66), C3(190, 160, 70), C3(80, 124, 96), C3(130, 136, 146)})[i]), CF(X + 12.6, 0, z)) end
local bus = Instance.new("Model") bus.Name = "Bus" do local yl, bk = C3(250, 184, 32), C3(28, 28, 31)
	local function b(size, off, col, mat, ex) local p = P(nil, size, CF(), col, mat, ex) p:SetAttribute("Off", off) p.Parent = bus return p end
	b(V3(8, 6.2, 22), CF(0, 5, 2), yl) b(V3(7.4, .7, 21.4), CF(0, 8.4, 2), C3(250, 246, 236)) b(V3(7.4, 3.2, 4.6), CF(0, 3.5, -11), yl) b(V3(7.8, .5, 26.4), CF(0, 1.7, 0), bk, M.Metal) b(V3(.8, .8, 20), CF(1.5, 1.1, 0), C3(70, 72, 78), M.Metal)
	for _, s in {-1, 1} do for k = 0, 5 do b(V3(.12, 2.3, 2.7), CF(s * 4.02, 6.2, -6.6 + k * 3.3), C3(60, 80, 96), M.Glass, {Reflectance = .25}) end for _, y in {3.2, 4.5} do b(V3(.1, .28, 22), CF(s * 4.03, y, 2), bk) end
		for _, z in {-9.6, 8.6} do b(V3(1.3, 3.2, 3.2), CF(s * 3.6, 1.6, z), C3(22, 22, 24), M.Rubber, {Shape = Enum.PartType.Cylinder}) b(V3(1.36, 1.8, 1.8), CF(s * 3.62, 1.6, z), C3(214, 214, 210), M.Metal, {Shape = Enum.PartType.Cylinder}) end
		b(V3(1, 1, .3), CF(s * 2.7, 3.7, -13.3), C3(255, 250, 230), M.Glass, {Reflectance = .1}) b(V3(.8, .8, .2), CF(s * 3, 7.9, -9.1), C3(230, 70, 40), M.Glass) b(V3(.2, 1.4, .8), CF(s * 4.7, 5.8, -9.4), bk) b(V3(1, .8, .2), CF(s * 3, 4, 13.05), C3(210, 30, 30), M.Glass) end
	b(V3(6.8, 2.5, .15), CF(0, 6, -9.05), C3(60, 80, 96), M.Glass, {Reflectance = .25}) b(V3(4.2, 1.7, .2), CF(0, 3.3, -13.35), C3(60, 62, 68), M.Metal) for k = -2, 2 do b(V3(4, .1, .1), CF(0, 3.3 + k * .3, -13.48), C3(180, 182, 188), M.Metal) end b(V3(8.2, .8, .6), CF(0, 1.8, -13.5), bk, M.Metal) b(V3(8.2, .8, .6), CF(0, 1.8, 13.2), bk, M.Metal)
	b(V3(2.8, 4.6, .12), CF(0, 5, 13.05), yl:Lerp(C3(0, 0, 0), .12)) b(V3(2.2, 1.6, .14), CF(0, 6.3, 13.08), C3(60, 80, 96), M.Glass, {Reflectance = .25})
	for _, q in {{-9.16, Enum.NormalId.Front, "Front"}, {13.1, Enum.NormalId.Back, "Back"}} do local sp = b(V3(5.4, .9, .2), CF(0, 7.85, q[1]), C3(250, 184, 32)) local g = Instance.new("SurfaceGui") g.Face = q[2] g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud g.PixelsPerStud = 60 g.Parent = sp local l = Instance.new("TextLabel") l.Size = UDim2.fromScale(1, 1) l.BackgroundTransparency = 1 l.Text = "SCHOOL BUS" l.TextScaled = true l.Font = Enum.Font.GothamBlack l.TextColor3 = bk l.Parent = g end
	bus.Parent = D place(bus, CF(600, -400, 0)) end
---------------------------------------------------------------- hero's bedroom window (outside wall at z = 600, camera on the -Z side)
local B = group("Bedroom") local O = CF(0, 0, 600) local wc = C3(142, 172, 190)
for _, q in {{V3(18, 40, 1), CF(-14.2, 10, 0)}, {V3(18, 40, 1), CF(14.2, 10, 0)}, {V3(10.4, 14, 1), CF(0, 0, 0)}, {V3(10.4, 14, 1), CF(0, 23, 0)}} do P(B, q[1], O * q[2], wc, M.WoodPlanks) end
for _, s in {-1, 1} do P(B, V3(.8, 9.8, 1.6), O * CF(s * 5.2, 11.5, -.2), C3(242, 240, 234), M.Wood) P(B, V3(2.6, 9.6, .4), O * CF(s * 7.1, 11.5, -.7), C3(58, 82, 104), M.WoodPlanks) for k = 0, 11 do P(B, V3(2.1, .3, .5), O * CF(s * 7.1, 7.6 + k * .7, -.8), C3(70, 96, 120), M.Wood) end P(B, V3(1.6, 9, .3), O * CF(s * 4.2, 11.6, 1.4), C3(226, 214, 190), M.Fabric) end
P(B, V3(11.4, .8, 1.6), O * CF(0, 16.4, -.2), C3(242, 240, 234), M.Wood) P(B, V3(12, .7, 2.2), O * CF(0, 6.8, -.3), C3(242, 240, 234), M.Wood) P(B, V3(10, 1.5, 1.6), O * CF(0, 5.4, -1.4), C3(132, 90, 60), M.WoodPlanks)
for i = -4, 4 do local q = O * CF(i * 1.1, 5.6, -1.4) Mesh(B, "bush.mesh", "leaf_pink.png", q, .42) end
P(B, V3(26, 1, 20), O * CF(0, 4.6, 10.6), C3(150, 104, 70), M.WoodPlanks) Ov(P(B, V3(26, 18, 1), O * CF(0, 13, 20), C3(92, 124, 150), M.Plaster), "ao_room.png", {"Front"}) for _, s in {-1, 1} do P(B, V3(1, 18, 20), O * CF(s * 12.5, 13, 10.5), C3(92, 124, 150), M.Plaster) end P(B, V3(26, 1, 20), O * CF(0, 21.6, 10.6), C3(230, 228, 220), M.Plaster)
P(B, V3(4, 9, 1.6), O * CF(-4.6, 9.6, 18.6), C3(128, 88, 58), M.WoodPlanks) for y = 0, 3 do for k = 0, 6 do P(B, V3(.36, R:NextNumber(1.2, 1.7), 1.1), O * CF(-6.1 + k * .48, 7.2 + y * 2.1, 17.9), Color3.fromHSV(R:NextNumber(), .5, .75), M.Fabric) end end

P(B, V3(7, 1.8, 10), O * CF(8, 6, 13), C3(120, 84, 58), M.WoodPlanks) MeshV(B, "duvet.mesh", "quiltb.png", O * CF(8, 7.1, 12), V3(6.9, 2.2, 8.2)) MeshV(B, "pillow.mesh", nil, O * CF(8, 8.3, 16.8) * ANG(-.25, 0, 0), V3(4.8, 1.5, 2.6), C3(246, 246, 242)) Pic(B, 3.2, 2.6, O * CF(3.4, 14.6, 19.3), "photo_b.png", C3(120, 82, 54)) for i = 0, 18 do local u = i / 18 P(B, V3(.26, .26, .26), O * CF(-11.5 + 23 * u, 19.4 - 5 * u * (1 - u), 19.2), C3(255, 222, 150), M.Neon, {Shape = Enum.PartType.Ball}) end do local pp = P(B, V3(3.4, 4.4, .12), O * CF(-.6, 13.8, 19.3), C3(255, 255, 255)) local dl = Instance.new("Decal") dl.Face = Enum.NormalId.Front dl.Texture = TEX .. "poster1.png" dl.Parent = pp end
for _, s in {-1, 1} do for k = 0, 4 do Cyl(B, .42, 9, O * CF(s * (3.55 + k * .34), 11.6, 1.15), C3(226, 214, 190):Lerp(C3(150, 136, 112), k % 2 * .3), M.Fabric) end end Cyl(B, .22, 11, O * CF(0, 16.1, 1.1) * ANG(0, 0, math.pi / 2), C3(120, 90, 60), M.Metal)
Cyl(B, .4, 4, O * CF(5.6, 8, 17), C3(180, 150, 90), M.Metal) local shd = Cyl(B, 2.6, 2, O * CF(5.6, 10.8, 17), C3(255, 232, 190)) shd.Material = M.Neon shd.Color = C3(196, 156, 108) local wl = Instance.new("PointLight") wl.Color = C3(255, 190, 120) wl.Range = 30 wl.Brightness = 1.7 wl.Parent = shd
local tvl = P(B, V3(1, 1, 1), O * CF(-3, 14, -12), C3(0, 0, 0), nil, {Transparency = 1}) tvl.Name = "TVGlow" local pl = Instance.new("PointLight") pl.Color = C3(120, 180, 255) pl.Range = 26 pl.Brightness = 2 pl.Parent = tvl
---------------------------------------------------------------- birthday room (origin -600; camera on the -Z side looking +Z)
local Y = group("Party") local Q = CF(-600, 0, 0)
P(Y, V3(44, 1, 44), Q * CF(0, -.5, 0), C3(158, 112, 74), M.WoodPlanks) local function paper(p, f) local t = Instance.new("Texture") t.Texture = TEX .. "wallpaper.png" t.Face = f t.StudsPerTileU = 5 t.StudsPerTileV = 5 t.Parent = p Ov(p, "ao_room.png", {f.Name}) end
paper(P(Y, V3(44, 20, 1), Q * CF(0, 10, 16), C3(196, 176, 148)), Enum.NormalId.Front) for _, s in {-1, 1} do paper(P(Y, V3(1, 20, 44), Q * CF(s * 17, 10, -4), C3(196, 176, 148)), s == 1 and Enum.NormalId.Left or Enum.NormalId.Right) P(Y, V3(.5, 4.4, 44), Q * CF(s * 16.4, 2.2, -4), C3(240, 238, 230), M.WoodPlanks) end P(Y, V3(44, 4.4, .5), Q * CF(0, 2.2, 15.4), C3(240, 238, 230), M.WoodPlanks) P(Y, V3(44, .35, .9), Q * CF(0, 4.5, 15.3), C3(240, 238, 230), M.Wood) P(Y, V3(44, .8, .8), Q * CF(0, 19.2, 15.2), C3(240, 238, 230), M.Wood)
local function pic(sz, cf, file, face) local p = P(Y, sz, cf, C3(255, 255, 255)) local dl = Instance.new("Decal") dl.Face = face or Enum.NormalId.Front dl.Texture = TEX .. file dl.Parent = p return p end
Pic(Y, 5.4, 4.2, Q * CF(6.4, 10.6, 15.3), "paint1_b.png", C3(122, 82, 50)) Pic(Y, 3.2, 2.6, Q * CF(12.2, 11.6, 15.3), "photo_b.png", C3(226, 220, 206)) Pic(Y, 2.2, 1.9, Q * CF(12.2, 8.6, 15.3), "paint1_b.png", C3(122, 82, 50)) Spot(Y, 15, 7, Q * CF(8, .05, 12.6)) Spot(Y, 13, 13, Q * CF(0, .13, 0))
local rg = Cyl(Y, 17, .12, Q * CF(0, .06, 2), C3(255, 255, 255)) local rd = Instance.new("Decal") rd.Face = Enum.NormalId.Right rd.Texture = TEX .. "rug.png" rd.Parent = rg
P(Y, V3(3, 6, 9), Q * CF(15, 3, 3), C3(134, 92, 60), M.WoodPlanks) P(Y, V3(3.3, .4, 9.4), Q * CF(15, 6.2, 3), C3(110, 74, 48), M.Wood) for k = -1, 1 do P(Y, V3(.15, 4.6, 2.6), Q * CF(13.45, 3, 3 + k * 2.9), C3(150, 106, 70), M.Wood) P(Y, V3(.2, .4, .4), Q * CF(13.3, 3.4, 4 + k * 2.9), C3(220, 190, 110), M.Metal) Cyl(Y, 1.1, 1.6, Q * CF(15, 7.2, 3 + k * 2.6), ({C3(120, 160, 170), C3(214, 120, 96), C3(236, 214, 150)})[k + 2], M.CeramicTiles) end
Cyl(Y, 2.6, 2.6, Q * CF(-14.2, 1.3, 11), C3(196, 108, 78), M.CeramicTiles) Mesh(Y, "bush.mesh", "leaf_green.png", Q * CF(-14.2, 2.4, 11), 1.15).Material = M.Fabric Cyl(Y, .3, 9, Q * CF(1.2, 4.5, 13.4), C3(180, 150, 90), M.Metal) do local ls = Cyl(Y, 3, 2.3, Q * CF(1.2, 9.6, 13.4), C3(255, 214, 160), M.Neon) ls.Color = C3(196, 156, 108) for _, y in {-1.15, 1.15} do Cyl(Y, 3.08, .16, Q * CF(1.2, 9.6 + y, 13.4), C3(150, 104, 62)) end local ll = Instance.new("PointLight") ll.Color = C3(255, 200, 130) ll.Range = 14 ll.Brightness = .9 ll.Parent = ls end P(Y, V3(44, 1, 44), Q * CF(0, 20, 0), C3(244, 242, 236), M.Plaster) P(Y, V3(44, 1.2, .4), Q * CF(0, .6, 15.4), C3(244, 242, 236), M.Wood)
P(Y, V3(9, 8, .3), Q * CF(-8.5, 9.5, 15.4), C3(244, 242, 236), M.Wood) pic(V3(8, 7, .3), Q * CF(-8.5, 9.5, 15.2), "view_day_b.png").Material = M.Neon for _, x in {-10.5, -6.5} do P(Y, V3(.22, 7, .3), Q * CF(x, 9.5, 15), C3(244, 242, 236), M.Wood) end P(Y, V3(.4, 7, .4), Q * CF(-8.5, 9.5, 15), C3(244, 242, 236), M.Wood) P(Y, V3(8, .4, .4), Q * CF(-8.5, 9.8, 15), C3(244, 242, 236), M.Wood) P(Y, V3(9.8, .5, 1.6), Q * CF(-8.5, 5.4, 14.9), C3(244, 242, 236), M.Wood)
for _, s in {-1, 1} do for k = 0, 5 do Cyl(Y, .56, 10.4, Q * CF(-8.5 + s * (4.2 + k * .42), 9.3, 14.5 - (k % 2) * .16), C3(178, 76, 74):Lerp(C3(110, 40, 44), k % 2 * .5), M.Fabric) end P(Y, V3(2.7, .5, .75), Q * CF(-8.5 + s * 5.2, 7.4, 14.4), C3(226, 184, 98), M.Fabric) end Cyl(Y, .28, 15, Q * CF(-8.5, 14.7, 14.4) * ANG(0, 0, math.pi / 2), C3(150, 112, 62), M.Metal)
local bn = P(Y, V3(17, 2.65, .06), Q * CF(1.2, 14.5, 14.3), C3(255, 255, 255), nil, {Transparency = 1}) Ov(bn, "banner.png", {"Front"}, 1)
P(Y, V3(12, 1.7, 4), Q * CF(8, 1.2, 12.6), C3(84, 104, 116), M.Fabric) for _, s in {-1, 1} do MeshV(Y, "pillow.mesh", nil, Q * CF(8 + s * 2.95, 2.4, 12.4), V3(6, 1.7, 4.4), C3(98, 122, 136)) MeshV(Y, "pillow.mesh", nil, Q * CF(8 + s * 2.95, 4.3, 14.3) * ANG(math.pi / 2 - .12, 0, 0), V3(6, 1.7, 3.6), C3(94, 116, 130)) end for _, s in {-1, 1} do P(Y, V3(1.4, 3.2, 4.4), Q * CF(8 + s * 6.4, 2.2, 12.8), C3(84, 104, 116), M.Fabric) MeshV(Y, "pillow.mesh", nil, Q * CF(8 + s * 3.9, 4.1, 12.9) * ANG(math.pi / 2 - .3, 0, 0) * ANG(0, s * .25, 0), V3(2.5, 1.1, 2.5), s == 1 and C3(226, 180, 90) or C3(206, 108, 92)) end
for i = -5, 5 do local h = Wedge(Y, V3(.1, 1.5, .8), Q * CF(i * 2.6 - .4, 15.6 - 1.4 * (1 - (i / 5.5) ^ 2), 14.6) * ANG(0, math.pi / 2, 0) * ANG(math.pi, 0, 0), Color3.fromHSV((i % 5) / 5, .55, .9), M.Fabric) Wedge(Y, V3(.1, 1.5, .8), Q * CF(i * 2.6 + .4, 15.6 - 1.4 * (1 - (i / 5.5) ^ 2), 14.6) * ANG(0, -math.pi / 2, 0) * ANG(math.pi, 0, 0), Color3.fromHSV((i % 5) / 5, .55, .9), M.Fabric) end
for i, b in {{-13, 12, 10}, {-11, 14.2, 11.5}, {-14, 15.4, 12}, {13, 13, 9}, {11.5, 15.4, 11}, {14, 15.8, 12}, {-9.6, 12.4, 10}, {9.8, 13.2, 10.4}} do local c = Color3.fromHSV(i / 6, .6, .92) MeshV(Y, "balloon.mesh", "balloon.png", Q * CF(b[1], b[2], b[3]) * ANG(0, i, math.sin(i) * .1), V3(1.05, 1.05, 1.05), c, {Reflectance = .06}).Mesh.VertexColor = V3(c.R, c.G, c.B) * 1.12 P(Y, V3(.05, b[2] - 2, .05), Q * CF(b[1], b[2] / 2 - .4, b[3]), C3(230, 230, 230)) end
Cyl(Y, 10.8, .4, Q * CF(0, 3.9, 0), C3(246, 244, 238)) Cyl(Y, 1.6, 3.8, Q * CF(0, 1.9, 0), C3(120, 82, 54), M.Wood) Mesh(Y, "cloth.mesh", "cloth.png", Q * CF(0, 4.13, 0), 1)
for k = 0, 9 do local f = Instance.new("Part") f:Destroy() Mesh(Y, "cake" .. k .. ".mesh", "cake.png", Q * CF(0, 4.15, 0), 1).Name = "Cake" end
for i = 0, 9 do local a = i / 10 * math.pi * 2 local f = Spr(Y, "Flame", {"flame.png"}, .8, Q * CF(math.cos(a) * 1.06, 7.98, math.sin(a) * 1.06)) f.SurfaceGui.Brightness = 2.2 f:SetAttribute("Home", f.Position) end
local cl = P(Y, V3(.2, .2, .2), Q * CF(0, 8.6, -.6), C3(255, 255, 255), nil, {Transparency = 1}) cl.Name = "CakeLight" local cp = Instance.new("PointLight") cp.Color = C3(255, 186, 110) cp.Range = 13 cp.Brightness = .8 cp.Parent = cl
for i, b in {{-3.8, -1.6, 1.4, 210}, {3.7, -1.2, 1.7, 40}, {3.2, 2.4, 1.3, 130}} do local h = b[3] P(Y, V3(h, h, h), Q * CF(b[1], 4.15 + h / 2, b[2]) * ANG(0, i, 0), Color3.fromHSV(b[4] / 360, .5, .85), M.Cardboard) P(Y, V3(h + .04, h + .04, .25), Q * CF(b[1], 4.15 + h / 2, b[2]) * ANG(0, i, 0), C3(250, 244, 230), M.Fabric) Spot(Y, h * 1.7, h * 1.7, Q * CF(b[1], 4.18, b[2]) * ANG(0, i, 0)) P(Y, V3(.25, h + .04, h + .04), Q * CF(b[1], 4.15 + h / 2, b[2]) * ANG(0, i, 0), C3(250, 244, 230), M.Fabric) end
Cyl(Y, 4, 1, Q * CF(0, 19, 2), C3(255, 246, 224), M.Glass) local rl = P(Y, V3(.2, .2, .2), Q * CF(0, 16, -6), C3(255, 255, 255), nil, {Transparency = 1}) local rp = Instance.new("PointLight") rp.Color = C3(255, 238, 214) rp.Range = 46 rp.Brightness = .85 rp.Shadows = true rp.Parent = rl
for _, h in {"L", "R"} do local g = Spr(Y, "Orb" .. h, {"orb1.png", "orb2.png", "orb3.png"}, 3, Q) g.SurfaceGui.Brightness = 2 local q = Instance.new("PointLight") q.Color = C3(110, 190, 255) q.Range = 11 q.Brightness = 0 q.Parent = g end
do local q = P(Y, V3(.2, .2, .2), Q * CF(-3, 6.5, -8), C3(255, 255, 255), nil, {Transparency = 1, CastShadow = false}) local l = Instance.new("PointLight") l.Color = C3(255, 226, 190) l.Range = 13 l.Brightness = .7 l.Parent = q end
for i = 1, 40 do Spr(Y, "Star", {"spark.png"}, .4, Q).SurfaceGui.Brightness = 2 end
-- dust for the TV landing, scraps for running
local F = group("FX") for i = 1, 60 do local p = P(F, V3(1, 1, 1), CF(0, -60, 0), C3(186, 176, 160), M.SmoothPlastic, {Shape = Enum.PartType.Ball, Transparency = 1, CastShadow = false}) p.Name = "Dust" end
for i = 1, 14 do local p = P(F, V3(.1, .1, 6), CF(0, -60, 0), C3(255, 255, 255), M.SmoothPlastic, {Transparency = 1, CastShadow = false}) p.Name = "Streak" end
-- our own realistic surface textures on every wall, roof, road and floor
local MAP = {Brick = {"brick", 5}, WoodPlanks = {"plank", 5}, RoofShingles = {"shingle", 7}, Cobblestone = {"cobble", 11}, Asphalt = {"asphalt", 9}, Concrete = {"concrete", 8}, Wood = {"wood", 7}, Plaster = {"plaster", 9}, Fabric = {"fabric", 3}}
local cnt = 0
for _, p in World:GetDescendants() do local m = p:IsA("BasePart") and MAP[p.Material.Name] if m and not p:FindFirstChildOfClass("SpecialMesh") and math.max(p.Size.X, p.Size.Y, p.Size.Z) > 1.4 then
	local tex, st = m[1], m[2] if tex == "plank" and math.min(p.Size.X, p.Size.Y, p.Size.Z) > 4 or p:IsA("WedgePart") and tex == "plank" then tex, st = "siding", 6 end
	for _, f in Enum.NormalId:GetEnumItems() do local t = Instance.new("Texture") t.Face = f t.Texture = TEX .. "tile_" .. (tex == "shingle" and (f == Enum.NormalId.Top or f == Enum.NormalId.Bottom) and "shingleR" or tex) .. ".png" t.StudsPerTileU = st t.StudsPerTileV = st if tex == "fabric" or tex == "plaster" then t.Transparency = .55 end local _, _, vv = p.Color:ToHSV() if vv > .84 and (tex == "wood" or tex == "plank") then t.Transparency = .68 end t.Parent = p end
		if tex == "fabric" or tex == "plaster" then p.Material = M.SmoothPlastic end cnt += 1 if cnt % 300 == 0 then task.wait() end end end
-- lower the birthday table so the kid shows above the cake
for _, p in Y:GetDescendants() do if p:IsA("BasePart") then local d = p.Position - V3(-600, 0, 0) if V3(d.X, 0, d.Z).Magnitude < 5.6 and d.Y > .5 and d.Y < 9 then p.CFrame = p.CFrame - V3(0, 1.9, 0) if p.Name == "Flame" then p:SetAttribute("Home", p.Position) end end end end
workspace.StreamingEnabled = false
return #World:GetDescendants()
