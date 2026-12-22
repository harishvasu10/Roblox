"""Richer sets and clothes (22 Dec 2026): v3_before_corrections -> src"""
R = "C:/Users/Admin/Downloads/roblox_studio_sample/src/"; F = {}
for n in ("world", "world2", "cast"): F[n] = open(R + f"v3_before_corrections/{n}.luau", encoding="utf-8").read()
def rep(n, x, y, c=1):
    if F[n].count(x) == 0 and x[0] == '\t': x = x[1:]; y = y[1:]
    assert F[n].count(x) == c, (n, F[n].count(x), x[:90]); F[n] = F[n].replace(x, y)
def cut(n, x, z, y): i = F[n].index(x); j = F[n].index(z, i); F[n] = F[n][:i] + y + F[n][j:]
# ---------------- shared helpers (world2 gets them too: it copies everything before "local WALLS")
rep("world", "local function group(n, par)", '''local function MeshV(par, file, tex, cf, size, col, ex) local p = Mesh(par, file, tex, cf, 1, col, ex) p.Mesh.Scale = size return p end
local function Ov(p, file, faces, z) for _, f in faces do local d = Instance.new("Decal") d.Texture = TEX .. file d.Face = Enum.NormalId[f] d.ZIndex = z or 6 d.Parent = p end return p end
local function Spr(par, name, files, size, cf) local p = P(par, V3(size, size, .02), cf, C3(255, 255, 255), nil, {Transparency = 1, CastShadow = false}) p.Name = name local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Front g.CanvasSize = Vector2.new(384, 384) g.LightInfluence = 0 g.Brightness = 1.6 g.Parent = p for i, f in files do local im = Instance.new("ImageLabel") im.Name = #files > 1 and "I" .. i or "I" im.Size = UDim2.fromScale(1, 1) im.BackgroundTransparency = 1 im.Image = TEX .. f im.ZIndex = i im.Parent = g end return p end
local function Spot(par, w, d, cf) return Ov(P(par, V3(w, .02, d), cf, C3(0, 0, 0), nil, {Transparency = 1, CastShadow = false}), "ao_floor.png", {"Top"}) end
local function Pic(par, w, h, cf, file, wood) for _, s in {-1, 1} do P(par, V3(.35, h + .7, .4), cf * CF(s * (w / 2 + .17), 0, 0), wood, M.Wood) P(par, V3(w, .35, .4), cf * CF(0, s * (h / 2 + .17), 0), wood, M.Wood) end P(par, V3(w, h, .12), cf * CF(0, 0, .1), C3(246, 242, 232)) local p = P(par, V3(w - .5, h - .5, .14), cf * CF(0, 0, .06), C3(255, 255, 255)) Ov(p, file, {"Front"}, 1) return p end
local function group(n, par)''')
# white painted wood keeps clean, only dark wood shows strong grain
rep("world", 'if tex == "fabric" or tex == "plaster" then t.Transparency = .55 end t.Parent = p', 'if tex == "fabric" or tex == "plaster" then t.Transparency = .55 end local _, _, vv = p.Color:ToHSV() if vv > .84 and (tex == "wood" or tex == "plank") then t.Transparency = .68 end t.Parent = p')
# ---------------- houses
rep("world", 'P(g, V3(w, h, d), cf * CF(0, 1.2 + h / 2, 0), wl[2], wl[1])', 'Ov(P(g, V3(w, h, d), cf * CF(0, 1.2 + h / 2, 0), wl[2], wl[1]), "ao_wall.png", {"Front", "Back", "Left", "Right"}) P(g, V3(w + .9, 1, d + .9), cf * CF(0, .4, 0), C3(138, 130, 120), M.Cobblestone)')
rep("world", '\treturn g\nend\nlocal function Lamp(', '''	-- roof trim, gable timber, side windows, porch things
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
local function Lamp(''')
# square: planters, bins, flags between the lamp posts
rep("world", '-- string lights over the square\n', '''for _, z in {-36, -8, 20, 48} do for _, s in {-1, 1} do P(S, V3(2.6, 1.7, 5), CF(s * 36.2, .85, z), C3(150, 96, 66), M.Brick) P(S, V3(2.9, .25, 5.3), CF(s * 36.2, 1.75, z), C3(196, 192, 184), M.Concrete) for k = -1, 1 do Mesh(S, "bush.mesh", k == 0 and "leaf_pink.png" or "leaf_green.png", CF(s * 36.2, 1.7, z + k * 1.4) * ANG(0, k + z, 0), .62).Material = M.Fabric end end end
for _, z in {-16, 44} do for _, s in {-1, 1} do Cyl(S, 1.7, 2.8, CF(s * 34.6, 1.4, z), C3(52, 74, 62), M.Metal) Cyl(S, 1.9, .3, CF(s * 34.6, 2.9, z), C3(38, 54, 46), M.Metal) end end
-- string lights over the square
''')
# street: poles with wires, hydrants, bins, drains
rep("world", 'place(Car(D, "RaceCar"', '''for z = -190, 190, 38 do local px = X + 26 Cyl(D, .8, 30, CF(px, 15, z), C3(104, 80, 60), M.Wood) P(D, V3(7, .5, .4), CF(px, 27.5, z), C3(92, 70, 52), M.Wood) P(D, V3(5, .4, .4), CF(px, 24.8, z), C3(92, 70, 52), M.Wood) Cyl(D, 1.3, 2.2, CF(px - 1, 22.6, z), C3(120, 124, 130), M.Metal)
	for _, q in {-3.2, -1.2, 1.2, 3.2} do Cyl(D, .25, .5, CF(px + q, 28, z), C3(70, 110, 120), M.Glass) for k = 0, 3 do local u, u2 = k / 4, (k + 1) / 4 local p1, p2 = V3(px + q, 28 - 9 * u * (1 - u), z + 38 * u), V3(px + q, 28 - 9 * u2 * (1 - u2), z + 38 * u2) P(D, V3(.09, .09, (p2 - p1).Magnitude), CFrame.lookAt((p1 + p2) / 2, p2), C3(24, 24, 26)) end end end
for _, z in {-104, -36, 32, 100} do local hx = X - 19.4 Cyl(D, .9, 2, CF(hx, 1.2, z), C3(196, 44, 40), M.Metal) P(D, V3(1, 1, 1), CF(hx, 2.3, z), C3(196, 44, 40), M.Metal, {Shape = Enum.PartType.Ball}) Cyl(D, .5, 1.6, CF(hx, 1.5, z) * ANG(0, 0, math.pi / 2), C3(176, 38, 36), M.Metal) Cyl(D, 3, .06, CF(X + 5, .06, z + 14), C3(58, 58, 62), M.Metal) P(D, V3(1.4, .08, 4), CF(X - 16.1, .06, z + 7), C3(36, 36, 40), M.Metal) Cyl(D, 1.7, 2.8, CF(X + 20, 1.6, z + 9), C3(52, 74, 62), M.Metal) end
place(Car(D, "RaceCar"''')
# ---------------- hero's bedroom
rep("world", 'P(B, V3(6.6, 1.2, 9.6), O * CF(8, 7.3, 13), C3(60, 120, 150), M.Fabric) P(B, V3(4.6, .9, 2), O * CF(8, 8.2, 16.8), C3(244, 244, 240), M.Fabric)', 'MeshV(B, "duvet.mesh", "quiltb.png", O * CF(8, 7.1, 12), V3(6.9, 2.2, 8.2)) MeshV(B, "pillow.mesh", nil, O * CF(8, 8.3, 16.8) * ANG(-.25, 0, 0), V3(4.8, 1.5, 2.6), C3(246, 246, 242)) Pic(B, 3.2, 2.6, O * CF(3.4, 14.6, 19.3), "photo.png", C3(120, 82, 54)) for i = 0, 18 do local u = i / 18 P(B, V3(.26, .26, .26), O * CF(-11.5 + 23 * u, 19.4 - 5 * u * (1 - u), 19.2), C3(255, 222, 150), M.Neon, {Shape = Enum.PartType.Ball}) end')
rep("world", 'P(B, V3(26, 18, 1), O * CF(0, 13, 20), C3(92, 124, 150), M.Plaster)', 'Ov(P(B, V3(26, 18, 1), O * CF(0, 13, 20), C3(92, 124, 150), M.Plaster), "ao_room.png", {"Front"})')
rep("world", 'local shd = Cyl(B, 2.6, 2, O * CF(5.6, 10.8, 17), C3(255, 226, 176), M.Fabric)', 'local shd = Cyl(B, 2.6, 2, O * CF(5.6, 10.8, 17), C3(255, 232, 190)) shd.Material = M.Neon shd.Color = C3(236, 196, 138)')
# ---------------- birthday room
rep("world", 'C3(206, 190, 164)), Enum.NormalId.Front)', 'C3(196, 176, 148)), Enum.NormalId.Front)'); rep("world", 'C3(206, 190, 164)), s == 1', 'C3(196, 176, 148)), s == 1')
rep("world", 't.StudsPerTileU = 5 t.StudsPerTileV = 5 t.Parent = p end', 't.StudsPerTileU = 5 t.StudsPerTileV = 5 t.Parent = p Ov(p, "ao_room.png", {f.Name}) end')
rep("world", 'P(Y, V3(5.6, 4.4, .3), Q * CF(6, 11, 15.4), C3(150, 108, 66), M.Wood) pic(V3(5, 3.8, .3), Q * CF(6, 11, 15.3), "painting.png") P(Y, V3(3.2, 4, .3), Q * CF(12.4, 11.4, 15.4), C3(150, 108, 66), M.Wood) pic(V3(2.7, 3.5, .3), Q * CF(12.4, 11.4, 15.3), "poster1.png")', 'Pic(Y, 5.4, 4.2, Q * CF(6.4, 10.6, 15.3), "paint1.png", C3(122, 82, 50)) Pic(Y, 3.2, 2.6, Q * CF(12.2, 11.6, 15.3), "photo.png", C3(226, 220, 206)) Pic(Y, 2.2, 1.9, Q * CF(12.2, 8.6, 15.3), "paint1.png", C3(122, 82, 50)) Spot(Y, 15, 7, Q * CF(8, .05, 12.6)) Spot(Y, 13, 13, Q * CF(0, .13, 0))')
rep("world", 'Cyl(Y, 3, 2.2, Q * CF(1.2, 9.6, 13.4), C3(255, 236, 200), M.Fabric)', 'do local ls = Cyl(Y, 3, 2.3, Q * CF(1.2, 9.6, 13.4), C3(255, 214, 160), M.Neon) ls.Color = C3(238, 196, 136) for _, y in {-1.15, 1.15} do Cyl(Y, 3.08, .16, Q * CF(1.2, 9.6 + y, 13.4), C3(150, 104, 62)) end local ll = Instance.new("PointLight") ll.Color = C3(255, 200, 130) ll.Range = 14 ll.Brightness = .9 ll.Parent = ls end')
cut("world", 'P(Y, V3(9, 8, .3), Q * CF(-8.5, 9.5, 15.4)', 'P(Y, V3(12, 2.4, 4), Q * CF(8, 1.8, 12.6)', '''P(Y, V3(9, 8, .3), Q * CF(-8.5, 9.5, 15.4), C3(244, 242, 236), M.Wood) pic(V3(8, 7, .3), Q * CF(-8.5, 9.5, 15.2), "view_day.png").Material = M.Neon for _, x in {-10.5, -6.5} do P(Y, V3(.22, 7, .3), Q * CF(x, 9.5, 15), C3(244, 242, 236), M.Wood) end P(Y, V3(.4, 7, .4), Q * CF(-8.5, 9.5, 15), C3(244, 242, 236), M.Wood) P(Y, V3(8, .4, .4), Q * CF(-8.5, 9.8, 15), C3(244, 242, 236), M.Wood) P(Y, V3(9.8, .5, 1.6), Q * CF(-8.5, 5.4, 14.9), C3(244, 242, 236), M.Wood)
for _, s in {-1, 1} do for k = 0, 5 do Cyl(Y, .56, 10.4, Q * CF(-8.5 + s * (4.2 + k * .42), 9.3, 14.5 - (k % 2) * .16), C3(178, 76, 74):Lerp(C3(110, 40, 44), k % 2 * .5), M.Fabric) end P(Y, V3(2.7, .5, .75), Q * CF(-8.5 + s * 5.2, 7.4, 14.4), C3(226, 184, 98), M.Fabric) end Cyl(Y, .28, 15, Q * CF(-8.5, 14.7, 14.4) * ANG(0, 0, math.pi / 2), C3(150, 112, 62), M.Metal)
local bn = P(Y, V3(17, 2.65, .06), Q * CF(1.2, 14.5, 14.3), C3(255, 255, 255), nil, {Transparency = 1}) Ov(bn, "banner.png", {"Front"}, 1)
''')
rep("world", 'P(Y, V3(12, 2.4, 4), Q * CF(8, 1.8, 12.6), C3(94, 116, 128), M.Fabric) P(Y, V3(12, 3.6, 1.4), Q * CF(8, 3.6, 14.6), C3(94, 116, 128), M.Fabric)', 'P(Y, V3(12, 1.7, 4), Q * CF(8, 1.2, 12.6), C3(84, 104, 116), M.Fabric) for _, s in {-1, 1} do MeshV(Y, "pillow.mesh", nil, Q * CF(8 + s * 2.95, 2.4, 12.4), V3(6, 1.7, 4.4), C3(98, 122, 136)) MeshV(Y, "pillow.mesh", nil, Q * CF(8 + s * 2.95, 4.3, 14.3) * ANG(math.pi / 2 - .12, 0, 0), V3(6, 1.7, 3.6), C3(94, 116, 130)) end')
rep("world", 'P(Y, V3(2.2, 2.2, .8), Q * CF(8 + s * 3.6, 4, 13.4) * ANG(-.25, 0, s * .2), C3(226, 180, 90), M.Fabric)', 'MeshV(Y, "pillow.mesh", nil, Q * CF(8 + s * 3.9, 4.1, 12.9) * ANG(math.pi / 2 - .3, 0, 0) * ANG(0, s * .25, 0), V3(2.5, 1.1, 2.5), s == 1 and C3(226, 180, 90) or C3(206, 108, 92))')
rep("world", 'P(Y, V3(3, 3.5, 3), Q * CF(b[1], b[2], b[3]), c, nil, {Reflectance = .08}).Shape = Enum.PartType.Ball', 'MeshV(Y, "balloon.mesh", "balloon.png", Q * CF(b[1], b[2], b[3]) * ANG(0, i, math.sin(i) * .1), V3(1.05, 1.05, 1.05), c, {Reflectance = .06}).Mesh.VertexColor = V3(c.R, c.G, c.B) * 1.12')
rep("world", "for i, b in {{-13, 12, 10}, {-11, 14, 11.5}, {-14, 15, 12}, {13, 13, 9}, {11.5, 15.4, 11}, {14, 15.8, 12}} do", "for i, b in {{-13, 12, 10}, {-11, 14.2, 11.5}, {-14, 15.4, 12}, {13, 13, 9}, {11.5, 15.4, 11}, {14, 15.8, 12}, {-9.6, 12.4, 10}, {9.8, 13.2, 10.4}} do")
cut("world", 'Cyl(Y, 11, .5, Q * CF(0, 3.9, 0)', 'local cl = P(Y, V3(.2, .2, .2)', '''Cyl(Y, 10.8, .4, Q * CF(0, 3.9, 0), C3(246, 244, 238)) Cyl(Y, 1.6, 3.8, Q * CF(0, 1.9, 0), C3(120, 82, 54), M.Wood) Mesh(Y, "cloth.mesh", "cloth.png", Q * CF(0, 4.13, 0), 1)
for k = 0, 9 do local f = Instance.new("Part") f:Destroy() Mesh(Y, "cake" .. k .. ".mesh", "cake.png", Q * CF(0, 4.15, 0), 1).Name = "Cake" end
for i = 0, 9 do local a = i / 10 * math.pi * 2 local f = Spr(Y, "Flame", {"flame.png"}, .8, Q * CF(math.cos(a) * 1.06, 7.98, math.sin(a) * 1.06)) f.SurfaceGui.Brightness = 2.2 f:SetAttribute("Home", f.Position) end
''')
rep("world", 'P(Y, V3(.25, h + .04, h + .04), Q', 'Spot(Y, h * 1.7, h * 1.7, Q * CF(b[1], 4.18, b[2]) * ANG(0, i, 0)) P(Y, V3(.25, h + .04, h + .04), Q')
cut("world", 'for _, h in {"L", "R"} do local g = P(Y, V3(1.35', '-- dust for the TV landing', '''for _, h in {"L", "R"} do local g = Spr(Y, "Orb" .. h, {"orb1.png", "orb2.png", "orb3.png"}, 3, Q) g.SurfaceGui.Brightness = 2 local q = Instance.new("PointLight") q.Color = C3(110, 190, 255) q.Range = 11 q.Brightness = 0 q.Parent = g end
for i = 1, 40 do Spr(Y, "Star", {"spark.png"}, .4, Q).SurfaceGui.Brightness = 2 end
''')
# ---------------- Lily's room
rep("world2", 't.StudsPerTileU = 4 t.StudsPerTileV = 4 t.Parent = p end', 't.StudsPerTileU = 4 t.StudsPerTileV = 4 t.Parent = p Ov(p, "ao_room.png", {f.Name}) end')
rep("world2", '{{"WinNight", "nightwin.png"}, {"WinDay", "painting.png"}}', '{{"WinNight", "view_night.png"}, {"WinDay", "view_day.png"}}'); rep("world2", 'w.Name = q[1] dec(w, q[2]) end', 'w.Name = q[1] w.Material = M.Neon dec(w, q[2]) end')
rep("world2", 'P(H, V3(7.8, .6, 8.6), O * CF(9.6, 3.9, 3.3), C3(230, 120, 156), M.Fabric) for i = 0, 5 do P(H, V3(1.22, .08, 8.7), O * CF(6.5 + i * 1.24, 4.23, 3.3), i % 2 == 0 and C3(246, 190, 206) or C3(250, 222, 150), M.Fabric) end P(H, V3(5, 1.2, 2.4), O * CF(9.6, 4.3, 9.8) * ANG(.2, 0, 0), WH, M.Fabric)', 'MeshV(H, "duvet.mesh", "quilt.png", O * CF(9.6, 3.3, 3.3), V3(7.9, 2.5, 8.9)) for _, s in {-1, 1} do MeshV(H, "pillow.mesh", nil, O * CF(9.6 + s * 1.75, 4.5, 10) * ANG(-.45, s * .06, 0), V3(3.5, 1.5, 2.6), s == 1 and C3(252, 248, 244) or C3(250, 214, 224)) end MeshV(H, "pillow.mesh", nil, O * CF(9.4, 5, 8.8) * ANG(-.7, .1, 0), V3(2.1, 1, 1.9), C3(246, 206, 120)) Spot(H, 11, 16, O * CF(9.6, .03, 5.4)) Spot(H, 8, 5, O * CF(-11, .03, 10.6)) Spot(H, 5, 5, O * CF(-6.6, .03, 10.4))')
rep("world2", 'Cyl(H, 2.4, 1.7, O * CF(-6.6, 5.4, 10.6), C3(255, 238, 206), M.Fabric)', 'Cyl(H, 2.4, 1.7, O * CF(-6.6, 5.4, 10.6), C3(240, 200, 142), M.Neon) for _, y in {4.55, 6.25} do Cyl(H, 2.48, .14, O * CF(-6.6, y, 10.6), C3(236, 150, 168)) end')
rep("world2", 'dec(P(H, V3(2.6, 3.4, .2), O * CF(5.4, 11.6, 12.4), WH), "poster3.png") dec(P(H, V3(3.6, 2.8, .2), O * CF(10.6, 12, 12.4), WH), "painting.png")', 'dec(P(H, V3(2.6, 3.4, .2), O * CF(5.9, 11.6, 12.4), WH), "poster3.png") Pic(H, 3.8, 3, O * CF(10.6, 12, 12.3), "photo.png", C3(244, 236, 226))')
# ---------------- school hallway
rep("world2", 'P(H, V3(9, 2.4, .2), O * CF(0, 13.2, 28), C3(70, 132, 140))', '''for z = -12, 92, 4 do P(H, V3(24, .06, .12), O * CF(0, 15.48, z), C3(196, 194, 188)) end for x = -10, 10, 4 do P(H, V3(.12, .06, 110), O * CF(x, 15.48, 40), C3(196, 194, 188)) end
		for _, s in {-1, 1} do Ov(P(H, V3(4, .02, 110), O * CF(s * 9, .02, 40), WH, nil, {Transparency = 1}), "ao_floor.png", {"Top"}) for k = 0, 2 do local z = 22 + k * 30 P(H, V3(.3, 4.4, 5.4), O * CF(s * 11.2, 6, z), C3(150, 104, 66), M.Wood) P(H, V3(.32, 3.8, 4.8), O * CF(s * 11.15, 6, z), C3(196, 150, 104), M.Fabric) for q = 0, 5 do P(H, V3(.36, 1.1, .85), O * CF(s * 11.12, 5.1 + (q % 2) * 1.6, z - 1.6 + (q // 2) * 1.6) * ANG((q * 7 % 5 - 2) * .04, 0, 0), ({C3(250, 246, 236), C3(250, 226, 130), C3(170, 210, 236), C3(244, 176, 170)})[q % 4 + 1]) end end end
		Cyl(H, 2.6, .3, O * CF(-6.4, 13.4, 27.6) * ANG(math.pi / 2, 0, 0), C3(40, 42, 48)) Cyl(H, 2.3, .34, O * CF(-6.4, 13.4, 27.58) * ANG(math.pi / 2, 0, 0), WH) P(H, V3(.12, .9, .4), O * CF(-6.4, 13.8, 27.5), BK) P(H, V3(.7, .12, .4), O * CF(-6.1, 13.4, 27.5), BK)
		P(H, V3(9, 2.4, .2), O * CF(0, 13.2, 28), C3(70, 132, 140))''')
# ---------------- maze: a real way out with the town outside, and the corner for clip 66
rep("world2", 'P(H, V3(90, 1, 180), O * CF(0, -.5, -60), C3(70, 76, 96), M.Concrete)', 'P(H, V3(90, 1, 160), O * CF(0, -.5, -49.5), C3(70, 76, 96), M.Concrete)')
rep("world2", 'for z = 20, -140, -8 do', 'for z = 20, -124, -8 do')
rep("world2", 'local dl = P(H, V3(8, 11.6, .4), O * CF(0, 5.8, -129.6), C3(255, 236, 188), M.Neon) dl.Name = "DoorLight" lamp(H, O * CF(0, 7, -120)', 'lamp(H, O * CF(0, 7, -120)')
rep("world2", '\t\t-- top view: a real maze, some walls slide', '''		local function sign(cf) local ex = P(H, V3(6, 2, .4), cf, C3(30, 130, 70)) local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Back g.LightInfluence = 0 g.Brightness = 1.6 g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud g.PixelsPerStud = 40 g.Parent = ex local l = Instance.new("TextLabel") l.Size = UDim2.fromScale(1, 1) l.BackgroundColor3 = C3(24, 120, 62) l.Text = "EXIT" l.TextScaled = true l.Font = Enum.Font.GothamBlack l.TextColor3 = WH l.Parent = g end
		-- a garden behind an opening; gate frame g looks out along its -Z
		local function garden(g, far)
			P(H, V3(110, 1, far), g * CF(0, -.52, -far / 2), C3(92, 128, 62), M.LeafyGrass) P(H, V3(9, .3, far - 8), g * CF(0, -.1, -far / 2 + 4), C3(172, 164, 152), M.Cobblestone) for _, s in {-1, 1} do P(H, V3(.6, .5, far - 8), g * CF(s * 4.8, 0, -far / 2 + 4), C3(150, 146, 140), M.Concrete) end
			for k = 0, math.floor(far / 18) - 1 do for _, s in {-1, 1} do local c = g * CF(s * 6.6, 0, -7 - k * 16) Cyl(H, 1.2, .9, c * CF(0, .45, 0), C3(34, 36, 40), M.Metal) Cyl(H, .4, 9, c * CF(0, 5, 0), C3(34, 36, 40), M.Metal) P(H, V3(1.2, 1.6, 1.2), c * CF(0, 10.2, 0), C3(255, 214, 140), M.Neon) P(H, V3(1.8, .4, 1.8), c * CF(0, 11.2, 0), C3(34, 36, 40), M.Metal) if k < 3 then lamp(H, c * CF(-s * 2, 9, 0), C3(255, 214, 150), 40, 1.5) end
				local b = g * CF(s * 8.6, 0, -13 - k * 16) Mesh(H, "bush.mesh", k % 2 == 0 and "leaf_pink.png" or "leaf_green.png", b, 1.2).Material = M.Fabric local tt = g * CF(s * (15 + k % 2 * 7), 0, -9 - k * 14) Tree(H, tt.X, tt.Z, 1) end end end
		garden(O * CF(0, 0, -129.4), 76)
		do local W2 = CF(800, 0, -1500) local function wl(sx, sz, x, z) P(H, V3(sx, 11, sz), W2 * CF(x, 5.5, z), wc, M.Concrete) P(H, V3(sx + .2, .35, sz + .2), W2 * CF(x, 11.1, z), tc, M.Metal) P(H, V3(sx + .12, .3, sz + .12), W2 * CF(x, 1.2, z), C3(50, 60, 90), M.Metal) end
			P(H, V3(92.4, 1, 140), W2 * CF(-13, -.5, -20), C3(70, 76, 96), M.Concrete) wl(3, 72, -7.6, 3.7) wl(3, 57, 7.6, 10) wl(21.4, 3, 19.9, -17) wl(41, 3, 11.4, -32.2)
			for _, z in {-19.5, -29.7} do P(H, V3(3.4, 9.4, 1), W2 * CF(31.7, 4.7, z), C3(240, 236, 220), M.Metal) end P(H, V3(3.4, 1, 11.2), W2 * CF(31.7, 9.9, -24.6), C3(240, 236, 220), M.Metal) wl(3, 26, 31.7, -2.4) wl(3, 26, 31.7, -46.8)
			wl(3, 30, -21, 0) wl(26, 3, -20, -40) wl(3, 26, 6, -47) wl(14, 3, 18, -46) wl(12, 3, -30, -18) wl(3, 26, 20, 4) wl(24, 3, -22, 24)
			sign(W2 * CF(28.6, 12.6, -23.4) * ANG(0, -.72, 0)) garden(W2 * CF(33.2, 0, -24.6) * ANG(0, -math.pi / 2, 0), 44)
			for _, q in {{0, 9, 4, 1, 186, 200, 255, 30}, {0, 9, -22, .8, 186, 200, 255, 26}, {24, 6, -24.6, 1.5, 255, 216, 150, 30}, {31, 7, -24.6, 1.4, 255, 216, 150, 34}, {-20, 12, -20, .6, 186, 200, 255, 40}, {14, 13, 6, .6, 186, 200, 255, 36}} do lamp(H, W2 * CF(q[1], q[2], q[3]), C3(q[5], q[6], q[7]), q[8], q[4]) end end
		-- top view: a real maze, some walls slide''')
F["world2"] += '''
--AFTER
do local function clone(src, to) local h = src:Clone() local base = src:GetChildren()[1].CFrame * CF(0, -.6, 0) for _, p in h:GetDescendants() do if p:IsA("BasePart") then p.CFrame = to * base:ToObjectSpace(p.CFrame) if p.Name == "WinLit" then local d = p:FindFirstChildOfClass("Decal") if d then d.Texture = TEX .. "win_lit.png" d.Color3 = Color3.new(1.5, 1.4, 1.3) end elseif p.Name == "Bulb" then p.Material = Enum.Material.Neon end end end h.Parent = World.Maze end
	local L = {} for _, h in workspace.World.Square:GetChildren() do if h.Name == "House" then L[#L + 1] = h end end local O = CF(600, 0, -1500)
	clone(L[2], O * CF(0, 0, -194) * ANG(0, math.pi, 0)) clone(L[5], O * CF(-30, 0, -186) * ANG(0, math.pi - .35, 0)) clone(L[7], O * CF(30, 0, -186) * ANG(0, math.pi + .35, 0)) end
'''
# ---------------- clothes
rep("cast", "\tlocal skin = o.skin or C3(234, 184, 146)\n", '''	local skin = o.skin or C3(234, 184, 146)
	local function sh(p) for _, f in {"Front", "Back", "Left", "Right"} do local d = Instance.new("Decal") d.Texture = TEX .. "ao_cloth.png" d.Face = Enum.NormalId[f] d.ZIndex = 5 d.Parent = p end return p end
	local dk0 = function(c, k) return c:Lerp(C3(0, 0, 0), k or .3) end
	local lt0 = function(c, k) return c:Lerp(C3(255, 255, 255), k or .3) end
''')
rep("cast", "\t\tpart(l, V3(1, 2, 1), CF(), o.pants or C3(40, 40, 46), M.Fabric)\n", '''		sh(part(l, V3(1, 2, 1), CF(), o.pants or C3(40, 40, 46), M.Fabric))
		local sx = l == "RL" and 1 or -1
		if not o.few then -- laces, toe cap, pocket and knee seams
			local sc = o.shoe or C3(245, 245, 245) local _, _, v = sc:ToHSV() local lc = v > .7 and dk0(sc, .35) or lt0(sc, .7)
			for k = 0, 1 do part(l, V3(.46, .045, .03), CF(0, -.7 - k * .085, -.665), lc) end part(l, V3(1.075, .05, 1.2), CF(0, -.885, -.07), lc)
			if not o.skirt then local pc = o.pants or C3(40, 40, 46) local _, _, pv = pc:ToHSV() local sc2 = pv < .25 and lt0(pc, .16) or dk0(pc, .28)
				part(l, V3(.5, .035, .02), CF(sx * .2, .62, -.505) * CFrame.Angles(0, 0, sx * .5), sc2) part(l, V3(.035, 1.7, .02), CF(sx * .3, -.02, -.503), sc2) part(l, V3(.46, .42, .02), CF(0, .55, .505), sc2) part(l, V3(1.02, .05, 1.02), CF(0, -.58, 0), sc2) end
		end
''')
rep("cast", "local sl = part(a, V3(1.07, len, 1.07), CF(0, 1.02 - len / 2, 0), o.sleeve, M.Fabric) cloth(sl, o.fold)", "local sl = sh(part(a, V3(1.07, len, 1.07), CF(0, 1.02 - len / 2, 0), o.sleeve, M.Fabric)) cloth(sl, o.fold) if not o.few then part(a, V3(1.085, .035, 1.085), CF(0, 1.02 - len + .17, 0), dk0(o.sleeve, .16)) part(a, V3(1.09, .035, 1.09), CF(0, .8, 0), dk0(o.sleeve, .14)) end")
rep("cast", "\t\tpart(\"Torso\", V3(2.1, .13, .14), CF(0, -1.02, .54), dk, M.Fabric)\n", '''		part("Torso", V3(2.1, .13, .14), CF(0, -1.02, .54), dk, M.Fabric)
		if o.hero then -- collar, pocket flaps with buttons, zip teeth, seams
			for _, sx in {-1, 1} do part("Torso", V3(.5, .2, .1), CF(sx * .5, .93, -.6) * CFrame.Angles(0, 0, sx * .55), j:Lerp(C3(0, 0, 0), .16)) part("Torso", V3(.36, .11, .05), CF(sx * .66, .5, -.655), j:Lerp(C3(0, 0, 0), .42)) part("Torso", V3(.07, .07, .04), CF(sx * .66, .47, -.685), C3(226, 232, 236), M.Metal)
				for k = 0, 15 do part("Torso", V3(.05, .035, .02), CF(sx * .27, .9 - k * .125, -.632), C3(190, 200, 206), M.Metal) end part("Torso", V3(.03, 2, .02), CF(sx * .94, -.02, -.614), dk) part("Torso", V3(.7, .03, .02), CF(sx * .66, .72, -.614), dk) for k = 0, 5 do part("Torso", V3(.025, .13, .02), CF(sx * (.36 + k * .115), -1.02, -.632), j) end end
			part("Torso", V3(.09, .2, .04), CF(-.27, -.92, -.65), C3(214, 220, 226), M.Metal) part("Torso", V3(1.5, .2, .14), CF(0, .98, .52), j:Lerp(C3(0, 0, 0), .16)) end
''')
rep("cast", "CF(0, .01, 0), o.shirt, M.Fabric) pat(b, o.pat, o.st or 1)\n", '''CF(0, .01, 0), o.shirt, M.Fabric) pat(b, o.pat, o.st or 1) sh(b)
		if not o.few then part("Torso", V3(2.075, .04, 1.075), CF(0, -.86, 0), dk0(o.shirt, .16))
			if not (o.print or o.vest or o.bib or o.hood or o.tie or o.zip or o.skirt) then part("Torso", V3(.24, 1.9, .03), CF(0, -.03, -.54), dk0(o.shirt, .1)) for k = 0, 4 do part("Torso", V3(.08, .08, .03), CF(0, .7 - k * .36, -.565), C3(246, 242, 232)) end for _, sx in {-1, 1} do part("Torso", V3(.42, .17, .08), CF(sx * .26, .9, -.56) * CFrame.Angles(0, 0, sx * .5), lt0(o.shirt, .25)) end part("Torso", V3(.42, .42, .03), CF(.56, .35, -.545), dk0(o.shirt, .12)) end
			if not o.skirt and not o.bib and not o.belt then part("Torso", V3(2.04, .14, 1.04), CF(0, -1.03, 0), dk0(o.pants or C3(40, 40, 46), .25)) end end
''')
rep("cast", '\t\tpart("Torso", V3(1.25, 1.1, .1), CF(0, -.28, -.55), o.skirt, M.Fabric)\n', '''		part("Torso", V3(1.25, 1.1, .1), CF(0, -.28, -.55), o.skirt, M.Fabric)
		if not o.few then for _, sx in {-1, 1} do part("Torso", V3(.12, .12, .04), CF(sx * .5, .2, -.615), C3(250, 236, 200)) end part("Torso", V3(1.27, .07, .11), CF(0, .24, -.55), lt0(o.skirt, .6)) part("Torso", V3(.5, .42, .03), CF(0, -.3, -.61), dk0(o.skirt, .14)) part("Torso", V3(.54, .07, .04), CF(0, -.1, -.615), lt0(o.skirt, .6))
			for i = 0, 11 do local a = i / 12 * math.pi * 2 part("Torso", V3(.84, .09, .175), CF(math.sin(a) * 1.08, -1.32, math.cos(a) * .72) * CFrame.Angles(0, a, 0) * CFrame.Angles(math.rad(-15), 0, 0) * CF(0, -.44, 0), lt0(o.skirt, .65)) end end
''')
for n in F: open(R + n + ".luau", "w", encoding="utf-8", newline="\n").write(F[n])
# building: world2's --AFTER part runs once the textures are on; cake is cut in pieces Studio can load
p = "build.py"; t = open(p, encoding="utf-8-sig").read()
if "--AFTER" not in t: t = t.replace('return pre + t + post + "return #World:GetDescendants()"', 't, _, after = t.partition("--AFTER"); return pre + t + post + after + "\\nreturn #World:GetDescendants()"'); open(p, "w", encoding="utf-8").write(t)
p = "make_party.py"; t = open(p, encoding="utf-8").read()
if "cake%d" not in t: t = t.replace('m.save("cake.mesh")', 'allf = m.f; q = -(-len(allf) // 10)\nfor i in range(10): m.f = allf[i * q:(i + 1) * q]; m.save("cake%d.mesh" % i)'); open(p, "w", encoding="utf-8").write(t)
print("ok")
