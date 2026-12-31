-- Written by tools/make_people.py. All people of the film except the hero, and the crowd of 300.
local PE = {} local C3, V3, CF, ANG = Color3.fromRGB, Vector3.new, CFrame.new, CFrame.Angles local rad, sin, cos, pi, abs = math.rad, math.sin, math.cos, math.pi, math.abs
local TEX = "rbxasset://bubbleboy/" local Cast = workspace:WaitForChild("Cast") local M = Enum.Material local ST
local FACES = {"smile","curious","startled","worried","nervgrin","scared","yell","gulp","amazed","proud","joy","blink","sure","sad"}
local FEW = {"smile","worried","startled","joy","amazed","scared","curious","yell"}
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
local function extra(m, limb, size, off, col, mat, ex) local s = m:GetAttribute("Scale") local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 p.Size = size * s p.Color = col p.Material = mat or M.SmoothPlastic p:SetAttribute("Limb", limb) p:SetAttribute("Off", CF(off.Position * s) * off.Rotation) if ex then for k, v in ex do p[k] = v end end if p.Name == "Part" then p.Name = limb == "Head" and "HeadX" or limb end p.Parent = m return p end
local function addf(m, l) local h = m.Head for _, n in l do local d = Instance.new("Decal") d.Name = n d.Texture = TEX .. "aw_face_" .. (({oneeye = "oneeye2", strain = "strain2", peek = "peek2"})[n] or n) .. ".png" d.Face = Enum.NormalId.Front d.Transparency = 1 d.Parent = h end end
local W = C3(229, 229, 228)
local sk = {C3(234, 184, 146), C3(160, 104, 72), C3(204, 142, 105), C3(108, 70, 48), C3(245, 205, 175)}
local ha = {{"dad", "brown"}, {"mom", "dark"}, {"hero", "brown"}, {"lily", "brown"}, {"dad", "blonde"}, {"mom", "ginger"}, {"hero", "ginger"}, {"lily", "dark"}, {"dad", "dark"}, {"mom", "brown"}}
local GOLD = C3(250, 200, 70)
local function glasses(m, col) for _, x in {-1, 1} do for _, q in {{.52, .06, 0, .36}, {.52, .06, 0, -.06}, {.06, .46, .26, .15}, {.06, .46, -.26, .15}} do extra(m, "Head", V3(q[1], q[2], .06), CF(x * .3 + q[3], q[4], -.66), col) end extra(m, "Head", V3(.06, .07, .7), CF(x * .64, .2, -.34), col) end extra(m, "Head", V3(.12, .06, .06), CF(0, .2, -.665), col) end
local function bow(m, limb, at, k, col) local d = col:Lerp(C3(0, 0, 0), .28) for _, s in {-1, 1} do extra(m, limb, V3(.62, .52, .24) * k, at * CF(s * .40 * k, .02, 0) * ANG(0, 0, rad(s * 16)), col, nil, {Name = "Bow"}) extra(m, limb, V3(.30, .30, .27) * k, at * CF(s * .26 * k, 0, 0) * ANG(0, 0, rad(45)), d, nil, {Name = "Bow"}) extra(m, limb, V3(.20, .50, .16) * k, at * CF(s * .22 * k, -.36 * k, .02) * ANG(0, 0, rad(s * 24)), d, nil, {Name = "Bow"}) end extra(m, limb, V3(.30, .32, .32) * k, at, col:Lerp(C3(255, 255, 255), .12), nil, {Name = "Bow"}) end
local function medal(m, limb, at) for _, s in {-1, 1} do extra(m, limb, V3(.13, .95, .05), at * CF(s * .22, .50, 0) * ANG(0, 0, rad(s * -26)), C3(44, 90, 190), nil, {Name = "Medal"}) end extra(m, limb, V3(.09, .52, .52), at * CF(0, -.08, -.03) * ANG(0, pi / 2, 0), GOLD, M.Metal, {Shape = Enum.PartType.Cylinder, Name = "Medal"}) extra(m, limb, V3(.11, .34, .34), at * CF(0, -.08, -.035) * ANG(0, pi / 2, 0), C3(255, 232, 150), M.Metal, {Shape = Enum.PartType.Cylinder, Name = "Medal"}) end
PE.Cast, PE.rig, PE.extra = Cast, rig, extra -- rig for Short 14 without building the old people
function PE.build()
	for _, m in Cast:GetChildren() do if not m.Name:match("^Hero") then m:Destroy() end end
	local li = rig("Lily", {scale = .88, skin = W, shirt = C3(250, 214, 226), sleeve = C3(250, 214, 226), pants = W, skirt = C3(238, 120, 168), shoe = C3(240, 120, 165), sole = C3(250, 250, 250), hair = {"lily", "blonde"}}) bow(li, "Head", CF(.34, .80, -.10) * ANG(rad(-8), 0, rad(-10)), 1, C3(220, 26, 38)) addf(li, {"bored", "cry", "side"})
	local mx = rig("Max", {scale = .98, skin = sk[3], shirt = C3(214, 34, 40), print = "bolt", collar = C3(250, 250, 250), pants = C3(26, 30, 44), stripes = true, shoe = C3(250, 206, 60), sole = C3(250, 250, 250), hair = {"dad", "brown"}})
	for _, a in {"RA", "LA"} do extra(mx, a, V3(1.04, .16, 1.04), CF(0, -.52, 0), C3(250, 250, 250)) end for _, l in {"RL", "LL"} do extra(mx, l, V3(1.035, .62, 1.035), CF(0, -.33, 0), sk[3]) extra(mx, l, V3(1.05, .10, 1.05), CF(0, .0, 0), C3(214, 34, 40)) end extra(mx, "Head", V3(.2, 1.42, 1.42), CF(0, .40, 0) * ANG(0, 0, rad(90)), C3(38, 82, 196), M.Fabric, {Shape = Enum.PartType.Cylinder}) medal(mx, "Torso", CF(0, .02, -.62)) addf(mx, {"strain", "dizzy", "side"})
	local pr = rig("Principal", {scale = 1.18, skin = sk[1], shirt = C3(246, 246, 242), tie = C3(136, 26, 38), vest = C3(66, 70, 82), sleeve = C3(66, 70, 82), pants = C3(54, 57, 68), belt = C3(40, 30, 26), shoe = C3(26, 24, 26), hair = {"dad", "dark"}}) glasses(pr, C3(40, 34, 32)) for _, s in {-1, 1} do extra(pr, "Head", V3(.34, .12, .08), CF(s * .16, -.17, -.665) * ANG(0, 0, rad(s * -12)), C3(44, 34, 30)) end
	extra(pr, "RA", V3(.24, .24, .85), CF(0, -1.12, -.42), C3(30, 30, 34), M.Metal, {Name = "Mic"}) extra(pr, "RA", V3(.46, .46, .46), CF(0, -1.12, -.92), C3(170, 176, 186), M.Metal, {Shape = Enum.PartType.Ball, Name = "Mic"})
	local te = rig("Teacher", {scale = 1.13, skin = sk[2], shirt = C3(222, 168, 62), collar = C3(250, 248, 240), sleeve = C3(222, 168, 62), band = C3(250, 244, 226), pants = C3(92, 70, 58), shoe = C3(64, 42, 32), hair = {"mom", "dark"}}) for _, s in {-1, 1} do extra(te, "Head", V3(.13, .26, .13), CF(s * .68, -.14, -.05), C3(230, 80, 70)) end
	extra(te, "RA", V3(.62, .52, .52), CF(0, -1.02, -.66) * ANG(0, 0, rad(90)), C3(250, 250, 246), M.CeramicTiles, {Shape = Enum.PartType.Cylinder, Name = "Cup"}) extra(te, "RA", V3(.04, .44, .44), CF(0, -.70, -.66) * ANG(0, 0, rad(90)), C3(70, 40, 24), nil, {Shape = Enum.PartType.Cylinder, Name = "Cup"}) extra(te, "RA", V3(.10, .34, .20), CF(-.32, -1.02, -.66), C3(250, 250, 246), M.CeramicTiles, {Name = "Cup"})
	-- twenty different kids
	for i = 1, 20 do local f = table.clone(FIT[i]) for _, k in {"shirt", "sleeve", "skirt", "hood", "bib", "vest"} do if f[k] then local h, s, v = f[k]:ToHSV() if s > .15 then f[k] = Color3.fromHSV((h + .43) % 1, s * .92, v) end end end f.scale = .88 + (i * 7 % 5) * .03 f.skin = sk[(i * 2) % 5 + 1] f.hair = ha[(i * 3) % 10 + 1] if f.skirt then f.pants = f.skin end if f.print == "7" or f.print == "23" or f.print == "4" then f.print = "sun" end rig("Kid" .. i, f) end
	-- six kids in very old school clothes: caps, waistcoats, braces, knee socks, long pinafores
	local brown, cream, tweed, soot = C3(92, 66, 46), C3(232, 220, 194), C3(122, 104, 80), C3(48, 44, 44)
	local old = {{shirt = cream, tie = soot, vest = tweed, pants = tweed, cap = tweed, hair = {"dad", "brown"}}, {shirt = cream, skirt = C3(74, 80, 92), apron = true, ribbon = C3(120, 40, 44), hair = {"lily", "dark"}}, {shirt = C3(206, 196, 172), pants = brown, braces = true, cap = soot, hair = {"hero", "brown"}}, {shirt = C3(120, 60, 54), skirt = C3(120, 60, 54), apron = true, ribbon = cream, hair = {"mom", "brown"}}, {shirt = soot, collar = cream, pants = soot, cap = brown, tie = C3(110, 40, 40), hair = {"dad", "dark"}}, {shirt = cream, skirt = tweed, apron = false, ribbon = soot, hair = {"lily", "blonde"}}}
	for i, f in old do f.sleeve = f.shirt f.scale = .88 + i % 3 * .03 f.skin = sk[(i * 3) % 5 + 1]:Lerp(C3(190, 180, 170), .18) f.shoe = C3(34, 28, 26) if f.skirt then f.pants = soot end local m = rig("Old" .. i, f)
		for _, l in {"RL", "LL"} do if not f.skirt then extra(m, l, V3(1.035, .86, 1.035), CF(0, -.24, 0), C3(176, 166, 148)) extra(m, l, V3(1.09, .14, 1.09), CF(0, .20, 0), f.pants:Lerp(C3(0, 0, 0), .3)) end end
		if f.cap then extra(m, "Head", V3(1.52, .34, 1.46), CF(0, .72, .02), f.cap) extra(m, "Head", V3(1.30, .16, 1.24), CF(0, .95, .06), f.cap:Lerp(C3(0, 0, 0), .12)) extra(m, "Head", V3(1.05, .09, .5), CF(0, .60, -.86) * ANG(rad(-10), 0, 0), f.cap:Lerp(C3(0, 0, 0), .25)) end if f.ribbon then bow(m, "Head", CF(0, .84, .06), 1.1, f.ribbon) end
		if f.apron then extra(m, "Torso", V3(1.5, 1.5, .08), CF(0, -.02, -.66), cream) extra(m, "Torso", V3(1.5, .95, .08), CF(0, -1.24, -.99) * ANG(rad(16), 0, 0), cream) for _, s in {-1, 1} do extra(m, "Torso", V3(.3, .8, .1), CF(s * .62, .64, -.64), cream) end end if f.braces then for _, s in {-1, 1} do extra(m, "Torso", V3(.16, 2, .06), CF(s * .5, 0, -.56), soot) extra(m, "Torso", V3(.16, 2, .06), CF(s * .5, 0, .56), soot) end end end
		-- the people of Butterfingers
		local RIB = C3(132, 96, 190)
		local function round(m, col) for _, x in {-1, 1} do for k = 0, 9 do local a = k * pi / 5 extra(m, "Head", V3(.17, .055, .06), CF(x * .3 + sin(a) * .235, .15 + cos(a) * .235, -.67) * ANG(0, 0, -a), col) end extra(m, "Head", V3(.05, .06, .7), CF(x * .63, .2, -.34), col) end extra(m, "Head", V3(.12, .05, .06), CF(0, .2, -.67), col) end
		local da = rig("Dad", {scale = 1.17, skin = W, shirt = C3(66, 110, 86), pat = "plaid", st = 1, sleeve = C3(66, 110, 86), pants = C3(62, 72, 98), belt = C3(74, 48, 34), shoe = C3(88, 58, 40), hair = {"dad", "brown"}}) addf(da, {"side", "cry"}) for _, s in {-1, 1} do extra(da, "Head", V3(.30, .09, .06), CF(s * .15, -.14, -.665) * ANG(0, 0, rad(s * -10)), C3(92, 60, 40)) end
		local gr = rig("Grandma", {scale = 1.02, skin = W, shirt = C3(250, 244, 232), sleeve = C3(158, 126, 176), jacket = C3(158, 126, 176), pants = C3(196, 176, 160), shoe = C3(96, 62, 58), hair = {"mom", "grey"}}) addf(gr, {"side", "cry"}) round(gr, C3(196, 150, 66)) local GH = C3(206, 206, 212) extra(gr, "Head", V3(.86, .86, .86), CF(0, 1.02, .34), GH, nil, {Shape = Enum.PartType.Ball}) extra(gr, "Head", V3(.5, .5, .5), CF(0, 1.34, .42), GH:Lerp(C3(255, 255, 255), .25), nil, {Shape = Enum.PartType.Ball}) bow(gr, "Head", CF(0, .86, -.12) * ANG(rad(-14), 0, 0), .62, RIB)
		for i = 0, 11 do local a = i / 12 * pi * 2 extra(gr, "Torso", V3(.86, 2.0, .16), CF(sin(a) * 1.12, -1.75, cos(a) * .78) * ANG(0, a, 0) * ANG(rad(-7), 0, 0), i % 2 == 0 and C3(112, 82, 132) or C3(120, 90, 142), nil, {Name = "Skirt"}) end for k = 0, 3 do extra(gr, "Torso", V3(.11, .11, .05), CF(-.27, .62 - k * .4, -.65), C3(236, 214, 150)) end extra(gr, "Torso", V3(.3, .3, .06), CF(.62, .62, -.64) * ANG(0, 0, rad(45)), C3(226, 90, 116))
		local sa = rig("Sam", {scale = .95, skin = sk[3], shirt = C3(246, 170, 40), print = "4", ink = C3(30, 30, 36), sleeve = C3(246, 170, 40), collar = C3(34, 38, 48), cuff = C3(34, 38, 48), pants = C3(34, 38, 48), stripes = true, shoe = C3(240, 240, 240), hair = {"dad", "dark"}}) addf(sa, {"strain", "dizzy", "side", "cry"}) medal(sa, "Torso", CF(0, .12, -.66)) for _, a in {"RA", "LA"} do local s = a == "RA" and 1 or -1 extra(sa, a, V3(1.34, .30, 1.34), CF(0, -.38, 0), C3(40, 44, 54)) extra(sa, a, V3(1.40, .92, 1.36), CF(0, -.94, 0), C3(92, 196, 92)) extra(sa, a, V3(.42, .62, .5), CF(-s * .82, -.80, -.1) * ANG(0, 0, rad(s * 16)), C3(92, 196, 92)) for k = -1, 1 do extra(sa, a, V3(.07, .7, .04), CF(k * .35, -1.05, -.69), C3(46, 120, 58)) end extra(sa, a, V3(1.0, .34, .04), CF(0, -.62, -.69), C3(244, 244, 240)) end
		local ba = rig("Baker", {scale = 1.14, skin = sk[1], shirt = C3(250, 248, 242), sleeve = C3(250, 248, 242), pants = C3(92, 96, 110), shoe = C3(52, 42, 40), hair = {"dad", "ginger"}}) for k = 0, 2 do extra(ba, "Head", V3(.34, 1.42 + k * .12, 1.42 + k * .12), CF(0, .72 + k * .42, .02) * ANG(0, 0, rad(90)), C3(250, 250, 248), nil, {Shape = Enum.PartType.Cylinder}) end for k = 0, 5 do local a = k * pi / 3 extra(ba, "Head", V3(.92, .92, .92), CF(sin(a) * .46, 1.96, cos(a) * .46), C3(252, 252, 250), nil, {Shape = Enum.PartType.Ball}) end extra(ba, "Head", V3(1.1, 1.1, 1.1), CF(0, 2.18, 0), C3(252, 252, 250), nil, {Shape = Enum.PartType.Ball})
		extra(ba, "Torso", V3(1.6, 1.9, .1), CF(0, -.2, -.60), C3(206, 70, 60)) extra(ba, "Torso", V3(1.6, .9, .08), CF(0, -1.5, -.66), C3(206, 70, 60)) extra(ba, "Torso", V3(.8, .4, .05), CF(0, -.5, -.67), C3(176, 52, 46)) extra(ba, "Torso", V3(2.12, .14, 1.12), CF(0, -.6, 0), C3(176, 52, 46)) for _, s in {-1, 1} do extra(ba, "Torso", V3(.16, .6, .1), CF(s * .6, .86, -.58), C3(206, 70, 60)) extra(ba, "Head", V3(.40, .15, .08), CF(s * .18, -.15, -.67) * ANG(0, 0, rad(s * -14)), C3(196, 92, 40)) end
		local ma = rig("Mailman", {scale = 1.12, skin = sk[4], shirt = C3(54, 92, 160), sleeve = C3(54, 92, 160), tie = C3(28, 34, 56), pants = C3(38, 46, 72), stripes = true, belt = C3(40, 30, 26), shoe = C3(26, 24, 26), hair = {"dad", "dark"}}) extra(ma, "Head", V3(.42, 1.46, 1.46), CF(0, .74, .02) * ANG(0, 0, rad(90)), C3(42, 72, 132), nil, {Shape = Enum.PartType.Cylinder}) extra(ma, "Head", V3(.2, 1.66, 1.66), CF(0, 1.0, .05) * ANG(0, 0, rad(90)), C3(54, 92, 160), nil, {Shape = Enum.PartType.Cylinder}) extra(ma, "Head", V3(1.14, .09, .56), CF(0, .58, -.86) * ANG(rad(-12), 0, 0), C3(24, 28, 44)) extra(ma, "Head", V3(.34, .26, .06), CF(0, .8, -.73), GOLD)
		extra(ma, "Torso", V3(.24, 2.9, .07), CF(0, 0, -.58) * ANG(0, 0, rad(-43)), C3(150, 96, 54)) extra(ma, "Torso", V3(.24, 2.9, .07), CF(0, 0, .58) * ANG(0, 0, rad(-43)), C3(150, 96, 54)) extra(ma, "Torso", V3(.66, 1.15, 1.7), CF(-1.34, -1.5, .62), C3(168, 108, 62)) extra(ma, "Torso", V3(.72, .6, 1.76), CF(-1.34, -1.16, .62), C3(146, 90, 50)) for k = 0, 2 do extra(ma, "Torso", V3(.08, .7, .9), CF(-1.5 + k * .16, -.82, .4 + k * .2) * ANG(rad(6 * k), 0, 0), C3(250, 246, 234)) end
		local te2 = rig("Miss", {scale = 1.1, skin = sk[2], shirt = C3(222, 168, 62), collar = C3(250, 248, 240), sleeve = C3(222, 168, 62), band = C3(250, 244, 226), pants = C3(92, 70, 58), shoe = C3(64, 42, 32), hair = {"mom", "dark"}}) round(te2, C3(40, 32, 34)) extra(te2, "LA", V3(.34, 1.3, 1.0), CF(.40, -.82, -.56), C3(172, 44, 48), nil, {Name = "Book"}) extra(te2, "LA", V3(.26, 1.2, .96), CF(.40, -.82, -.60), C3(248, 242, 224), nil, {Name = "Book"})
		local my = rig("Mayor", {scale = 1.2, skin = sk[5], shirt = C3(246, 246, 242), tie = C3(136, 26, 38), vest = C3(60, 48, 78), sleeve = C3(60, 48, 78), pants = C3(48, 44, 56), shoe = C3(26, 24, 26), hair = {"dad", "blonde"}}) extra(my, "Head", V3(.12, 2.1, 2.1), CF(0, .62, 0) * ANG(0, 0, rad(90)), C3(40, 34, 48), nil, {Shape = Enum.PartType.Cylinder}) extra(my, "Head", V3(1.2, 1.36, 1.36), CF(0, 1.2, 0) * ANG(0, 0, rad(90)), C3(46, 40, 54), nil, {Shape = Enum.PartType.Cylinder}) extra(my, "Head", V3(.24, 1.4, 1.4), CF(0, .82, 0) * ANG(0, 0, rad(90)), C3(136, 26, 38), nil, {Shape = Enum.PartType.Cylinder}) for k = -4, 4 do extra(my, "Torso", V3(.24, .24, .08), CF(k * .17, .1 + k * k * .045, -.66) * ANG(0, 0, rad(45)), GOLD, M.Metal) end extra(my, "Torso", V3(.1, .6, .6), CF(0, -.1, -.68) * ANG(0, pi / 2, 0), GOLD, M.Metal, {Shape = Enum.PartType.Cylinder}) for _, s in {-1, 1} do extra(my, "Head", V3(.38, .13, .08), CF(s * .17, -.15, -.67) * ANG(0, 0, rad(s * -8)), C3(214, 178, 110)) end
		local gi = rig("Girl", {scale = .9, skin = sk[5], shirt = C3(250, 250, 244), sleeve = C3(250, 250, 244), short = true, skirt = C3(250, 196, 66), pants = sk[5], shoe = C3(214, 66, 60), hair = {"lily", "dark"}}) addf(gi, {"side", "cry"}) bow(gi, "Head", CF(0, .92, .02), .9, C3(66, 148, 214))
		local oc, sock = C3(238, 226, 200), C3(196, 186, 166)
		local br = rig("Brother", {scale = .84, skin = W, shirt = oc, sleeve = oc, short = true, pants = C3(112, 84, 58), shoe = C3(58, 40, 32), hair = {"hero", "brown"}}) addf(br, {"side", "cry"}) for _, l in {"RL", "LL"} do extra(br, l, V3(1.035, .95, 1.035), CF(0, -.24, 0), sock) extra(br, l, V3(1.03, .26, 1.03), CF(0, .34, 0), W) extra(br, l, V3(1.08, .14, 1.08), CF(0, .52, 0), C3(84, 62, 42)) end for _, s in {-1, 1} do extra(br, "Torso", V3(.17, 2.02, .06), CF(s * .5, 0, -.57), C3(92, 48, 40)) extra(br, "Torso", V3(.17, 2.02, .06), CF(s * .5, 0, .57), C3(92, 48, 40)) end extra(br, "Head", V3(1.56, .36, 1.5), CF(0, .74, .02), C3(124, 106, 82)) extra(br, "Head", V3(1.3, .18, 1.26), CF(0, .98, .06), C3(110, 94, 72)) extra(br, "Head", V3(1.05, .09, .5), CF(0, .60, -.90) * ANG(rad(-10), 0, 0), C3(94, 80, 60))
		local ro = rig("Rosie", {scale = .9, skin = W, shirt = oc, sleeve = oc, skirt = C3(96, 122, 152), pants = sock, shoe = C3(58, 40, 32), hair = {"mom", "brown"}}) addf(ro, {"side", "cry"}) for k = 0, 5 do extra(ro, "Torso", V3(.46 - k * .02, .36, .42 - k * .02), CF(.42, .92 - k * .30, .78) * ANG(0, 0, rad(k % 2 == 0 and 14 or -14)), C3(112, 72, 44), nil, {Name = "Plait"}) end bow(ro, "Torso", CF(.42, -.80, .84), .7, RIB) bow(ro, "Head", CF(0, .92, -.02), .8, RIB)
	-- sixty simpler kids
	for i = 21, 80 do local a, b = FIT[(i * 7) % 20 + 1], FIT[(i * 11 + 3) % 20 + 1] local h, sa, v = a.shirt:ToHSV() local col = Color3.fromHSV((h + (i * .137)) % 1, math.min(sa, .66), v) rig("Kid" .. i, {few = true, shirt = col, pat = a.pat ~= "pin" and a.pat or nil, st = a.st, sleeve = i % 3 == 0 and C3(244, 243, 238) or col, short = i % 2 == 0, pants = b.skirt and C3(66, 98, 150) or b.pants, shoe = b.shoe, scale = (i % 5 < 3 and 1.08 or .86) + (i * 7 % 6) * .025, skin = sk[(i * 3) % 5 + 1], hair = ha[(i * 3) % 10 + 1]}) if i % 20 == 0 then task.wait() end end
	PE.Cast = Cast PE.rig, PE.extra = rig, extra local c10 = script.Parent:FindFirstChild("Cast10") if c10 then require(c10)(PE, rig, extra, round, bow, addf) end
	for _, m in Cast:GetChildren() do if m.Name ~= "Hero" then for _, p in m:GetChildren() do if p:IsA("BasePart") and (p.Size.X * p.Size.Y * p.Size.Z) < .25 then p.CastShadow = false end end end end
end
------------------------------------------------ the crowd: 1-20 detailed, 21-80 simple, 81-300 cheap copies for the back
local K = {} PE.K = K local HID = CF(0, -400, 0) PE.N = 300
local LB = {"Torso", "Head", "RA", "LA", "RL", "LL"}
local function cheap(i) local z = (i % 5 < 3 and 1.08 or .86) + (i * 7 % 6) * .025 local par = PE.folder local L = {} local a = FIT[(i * 7) % 20 + 1] local b = FIT[(i * 11 + 3) % 20 + 1] local h, sa, v = a.shirt:ToHSV() local col = Color3.fromHSV((h + i * .137) % 1, math.min(sa, .62), v * .95) local skin = sk[(i * 3) % 5 + 1] local hr = ha[(i * 3) % 10 + 1] local pc = b.skirt and C3(66, 98, 150) or b.pants
	local function q(limb, size, off, c, sh) local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.CastShadow = sh or false p.Size = size * z p.Color = c p.Material = M.SmoothPlastic p.CFrame = HID p.Parent = par L[#L + 1] = {p, limb, CF(off * z)} return p end
	q("Torso", V3(2.06, 2.04, 1.06), V3(), col, true) for _, s in {"RA", "LA"} do q(s, V3(1, 2, 1), V3(), skin, true) local len = i % 2 == 0 and .95 or 1.5 q(s, V3(1.07, len, 1.07), V3(0, 1.02 - len / 2, 0), i % 3 == 0 and C3(244, 243, 238) or col) end for _, s in {"RL", "LL"} do q(s, V3(1, 1.95, 1), V3(0, .025, 0), pc, true) q(s, V3(1.08, .42, 1.2), V3(0, -.79, -.07), b.shoe or C3(236, 236, 236)) end
	local hd = q("Head", V3(2, 1, 1), V3(), skin) hd.Material = M.Plaster local hm = Instance.new("SpecialMesh") hm.MeshType = Enum.MeshType.Head hm.Scale = V3(1.25, 1.25, 1.25) hm.Parent = hd local d = Instance.new("Decal") d.Face = Enum.NormalId.Front d.Texture = TEX .. "face_worried.png" d.Parent = hd
	local off = ({hero = V3(-.06, .45, 0), lily = V3(0, -.1, .09), mom = V3(0, .25, 0), dad = V3(-.01, .4, 0)})[hr[1]] local p = q("Head", V3(1, 1, 1), off, C3(255, 255, 255)) local sm = Instance.new("SpecialMesh") sm.MeshType = Enum.MeshType.FileMesh sm.MeshId = TEX .. "hair_" .. hr[1] .. ".mesh" sm.TextureId = TEX .. "hair_" .. hr[1] .. "_" .. hr[2] .. ".png" sm.Scale = V3(1.03, 1.03, 1.03) * z sm.Parent = p
	return {L = L, z = z, decal = d, face = "worried", i = i} end
function PE.init(st) ST = st PE.build() local o = workspace:FindFirstChild("Crowd") if o then o:Destroy() end PE.folder = Instance.new("Folder") PE.folder.Name = "Crowd" PE.folder.Parent = workspace for i = 81, PE.N do K[i] = cheap(i) if i % 40 == 0 then task.wait() end end end
function PE.ready() for i = 1, 80 do local n = "Kid" .. i K[i] = {L = ST.parts[n], z = Cast[n]:GetAttribute("Scale"), model = Cast[n], i = i} end for i = 1, PE.N do K[i].hid = true end end
function PE.face(k, f) if k.face == f then return end k.face = f if k.decal then k.decal.Texture = TEX .. "face_" .. f .. ".png" else local ok = k.model.Head:FindFirstChild(f) and f or "worried" for _, d in k.model.Head:GetChildren() do if d:IsA("Decal") then d.Transparency = d.Name == ok and 0 or 1 end end end end
local function e(v) return v and ANG(rad(v[1] or 0), rad(v[2] or 0), rad(v[3] or 0)) or CF() end
local GB = {Torso = V3(2.1, 2.1, 1.1), RA = V3(1.1, 2, 1.1), LA = V3(1.1, 2, 1.1), RL = V3(1.1, 2.02, 1.30), LL = V3(1.1, 2.02, 1.30)} -- how far a body has to go up so that nothing is under the floor
function PE.ground(F, z) local m = 0 for n, s in GB do local c = F[n] local y = c.Position.Y if y < 2.2 and y > -50 then local h = (math.abs(c.RightVector.Y) * s.X + math.abs(c.UpVector.Y) * s.Y + math.abs(c.LookVector.Y) * s.Z) / 2 * z if y - h < m then m = y - h end end end if m < -.012 then local u = V3(0, -m, 0) for n, c in F do F[n] = c + u end end return F end
function PE.frame(root, q, z) if q.root then root = root * (CF(q.root.Position * z) * q.root.Rotation) end local function S(x, y, w) return CF(x * z, y * z, w * z) end local o = q.off or V3() local tr = root * S(o.X, 3 + o.Y, o.Z) * e(q.Torso) return {Torso = tr, Head = tr * S(0, 1, 0) * e(q.Head) * S(0, .5, 0), RA = tr * S(1.5, .5, 0) * e(q.RA) * S(0, -.5, 0), LA = tr * S(-1.5, .5, 0) * e(q.LA) * S(0, -.5, 0), RL = tr * S(.5, -1, 0) * e(q.RL) * S(0, -1, 0), LL = tr * S(-.5, -1, 0) * e(q.LL) * S(0, -1, 0)} end
------------------------------------------------ what a body can do: AC.name(t, s) gives the turns for ST.pose. s = a number of his own, so nobody moves the same way
local AC = {} PE.AC = AC
local function ss(a, b, x) x = math.clamp((x - a) / (b - a), 0, 1) return x * x * (3 - 2 * x) end PE.ss = ss
local function r(s, k) return sin(s * 12.9898 + k * 78.233) * 43758.5453 % 1 end PE.r = r
function AC.idle(t, s) local a = sin(t * 1.7 + s * 2.1) return {Head = {2 + 2 * a, 7 * sin(t * .8 + s * 1.7), 0}, Torso = {0, 2 * sin(t * .6 + s), 0}, RA = {3 + 2 * a, 0, 5}, LA = {2 - 2 * a, 0, -5}} end
function AC.worried(t, s) local q = AC.idle(t, s) q.Head = {-3 + 9 * r(s, 1), 24 * sin(t * 1.1 + s * 2.3), 4 * sin(t + s)} q.RA = {18 + 10 * r(s, 2), 0, -10} q.LA = {16 + 10 * r(s, 3), 0, 10} return q end
function AC.scared(t, s) local v = 1.6 * sin(t * 38 + s * 5) local h = r(s, 4) return {Torso = {4, v, v * .5}, Head = {8 * (r(s, 5) - .2), 10 * sin(t * 1.3 + s) + v, 3 * v}, RA = {h > .5 and 128 or 52, 0, h > .5 and -24 or -30}, LA = {h > .35 and 124 or 48, 0, h > .35 and 24 or 30}, RL = {5, 0, -1}, LL = {-6, 0, 1}} end
-- one clap at time c
function AC.clap(t, s, c) local d = t - (c or 0) local k = ss(-.16, 0, d) * (1 - ss(.10, .34, d)) local up = ss(-.45, -.18, d) * (1 - ss(.5, .9, d)) return {Head = {4 * up, 3 * sin(s), 0}, Torso = {-2 * k, 0, 0}, RA = {3 + 79 * up, 0, 5 + (-2 - 46 * k) * up}, LA = {3 + 79 * up, 0, -5 - (-2 - 46 * k) * up}} end
function AC.hop(t, s, per) per = per or .52 local f = ((t + r(s, 6) * .10) % per) / per local u = math.clamp((f - .22) / .78, 0, 1) local h = 1.15 * 4 * u * (1 - u) local c = f < .22 and sin(f / .22 * pi) or 0 return {off = V3(0, h - .16 * c, 0), Torso = {-5 * c, 0, 0}, Head = {4, 5 * sin(s), 0}, RA = {24 + 18 * h, 0, 14 + 16 * h}, LA = {24 + 18 * h, 0, -14 - 16 * h}, RL = {8 * h + 14 * c, 0, 0}, LL = {-14 * h + 12 * c, 0, 0}} end
function AC.hand(t, s, c) local k = ss(0, .28, t - (c or 0) - r(s, 7) * .25) local right = r(s, 8) > .4 local a = {3 + 172 * k, 0, (5 + 4 * k + 5 * k * sin(t * 6 + s)) * (right and 1 or -1)} return {Head = {12 * k, 6 * sin(s * 3), 0}, off = V3(), RA = right and a or {3, 0, 6}, LA = right and {3, 0, -6} or a} end
function AC.run(t, s, sp) local a = t * (sp or 11) + s * 1.3 local w = sin(a) return {off = V3(0, .22 * abs(cos(a)) - .05, 0), Torso = {-11, 5 * w, 0}, Head = {9, -5 * w, 0}, RA = {-58 * w + 14, 0, 8}, LA = {58 * w + 14, 0, -8}, RL = {52 * w + 6, 0, 0}, LL = {-52 * w + 6, 0, 0}} end
function AC.walk(t, s, sp) local a = t * (sp or 6.5) + s * 1.3 local w = sin(a) return {off = V3(0, .05 * abs(cos(a)) - .05, 0), Torso = {-2, 3 * w, 0}, Head = {1, -3 * w, 0}, RA = {-28 * w, 0, 5}, LA = {28 * w, 0, -5}, RL = {27 * w, 0, 0}, LL = {-27 * w, 0, 0}} end
function AC.scratch(t, s, c) local k = ss(0, .3, t - (c or 0)) return {Head = {-2, 0, -9 * k}, RA = {3 + 160 * k + 7 * k * sin(t * 17), 0, 6 - 26 * k}, LA = {3, 0, -5}} end
-- falls on his back laughing: k = 0 standing, 1 lying
function AC.fall(t, s, c) local k = ss(0, .42 + .2 * r(s, 9), t - (c or 0) - .25 * r(s, 10)) local b = sin(t * 19 + s * 3) return {root = CF(0, .62 * k, 0) * ANG(rad(88 * k), 0, 0) * CF(0, -3 * k, 0) * CF(0, 0, 0), Torso = {2.5 * b * k, 0, 4 * b * k}, Head = {(8 + 8 * b) * k, 0, 6 * b * k}, RA = {60 * k + 16 * b * k, 0, 6 - 40 * k}, LA = {58 * k - 14 * b * k, 0, -6 + 40 * k}, RL = {(34 + 30 * b) * k, 0, 0}, LL = {(34 - 30 * b) * k, 0, 0}} end
function AC.laugh(t, s) local b = sin(t * 20 + s * 2) return {off = V3(0, 0, 0), Torso = {-9 + 4 * b, 0, 2 * b}, Head = {14 + 7 * b, 0, 5 * b}, RA = {52 + 6 * b, 0, -34}, LA = {50 - 6 * b, 0, 34}, RL = {9 - 4 * b, 0, 0}, LL = {9 - 4 * b, 0, 0}} end
function AC.sit(t, s) return {off = V3(0, .06, 0), Head = {3 + 2 * sin(t * 1.6 + s), 8 * sin(t * .8 + s), 0}, RA = {98, 0, -12}, LA = {98, 0, 12}, RL = {90, 0, 0}, LL = {90, 0, 0}} end
function AC.stiff() return {Head = {0, 0, 0}, RA = {0, 0, 0}, LA = {0, 0, 0}} end
-- everybody cheers
function AC.cheer(t, s) local b = abs(sin(t * 7 + s * 2)) return {off = V3(0, .55 * b, 0), Head = {10, 6 * sin(s * 3), 0}, RA = {165 + 10 * b, 0, 14 + 10 * b}, LA = {165 + 10 * b, 0, -14 - 10 * b}, RL = {6 * b}, LL = {-8 * b}} end
-- the boy's big scream: the whole body jumps, arms and legs everywhere
function AC.scream(t, s) local u = math.clamp(t / .62, 0, 1) local h = 2.1 * 4 * u * (1 - u) local g = math.min(1, t / .07) return {off = V3(0, h, 0), Torso = {8 * sin(t * 31) * g, 9 * sin(t * 23) * g, 10 * sin(t * 27 + 1) * g}, Head = {16 * g, 12 * sin(t * 34), 8 * sin(t * 29)}, RA = {(130 + 40 * sin(t * 33)) * g, 0, (38 + 24 * sin(t * 26)) * g}, LA = {(130 + 40 * sin(t * 33 + 2)) * g, 0, (-38 - 24 * sin(t * 25 + 1)) * g}, RL = {52 * sin(t * 27) * g * math.min(1, h), 0, 16 * math.min(1, h)}, LL = {-52 * sin(t * 27) * g * math.min(1, h), 0, -16 * math.min(1, h)}} end
function PE.mix(a, b, k) local q = {} for _, n in LB do local x, y = a[n] or {0, 0, 0}, b[n] or {0, 0, 0} q[n] = {} for i = 1, 3 do q[n][i] = (x[i] or 0) + ((y[i] or 0) - (x[i] or 0)) * k end end q.off = (a.off or V3()):Lerp(b.off or V3(), k) if a.root or b.root then q.root = (a.root or CF()):Lerp(b.root or CF(), k) end return q end
------------------------------------------------ everybody at once
-- list[i] = {root CFrame, act name or turns table, time, face, extra}. Kids that are not in the list are away
local PS, CS = {}, {} PE.LOW = 9
function PE.crowd(list) table.clear(PS) table.clear(CS) local n = 0
	for i = 1, PE.N do local k, q = K[i], list[i] if q then local p = type(q[2]) == "string" and AC[q[2]](q[3] or 0, i, q[5]) or q[2] if q[4] then PE.face(k, q[4]) end local F = PE.ground(PE.frame(q[1], p, k.z), k.z) k.F = F for _, a in k.L do local f = F[a[2]] if f then n += 1 PS[n] = a[1] CS[n] = f * a[3] end end k.hid = false elseif not k.hid then for _, a in k.L do n += 1 PS[n] = a[1] CS[n] = HID end k.hid = true end end
	if n > 0 then workspace:BulkMoveTo(PS, CS, Enum.BulkMoveMode.FireCFrameChanged) end return n end
function PE.none() PE.crowd({}) for _, m in Cast:GetChildren() do if ST.parts[m.Name] and not m.Name:match("^Kid") then ST.hide(m.Name) end end end
-- rows of places round an empty middle. Returns {x, z} sorted from the camera side to the back
function PE.rows(o) local L = {} local sx, sz = o.dx or 2.9, o.dz or 3.0 local k = 0 for z = o.z0, o.z1, sz do k += 1 for x = o.x0 + (k % 2) * sx / 2, o.x1, sx do local jx, jz = (r(x * .37 + z, 1) - .5) * .22, (r(z * .53 + x, 2) - .5) * .6 local p = V3(x + jx, 0, z + jz) local ok = true for _, h in o.holes or {} do if ((p.X - h[1]) / h[3]) ^ 2 + ((p.Z - h[2]) / (h[4] or h[3])) ^ 2 < 1 then ok = false end end if ok then L[#L + 1] = p end end end local c = o.near or V3(0, 0, -60) table.sort(L, function(a, b) return (a - c).Magnitude < (b - c).Magnitude end) while #L > (o.n or PE.N) do table.remove(L) end return L end
return PE
