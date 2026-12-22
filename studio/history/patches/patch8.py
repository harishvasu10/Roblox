# full film: better houses, furnished rooms, clouds, a pit under the square (for the lava round)
import re
F = "../src/world.luau"; s = open(F, encoding="utf-8").read(); open("../src/world_before_full.luau", "w", encoding="utf-8").write(s)
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# windows: picture of a furnished room, shutters, flower box
a = s.index("\tlocal function win(x, y, ww, wh, lit)"); b = s.index("\twin(-w * .3, 5.8, 3.6, 4.2, true)")
s = s[:a] + '''	local shc = ({C3(58, 82, 104), C3(70, 92, 74), C3(120, 58, 52), C3(60, 60, 68)})[i % 4 + 1]
	local function win(x, y, ww, wh, lit, box)
		P(g, V3(ww + .7, wh + .7, .3), cf * CF(x, y, -d / 2 - .1), tr, M.Wood)
		local gl = P(g, V3(ww, wh, .2), cf * CF(x, y, -d / 2 - .2), C3(255, 255, 255), M.SmoothPlastic) gl.Name = lit and "WinLit" or "Win"
		local de = Instance.new("Decal") de.Face = Enum.NormalId.Front de.Texture = TEX .. "win_day.png" de.Parent = gl
		P(g, V3(.16, wh, .2), cf * CF(x, y, -d / 2 - .28), tr, M.Wood) P(g, V3(ww, .16, .2), cf * CF(x, y, -d / 2 - .28), tr, M.Wood) P(g, V3(ww + 1.1, .3, .8), cf * CF(x, y - wh / 2 - .45, -d / 2 - .3), tr, M.Wood) P(g, V3(ww + 1.1, .35, .55), cf * CF(x, y + wh / 2 + .5, -d / 2 - .22), tr, M.Wood)
		for _, q in {-1, 1} do local sx = x + q * (ww / 2 + 1.05) P(g, V3(1.3, wh + .4, .22), cf * CF(sx, y, -d / 2 - .16), shc, M.SmoothPlastic) for k = 0, 6 do P(g, V3(1.02, .14, .12), cf * CF(sx, y - wh * .42 + k * wh * .14, -d / 2 - .3) * ANG(.5, 0, 0), shc:Lerp(C3(255, 255, 255), .16), M.SmoothPlastic) end end
		if box then P(g, V3(ww + .4, .9, 1.1), cf * CF(x, y - wh / 2 - 1.05, -d / 2 - .75), C3(120, 82, 56), M.WoodPlanks) for k = -1, 1 do Mesh(g, "bush.mesh", k == 0 and "leaf_pink.png" or "leaf_green.png", cf * CF(x + k * 1.1, y - wh / 2 - .95, -d / 2 - .75), .34).Material = M.Fabric end end
	end
''' + s[b:]
rep("win(-w * .3, 5.8, 3.6, 4.2, true) win(w * .3, 5.8, 3.6, 4.2, R:NextNumber() < .7)", "win(-w * .3, 5.8, 3.6, 4.2, true, true) win(w * .3, 5.8, 3.6, 4.2, R:NextNumber() < .7, true)")
# door panels, lantern, porch rail, gutters, attic window, chimney cap, mailbox, path
rep("\tfor _, x in {-w * .42, -w * .27, w * .27, w * .42} do local q = cf", '''	local dc = ({C3(150, 48, 44), C3(44, 82, 74), C3(58, 74, 116)})[i % 3 + 1]:Lerp(C3(0, 0, 0), .22) for _, q in {{-.8, 3.3, 2.4}, {.8, 3.3, 2.4}} do P(g, V3(1.2, q[3], .12), cf * CF(q[1], q[2], -d / 2 - .42), dc, M.Wood) end
	local dg = P(g, V3(2.5, 1.9, .1), cf * CF(0, 6.7, -d / 2 - .42), C3(255, 255, 255)) dg.Name = "WinLit" local dd = Instance.new("Decal") dd.Face = Enum.NormalId.Front dd.Texture = TEX .. "win_day.png" dd.Parent = dg P(g, V3(.12, 1.9, .12), cf * CF(0, 6.7, -d / 2 - .48), tr, M.Wood)
	for _, q in {-1, 1} do local lb = P(g, V3(.42, .7, .42), cf * CF(q * 2.75, 6.6, -d / 2 - .5), C3(255, 226, 170), M.Glass) lb.Name = "Bulb" P(g, V3(.6, .14, .6), cf * CF(q * 2.75, 7.02, -d / 2 - .5), C3(34, 36, 40), M.Metal) P(g, V3(.6, .14, .6), cf * CF(q * 2.75, 6.2, -d / 2 - .5), C3(34, 36, 40), M.Metal)
		P(g, V3(.18, .18, 4.4), cf * CF(q * 4, 4, -d / 2 - 2.6), tr, M.Wood) for k = 0, 5 do P(g, V3(.16, 2.5, .16), cf * CF(q * 4, 2.6, -d / 2 - .8 - k * .75), tr, M.Wood) end
		P(g, V3(.5, .45, d + 3), cf * CF(q * (w / 2 + 1), h + .95, 0), C3(236, 236, 230), M.Metal) P(g, V3(.34, h - .5, .34), cf * CF(q * (w / 2 + .45), h / 2 + .7, -d / 2 - .35), C3(236, 236, 230), M.Metal) end
	P(g, V3(2.6, 2.6, .3), cf * CF(0, h + 4.2, -d / 2 - .1), tr, M.Wood) local at = P(g, V3(2, 2, .2), cf * CF(0, h + 4.2, -d / 2 - .22), C3(255, 255, 255)) at.Name = "WinLit" local ad = Instance.new("Decal") ad.Face = Enum.NormalId.Front ad.Texture = TEX .. "win_day.png" ad.Parent = at P(g, V3(.14, 2, .2), cf * CF(0, h + 4.2, -d / 2 - .3), tr, M.Wood) P(g, V3(2, .14, .2), cf * CF(0, h + 4.2, -d / 2 - .3), tr, M.Wood)
	P(g, V3(2.6, .5, 2.6), cf * CF(w * .28, h + rh * .8 + 5.1, d * .15), C3(176, 170, 160), M.Concrete) for _, q in {-.5, .5} do Cyl(g, .7, .9, cf * CF(w * .28 + q, h + rh * .8 + 5.7, d * .15), C3(150, 84, 64), M.Brick) end
	P(g, V3(w + .7, .5, .3), cf * CF(0, 9.4, -d / 2 - .1), tr, M.Wood) P(g, V3(.3, 3.4, .3), cf * CF(5.6, 1.7, -d / 2 - 7.4), C3(120, 86, 60), M.Wood) P(g, V3(.8, .8, 1.3), cf * CF(5.6, 3.7, -d / 2 - 7.4), shc, M.Metal) P(g, V3(4.6, .22, 3), cf * CF(0, .1, -d / 2 - 8.4), C3(186, 182, 174), M.Concrete)
	for _, x in {-w * .42, -w * .27, w * .27, w * .42} do local q = cf''')
# pit under the square, floor in tiles that can drop
rep('T:FillBlock(CF(0, -4, -5), V3(80, 12, 152), M.Air) T:FillBlock(CF(0, -8, -5), V3(80, 8, 152), M.Concrete) task.wait()', 'T:FillBlock(CF(0, -14, 20), V3(420, 20, 420), M.Ground) task.wait() T:FillBlock(CF(0, -12, -5), V3(80, 28, 152), M.Air) task.wait()')
rep('P(S, V3(84, 5, 156), CF(0, -2.62, -5), C3(120, 112, 100), M.Concrete) P(S, V3(76, 1, 150), CF(0, -.4, -5), C3(172, 164, 152), M.Cobblestone)', '''for _, q in {{V3(9, 5, 156), CF(37.6, -2.62, -5)}, {V3(9, 5, 156), CF(-37.6, -2.62, -5)}, {V3(66, 5, 46), CF(0, -2.62, -59.2)}, {V3(66, 5, 10), CF(0, -2.62, 68.2)}} do P(S, q[1], q[2], C3(120, 112, 100), M.Concrete) end
local cob = C3(172, 164, 152) for _, q in {{V3(5, 1, 150), CF(35.5, -.4, -5)}, {V3(5, 1, 150), CF(-35.5, -.4, -5)}, {V3(66, 1, 44), CF(0, -.4, -58)}, {V3(66, 1, 7), CF(0, -.4, 66.5)}} do P(S, q[1], q[2], cob, M.Cobblestone) end
local FL = group("Floor") for ix = 0, 5 do for iz = 0, 8 do local p = P(FL, V3(11, 1, 11), CF(-27.5 + ix * 11, -.4, -30.5 + iz * 11), cob, M.Cobblestone) p:SetAttribute("Home", p.Position) end end
for _, q in {{V3(1, 20, 101), CF(33.4, -10.5, 13.5)}, {V3(1, 20, 101), CF(-33.4, -10.5, 13.5)}, {V3(67, 20, 1), CF(0, -10.5, -36.4)}, {V3(67, 20, 1), CF(0, -10.5, 63.4)}} do P(S, q[1], q[2], C3(120, 96, 84), M.Brick) end''')
# clouds
rep("---------------------------------------------------------------- day street", '''local cd = T:FindFirstChildOfClass("Clouds") or Instance.new("Clouds") cd.Cover = .62 cd.Density = .55 cd.Color = C3(255, 255, 255) cd.Enabled = true cd.Parent = T
---------------------------------------------------------------- day street''')
# school bus on the street
rep("---------------------------------------------------------------- hero's bedroom window", '''local bus = Instance.new("Model") bus.Name = "Bus" do local yl, bk = C3(250, 184, 32), C3(28, 28, 31)
	local function b(size, off, col, mat, ex) local p = P(nil, size, CF(), col, mat, ex) p:SetAttribute("Off", off) p.Parent = bus return p end
	b(V3(8, 6.2, 22), CF(0, 5, 2), yl) b(V3(7.4, .7, 21.4), CF(0, 8.4, 2), C3(250, 246, 236)) b(V3(7.4, 3.2, 4.6), CF(0, 3.5, -11), yl) b(V3(7.8, .5, 26.4), CF(0, 1.7, 0), bk, M.Metal) b(V3(.8, .8, 20), CF(-1.5, 1.1, 0), C3(70, 72, 78), M.Metal)
	for _, s in {-1, 1} do for k = 0, 5 do b(V3(.12, 2.3, 2.7), CF(s * 4.02, 6.2, -6.6 + k * 3.3), C3(60, 80, 96), M.Glass, {Reflectance = .25}) end for _, y in {3.2, 4.5} do b(V3(.1, .28, 22), CF(s * 4.03, y, 2), bk) end
		for _, z in {-9.6, 8.6} do b(V3(1.3, 3.2, 3.2), CF(s * 3.6, 1.6, z), C3(22, 22, 24), M.Rubber, {Shape = Enum.PartType.Cylinder}) b(V3(1.36, 1.8, 1.8), CF(s * 3.62, 1.6, z), C3(214, 214, 210), M.Metal, {Shape = Enum.PartType.Cylinder}) end
		b(V3(1, 1, .3), CF(s * 2.7, 3.7, -13.3), C3(255, 250, 230), M.Glass, {Reflectance = .1}) b(V3(.8, .8, .2), CF(s * 3, 7.9, -9.1), C3(230, 70, 40), M.Glass) b(V3(.2, 1.4, .8), CF(s * 4.7, 5.8, -9.4), bk) b(V3(1, .8, .2), CF(s * 3, 4, 13.05), C3(210, 30, 30), M.Glass) end
	b(V3(6.8, 2.5, .15), CF(0, 6, -9.05), C3(60, 80, 96), M.Glass, {Reflectance = .25}) b(V3(4.2, 1.7, .2), CF(0, 3.3, -13.35), C3(60, 62, 68), M.Metal) for k = -2, 2 do b(V3(4, .1, .1), CF(0, 3.3 + k * .3, -13.48), C3(180, 182, 188), M.Metal) end b(V3(8.2, .8, .6), CF(0, 1.8, -13.5), bk, M.Metal) b(V3(8.2, .8, .6), CF(0, 1.8, 13.2), bk, M.Metal)
	b(V3(2.8, 4.6, .12), CF(0, 5, 13.05), yl:Lerp(C3(0, 0, 0), .12)) b(V3(2.2, 1.6, .14), CF(0, 6.3, 13.08), C3(60, 80, 96), M.Glass, {Reflectance = .25})
	for _, q in {{-9.16, Enum.NormalId.Front, "Front"}, {13.1, Enum.NormalId.Back, "Back"}} do local sp = b(V3(5.4, .9, .2), CF(0, 7.85, q[1]), C3(250, 184, 32)) local g = Instance.new("SurfaceGui") g.Face = q[2] g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud g.PixelsPerStud = 60 g.Parent = sp local l = Instance.new("TextLabel") l.Size = UDim2.fromScale(1, 1) l.BackgroundTransparency = 1 l.Text = "SCHOOL BUS" l.TextScaled = true l.Font = Enum.Font.GothamBlack l.TextColor3 = bk l.Parent = g end
	bus.Parent = D place(bus, CF(600, -400, 0)) end
---------------------------------------------------------------- hero's bedroom window''')
# birthday room: wallpaper, rug, painting, plants, sideboard, floor lamp, doorway, real view
rep("P(Y, V3(44, 20, 1), Q * CF(0, 10, 16), C3(232, 214, 186), M.Plaster) for _, s in {-1, 1} do P(Y, V3(1, 20, 44), Q * CF(s * 17, 10, -4), C3(232, 214, 186), M.Plaster) end", '''local function paper(p, f) local t = Instance.new("Texture") t.Texture = TEX .. "wallpaper.png" t.Face = f t.StudsPerTileU = 5 t.StudsPerTileV = 5 t.Parent = p end
paper(P(Y, V3(44, 20, 1), Q * CF(0, 10, 16), C3(206, 190, 164)), Enum.NormalId.Front) for _, s in {-1, 1} do paper(P(Y, V3(1, 20, 44), Q * CF(s * 17, 10, -4), C3(206, 190, 164)), s == 1 and Enum.NormalId.Left or Enum.NormalId.Right) P(Y, V3(.5, 4.4, 44), Q * CF(s * 16.4, 2.2, -4), C3(240, 238, 230), M.WoodPlanks) end P(Y, V3(44, 4.4, .5), Q * CF(0, 2.2, 15.4), C3(240, 238, 230), M.WoodPlanks) P(Y, V3(44, .35, .9), Q * CF(0, 4.5, 15.3), C3(240, 238, 230), M.Wood) P(Y, V3(44, .8, .8), Q * CF(0, 19.2, 15.2), C3(240, 238, 230), M.Wood)
local function pic(sz, cf, file, face) local p = P(Y, sz, cf, C3(255, 255, 255)) local dl = Instance.new("Decal") dl.Face = face or Enum.NormalId.Front dl.Texture = TEX .. file dl.Parent = p return p end
P(Y, V3(5.6, 4.4, .3), Q * CF(6, 11, 15.4), C3(150, 108, 66), M.Wood) pic(V3(5, 3.8, .3), Q * CF(6, 11, 15.3), "painting.png") P(Y, V3(3.2, 4, .3), Q * CF(12.4, 11.4, 15.4), C3(150, 108, 66), M.Wood) pic(V3(2.7, 3.5, .3), Q * CF(12.4, 11.4, 15.3), "poster1.png")
local rg = Cyl(Y, 17, .12, Q * CF(0, .06, 2), C3(255, 255, 255)) local rd = Instance.new("Decal") rd.Face = Enum.NormalId.Right rd.Texture = TEX .. "rug.png" rd.Parent = rg
P(Y, V3(3, 6, 9), Q * CF(15, 3, 3), C3(134, 92, 60), M.WoodPlanks) P(Y, V3(3.3, .4, 9.4), Q * CF(15, 6.2, 3), C3(110, 74, 48), M.Wood) for k = -1, 1 do P(Y, V3(.15, 4.6, 2.6), Q * CF(13.45, 3, 3 + k * 2.9), C3(150, 106, 70), M.Wood) P(Y, V3(.2, .4, .4), Q * CF(13.3, 3.4, 4 + k * 2.9), C3(220, 190, 110), M.Metal) Cyl(Y, 1.1, 1.6, Q * CF(15, 7.2, 3 + k * 2.6), ({C3(120, 160, 170), C3(214, 120, 96), C3(236, 214, 150)})[k + 2], M.CeramicTiles) end
Cyl(Y, 2.6, 2.6, Q * CF(-14.2, 1.3, 11), C3(196, 108, 78), M.CeramicTiles) Mesh(Y, "bush.mesh", "leaf_green.png", Q * CF(-14.2, 2.4, 11), 1.15).Material = M.Fabric Cyl(Y, .3, 9, Q * CF(1.2, 4.5, 13.4), C3(180, 150, 90), M.Metal) Cyl(Y, 3, 2.2, Q * CF(1.2, 9.6, 13.4), C3(255, 236, 200), M.Fabric)''')
rep("P(Y, V3(8, 7, .3), Q * CF(-8.5, 9.5, 15.2), C3(150, 200, 232), M.SmoothPlastic)", 'pic(V3(8, 7, .3), Q * CF(-8.5, 9.5, 15.2), "painting.png")')
rep("local rl = P(Y, V3(.2, .2, .2), Q * CF(0, 16, -6)", "Cyl(Y, 4, 1, Q * CF(0, 19, 2), C3(255, 246, 224), M.Glass) local rl = P(Y, V3(.2, .2, .2), Q * CF(0, 16, -6)")
# bedroom behind the hero's window: bed, poster, curtains get folds
rep("Cyl(B, .4, 4, O * CF(5.6, 8, 17)", '''P(B, V3(7, 1.8, 10), O * CF(8, 6, 13), C3(120, 84, 58), M.WoodPlanks) P(B, V3(6.6, 1.2, 9.6), O * CF(8, 7.3, 13), C3(60, 120, 150), M.Fabric) P(B, V3(4.6, .9, 2), O * CF(8, 8.2, 16.8), C3(244, 244, 240), M.Fabric) do local pp = P(B, V3(3.4, 4.4, .12), O * CF(-.6, 13.8, 19.3), C3(255, 255, 255)) local dl = Instance.new("Decal") dl.Face = Enum.NormalId.Front dl.Texture = TEX .. "poster1.png" dl.Parent = pp end
for _, s in {-1, 1} do for k = 0, 4 do Cyl(B, .42, 9, O * CF(s * (3.55 + k * .34), 11.6, 1.15), C3(226, 214, 190):Lerp(C3(150, 136, 112), k % 2 * .3), M.Fabric) end end Cyl(B, .22, 11, O * CF(0, 16.1, 1.1) * ANG(0, 0, math.pi / 2), C3(120, 90, 60), M.Metal)
Cyl(B, .4, 4, O * CF(5.6, 8, 17)''')
rep('P(B, V3(3.4, 4.4, .1), O * CF(1.2, 13.6, 19.4), C3(230, 170, 70), M.Cardboard) Cyl(B, 2.2, .12, O * CF(1.2, 14, 19.3) * ANG(math.pi / 2, 0, 0), C3(200, 70, 60)) P(B, V3(2.6, .3, .12), O * CF(1.2, 12.3, 19.3), C3(60, 60, 80))', "")
open(F, "w", encoding="utf-8").write(s); print("world ok", len(s))
