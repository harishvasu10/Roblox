-- The Locker Man. LM.build() makes him once, LM.pose(root, p) puts every bone where it belongs, LM.POSES has ready poses.
-- root = the floor under him, he looks along -Z. Every number is in studs or degrees. His own left hand is at -X.
local LM = {} local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB
local rad, sin, cos, abs = math.rad, math.sin, math.cos, math.abs
local MF = require(script.Parent:WaitForChild("LMManifest")) local B = "rbxasset://bubbleboy/lm" .. MF.ver .. "_" local TB = "rbxasset://bubbleboy/lm" .. MF.tex .. "_"
local A = game:GetService("AssetService")
LM.tex = MF.tex local UP = {upper = 4.3, fore = 4.3, thigh = 3.7, shin = 3.7, f1 = 1.05, f2 = .95, neck = .95} LM.LEN = UP
local KN = {V3(-.60, -1.00, 0), V3(-.21, -1.12, 0), V3(.21, -1.12, 0), V3(.60, -1.00, 0), V3(.62, -.42, -.10)}
local SH, HP, SOLE = V3(1.95, 2.58, 0), V3(.95, -3.62, .05), .62
local DOOR, LEAF = CF(1.28, 0, -1.04), CF(-1.28, 0, -1.04)
local HID = CF(0, -600, 0)
LM.SCALE = 1.7 -- one number for his whole size. 1 = 15 studs standing (our hero is 5)
LM.HEADDOOR = false -- the owner does not want the rusted door beside his face (24 Dec 2026)
local black = {black = true}
local cache = {}
local function images(mat) if cache[mat] then return cache[mat] end local t = {} for k, n in {Color = "c", Normal = "n", Roughness = "r", Metalness = "m"} do t[k .. "MapContent"] = Content.fromObject(A:CreateEditableImageAsync(Content.fromUri(TB .. mat .. "_" .. n .. ".png"))) end cache[mat] = t return t end
function LM.skin(p, mat) for _, o in p:GetChildren() do if o:IsA("SurfaceAppearance") then o:Destroy() end end local s = Instance.new("SurfaceAppearance") for k, v in images(mat) do s[k] = v end s.Parent = p end
local M -- the model
local bones = {} -- bone name -> list of {part, offset}
local proto = {}
local function piece(n, bone, parent)
	local q = MF[n] local p = proto[n] if p then p = p:Clone() else
		p = A:CreateMeshPartAsync(Content.fromUri(B .. n .. ".mesh"), {CollisionFidelity = Enum.CollisionFidelity.Box}) p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.Size = q[1] * LM.SCALE p.Name = n p.Color = C3(255, 255, 255) p.Material = Enum.Material.SmoothPlastic
		if q[3] == "black" then p.Color = C3(0, 0, 0) p.Material = Enum.Material.Neon p.CastShadow = false elseif q[3] == "dial" then p.Material = Enum.Material.Plaster p.TextureID = "rbxasset://bubbleboy/lm_dial_5.png" else p.TextureID = TB .. q[3] .. "_c.png" if LM.live then LM.skin(p, q[3]) end end
		proto[n] = p p = p:Clone() end
	p.Parent = parent or M if bone then bones[bone] = bones[bone] or {} table.insert(bones[bone], {p, CF(q[2]), p.Size}) end return p, CF(q[2])
end
local chains, links, locks, faces, eyes, ghosts = {}, {}, {}, {}, {}, {} local blink = {}   -- blink: thin black plates beside each eye, so no eye shows from the side
-- chains: bone, where on it, length, padlock, then what happens to the end: "hang" (falls straight, lies on the floor if it is long) or {bone, point} (hangs between two points)
local CH = {
	{"chest", V3(1.35, 3.42, -.95), 3.3, true}, {"chest", V3(-1.42, 3.36, -1.02), 4.6, true}, {"chest", V3(1.76, 2.2, -.82), 6.3, true}, {"chest", V3(-1.78, 2.1, -.70), 5.4, true}, {"chest", V3(1.80, 1.6, .5), 9.5, false, V3(.6, 0, -.5)}, {"chest", V3(-1.80, 1.2, .3), 10.5, false, V3(-.9, 0, -.55)},
	{"upR", V3(.28, -.7, -.26), 1.7, true}, {"upL", V3(-.28, -.6, -.26), 2.1, true}, {"chest", V3(.9, 3.55, -.3), 0, false, nil, {"chest", V3(1.9, 1.9, -.75), 3.0}}, {"chest", V3(-.8, 3.55, -.3), 0, false, nil, {"chest", V3(-1.9, 2.0, -.72), 3.4}},
	{"chest", V3(.75, -3.35, -.5), 3.6, true}, {"chest", V3(-.7, -3.35, -.35), 9.0, false, V3(-.5, 0, -.8)}, {"neck2", V3(.30, -.4, .1), 1.5, true}, {"neck3", V3(-.31, -.5, .0), 1.9, true}, {"chest", V3(0, -3.45, .3), 5.5, false, V3(.2, 0, .9)}}
local STEP = .232
local bulge, folded = {}, false
local GROUP = {head = "head", jaw = "head", neck1 = "head", neck2 = "head", neck3 = "head", neck4 = "head", shoulders = "R", hips = "RL"}
for _, s in {"R", "L"} do for _, b in {"up", "fo", "pa"} do GROUP[b .. s] = s end for f = 1, 5 do for j = 1, 3 do GROUP["f" .. s .. f .. j] = s end end for _, b in {"th", "sh", "ft"} do GROUP[b .. s] = s .. "L" end end
function LM.build(parent, live)
	LM.live = live local old = parent:FindFirstChild("LockerMan") if old then old:Destroy() end M = Instance.new("Model") M.Name = "LockerMan" bones, proto, links, locks, faces, eyes, ghosts, chains = {}, {}, {}, {}, {}, {}, {}, {} blink = {}
	for _, n in {"body", "edge", "liner"} do piece(n, "chest") end piece("shoulders", "shoulders") piece("hips", "hips") bulge = {}
	for lv = 0, 3 do bulge[lv] = {} for _, n in {"door", "dooredge", "slot"} do bulge[lv][#bulge[lv] + 1] = piece(lv == 0 and n or n .. lv, "door") end end for _, n in {"leaf", "leafedge"} do piece(n, "leaf") end piece("dial", "dial")
	for k = 0, 5 do local p = piece("dialface", "dial") p.TextureID = "rbxasset://bubbleboy/lm_dial_" .. k .. ".png" p.Name = "Dial" .. k faces[k] = p end
	for i = 1, 4 do piece("neck" .. (i - 1) % 3, "neck" .. i) end
	for _, n in {"skull", "skulledge", "teethU", "skullin"} do piece(n, "head") end for _, n in {"jaw", "jawedge", "teethL", "jawin"} do piece(n, "jaw") end if LM.HEADDOOR then for _, n in {"flap", "flapedge"} do piece(n, "flap") end end
	for _, s in {"R", "L"} do piece("upper", "up" .. s) piece("fore", "fo" .. s) piece("palm" .. s, "pa" .. s) piece("thigh", "th" .. s) piece("shin", "sh" .. s) piece("foot", "ft" .. s) piece("toes", "ft" .. s) for f = 1, 5 do for j = 1, 3 do piece("f" .. j, "f" .. s .. f .. j) end end end
	for i = 1, 2 do local e = Instance.new("Part") e.Name = "Eye" e.Shape = Enum.PartType.Ball e.Anchored = true e.CanCollide = false e.CanQuery = false e.CastShadow = false e.Material = Enum.Material.Neon e.Color = C3(255, 255, 255) e.Size = V3(.075, .075, .075) * LM.SCALE e.Parent = M eyes[i] = e
		for _, s in {-1, 1} do local b = Instance.new("Part") b.Name = "Blinker" b.Anchored = true b.CanCollide = false b.CanQuery = false b.CastShadow = false b.Material = Enum.Material.Neon b.Color = C3(0, 0, 0) b.Size = V3(.02, .18, .30) * LM.SCALE b.Parent = M blink[#blink + 1] = {b, i, CF(V3(s * .075, 0, .10) * LM.SCALE)} end end
	for i = 1, 11 do local p, o = piece("arm" .. i % 3) ghosts[i] = {p, o.Position, p.Size} end
	for i, c in CH do local L = c[6] and c[6][3] or c[3] local l = {} for k = 1, math.floor(L / STEP) do l[k] = {piece("link")} end chains[i] = {c = c, l = l, lock = c[4] and {{piece("lock")}, {piece("lockhole")}, {piece("shackle")}} or nil} end
	M.Parent = parent return M
end
local function aim(S, E, ref) -- bone hangs from S to E, its front (-Z) looks towards ref
	local y = (S - E).Unit local z = -(ref - y * ref:Dot(y)) z = z.Magnitude > 1e-3 and z.Unit or V3(0, 0, 1) return CFrame.fromMatrix(S, y:Cross(z), y, z) end
local function ik(S, W, pole, a, b) -- where the elbow goes. If the hand is too far away the arm is stretched out and the hand comes closer
	local d = W - S local L = d.Magnitude local n = d.Unit if L > (a + b) * .995 then L = (a + b) * .995 W = S + n * L end if L < abs(a - b) + .3 then L = abs(a - b) + .3 W = S + n * L end
	local x = (a * a - b * b + L * L) / (2 * L) local h = math.sqrt(math.max(0, a * a - x * x)) local q = pole - n * pole:Dot(n) return S + n * x + q.Unit * h, W end
LM.F = {}
local function tipOf(H, i, q, base, splay, s) local k = KN[i] local c = H * CF(k.X * s, k.Y, k.Z) * ANG(0, 0, rad(splay)) * ANG(rad(base), 0, 0) local c2 = c * CF(0, -UP.f1, 0) * ANG(rad(q[1]), 0, 0) local c3 = c2 * CF(0, -UP.f2, 0) * ANG(rad(q[2]), 0, 0) return c, c2, c3 end
local function low(c, c2, c3) local y = math.min(c2.Position.Y - .142, c3.Position.Y - .14) for _, t in {.35, .6, .85, 1} do local r = .125 * (1 - t) ^ .72 y = math.min(y, (c3 * CF(0, -1.75 * sin(t * 1.02) / .852, -.735 * (1 - cos(t * 1.5)) / .929)).Position.Y - r) end return y end
-- one hand. h = {cf = wrist, curl = {joint 2, joint 3}, base = degrees, floor = true: every claw finds the floor by itself, splay = 0..1}
local function hand(s, sg, H, h, F, y0)
	for i = 1, 5 do
		local c = h.fing and h.fing[i] or h.curl or {30, 30} local sp = (i == 5 and 58 or KN[i].X * 34) * (h.splay or 1) * sg local base = h.fing and h.fing[i][3] or h.base or 10
		local want = base if h.floor or low(tipOf(H, i, c, base, sp, sg)) < y0 + .015 then local fl, last = y0 + .015, nil -- turn the finger down from above until the claw just touches the floor
			for g = -100, 90, 5 do local y = low(tipOf(H, i, c, g, sp, sg)) - fl if last and y < 0 then local p, q = last, g for _ = 1, 14 do local m = (p + q) / 2 if low(tipOf(H, i, c, m, sp, sg)) >= fl then p = m else q = m end end base = p break end if y >= 0 then last = g end end if type(h.floor) == "number" then local m, b0 = want + (base - want) * h.floor, base for g = 1, 24 do local x = b0 + (m - b0) * g / 24 if low(tipOf(H, i, c, x, sp, sg)) < fl - .004 then break end base = x end end end
		local a, b, d = tipOf(H, i, c, base, sp, sg) F["f" .. s .. i .. 1], F["f" .. s .. i .. 2], F["f" .. s .. i .. 3] = a, b, d
	end
end
local function deg(t) t = t or {} return ANG(0, rad(t[2] or 0), 0) * ANG(rad(t[1] or 0), 0, 0) * ANG(0, 0, rad(t[3] or 0)) end
--[[ p: chest = CFrame from the floor point (middle of the locker), neck = {4 x {pitch, yaw, roll}}, head = {pitch, yaw, roll} measured from the root, jaw, flap, door, leaf = degrees open,
	R, L = hand: at = wrist from the root, look = direction the hand points, palm = where the palm looks, pole = where the elbow goes; footR, footL = {at, yaw}, kneeR, kneeL; dial = 0..5; ghosts = true; t = seconds for swinging chains ]]
-- how far a part would sink under height fl (0 = it does not touch), with a hair of air under it
function LM.sink(c, s, fl) local h = (abs(c.RightVector.Y) * s.X + abs(c.UpVector.Y) * s.Y + abs(c.LookVector.Y) * s.Z) / 2 return math.max(0, fl + .012 - (c.Position.Y - h)) end
function LM.pose(root, p)
	local FL = root.Position.Y local function lay(l, c) local d = LM.sink(c, l[1].Size, FL) l[1].CFrame = d > 0 and c + V3(0, d, 0) or c end
	local air = p.air or 0 root = root * CF(0, air, 0) local K = LM.SCALE local ri = root:Inverse() local function big(c) local r = ri * c return root * (CF(r.Position * K) * r.Rotation) end
	local F = LM.F table.clear(F) local t, y0 = p.t or 0, root.Position.Y - air / K local ch = root * p.chest F.chest = ch F.shoulders = ch F.hips = ch
	F.door = ch * DOOR * ANG(0, rad(-(p.door or 0)), 0) F.leaf = ch * LEAF * ANG(0, rad(p.leaf or 0), 0) * ANG(0, 0, rad(180)) F.dial = F.door * CF(-.83, .72, -.03)
	local n = ch * CF(0, 3.45, .15) * ANG(rad(180), 0, 0) * ANG(0, rad(180), 0) for i = 1, 4 do n = n * deg(p.neck and p.neck[i]) F["neck" .. i] = n n = n * CF(0, -UP.neck, 0) end
	local hd = CF(n.Position) * root.Rotation * deg(p.head) F.head = hd * CF(0, -.80, -.50) F.jaw = F.head * ANG(rad(-(p.jaw or 20)), 0, 0) F.flap = F.head * CF(-1.40, .22, -2.30) * ANG(0, rad(-(p.flap or 25)), 0) * ANG(0, 0, rad(p.flapDrop or 0))
	for s, sg in {R = 1, L = -1} do
		local h = p[s] local S = ch * V3(SH.X * sg, SH.Y, SH.Z) local E, W = ik(S, root * h.at, root:VectorToWorldSpace(h.pole), UP.upper, UP.fore) local pl = root:VectorToWorldSpace(h.pole)
		F["up" .. s] = aim(S, E, pl) F["fo" .. s] = aim(E, W, -pl) local H = aim(W, W + root:VectorToWorldSpace(h.look).Unit, root:VectorToWorldSpace(h.palm)) F["pa" .. s] = H hand(s, sg, H, h, F, y0)
		local f = p["foot" .. s] local K, T = ik(ch * V3(HP.X * sg, HP.Y, HP.Z), root * (f.at + V3(0, SOLE, 0)), root:VectorToWorldSpace(p["knee" .. s]), UP.thigh, UP.shin) local kp = root:VectorToWorldSpace(p["knee" .. s])
		F["th" .. s] = aim(ch * V3(HP.X * sg, HP.Y, HP.Z), K, kp) F["sh" .. s] = aim(K, T, -kp) F["ft" .. s] = CF(T) * root.Rotation * ANG(0, rad(f.yaw or 0), 0) end
	-- fold: every limb can shrink into the black gap (0 = out, 1 = inside)
	local fo = p.fold local G = ch * V3(-.95, -.2, -.5) if fo then for b, g in GROUP do local f = fo[g] or 0 if f > 0 and F[b] then F[b] = CF(F[b].Position:Lerp(G, f)) * F[b].Rotation end end end
	for b, l in bones do local c = F[b] local f = fo and GROUP[b] and fo[GROUP[b]] or 0 for _, q in l do if f >= .97 then q[1].CFrame = HID elseif f > 0 then q[1].Size = q[3] * (1 - f) q[1].CFrame = big(c * CF(q[2].Position * (1 - f))) else if folded then q[1].Size = q[3] end q[1].CFrame = big(c * q[2]) end end end folded = fo ~= nil
	for lv = 0, 3 do local on = lv == (p.bulge or 0) for _, b in bulge[lv] do b.Transparency = on and 0 or 1 b.CastShadow = on end end
	local dv = p.dial or 5 if dv == 5 and LM.rest then dv = LM.rest end for k = 0, 5 do local on = k == dv faces[k].Transparency = on and 0 or 1 end
	for i = 1, 2 do local f = fo and fo.head or 0 eyes[i].CFrame = f > .5 and HID or big(F.head * CF(V3((i - 1.5) * .62, p.eye or .07, -.36) * (1 - f))) end for _, q in blink do q[1].CFrame = eyes[q[2]].CFrame * q[3] end
	for i, g in ghosts do if p.ghosts == false or (p.leaf or 0) < 30 then g[1].CFrame = HID else local row = (i - 1) local a = sin(t * 2.3 + i * 1.7) local k = math.clamp(((p.leaf or 0) - 30) / 90, .25, 1) * (p.reach or 1) * (1 + .03 * a) g[1].Size = g[3] * k g[1].CFrame = big(ch * CF(-.84, 2.45 - row * .49, -.45) * ANG(0, rad((i % 3 == 0 and 22 or i % 3 == 1 and 34 or 12) + 5 * sin(i * 1.9) + 4 * a), 0) * CF(0, 0, 1) * ANG(rad(6 * sin(i * 3.1) + 3 * a), 0, rad(90 + 60 * sin(i * 2.7))) * CF(g[2] * k)) end end
	-- chains
	for i, C in chains do local c = C.c local gone = fo and GROUP[c[1]] and (fo[GROUP[c[1]]] or 0) > .6 if gone then for _, l in C.l do l[1].CFrame = HID end if C.lock then for _, l in C.lock do l[1].CFrame = HID end end continue end local P = F[c[1]] * c[2] local pts, N = {P}, #C.l
		if c[6] then local Q = F[c[6][1]] * c[6][2] local L = N * STEP local D = (Q - P).Magnitude local sag = math.sqrt(math.max(0, (L - D) * D * 3 / 8)) local fine, acc = {}, {0} for k = 0, 60 do local u = k / 60 fine[k + 1] = P:Lerp(Q, u) - V3(0, 4 * sag * u * (1 - u), 0) + ch.LookVector * .25 * sin(u * 3.14) if k > 0 then acc[k + 1] = acc[k] + (fine[k + 1] - fine[k]).Magnitude end end
			local j = 1 for k = 1, N do local w = acc[61] * k / N while j < 60 and acc[j + 1] < w do j += 1 end pts[k + 1] = fine[j]:Lerp(fine[j + 1], (w - acc[j]) / math.max(1e-4, acc[j + 1] - acc[j])) end
		else local sw = (p.swing or 1) * .035 local dir = c[5] and root:VectorToWorldSpace(c[5]).Unit or V3(0, 0, 0) local q, ang = P, 0
			for k = 1, N do local s1, s2 = sw * sin(t * 2.1 + i * 1.3 - k * .06), sw * cos(t * 1.7 + i * 2.1 - k * .05) local nx = q + V3(s1, -1, s2).Unit * STEP if nx.Y < y0 + .06 then local r = 1.1 * sin(k * .21 + i) local g = dir.Magnitude > 0 and dir or V3(sin(i * 2), 0, cos(i * 2)) local gd = V3(g.X * cos(r) - g.Z * sin(r), 0, g.X * sin(r) + g.Z * cos(r)) nx = V3(q.X, math.max(y0 + .06, q.Y - STEP * .9), q.Z) nx = nx + gd * math.sqrt(math.max(0, STEP * STEP - (q.Y - nx.Y) ^ 2)) end q = nx pts[k + 1] = q end end
		for k, l in C.l do local a, b = pts[k], pts[k + 1] local d = (a - b).Unit local x = abs(d.Y) > .9 and V3(1, 0, 0) or V3(0, 1, 0) x = (x - d * x:Dot(d)).Unit lay(l, big(CFrame.fromMatrix((a + b) / 2, x, d) * ANG(0, k % 2 * 1.45 + .35 + (abs(d.Y) < .3 and .35 or 0), 0) * l[2])) end
		if C.lock then local e = pts[N + 1] local c0 = CF(e + V3(0, .03, 0)) * CF(0, 0, 0) * ANG(rad(4 * sin(t * 2 + i)), 0, rad(6 * sin(t * 1.6 + i))) local lie = math.acos(math.clamp((e.Y - y0 - .15) / .80, 0, 1)) c0 = CF(c0.Position.X, math.max(c0.Position.Y, y0 + .17), c0.Position.Z) * root.Rotation * ANG(0, rad(25 * sin(i * 2.2)), 0) * ANG(lie, 0, 0) * c0.Rotation local up = 0 for _, l in C.lock do up = math.max(up, LM.sink(big(c0 * l[2]), l[1].Size, FL)) end for _, l in C.lock do l[1].CFrame = big(c0 * l[2]) + V3(0, up, 0) end end
	end
	-- for checks: height of every claw tip and sole over the floor, in studs
	LM.INFO = {} for _, s in {"R", "L"} do for f = 1, 5 do LM.INFO[#LM.INFO + 1] = string.format("%s%d %.2f", s, f, (low(F["f" .. s .. f .. 1], F["f" .. s .. f .. 2], F["f" .. s .. f .. 3]) - y0) * K) end LM.INFO[#LM.INFO + 1] = string.format("foot%s %.2f", s, (F["ft" .. s].Position.Y - SOLE - y0) * K) end
	for k, c in F do F[k] = big(c) end return F
end
local P = {} LM.POSES = P
P.crawl = {chest = CF(0, 6.15, .6) * ANG(rad(-4), rad(8), rad(7)), neck = {{8, 0, 6}, {10, 0, 8}, {6, 0, 8}, {4, 0, 4}}, head = {-3, 24, 19}, jaw = 34, flap = 28, flapDrop = 24, door = 10, leaf = 138, dial = 5,
	R = {at = V3(3.6, 2.45, -4.0), look = V3(.18, -.72, -.62), palm = V3(-.05, -.62, .75), pole = V3(1, .75, .1), floor = true, curl = {38, 34}, splay = 1.25}, L = {at = V3(-3.8, 2.35, -3.5), look = V3(-.2, -.72, -.62), palm = V3(.05, -.62, .75), pole = V3(-1, .75, .2), floor = true, curl = {40, 34}, splay = 1.25},
	footR = {at = V3(3.6, 0, 4.4), yaw = -30}, footL = {at = V3(-3.9, 0, 4.0), yaw = 30}, kneeR = V3(.75, 1, .1), kneeL = V3(-.75, 1, .1)}
P.stand = {eye = .22, chest = CF(0, 9.55, .2) * ANG(rad(-5), rad(8), rad(6)), neck = {{12, 0, 6}, {24, 0, 10}, {26, 0, 10}, {24, 0, 6}}, head = {-10, 30, 14}, jaw = 30, flap = 28, flapDrop = 20, door = 9, leaf = 138, dial = 5,
	R = {at = V3(3.7, 5.3, -1.2), look = V3(.12, -1, -.12), palm = V3(-.75, 0, -.5), pole = V3(1, .15, .55), curl = {24, 26}, base = 6, splay = .8}, L = {at = V3(-4.5, 4.9, -1.9), look = V3(-.12, -1, -.2), palm = V3(.75, 0, -.5), pole = V3(-1, .1, .5), curl = {22, 24}, base = 8, splay = .8},
	footR = {at = V3(1.7, 0, .5), yaw = -16}, footL = {at = V3(-1.8, 0, -.4), yaw = 18}, kneeR = V3(.45, 0, -1), kneeL = V3(-.45, 0, -1)}
-- blend two poses: numbers, points and turns, also inside the hands
local function mix(a, b, k) local ta, tb = typeof(a), typeof(b) if ta == "boolean" then a = a and 1 or 0 ta = "number" end if tb == "boolean" then b = b and 1 or 0 tb = "number" end if a == nil then return b end if b == nil then return a end if ta ~= tb then return k < .5 and a or b end
	if ta == "number" then return a + (b - a) * k elseif ta == "Vector3" or ta == "CFrame" then return a:Lerp(b, k) elseif ta == "table" then local q = {} for i, v in a do q[i] = mix(v, b[i], k) end for i, v in b do if a[i] == nil then q[i] = v end end return q end return a end
local HANDKEYS = {curl = {30, 30}, base = 10, splay = 1, floor = 0}
function LM.mix(a, b, k) if k <= 0 then return table.clone(a) elseif k >= 1 then return table.clone(b) end local A2, B2 = table.clone(a), table.clone(b) for _, s in {"R", "L"} do for _, q in {A2, B2} do q[s] = table.clone(q[s]) for n, v in HANDKEYS do if q[s][n] == nil then q[s][n] = v end end end if (A2[s].fing == nil) ~= (B2[s].fing == nil) then for _, q in {A2, B2} do if not q[s].fing then local f = {} for i = 1, 5 do f[i] = {q[s].curl[1], q[s].curl[2], q[s].base} end q[s].fing = f end end end end
	for n, v in {eye = .07, swing = 1, reach = 1, air = 0, bulge = 0, leaf = 0, door = 0, jaw = 20} do if A2[n] == nil then A2[n] = v end if B2[n] == nil then B2[n] = v end end if (A2.fold == nil) ~= (B2.fold == nil) then local z = {head = 0, R = 0, L = 0, RL = 0, LL = 0} A2.fold = A2.fold or z B2.fold = B2.fold or z end
	local q = mix(A2, B2, k) q.dial = k < .5 and a.dial or b.dial q.bulge = math.round(q.bulge) return q end
local function with(b, o) local q = table.clone(b) for k, v in o do q[k] = v end return q end LM.with = with
P.clap_open = with(P.stand, {head = {-6, 8, 9}, jaw = 42, chest = CF(0, 9.4, .4) * ANG(rad(-8), 0, 0), R = {at = V3(3.7, 5.9, -5.4), look = V3(.12, .92, -.38), palm = V3(-1, 0, -.75), pole = V3(1, -.5, .3), curl = {16, 22}, base = -8, splay = 1}, L = {at = V3(-3.7, 5.9, -5.4), look = V3(-.12, .92, -.38), palm = V3(1, 0, -.75), pole = V3(-1, -.5, .3), curl = {16, 22}, base = -8, splay = 1}})
P.clap_shut = with(P.clap_open, {R = {at = V3(.44, 6.7, -5.4), look = V3(0, .8, -.6), palm = V3(-1, 0, 0), pole = V3(1, -.6, .1), curl = {5, 3}, base = -14, splay = .8}, L = {at = V3(-.44, 6.7, -5.4), look = V3(0, .8, -.6), palm = V3(1, 0, 0), pole = V3(-1, -.6, .1), curl = {5, 3}, base = -14, splay = .8}})
P.lean = with(P.crawl, {chest = CF(0, 5.7, 1.4) * ANG(rad(-34), 0, rad(4)), neck = {{20, 0, 0}, {16, 0, 0}, {10, 0, 0}, {6, 0, 0}}, head = {-14, 0, 12}, jaw = 22})
P.laugh = with(P.stand, {neck = {{6, 0, 0}, {4, 0, 0}, {-2, 0, 0}, {-8, 0, 0}}, head = {24, 0, 8}, jaw = 62, door = 26})
-- "his head opens sideways": the head tips right over, the jaw opens to the side
P.sideways = with(P.stand, {neck = {{10, 0, 10}, {14, 0, 18}, {14, 0, 22}, {10, 0, 20}}, head = {2, 8, 84}, jaw = 43, eye = -.12})
P.point = with(P.stand, {head = {-8, 6, 12}, jaw = 24, R = {at = V3(3.5, 10.4, -4.6), look = V3(.05, 1, -.25), palm = V3(-.35, .1, -1), pole = V3(1, -.7, .2), fing = {{62, 56, 34}, {6, 6, -4}, {60, 56, 36}, {62, 58, 38}, {50, 40, 20}}, splay = .5}})
P.sit = with(P.stand, {chest = CF(0, 4.45, 1.2) * ANG(rad(6), rad(4), rad(4)), neck = {{12, 0, 4}, {18, 0, 6}, {20, 0, 8}, {18, 0, 6}}, head = {-6, 14, 12}, jaw = 24, R = {at = V3(4.7, 2.5, -1.6), look = V3(.25, -.75, -.6), palm = V3(-.05, -.62, .75), pole = V3(1, .7, .4), floor = 1, curl = {38, 34}, splay = 1.2}, L = {at = V3(-4.7, 2.5, -1.4), look = V3(-.25, -.75, -.6), palm = V3(.05, -.62, .75), pole = V3(-1, .7, .4), floor = 1, curl = {38, 34}, splay = 1.2},
	footR = {at = V3(2.7, 0, -3.3), yaw = -22}, footL = {at = V3(-2.7, 0, -3.1), yaw = 22}, kneeR = V3(.7, 1, -.1), kneeL = V3(-.7, 1, -.1)})
P.crouch = with(P.stand, {chest = CF(0, 7.9, .6) * ANG(rad(-16), rad(4), rad(3)), jaw = 26, R = {at = V3(4.4, 4.9, 1.0), look = V3(.25, -1, .1), palm = V3(-.75, 0, -.5), pole = V3(1, .3, .6), curl = {30, 26}, base = 8, splay = 1}, L = {at = V3(-4.5, 4.9, 1.0), look = V3(-.25, -1, .1), palm = V3(.75, 0, -.5), pole = V3(-1, .3, .6), curl = {30, 26}, base = 8, splay = 1}})
P.knees = with(P.laugh, {chest = CF(0, 8.6, .8) * ANG(rad(-30), 0, 0), neck = {{16, 0, 0}, {12, 0, 0}, {10, 0, 0}, {6, 0, 0}}, head = {-6, 0, 6}, jaw = 14, door = 9, R = {at = V3(2.9, 4.5, -3.4), look = V3(-.1, -.95, .1), palm = V3(0, 0, 1), pole = V3(1, .3, .3), curl = {44, 40}, base = 26, splay = .8}, L = {at = V3(-2.9, 4.4, -3.6), look = V3(.1, -.95, .1), palm = V3(0, 0, 1), pole = V3(-1, .3, .3), curl = {44, 40}, base = 26, splay = .8}})
-- only the locker is left, standing on the floor
P.box = with(P.stand, {chest = CF(0, 3.27, 0), leaf = 0, door = 0, jaw = 4, fold = {head = 1, R = 1, L = 1, RL = 1, LL = 1}, swing = .2})
-- the loose number plate he tears off, and the bare dial under it is dial = -1
function LM.plate(par) local p = faces[5]:Clone() p.Transparency = 0 p.Name = "TornFive" p.Parent = par or M return p end
return LM
