-- More children: SamP / SamQ = Sam in his pyjamas, Neon = the kid from 1985. Called once at the end of C.build() (before ST.ready()):
--   require(script.Parent:WaitForChild("SamCast"))(C, KT, {rig = rig, extra = extra, hair = hair, faces = faces, round = round, disc = disc, ell = ell})
return function(C, KT, q)
	local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos, pi = math.rad, math.sin, math.cos, math.pi local M = Enum.Material local CY = {Shape = Enum.PartType.Cylinder}
	local rig, extra, hair, faces, round, disc, ell = q.rig, q.extra, q.hair, q.faces, q.round, q.disc, q.ell
	-- Sam at home: the same face, hair and glasses. SamP = light green pyjamas with small dinosaurs, brown slippers. SamQ = the striped blue ones of Saturday night
	local gr, dk, br = C3(126, 196, 124), C3(58, 122, 74), C3(134, 88, 54)
	local function sam(name, gr, dk, pat, st) local sa = rig(name, {scale = .96, skin = C3(104, 68, 48), shirt = gr, sleeve = gr, pat = pat, st = st, pants = gr, shoe = br, sole = C3(70, 48, 36), collar = dk, cuff = dk})
	hair(sa, "short", C3(28, 22, 22)) round(sa, C3(246, 196, 52), .25)
	for _, l in {"RL", "LL"} do local p = extra(sa, l, V3(1.03, 1.52, 1.03), CF(0, .22, 0), gr) if pat == "dino" then for _, f in Enum.NormalId:GetEnumItems() do local x = Instance.new("Texture") x.Texture = KT.B .. "pat_dino.png" x.StudsPerTileU = 1.3 x.StudsPerTileV = 1.3 x.Face = f x.Parent = p end end extra(sa, l, V3(1.10, .16, 1.10), CF(0, -.56, 0), dk) ell(sa, l, V3(.78, .30, .62), CF(0, -.62, -.34), C3(206, 168, 124)) end
	faces(sa, {"side", "strain", "cry", "peek", "oneeye"}) end
	sam("SamP", gr, dk, "dino", 1.35) sam("SamQ", C3(96, 140, 196), C3(44, 72, 122), "stripe", .7)
	-- the kid from 1985: neon yellow and blue tracksuit, big headphones, freckles
	local ye, bl, or_ = C3(232, 226, 50), C3(34, 96, 206), C3(238, 104, 46) local ne = rig("Neon", {scale = .95, skin = C3(244, 212, 188), shirt = ye, sleeve = ye, zip = C3(240, 240, 236), collar = bl, cuff = bl, pants = bl, stripes = true, shoe = C3(246, 246, 242), sole = or_})
	hair(ne, "wavy", C3(150, 104, 62)) extra(ne, "Torso", V3(2.075, .62, 1.075), CF(0, .60, 0), bl) extra(ne, "Torso", V3(2.085, .14, 1.085), CF(0, .22, 0), or_) for _, a in {"RA", "LA"} do extra(ne, a, V3(1.09, .30, 1.09), CF(0, .52, 0), bl) end
	-- headphones: a steel band over the hair, orange foam at the ears
	for i = 0, 9 do local a = (-81 + i * 18) * pi / 180 extra(ne, "Head", V3(.34, .06, .20), CF(sin(a) * .93, .10 + cos(a) * .93, 0) * ANG(0, 0, -a), C3(70, 72, 80), M.Metal) end for _, s in {-1, 1} do disc(ne, "Head", .30, .20, CF(s * .82, .06, 0) * ANG(0, 0, rad(90)), or_) disc(ne, "Head", .22, .08, CF(s * .95, .06, 0) * ANG(0, 0, rad(90)), C3(40, 42, 50)) end
	for _, p in {{-.34, -.02}, {-.25, -.09}, {-.40, -.11}, {.34, -.02}, {.25, -.09}, {.40, -.11}} do extra(ne, "Head", V3(.05, .05, .02), CF(p[1], p[2], -.628), C3(206, 146, 112)) end faces(ne, {"side", "strain"})
end
