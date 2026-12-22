-- Builds the cast into Workspace.Cast (only replaces what this script made before)
local C3, V3, CF = Color3.fromRGB, Vector3.new, CFrame.new
local TEX = "rbxasset://bubbleboy/"
local old = workspace:FindFirstChild("Cast") if old then old:Destroy() end
local Cast = Instance.new("Folder") Cast.Name = "Cast"
local FACES = {"smile","curious","startled","worried","nervgrin","scared","host","yell","gulp","amazed","proud","joy","blink","evil","sure","sad","shy","hiccup"}
local FEW = {"smile","worried","startled","joy","amazed","scared","proud","curious"}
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
	local function pat(p, t, st) if t then for _, f in Enum.NormalId:GetEnumItems() do local x = Instance.new("Texture") x.Texture = TEX .. "pat_" .. t .. ".png" x.StudsPerTileU = st * s x.StudsPerTileV = st * s x.Face = f x.Parent = p end end end
	local function cloth(p, tex, tr)
		if not o.hero then return end -- this marbled pattern is the hero's alone
		for _, f in Enum.NormalId:GetEnumItems() do local t = Instance.new("Decal") t.Texture = TEX .. (tex or "folds1.png") t.Transparency = tr or .5 t.Face = f t.Parent = p end
	end
	local skin = o.skin or C3(234, 184, 146)
	local function sh(p) for _, f in {"Front", "Back", "Left", "Right"} do local d = Instance.new("Decal") d.Texture = TEX .. "ao_cloth.png" d.Face = Enum.NormalId[f] d.ZIndex = 5 d.Parent = p end return p end
	local dk0 = function(c, k) return c:Lerp(C3(0, 0, 0), k or .3) end
	local lt0 = function(c, k) return c:Lerp(C3(255, 255, 255), k or .3) end
	-- body
	part("Torso", V3(2, 2, 1), CF(), o.tee or C3(245, 245, 245), M.Fabric)
	for _, a in {"RA", "LA"} do part(a, V3(1, 2, 1), CF(), skin) end
	for _, l in {"RL", "LL"} do
		sh(part(l, V3(1, 2, 1), CF(), o.pants or C3(40, 40, 46), M.Fabric))
		local sx = l == "RL" and 1 or -1
		if not o.few then -- laces, toe cap, pocket and knee seams
			local sc = o.shoe or C3(245, 245, 245) local _, _, v = sc:ToHSV() local lc = v > .7 and dk0(sc, .35) or lt0(sc, .7)
			for k = 0, 1 do part(l, V3(.46, .045, .03), CF(0, -.7 - k * .085, -.665), lc) end part(l, V3(1.075, .05, 1.2), CF(0, -.885, -.07), lc)
			if not o.skirt then local pc = o.pants or C3(40, 40, 46) local _, _, pv = pc:ToHSV() local sc2 = pv < .25 and lt0(pc, .16) or dk0(pc, .28)
				part(l, V3(.5, .035, .02), CF(sx * .2, .62, -.505) * CFrame.Angles(0, 0, sx * .5), sc2) part(l, V3(.035, 1.7, .02), CF(sx * .3, -.02, -.503), sc2) part(l, V3(.46, .42, .02), CF(0, .55, .505), sc2) part(l, V3(1.02, .05, 1.02), CF(0, -.58, 0), sc2) end
		end
		part(l, V3(1.06, .36, 1.18), CF(0, -.82, -.07), o.shoe or C3(245, 245, 245))
		part(l, V3(1.1, .12, 1.24), CF(0, -.95, -.07), o.sole or C3(30, 30, 34))
	end
	local h = part("Head", V3(2, 1, 1), CF(), skin)
	local hm = Instance.new("SpecialMesh") hm.MeshType = Enum.MeshType.Head hm.Scale = V3(1.25, 1.25, 1.25) * 1 hm.Parent = h
	if not o.tv then
		for _, f in (o.few and FEW or FACES) do local d = Instance.new("Decal") d.Name = f d.Texture = TEX .. "face_" .. f .. ".png" d.Face = Enum.NormalId.Front d.Transparency = f == "smile" and 0 or 1 d.Parent = h end
	end
	-- sleeves
	if o.sleeve then
		for _, a in {"RA", "LA"} do
			local len = o.short and .95 or 1.5
			local sl = sh(part(a, V3(1.07, len, 1.07), CF(0, 1.02 - len / 2, 0), o.sleeve, M.Fabric)) cloth(sl, o.fold) if not o.few then part(a, V3(1.085, .035, 1.085), CF(0, 1.02 - len + .17, 0), dk0(o.sleeve, .16)) part(a, V3(1.09, .035, 1.09), CF(0, .8, 0), dk0(o.sleeve, .14)) end
			local cu = part(a, V3(1.12, o.hero and .22 or .12, 1.12), CF(0, 1.02 - len, 0), o.cuff or o.sleeve:Lerp(C3(0, 0, 0), .18), M.Fabric) if not o.plainSleeve then pat(sl, o.pat, o.st or 1) end
			if o.hero then for _, f in {"Front", "Back", "Left", "Right"} do local d = Instance.new("Decal") d.Texture = TEX .. "stitch.png" d.Face = Enum.NormalId[f] d.Transparency = .25 d.Parent = cu end end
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
		if o.hero then -- collar, pocket flaps with buttons, zip teeth, seams
			for _, sx in {-1, 1} do part("Torso", V3(.5, .2, .1), CF(sx * .5, .93, -.6) * CFrame.Angles(0, 0, sx * .55), j:Lerp(C3(0, 0, 0), .16)) part("Torso", V3(.36, .11, .05), CF(sx * .66, .5, -.655), j:Lerp(C3(0, 0, 0), .42)) part("Torso", V3(.07, .07, .04), CF(sx * .66, .47, -.685), C3(226, 232, 236), M.Metal)
				for k = 0, 15 do part("Torso", V3(.05, .035, .02), CF(sx * .27, .9 - k * .125, -.632), C3(190, 200, 206), M.Metal) end part("Torso", V3(.03, 2, .02), CF(sx * .94, -.02, -.614), dk) part("Torso", V3(.7, .03, .02), CF(sx * .66, .72, -.614), dk) for k = 0, 5 do part("Torso", V3(.025, .13, .02), CF(sx * (.36 + k * .115), -1.02, -.632), j) end end
			part("Torso", V3(.09, .2, .04), CF(-.27, -.92, -.65), C3(214, 220, 226), M.Metal) part("Torso", V3(1.5, .2, .14), CF(0, .98, .52), j:Lerp(C3(0, 0, 0), .16)) end
	elseif o.shirt then
		local b = part("Torso", V3(2.06, 2.04, 1.06), CF(0, .01, 0), o.shirt, M.Fabric) pat(b, o.pat, o.st or 1) sh(b)
		if not o.few then part("Torso", V3(2.075, .04, 1.075), CF(0, -.86, 0), dk0(o.shirt, .16))
			if not (o.print or o.vest or o.bib or o.hood or o.tie or o.zip or o.skirt) then part("Torso", V3(.24, 1.9, .03), CF(0, -.03, -.54), dk0(o.shirt, .1)) for k = 0, 4 do part("Torso", V3(.08, .08, .03), CF(0, .7 - k * .36, -.565), C3(246, 242, 232)) end for _, sx in {-1, 1} do part("Torso", V3(.42, .17, .08), CF(sx * .26, .9, -.56) * CFrame.Angles(0, 0, sx * .5), lt0(o.shirt, .25)) end part("Torso", V3(.42, .42, .03), CF(.56, .35, -.545), dk0(o.shirt, .12)) end
			if not o.skirt and not o.bib and not o.belt then part("Torso", V3(2.04, .14, 1.04), CF(0, -1.03, 0), dk0(o.pants or C3(40, 40, 46), .25)) end end
		part("Torso", V3(1.1, .1, 1.09), CF(0, 1, 0), o.collar or o.shirt:Lerp(C3(0, 0, 0), .2))
		if o.print then local g = part("Torso", V3(1.15, 1.15, .02), CF(0, .15, -.545), o.shirt) g.Transparency = 1 local d = Instance.new("Decal") d.Texture = TEX .. "print_" .. o.print .. ".png" d.Color3 = o.ink or C3(255, 255, 255) d.Face = Enum.NormalId.Front d.Parent = g end
		if o.vest then for _, sx in {-1, 1} do part("Torso", V3(.66, 2.06, .12), CF(sx * .72, -.01, -.57), o.vest) part("Torso", V3(.06, 2.06, 1.2), CF(sx * 1.04, -.01, 0), o.vest) end part("Torso", V3(2.12, 2.06, .1), CF(0, -.01, .57), o.vest) end
		if o.bib then part("Torso", V3(2.1, .75, 1.1), CF(0, -.66, 0), o.bib) part("Torso", V3(1.3, 1.05, .09), CF(0, .1, -.56), o.bib) part("Torso", V3(.6, .4, .05), CF(0, .15, -.62), o.bib:Lerp(C3(0, 0, 0), .2)) for _, sx in {-1, 1} do part("Torso", V3(.24, .5, .09), CF(sx * .5, .8, -.56), o.bib) part("Torso", V3(.24, 1.5, .09), CF(sx * .5, .3, .56), o.bib) part("Torso", V3(.14, .14, .06), CF(sx * .5, .55, -.62), C3(230, 200, 110)) end end
		if o.hood then part("Torso", V3(1.5, .5, .42), CF(0, .95, .62), o.hood) for _, sx in {-1, 1} do part("Torso", V3(.06, .6, .05), CF(sx * .22, .62, -.56), C3(245, 245, 240)) end part("Torso", V3(1.15, .55, .08), CF(0, -.55, -.55), o.hood) end
		if o.tie then part("Torso", V3(.26, 1.15, .06), CF(0, .3, -.56), o.tie) end
		if o.zip then part("Torso", V3(.08, 2.04, .05), CF(0, 0, -.55), o.zip) end
		if o.belt then part("Torso", V3(2.1, .2, 1.1), CF(0, -.92, 0), o.belt) part("Torso", V3(.32, .24, .06), CF(0, -.92, -.56), C3(222, 186, 92)) end
		if o.band then part("Torso", V3(2.09, .42, 1.09), CF(0, .15, 0), o.band, M.Fabric) end
		if o.pocket then part("Torso", V3(1.15, .55, .1), CF(0, -.55, -.55), o.shirt:Lerp(C3(0, 0, 0), .22), M.Fabric) end
	end
	if o.stripes then for _, l in {{"RL", 1}, {"LL", -1}} do for _, z in {-.13, .13} do part(l[1], V3(.04, 1.66, .1), CF(l[2] * .505, .15, z), C3(240, 240, 240)) end end end
	if o.skirt then
		for i = 0, 11 do local a = i / 12 * math.pi * 2
			cloth(part("Torso", V3(.82, 1.05, .16), CF(math.sin(a) * 1.08, -1.32, math.cos(a) * .72) * CFrame.Angles(0, a, 0) * CFrame.Angles(math.rad(-15), 0, 0), o.skirt, M.Fabric), "folds2.png") end
		part("Torso", V3(2.12, .16, 1.12), CF(0, -.84, 0), o.skirt:Lerp(C3(0, 0, 0), .25), M.Fabric)
		part("Torso", V3(1.25, 1.1, .1), CF(0, -.28, -.55), o.skirt, M.Fabric)
		if not o.few then for _, sx in {-1, 1} do part("Torso", V3(.12, .12, .04), CF(sx * .5, .2, -.615), C3(250, 236, 200)) end part("Torso", V3(1.27, .07, .11), CF(0, .24, -.55), lt0(o.skirt, .6)) part("Torso", V3(.5, .42, .03), CF(0, -.3, -.61), dk0(o.skirt, .14)) part("Torso", V3(.54, .07, .04), CF(0, -.1, -.615), lt0(o.skirt, .6))
			for i = 0, 11 do local a = i / 12 * math.pi * 2 part("Torso", V3(.84, .09, .175), CF(math.sin(a) * 1.08, -1.32, math.cos(a) * .72) * CFrame.Angles(0, a, 0) * CFrame.Angles(math.rad(-15), 0, 0) * CF(0, -.44, 0), lt0(o.skirt, .65)) end end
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
		local scr = part("Head", V3(1.9, 1.36, .08), CF(0, .28, -.64), C3(62, 132, 154), M.Neon) scr.Name = "HostScreen"
		for _, f in {"host", "hosthappy", "hostyell", "evil"} do local d = Instance.new("Decal") d.Name = f d.Texture = TEX .. "face_" .. f .. ".png" d.Face = Enum.NormalId.Front d.Transparency = f == "host" and 0 or 1 d.Parent = scr end
		local mh = part("LA", V3(.3, .8, .3), CF(0, -1.2, -.3) * CFrame.Angles(.5, 0, 0), C3(30, 30, 34), M.Metal) mh.Name = "Mic" local mb = part("LA", V3(.55, .55, .55), CF(0, -.85, -.55), C3(200, 204, 212), M.Metal, {Shape = Enum.PartType.Ball}) mb.Name = "Mic"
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
rig("Hero", {hero = true, skin = W, tee = C3(20, 20, 22), jacket = C3(0, 186, 176), sleeve = C3(0, 186, 176), cuff = C3(0, 122, 118), pants = C3(14, 14, 15), stripes = true, hair = {"hero", "gold"}})
rig("HeroWindow", {hero = true, skin = W, tee = C3(20, 20, 22), jacket = C3(0, 186, 176), sleeve = C3(0, 186, 176), cuff = C3(0, 122, 118), pants = C3(14, 14, 15), stripes = true, hair = {"hero", "gold"}})
rig("Lily", {scale = .88, skin = W, shirt = C3(250, 214, 226), sleeve = C3(250, 214, 226), pants = W, skirt = C3(238, 120, 168), shoe = C3(240, 120, 165), sole = C3(250, 250, 250), hair = {"lily", "blonde"}})
rig("Host", {scale = 1.28, skin = C3(245, 245, 245), tv = true, tee = C3(60, 36, 92), jacket = C3(78, 44, 122), sleeve = C3(78, 44, 122), pants = C3(38, 26, 58), shoe = C3(24, 22, 28), pat = "pin"})
rig("Loser", {scale = .96, skin = C3(204, 142, 105), shirt = C3(214, 84, 48), pat = "plaid", st = 1, sleeve = C3(214, 84, 48), pants = C3(66, 92, 134), belt = C3(92, 60, 40), hair = {"dad", "dark"}})
rig("Birthday", {scale = .92, skin = C3(234, 184, 146), shirt = C3(250, 250, 245), print = "10", ink = C3(255, 120, 130), sleeve = C3(244, 180, 40), short = true, pants = C3(70, 98, 146), hair = {"hero", "brown"}})
rig("Rex", {scale = 1.04, skin = C3(222, 164, 122), shirt = C3(206, 36, 44), print = "7", collar = C3(250, 250, 250), cuff = C3(250, 250, 250), sleeve = C3(206, 36, 44), short = true, pants = C3(32, 34, 44), stripes = true, hair = {"dad", "ginger"}})
local HERO = {hero = true, skin = W, tee = C3(20, 20, 22), jacket = C3(0, 186, 176), sleeve = C3(0, 186, 176), cuff = C3(0, 122, 118), pants = C3(14, 14, 15), stripes = true, hair = {"hero", "gold"}}
local h2 = table.clone(HERO) h2.scale = .5 rig("HeroMini", h2)
rig("LilyMini", {scale = .5, skin = W, shirt = C3(250, 214, 226), sleeve = C3(250, 214, 226), pants = W, skirt = C3(238, 120, 168), shoe = C3(240, 120, 165), sole = C3(250, 250, 250), hair = {"lily", "blonde"}})
rig("Mia", {scale = .98, skin = C3(150, 98, 68), shirt = C3(244, 122, 52), print = "bolt", ink = C3(255, 240, 200), sleeve = C3(244, 122, 52), short = true, cuff = C3(255, 236, 200), pants = C3(44, 50, 84), stripes = true, shoe = C3(250, 210, 80), hair = {"mom", "dark"}})
rig("Leo", {scale = .96, skin = C3(234, 184, 146), shirt = C3(116, 84, 176), hood = C3(94, 66, 150), sleeve = C3(116, 84, 176), pants = C3(120, 124, 134), shoe = C3(220, 44, 50), hair = {"hero", "dark"}})
rig("Mom", {scale = 1.05, skin = W, shirt = C3(252, 236, 226), pat = "dots", st = 1.2, sleeve = C3(252, 236, 226), pants = W, skirt = C3(150, 178, 146), shoe = C3(122, 84, 62), hair = {"mom", "blonde"}})
rig("Dad", {scale = 1.12, skin = W, shirt = C3(250, 250, 248), vest = C3(44, 74, 160), sleeve = C3(44, 74, 160), pants = C3(26, 26, 30), belt = C3(70, 46, 34), shoe = C3(48, 34, 28), hair = {"dad", "dark"}})
local sk = {C3(234, 184, 146), C3(160, 104, 72), C3(204, 142, 105), C3(108, 70, 48), C3(245, 205, 175)}
local ha = {{"dad", "brown"}, {"mom", "dark"}, {"hero", "brown"}, {"lily", "brown"}, {"dad", "blonde"}, {"mom", "ginger"}, {"hero", "ginger"}, {"lily", "dark"}, {"dad", "dark"}, {"mom", "brown"}}
local jean, navy, khaki, grey, black, wht = C3(66, 98, 150), C3(38, 48, 78), C3(176, 146, 104), C3(118, 122, 130), C3(34, 34, 38), C3(248, 248, 244)
local FIT = {
	{shirt = C3(70, 120, 196), pat = "stripe", st = .7, sleeve = C3(70, 120, 196), short = true, pants = khaki},
	{shirt = C3(246, 214, 222), sleeve = C3(246, 214, 222), skirt = C3(150, 96, 176), shoe = C3(150, 96, 176)},
	{shirt = C3(92, 160, 104), hood = C3(74, 134, 86), sleeve = C3(92, 160, 104), pants = jean},
	{shirt = C3(250, 206, 84), pat = "dots", st = .9, sleeve = C3(250, 206, 84), short = true, bib = C3(62, 92, 146), pants = C3(62, 92, 146), shoe = C3(200, 60, 56)},
	{shirt = wht, sleeve = wht, tie = C3(180, 40, 48), vest = C3(48, 58, 92), pants = navy, shoe = C3(70, 46, 34)},
	{shirt = C3(232, 104, 128), print = "heart", sleeve = wht, short = true, pants = jean, shoe = C3(236, 110, 140)},
	{shirt = C3(48, 50, 58), print = "bolt", sleeve = C3(48, 50, 58), short = true, pants = grey, shoe = C3(240, 190, 50)},
	{shirt = C3(238, 134, 60), sleeve = C3(238, 134, 60), short = true, skirt = C3(238, 134, 60), pat = "dots", st = .8, shoe = wht},
	{shirt = C3(176, 44, 54), zip = C3(240, 240, 235), sleeve = wht, cuff = C3(176, 44, 54), pants = black},
	{shirt = C3(120, 88, 170), pat = "zig", st = 2, sleeve = C3(120, 88, 170), plainSleeve = true, pants = black},
	{shirt = C3(150, 110, 76), pat = "plaid", st = 1, sleeve = C3(150, 110, 76), pants = navy, belt = C3(74, 48, 34)},
	{shirt = C3(120, 204, 190), print = "star", sleeve = C3(120, 204, 190), short = true, pants = wht},
	{shirt = C3(236, 232, 220), print = "sun", sleeve = C3(210, 90, 70), pants = C3(104, 84, 66)},
	{shirt = C3(200, 60, 66), pat = "stripe", st = .5, sleeve = C3(200, 60, 66), skirt = C3(52, 62, 96), shoe = C3(200, 60, 66)},
	{shirt = C3(54, 96, 84), print = "mount", sleeve = C3(54, 96, 84), pants = khaki, shoe = C3(120, 78, 50)},
	{shirt = C3(90, 170, 226), hood = C3(66, 140, 196), sleeve = C3(90, 170, 226), pants = grey},
	{shirt = C3(250, 250, 246), print = "23", ink = C3(90, 140, 230), sleeve = C3(70, 110, 200), short = true, pants = C3(70, 110, 200)},
	{shirt = C3(250, 196, 206), pat = "argyle", st = 1, sleeve = C3(250, 196, 206), pants = C3(120, 70, 96)},
	{shirt = C3(178, 176, 60), print = "4", sleeve = C3(178, 176, 60), short = true, pants = black},
	{shirt = C3(64, 66, 74), vest = C3(226, 120, 56), sleeve = C3(64, 66, 74), pants = jean},
}
for i = 1, 20 do local f = FIT[i] f.scale = .9 + (i * 7 % 5) * .03 f.skin = sk[(i * 3) % 5 + 1] f.hair = ha[(i - 1) % 10 + 1] if f.skirt then f.pants = f.skin end rig("Kid" .. i, f) end
-- 76 more kids so there really are a hundred, with mixed clothes
for i = 21, 96 do local a, b = FIT[(i * 7) % 20 + 1], FIT[(i * 11 + 3) % 20 + 1] local h, sa, v = a.shirt:ToHSV() local col = Color3.fromHSV((h + (i * .137)) % 1, math.min(sa, .72), v)
	local f = {few = true, shirt = col, pat = a.pat ~= "pin" and a.pat or nil, st = a.st, print = a.print, ink = a.ink, sleeve = i % 3 == 0 and C3(244, 243, 238) or col, short = i % 2 == 0, pants = b.skirt and C3(66, 98, 150) or b.pants, shoe = b.shoe, scale = .88 + (i * 7 % 6) * .03, skin = sk[(i * 3) % 5 + 1], hair = ha[(i * 3) % 10 + 1]} rig("Kid" .. i, f) if i % 12 == 0 then task.wait() end end
-- grown-ups of the town
for i, f in {{shirt = C3(90, 120, 90), pat = "plaid", st = 1, pants = C3(70, 60, 52), hair = {"dad", "brown"}}, {shirt = C3(190, 80, 96), pants = navy, hair = {"mom", "ginger"}}, {shirt = C3(236, 234, 226), tie = C3(48, 80, 140), pants = C3(80, 82, 92), hair = {"dad", "dark"}}, {shirt = C3(230, 190, 110), skirt = C3(120, 84, 66), hair = {"mom", "brown"}},
	{shirt = C3(70, 90, 120), zip = C3(220, 220, 220), pants = khaki, hair = {"hero", "brown"}}, {shirt = C3(150, 190, 210), pat = "stripe", st = .8, pants = jean, hair = {"mom", "dark"}}, {shirt = C3(120, 70, 60), vest = C3(60, 50, 46), pants = black, hair = {"dad", "blonde"}}, {shirt = C3(206, 170, 200), pants = C3(94, 80, 110), hair = {"lily", "brown"}}} do
	f.sleeve = f.shirt f.scale = 1.1 + (i % 3) * .03 f.skin = sk[(i * 2) % 5 + 1] f.shoe = C3(70, 48, 38) if f.skirt then f.pants = f.skin end rig("Adult" .. i, f) end
-- the kid as static blocks
local st = Instance.new("Model") st.Name = "Static" local b = .48
local function fill(cx, cy, w, h, d) for x = 0, w - 1 do for y = 0, h - 1 do for z = 0, d - 1 do
	local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.Size = V3(b, b, b) p.Material = M.SmoothPlastic p.Color = C3(150, 150, 150) p.TopSurface = 0 p.BottomSurface = 0
	p:SetAttribute("Home", V3(cx + (x - (w - 1) / 2) * b, cy + (y - (h - 1) / 2) * b, (z - (d - 1) / 2) * b)) p.Name = "B" p.Parent = st end end end end
fill(0, 2.9, 4, 4, 2) fill(-1.45, 2.9, 2, 4, 2) fill(1.45, 2.9, 2, 4, 2) fill(-.48, .97, 2, 4, 2) fill(.48, .97, 2, 4, 2) fill(0, 4.5, 3, 3, 3)
st.Parent = Cast
Cast.Parent = workspace
return #Cast:GetDescendants()
