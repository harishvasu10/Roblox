-- (*16*) Tilt: the parts of the street that Stage16 did not have yet. Called by TiltFilm right after Stage16.init(), street flat or tipped, it does not matter.
-- Gives T.side, T.frontdoor (= T.door), T.gate, T.tree, T.reset, and makes T.flower accept hide, at, beg, scream, squeeze. Meshes XO XHall XBack XP XKit XShelf XBranch XStalk go into content\tilt16\m (extra16.py), their list is Data16X.
return function(T)
	local P = script.Parent local V3, CF, ANG = Vector3.new, CFrame.new, CFrame.Angles local rad, sin = math.rad, math.sin local HID = CF(0, -900, 0) local H, PV = 5.6, .67
	-- a Stage16 that already has its own door, gate, window and flower poses keeps them (Studio PC's own version): then only T.reset and T.door are added here
	if T.MOCK or T.frontdoor then T.frontdoor = T.frontdoor or function() end T.door = T.frontdoor T.reset = T.reset or function() if T.side and not T.fresh then T.side(-1, false) T.side(1, false) end if not T.MOCK and not T.fresh then T.frontdoor(0) if T.gate then T.gate(0) end end end
		-- the mayor's branch (clip 10): a long branch on his tree, moves with the street
		if not T.MOCK and not T.tree then local K, S = require(P:WaitForChild("Kit16")), require(P:WaitForChild("Street16")) T.tilt(0) local o = S.G:FindFirstChild("MayorBranch") if o then o:Destroy() end local m = Instance.new("Model") m.Name = "MayorBranch" for n, q in require(P:WaitForChild("Data16X")) do if n:match("^XBranch__") then K.D.M[n] = q K.mesh(n, CF(), m) end end m.Parent = S.G K.flat(S.G) T.tree = V3(10.6, 15.0, 46) end
		-- T.notree = true in a clip: the mayor's tree is away in this picture (it stood between our boy and the flower in 1-3)
		do local S = not T.MOCK and require(P:WaitForChild("Street16")) local keep = {} local G0 = S and S.G for _, n in {"MayorTree", "MayorBranch"} do keep[n] = G0 and G0:FindFirstChild(n) end
			T.treeaway = function(yes) local l = shared.tilt16away or {} shared.tilt16away = l for n, m in keep do if m and yes and m.Parent then l[m] = m.Parent m.Parent = nil elseif m and not yes and l[m] then m.Parent = l[m] l[m] = nil end end end end return end
	local K, S, F = require(P:WaitForChild("Kit16")), require(P:WaitForChild("Street16")), require(P:WaitForChild("Flower16")) for n, q in require(P:WaitForChild("Data16X")) do K.D.M[n] = q end
	local kits = {} for n in K.D.M do local a, b = n:match("^(X.-)__(.+)$") if a then kits[a] = kits[a] or {} kits[a][b] = n end end
	T.tilt(0) local G = S.G local o = G:FindFirstChild("TiltExtra") if o then o:Destroy() end
	-- the stone front of our house gets one flat door sill, the wall of the pizza shop an open window; the old pieces wait in ReplicatedStorage.TiltOld
	local RS = game:GetService("ReplicatedStorage") local old = RS:FindFirstChild("TiltOld") or Instance.new("Folder") old.Name = "TiltOld" old.Parent = RS
	local OZ, PZ, GZ = 39.6 * H, 56 * H - 8.2, 39.1 * H local OW, PW = 15.0, 16.4 local HO, HP for _, m in G:GetChildren() do if m.Name:match("^OL%d+$") then HO = m elseif m.Name:match("^PL%d+$") then HP = m end end
	local function out(m, l) for _, n in l do local p = m and m:FindFirstChild(n) if p then p.Parent = old end end end out(HO, {"O__stone", "O__web", "O__steel", "O__bolts"}) out(HP, {"P__wall", "P__frame", "P__room", "P__curtain", "P__web", "P__steel", "P__bolts"}) K.flat(G)
	local X = Instance.new("Folder") X.Name = "TiltExtra" X.Parent = G
	-- own pieces: side = -1 left, 1 right, c = frame in the flat street
	local own = {} local function put(kit, side, c, tints, shadow) local m = Instance.new("Model") m.Name = kit local l = {} for b, n in kits[kit] do local p = K.mesh(n, c, m, tints and tints[b], shadow ~= false and b ~= "room" and b ~= "curtain" and b ~= "glow" and b ~= "bulb" and b ~= "frame") l[#l + 1] = {p, p.CFrame} end m.Parent = X own[kit] = {l = l, side = side} return m end
	local fO, fP = CF(-4.5 * H, PV, OZ + OW) * ANG(0, rad(90), 0), CF(-4.5 * H, PV, PZ + PW) * ANG(0, rad(90), 0)
	put("XO", -1, fO) put("XHall", -1, fO, {wall = Color3.fromRGB(236, 206, 160)}) put("XBack", -1, fO, {door = S.DOOR.green}) put("XP", -1, fP, {wall = S.P.cream}) put("XKit", -1, fP, {wall = Color3.fromRGB(238, 212, 172)}) put("XShelf", -1, fP) put("XBranch", 1, CF())
	for _, q in {{"XHall", 20, 1.5}, {"XKit", 22, 1.7}} do for _, p in own[q[1]].l do if p[1].Name:match("__bulb$") then local l = K.point(p[1], Color3.fromRGB(255, 196, 120), q[3], q[2], false) l.Name = "RoomLight" l.Enabled = true end end end
	T.tree = V3(10.6, 15.0, 46)
	-- which piece of the street stands on which side: houses by their name, the gate, the tree and the day things by their place
	local sides = {[-1] = {}, [1] = {}} local function add(m, s) for _, p in m:GetDescendants() do if p:IsA("BasePart") then table.insert(sides[s], p) end end end
	for _, m in G:GetChildren() do local s = m.Name:match("^[A-Z]([LR])%-?%d+$") if s then add(m, s == "L" and -1 or 1) elseif m.Name == "Gate" then add(m, -1) elseif m.Name == "MayorTree" then add(m, 1) end end
	-- door leaf (with iron, brass and its own back), gate leaf: they turn about their hinge
	local leaf, gate = {}, {} for _, n in {"O__door", "O__iron", "O__brass"} do local p = HO and HO:FindFirstChild(n) if p then leaf[#leaf + 1] = {p, p.CFrame} end end for _, q in own.XBack.l do leaf[#leaf + 1] = q end local g = G:FindFirstChild("Gate") local gi = g and g:FindFirstChild("gate__iron") if gi then gate[1] = {gi, gi.CFrame} end
	local hinge, ghinge = fO * CF(1.80, 0, -.74), CF(-4.5 * H, PV, GZ + 1.62) local off, dk, gk = {}, 0, 0 local tilt, light, flower = T.tilt, T.light, T.flower
	local Q, C = {}, {} local function mv(p, c) Q[#Q + 1] = p C[#C + 1] = c end local function flush() workspace:BulkMoveTo(Q, C, Enum.BulkMoveMode.FireCFrameChanged) table.clear(Q) table.clear(C) end
	local function parts() local R = T.R() local hl = off[-1] local w = R * hinge * ANG(0, rad(96 * dk), 0) * hinge:Inverse() for _, q in leaf do mv(q[1], hl and HID or w * q[2]) end w = R * ghinge * ANG(0, rad(-84 * gk), 0) * ghinge:Inverse() for _, q in gate do mv(q[1], hl and HID or w * q[2]) end end
	local function all() local R = T.R() for n, q in own do if n ~= "XBack" then local h = off[q.side] for _, p in q.l do mv(p[1], h and HID or R * p[2]) end end end parts()
		for s, l in sides do if off[s] then for _, p in l do mv(p, HID) end local d = workspace:FindFirstChild("DayThings") if d then for _, m in d:GetChildren() do for _, p in m:GetDescendants() do if p:IsA("BasePart") then local a = p:GetAttribute("flat") if not a then a = T.R():ToObjectSpace(p.CFrame) p:SetAttribute("flat", a) end if (a.Position.X > 0) == (s > 0) then mv(p, HID) end end end end end end end flush() end
	-- T.side(s, true) takes one side away: call T.tilt(angle) after it (TiltClips do). T.reset() at the start of every picture brings all back and closes the doors
	function T.side(s, v) off[s] = v or nil end function T.reset() off = {} dk, gk = 0, 0 end
	function T.tilt(a) tilt(a) all() end function T.frontdoor(k) dk = math.clamp(k, 0, 1) parts() flush() for _, p in own.XHall.l do for _, l in p[1]:GetDescendants() do if l.Name == "RoomLight" then l.Brightness = 1.5 * (.12 + .88 * dk * dk) end end end end T.door = T.frontdoor function T.gate(k) gk = math.clamp(k, 0, 1) parts() flush() end
	function T.light(n) light(n) for _, k in {"XHall", "XKit"} do for _, p in own[k].l do for _, l in p[1]:GetDescendants() do if l.Name == "RoomLight" then l.Enabled = n ~= "day" end end end end end
	-- the flower. hide: all of it away. at: world place of its throat, then no arms, a long stalk below. beg 0..1: petals half closed, head low, trembling. scream 0..1: wide open, tongue out, shaking. squeeze 0..1: both hands close harder, in waves
	put("XStalk", 0, CF()) local stalk = own.XStalk.l own.XStalk = nil for _, q in stalk do q[1].CFrame = HID end local gone = false
	local function away(f) local U = F.G if not U then return end for _, p in U:GetDescendants() do if p:IsA("BasePart") and (not f or f(p)) then mv(p, HID) end end end
	function T.flower(q) q = q or {} if q.hide then if not gone then gone = true away() for _, s in stalk do mv(s[1], HID) end flush() end return end gone = false
		local t = q.t or 0 if q.beg and q.beg > 0 then local b = q.beg q.up = (q.up or 4.85) - 1.6 * b q.shake = math.max(q.shake or 0, .22 * b) q.tongue = math.min(q.tongue or .55, .55 - .3 * b) end
		if q.scream and q.scream > 0 then local b = q.scream q.open = 1 q.shake = math.max(q.shake or 0, .9 * b) q.tongue = .55 + .35 * b + .08 * sin(t * 23) * b end
		if q.squeeze and q.squeeze > 0 then local b = q.squeeze q.gripAll = {math.clamp(.5 + .5 * b + .06 * sin(t * 9) * b, 0, 1), math.clamp(.5 + .5 * b + .06 * sin(t * 9 + 2) * b, 0, 1)} q.shake = math.max(q.shake or 0, .25 * b) end
		if q.at then local w = q.at * CF(0, -4.85, 0) q.frame = w F.pose(q) away(function(p) local n = p.Parent.Name return n == "trunk" or n:match("^arm") or n:match("^hand") or n:match("^finger") end) for _, s in stalk do mv(s[1], q.at * s[2]) end flush() else flower(q) for _, s in stalk do if s[1].CFrame ~= HID then s[1].CFrame = HID end end end end
	T.tilt(0)
end
