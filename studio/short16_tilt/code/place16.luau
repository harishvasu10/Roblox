-- Street16: the whole street of Tilt, one model. x right, y up, z up the hill, low end z = 0. H = 5.6 studs.
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad = math.rad
local K = require(script.Parent:WaitForChild("Kit16")) local S = {} local H = 5.6 local PV = .67
local WIDE = {A = 15.6, B = 12.4, C = 17.6, D = 13.4, E = 14.4} S.WIDE = WIDE
local P = {teal = C3(58, 108, 106), terra = C3(186, 100, 74), cream = C3(236, 224, 200), dark = C3(46, 80, 92), sand = C3(212, 172, 122), brick = C3(255, 236, 226), rust = C3(156, 78, 62), sage = C3(126, 146, 124), blue = C3(74, 104, 132), brickd = C3(214, 178, 170)} S.P = P
local DOOR = {green = C3(34, 78, 70), red = C3(158, 36, 34), blue = C3(34, 66, 116), yellow = C3(226, 164, 52), wood = C3(156, 100, 62), white = C3(236, 230, 216)} S.DOOR = DOOR
S.WARM = C3(255, 176, 92)
-- one house. side -1 left, 1 right; z = its low edge
function S.house(kit, side, z, wallc, doorc, par, far)
	local w = WIDE[kit] local cf = side < 0 and CF(-4.5 * H, PV, z + w) * ANG(0, rad(90), 0) or CF(4.5 * H, PV, z) * ANG(0, rad(-90), 0)
	local m = K.put(kit, cf, par, {wall = wallc, brickwall = wallc, door = doorc}, far and {grip = true, leaf = true, bolts = true, bloomA = true, bloomB = true, rope = true, iron = true, brass = true, curtain = true} or nil, true)
	m.Name = kit .. (side < 0 and "L" or "R") .. math.floor(z) for _, p in m:GetChildren() do if p.Name:match("__glow$") then p.Name = "glow" end end
	return m, w, cf
end
function S.lamp(z, par, lit) local m = Instance.new("Model") m.Name = "Lamp" .. math.floor(z / H + .5) m.Parent = par local at = CF(2.9 * H, PV, z)
	local post = K.put("lamp", at, m) post.Name = "Post" K.put("lampfoot", at, m).Name = "Foot" for i = 0, 3 do K.put("screw", at * CF((i % 2 * 2 - 1) * 1.08, .24, (math.floor(i / 2) * 2 - 1) * 1.08), m).Name = "Screw" .. (i + 1) end
	for _, p in post:GetChildren() do if p.Name == "lamp__bulb" then K.point(p, S.WARM, 1.45, 30, lit == "shadow").Name = "LampLight" end end return m end
function S.clear(n) local o = workspace:FindFirstChild(n) if o then o:Destroy() end local m = Instance.new("Model") m.Name = n m.Parent = workspace return m end
WIDE.O, WIDE.F, WIDE.P, WIDE.T = 15.0, 18.0, 16.4, 17.6
local COL = {A = {"teal", "sand", "blue", "cream"}, B = {"terra", "cream", "dark", "sage"}, C = {"cream", "rust", "teal", "sand"}, D = {"brick", "brickd"}, E = {"dark", "terra", "sage", "blue", "cream"}}
local DN = {"green", "red", "blue", "yellow", "wood", "white"}
-- behind our boy (teal jacket) stands never a teal or blue house: last three lamp posts, our gate, the crossing on the hilltop
local COLD = {teal = true, dark = true, blue = true, sage = true}
local function warmZone(a, b) for _, q in {{0, 24}, {35, 45}, {54, 61}} do if a < q[2] and b > q[1] then return true end end return false end
-- fills one side from z0 to z1 with houses, wall to wall, no two neighbours alike; the few left over parts of a stud are shared out
local function row(z0, z1, seed, lastCol)
	local need = z1 - z0 local best, be for s = seed, seed + 400 do
		local r = Random.new(s) local l, x, last = {}, 0, "" while x < need - 6 do local k repeat k = ("ABCDE"):sub(r:NextInteger(1, 5)) k = k:sub(1, 1) until k ~= last l[#l + 1] = k x += WIDE[k] last = k end
		local e = (need - x) / #l local c = math.abs(e - .02) if (not be or c < be) then best, be = l, c end if c < .03 then break end
	end
	local x = 0 for _, k in best do x += WIDE[k] end return best, (need - x) / #best
end
S.HINGE = V3(4.3 - 2.7 + .05, .76, -.74) S.GHINGE = V3(2.14, 0, 6.0) S.TOWER = V3(64, 0, -62)
-- hilltop: end of the road, wall, pole to hang on ("Bar" is loose, it comes off in clip 29), cracks (hidden until the giant squeezes), crumbs per hole (hidden while the hole is filled)
function S.hilltop(G) for _, n in {"Hilltop", "Bar", "Cracks"} do local o = G:FindFirstChild(n) if o then o:Destroy() end end K.put("hilltop", CF(), G).Name = "Hilltop" K.put("bar", CF(0, 8.65, 343.5), G).Name = "Bar"
	local function gone(m) for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.Transparency = 1 p.CastShadow = false end end end local c = K.put("cracks", CF(0, 0, 48 * H), G) c.Name = "Cracks" gone(c)
	for i = 0, 7 do local o = G:FindFirstChild("Crumbs" .. i + 1) if o then o:Destroy() end local m = K.put("crumbs", CF((i % 4 - 1.5) * 1.2 * H, .06, (58.4 + math.floor(i / 4) * 1.15) * H) * ANG(0, i * 1.1, 0), G) m.Name = "Crumbs" .. i + 1 gone(m) end end
function S.build()
	local G = S.clear("Street16") S.G = G local r = Random.new(16) S.houses = {}
	for i = 0, 4 do K.put(i == 4 and "roadtop" or "road", CF(0, 0, i * 12 * H), G).Name = "Road" .. i end
	local function add(k, side, z, wc, dc) local m, w, cf = S.house(k, side, z, P[wc], DOOR[dc], G, z > 25 * H and not ("OPFT"):find(k)) S.houses[#S.houses + 1] = {m = m, k = k, side = side, z = z, w = w, cf = cf} return w end
	local function fill(side, z0, z1, seed) local l, e = row(z0, z1, seed) local z, lastc, lastd = z0, "", "" for _, k in l do local c, d repeat c = COL[k][r:NextInteger(1, #COL[k])] until c ~= lastc and not (COLD[c] and warmZone(z / H, (z + WIDE[k]) / H)) repeat d = DN[r:NextInteger(1, 6)] until d ~= lastd add(k, side, z + e / 2, c, d) z += WIDE[k] + e lastc, lastd = c, d end end
	-- left: our house z 40 H with the garden gate at 39 H, pizza shop z 56 H. right: toy shop 28 H, fire station 50 H, mayor's tree 9 H
	fill(-1, 0, 38.6 * H, 100) add("O", -1, 39.6 * H, "cream", "green") fill(-1, 39.6 * H + 15.0, 56 * H - 8.2, 300) add("P", -1, 56 * H - 8.2, "cream", "red") add("B", -1, 56 * H + 8.2, "terra", "wood")
	fill(1, 0, 28 * H - 8.8, 500) add("T", 1, 28 * H - 8.8, "sand", "blue") fill(1, 28 * H + 8.8, 50 * H - 9, 700) add("F", 1, 50 * H - 9, "brick", "red") fill(1, 50 * H + 9, 60 * H, 900)
	-- garden gate beside our house
	local gz = 39.1 * H K.put("gate", CF(-4.5 * H, PV, gz) * ANG(0, rad(90), 0), G, {wall = P.sand}, {leaf = true}).Name = "Gate"
		-- our house: loose front door (hinge on its left), hall behind it, front garden with a loose gate
		for _, h in S.houses do if h.k == "O" then S.homeCF = h.cf local tint = {door = DOOR.green} K.put("doorleaf", h.cf * CF(S.HINGE), G, tint).Name = "FrontDoor" local m = K.put("hall", h.cf, G, {door = C3(236, 226, 206)}) m.Name = "Hall" local p = m:FindFirstChild("hall__bulb") if p then K.point(p, C3(255, 206, 140), 2.4, 22, true).Name = "HallLight" end K.put("garden", h.cf, G).Name = "Garden" K.put("gardengate", h.cf * CF(S.GHINGE), G).Name = "GardenGate" end end
	S.lamps = {} for _, z in {6, 13, 20, 27, 34, 41, 48, 55} do S.lamps[z] = S.lamp(z * H, G) end
	K.put("tree", CF(3.0 * H, PV, 9 * H), G, nil, nil, true).Name = "MayorTree" S.railing = K.put("railing", CF(0, .1, .4), G)
	S.hilltop(G) S.pot = {} for i = 0, 7 do local at = CF((i % 4 - 1.5) * 1.2 * H, .06, (58.4 + math.floor(i / 4) * 1.15) * H) K.put("hole", at, G).Name = "Hole" .. (i + 1) S.pot[i + 1] = {at, K.put("lid", at * CF(0, .0, 0), G)} S.pot[i + 1][2].Name = "Lid" .. (i + 1) end
	for _, x in G:GetDescendants() do if x.Name == "glow" and x:IsA("BasePart") and not x:FindFirstChildOfClass("Attachment") then K.point(x, S.WARM, .55, 15) end end
	K.put("cliff", CF(), G, nil, nil, true).Name = "Cliff" K.flat(G) return G
end
-- by day most houses are unstrapped: every fourth keeps its orange belts, the nets are rolled away
function S.braces(few)
	local n = 0 local hs = S.G:GetChildren() for m, p in shared.tilt16away or {} do if p == S.G then table.insert(hs, m) end end table.sort(hs, function(x, y) if x.Name ~= y.Name then return #x.Name == #y.Name and x.Name < y.Name or #x.Name < #y.Name end local u, v = x:GetAttribute("b16") or 0, y:GetAttribute("b16") or 0 return u < v end) for _, h in hs do local w for _, p in h:GetChildren() do if p.Name:match("__web$") then w = p end end
		if w then n += 1 local off = few and n % 4 ~= 0 for _, p in h:GetChildren() do local k = p:IsA("MeshPart") and p:GetAttribute("mat") if k == "web" or k == "net" or k == "rope" then p.Transparency = off and 1 or 0 p.CastShadow = not off and k ~= "net" end end end end
	for _, p in S.G:GetDescendants() do if p.Name:match("^railing__") then p.Transparency = few and 0 or 1 p.CastShadow = few == true end end -- the railing stands there only by day
	return n
end
-- things people left outside, for the flat street by day
function S.dayThings()
	local m = S.clear("DayThings") local function put(k, x, z, ry, y, rx, rz) return K.put(k, CF(x * H, y or PV, z * H) * ANG(0, rad(ry or 0), 0) * ANG(rad(rx or 0), 0, rad(rz or 0)), m, nil, nil, true) end
	put("mailbox", -2.85, 37.2, 90) put("bikeB", 3.55, 36.4, 4) put("bikeA", -3.5, 33.2, -6) put("binC", 3.76, 30.6) put("binA", -3.74, 44.6, 90) put("bench", 3.35, 43.2, -90) put("laundry", -3.45, 26.4, 0, 12.5) put("laundry", 3.45, 22.6, 0, 13.5) put("gnome1", -3.05, 39.95, 60) put("gnome0", -3.12, 40.3, 85)
	return m
end
-- the town clock stands upright below the street; its bell and hands are loose
function S.tower(W, cf) local o = W:FindFirstChild("Tower") if o then o:Destroy() end local G = Instance.new("Model") G.Name = "Tower" G.Parent = W G:SetAttribute("at", cf) K.put("tower", cf, G).Name = "Body" K.put("bell", cf * CF(0, 37.0, 0), G).Name = "Bell"
	for i = 0, 3 do K.put("hourhand", cf, G, nil, nil, false).Name = "Hour" .. i K.put("minhand", cf, G, nil, nil, false).Name = "Minute" .. i end local p = Instance.new("Part") p.Name = "BellLight" p.Anchored = true p.Transparency = 1 p.CanCollide = false p.CanQuery = false p.CanTouch = false p.CastShadow = false p.Size = V3(.2, .2, .2) p.CFrame = cf * CF(0, 31.4, 0) p.Parent = G K.point(p, S.WARM, 2.2, 18) return G end
-- the small town in the giant's hands (far views); stands far away from the street, see Stage16 T.far
function S.mini(at) local o = workspace:FindFirstChild("FarTown") if o then o:Destroy() end local G = Instance.new("Model") G.Name = "FarTown" G:SetAttribute("at", at) G.Parent = workspace K.put("mini", at, G).Name = "Town" for _, s in {"L", "R"} do K.put("bighand", at, G).Name = "Hand" .. s for i = 1, 16 do K.put("aseg", at, G).Name = "Arm" .. s .. i end end for i = 1, 12 do K.put("aseg", at, G).Name = "Stem" .. i end return G end
-- sea, harbor and hills stay upright when the street tips
function S.world()
	local W = S.clear("World16") S.W = W local r = Random.new(7) for i = -1, 1 do for j = -1, 0 do K.put("sea", CF(i * 1400, -31, -160 - 690 + j * 1400 + 700), W, nil, nil, false).Name = "sea" end end
	K.put("bank", CF(0, 0, 0), W, nil, nil, false) K.put("ground", CF(), W, nil, nil, true) K.put("land", CF(0, -31, 0), W, nil, nil, false) K.put("quay", CF(0, -30.4, -178), W, nil, nil, false) K.put("lighthouse", CF(-128, -5, -300), W, nil, nil, false)
	local tint = {P.cream, P.sand, P.terra, P.teal, P.sage, P.blue, P.rust}
	local function y(z) return -1.6 - 30 * (math.clamp(-z, 1, 175) / 175) ^ .9 end
	S.far = {} for i = 0, 6 do for j = 0, 8 do local x = (j - 4) * 27 + r:NextNumber(-6, 6) + (i % 2) * 12 local z = -30 - i * 21 + r:NextNumber(-4, 4) local free = true for _, o in S.far or {} do if (o - V3(x, 0, z)).Magnitude < 19 then free = false end end if free and not (i < 1 and math.abs(x) < 34) then table.insert(S.far, V3(x, 0, z)) local k, a, t = r:NextInteger(0, 2), r:NextNumber(-30, 30), r:NextInteger(1, 7) if (V3(x, 0, z) - S.TOWER).Magnitude > 17 then K.put("far" .. k, CF(x, y(z) + .6, z) * ANG(0, rad(a), 0), W, {wall = tint[t]}, nil, false) end end end end
		S.tower(W, CF(S.TOWER + V3(0, y(S.TOWER.Z), 0)))
	for i = 1, 16 do local a = r:NextNumber(0, 1) local x = -105 - a * 60 + r:NextNumber(-8, 8) local free = true for _, o in S.far do if (o - V3(x, 0, -205 - i * 9)).Magnitude < 19 then free = false end end if free then table.insert(S.far, V3(x, 0, -205 - i * 9)) K.put("far" .. i % 3, CF(x, -26 + 9 * a, -205 - i * 9), W, {wall = tint[1 + i % 7]}, nil, false) end end
	for i, q in {{-40, -214, 20}, {14, -232, -35}, {52, -206, 70}, {-8, -262, 10}, {80, -250, -60}, {30, -300, 120}, {-62, -250, 95}} do local b = K.put("boat", CF(q[1], -31, q[2]) * ANG(0, rad(q[3]), 0), W, nil, nil, false) b.Name = "Boat" .. i end
	-- small lights along the quay and their streaks on the water
	for i = -8, 8 do local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.CastShadow = false p.Material = Enum.Material.Neon p.Color = C3(214, 120, 48) p.Size = V3(.9, 1.1, .9) p.CFrame = CF(i * 9 + 2, -25.4, -174) p.Name = "QuayLight" p.Parent = W end
	return W
end
function S.count() local p, l, t = 0, 0, 0 for _, x in workspace:GetDescendants() do if x:IsA("BasePart") then p += 1 local q = K.D.M[x.Name] or x.Name == "glow" and K.D.M["A__glow"] if q then t += q[6] end elseif x:IsA("Light") then l += 1 end end return string.format("%d parts, %d lights, %d triangles, %d houses", p, l, t, #(S.houses or {})) end
return S