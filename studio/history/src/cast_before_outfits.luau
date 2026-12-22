-- Builds the cast into Workspace.Cast (only replaces what this script made before)
local C3, V3, CF = Color3.fromRGB, Vector3.new, CFrame.new
local TEX = "rbxasset://bubbleboy/"
local old = workspace:FindFirstChild("Cast") if old then old:Destroy() end
local Cast = Instance.new("Folder") Cast.Name = "Cast"
local FACES = {"smile","curious","startled","worried","nervgrin","scared","host","yell","gulp","amazed","proud","joy","blink"}
local M = Enum.Material

local function rig(name, o)
	local m = Instance.new("Model") m.Name = name
	local s = o.scale or 1 m:SetAttribute("Scale", s)
	local function part(limb, size, off, color, mat, extra)
		local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.CastShadow = true
		p.TopSurface = 0 p.BottomSurface = 0 p.Size = size * s p.Color = color p.Material = M.SmoothPlastic if mat and mat ~= M.Fabric then p.Material = mat end
		p:SetAttribute("Limb", limb) p:SetAttribute("Off", CF(off.Position * s) * off.Rotation)
		if extra then for k, v in extra do p[k] = v end end
		p.Name = limb p.Parent = m return p
	end
	local function cloth(p, tex, tr)
		for _, f in Enum.NormalId:GetEnumItems() do local t = Instance.new("Decal") t.Texture = TEX .. (tex or "folds1.png") t.Transparency = tr or .5 t.Face = f t.Parent = p end
	end
	local skin = o.skin or C3(234, 184, 146)
	-- body
	part("Torso", V3(2, 2, 1), CF(), o.tee or C3(245, 245, 245), M.Fabric)
	for _, a in {"RA", "LA"} do part(a, V3(1, 2, 1), CF(), skin) end
	for _, l in {"RL", "LL"} do
		part(l, V3(1, 2, 1), CF(), o.pants or C3(40, 40, 46), M.Fabric)
		part(l, V3(1.06, .36, 1.18), CF(0, -.82, -.07), o.shoe or C3(245, 245, 245))
		part(l, V3(1.1, .12, 1.24), CF(0, -.95, -.07), o.sole or C3(30, 30, 34))
	end
	local h = part("Head", V3(2, 1, 1), CF(), skin)
	local hm = Instance.new("SpecialMesh") hm.MeshType = Enum.MeshType.Head hm.Scale = V3(1.25, 1.25, 1.25) * 1 hm.Parent = h
	if not o.tv then
		for _, f in FACES do local d = Instance.new("Decal") d.Name = f d.Texture = TEX .. "face_" .. f .. ".png" d.Face = Enum.NormalId.Front d.Transparency = f == "smile" and 0 or 1 d.Parent = h end
	end
	-- sleeves
	if o.sleeve then
		for _, a in {"RA", "LA"} do
			local len = o.short and .95 or 1.5
			local sl = part(a, V3(1.07, len, 1.07), CF(0, 1.02 - len / 2, 0), o.sleeve, M.Fabric) cloth(sl, o.fold)
			local cu = part(a, V3(1.12, .22, 1.12), CF(0, 1.02 - len, 0), o.cuff or o.sleeve:Lerp(C3(0, 0, 0), .3), M.Fabric)
			for _, f in {"Front", "Back", "Left", "Right"} do local d = Instance.new("Decal") d.Texture = TEX .. "stitch.png" d.Face = Enum.NormalId[f] d.Transparency = .25 d.Parent = cu end
		end
	end
	if o.jacket then
		local j = o.jacket local dk = j:Lerp(C3(0, 0, 0), .32)
		for _, sx in {-1, 1} do
			cloth(part("Torso", V3(.76, 2.1, .14), CF(sx * .66, -.02, -.54), j, M.Fabric), o.fold)
			part("Torso", V3(.045, 2.1, .16), CF(sx * .27, -.02, -.545), C3(26, 40, 44))
			part("Torso", V3(.3, .3, .06), CF(sx * .66, .35, -.63), dk, M.Fabric)
			part("Torso", V3(.78, .13, .17), CF(sx * .66, -1.02, -.54), dk, M.Fabric)
			cloth(part("Torso", V3(.07, 2.1, 1.16), CF(sx * 1.02, -.02, 0), j, M.Fabric), o.fold)
		end
		cloth(part("Torso", V3(2.08, 2.1, .12), CF(0, -.02, .54), j, M.Fabric), o.fold)
		part("Torso", V3(2.1, .13, .14), CF(0, -1.02, .54), dk, M.Fabric)
	elseif o.shirt then
		cloth(part("Torso", V3(2.06, 2.04, 1.06), CF(0, .01, 0), o.shirt, M.Fabric), o.fold or "folds2.png")
		if o.band then part("Torso", V3(2.09, .42, 1.09), CF(0, .15, 0), o.band, M.Fabric) end
		if o.pocket then part("Torso", V3(1.15, .55, .1), CF(0, -.55, -.55), o.shirt:Lerp(C3(0, 0, 0), .22), M.Fabric) end
	end
	if o.stripes then for _, l in {{"RL", 1}, {"LL", -1}} do for _, z in {-.13, .13} do part(l[1], V3(.04, 1.66, .1), CF(l[2] * .505, .15, z), C3(240, 240, 240)) end end end
	if o.skirt then
		for i = 0, 11 do local a = i / 12 * math.pi * 2
			cloth(part("Torso", V3(.82, 1.05, .16), CF(math.sin(a) * 1.08, -1.32, math.cos(a) * .72) * CFrame.Angles(0, a, 0) * CFrame.Angles(math.rad(-15), 0, 0), o.skirt, M.Fabric), "folds2.png") end
		part("Torso", V3(2.12, .16, 1.12), CF(0, -.84, 0), o.skirt:Lerp(C3(0, 0, 0), .25), M.Fabric)
		part("Torso", V3(1.25, 1.1, .1), CF(0, -.28, -.55), o.skirt, M.Fabric)
		for _, sx in {-1, 1} do part("Torso", V3(.24, .9, .1), CF(sx * .5, .6, -.55), o.skirt, M.Fabric) end
	end
	if o.hair then
		local off = ({hero = V3(-.06, .45, 0), lily = V3(0, -.1, .09), mom = V3(0, .25, 0), dad = V3(-.01, .4, 0)})[o.hair[1]]
		local p = part("Head", V3(1, 1, 1), CF(off), C3(255, 255, 255)) p.Name = "Hair"
		local sm = Instance.new("SpecialMesh") sm.MeshType = Enum.MeshType.FileMesh sm.MeshId = TEX .. "hair_" .. o.hair[1] .. ".mesh"
		sm.TextureId = TEX .. "hair_" .. o.hair[1] .. "_" .. o.hair[2] .. ".png" sm.Scale = V3(1.03, 1.03, 1.03) * s sm.Parent = p
	end
	hm.Scale = V3(1.25, 1.25, 1.25)
	if o.tv then -- the host has a television for a head
		h.Transparency = 1
		part("Head", V3(2.3, 1.75, 1.3), CF(0, .28, .05), C3(38, 34, 44), M.Metal)
		part("Head", V3(2.06, 1.5, .1), CF(0, .28, -.6), C3(18, 16, 22))
		local scr = part("Head", V3(1.9, 1.36, .08), CF(0, .28, -.64), C3(120, 226, 255), M.Neon) scr.Name = "HostScreen"
		local d = Instance.new("Decal") d.Texture = TEX .. "face_host.png" d.Face = Enum.NormalId.Front d.Parent = scr
		for _, sx in {-1, 1} do part("Head", V3(.07, 1.1, .07), CF(sx * .45, 1.6, 0) * CFrame.Angles(0, 0, -sx * .45), C3(190, 190, 200), M.Metal) part("Head", V3(.2, .2, .2), CF(sx * .69, 2.1, 0), C3(230, 60, 70), nil, {Shape = Enum.PartType.Ball}) end
		part("Torso", V3(.5, 1.9, .06), CF(0, .04, -.52), C3(245, 245, 245), M.Fabric)
		for _, sx in {-1, 1} do part("Torso", V3(.34, .26, .16), CF(sx * .2, .84, -.62) * CFrame.Angles(0, 0, sx * .3), C3(214, 40, 58), M.Fabric) end
		part("RA", V3(.34, .8, .26), CF(0, -1.25, -.25), C3(30, 30, 36), M.Metal)
		local b = part("RA", V3(.2, .1, .2), CF(0, -1.12, -.42), C3(255, 40, 50), M.Neon) b.Name = "Button"
		part("RA", V3(.04, .7, .04), CF(.08, -1.95, -.25), C3(200, 200, 210), M.Metal)
	end
	m.Parent = Cast
	return m
end

local W = C3(247, 247, 245)
rig("Hero", {skin = W, tee = C3(250, 250, 250), jacket = C3(38, 142, 150), sleeve = C3(38, 142, 150), cuff = C3(28, 92, 98), pants = C3(44, 43, 49), stripes = true, hair = {"hero", "gold"}})
rig("HeroWindow", {skin = W, tee = C3(250, 250, 250), jacket = C3(38, 142, 150), sleeve = C3(38, 142, 150), cuff = C3(28, 92, 98), pants = C3(44, 43, 49), stripes = true, hair = {"hero", "gold"}})
rig("Lily", {scale = .88, skin = W, shirt = C3(250, 214, 226), sleeve = C3(250, 214, 226), pants = W, skirt = C3(238, 120, 168), shoe = C3(240, 120, 165), sole = C3(250, 250, 250), hair = {"lily", "blonde"}})
rig("Host", {scale = 1.28, skin = C3(245, 245, 245), tv = true, tee = C3(60, 36, 92), jacket = C3(78, 44, 122), sleeve = C3(78, 44, 122), pants = C3(38, 26, 58), shoe = C3(24, 22, 28), fold = "folds2.png"})
rig("Loser", {scale = .96, skin = C3(204, 142, 105), shirt = C3(228, 116, 52), pocket = true, sleeve = C3(228, 116, 52), pants = C3(66, 92, 134), hair = {"dad", "dark"}})
rig("Birthday", {scale = .92, skin = C3(234, 184, 146), shirt = C3(244, 196, 72), band = C3(250, 250, 245), sleeve = C3(244, 196, 72), short = true, pants = C3(70, 98, 146), hair = {"hero", "brown"}})
rig("Rex", {scale = 1.04, skin = C3(222, 164, 122), shirt = C3(200, 44, 48), band = C3(248, 248, 248), sleeve = C3(200, 44, 48), short = true, pants = C3(32, 34, 44), stripes = true, hair = {"dad", "ginger"}})
local sk = {C3(234, 184, 146), C3(160, 104, 72), C3(204, 142, 105), C3(108, 70, 48), C3(245, 205, 175)}
local sh = {C3(86, 140, 200), C3(226, 90, 84), C3(98, 164, 106), C3(236, 186, 80), C3(146, 110, 190), C3(70, 90, 130), C3(230, 130, 170), C3(90, 170, 176)}
local pa = {C3(60, 84, 124), C3(52, 50, 56), C3(128, 104, 78), C3(84, 88, 96)}
local ha = {{"dad", "brown"}, {"mom", "dark"}, {"hero", "brown"}, {"lily", "brown"}, {"dad", "blonde"}, {"mom", "ginger"}, {"hero", "ginger"}, {"lily", "dark"}, {"dad", "dark"}, {"mom", "brown"}}
for i = 1, 20 do
	rig("Kid" .. i, {scale = .9 + (i * 7 % 5) * .03, skin = sk[(i * 3) % 5 + 1], shirt = sh[(i * 5) % 8 + 1], band = i % 3 == 0 and C3(245, 245, 240) or nil, pocket = i % 3 == 1, sleeve = i % 4 == 0 and C3(240, 240, 236) or sh[(i * 5) % 8 + 1], short = i % 2 == 0, pants = pa[i % 4 + 1], hair = ha[(i - 1) % 10 + 1]})
end
-- the kid as static blocks
local st = Instance.new("Model") st.Name = "Static" local b = .48
local function fill(cx, cy, w, h, d) for x = 0, w - 1 do for y = 0, h - 1 do for z = 0, d - 1 do
	local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.Size = V3(b, b, b) p.Material = M.SmoothPlastic p.Color = C3(150, 150, 150) p.TopSurface = 0 p.BottomSurface = 0
	p:SetAttribute("Home", V3(cx + (x - (w - 1) / 2) * b, cy + (y - (h - 1) / 2) * b, (z - (d - 1) / 2) * b)) p.Name = "B" p.Parent = st end end end end
fill(0, 2.9, 4, 4, 2) fill(-1.45, 2.9, 2, 4, 2) fill(1.45, 2.9, 2, 4, 2) fill(-.48, .97, 2, 4, 2) fill(.48, .97, 2, 4, 2) fill(0, 4.5, 3, 3, 3)
st.Parent = Cast
Cast.Parent = workspace
return #Cast:GetDescendants()
