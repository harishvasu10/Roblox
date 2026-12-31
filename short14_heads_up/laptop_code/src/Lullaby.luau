-- Mr. Lullaby. ML.build(parent, live) makes him once, ML.pose(root, p) puts every bone where it belongs, ML.POSES has ready poses.
-- root = the floor under him, he looks along -Z, his own right hand is at +X. Studs and degrees. All numbers are for a body of 10 studs; ML.S makes him bigger (1.5 = 15 studs, three times the hero). ML.unit(root, worldpoint) turns a place in the world into these numbers.
-- p.hips = CFrame of the hips from the floor point. p.head = {at = middle of the head, r = {pitch, yaw, roll}}, both from the root.
-- p.R / p.L = arm: up = direction of the upper arm, at = wrist, pole = where the second elbow goes, look = where the hand points, palm = where the palm looks,
--   fing = {5 x {base, joint 2, joint 3}} or curl. space "root" = measured from the floor point, otherwise from the hips. bare = 1: the big sleeve slides up and shows the arm.
-- p.footR / p.footL = {at, yaw, pitch}, p.key = turn of the key in degrees (false = key is out), p.pull = studs the key is pulled out, p.jaw, p.eye, p.t = seconds for the swing.
local ML = {} local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB
local rad, sin, cos, abs = math.rad, math.sin, math.cos, math.abs
local MF, HG = require(script.Parent:WaitForChild("MLManifest")), require(script.Parent:WaitForChild("MLGown")) local B = "rbxasset://bubbleboy/"
local A = game:GetService("AssetService") local HID = CF(0, -600, 0)
local LEN = {upper = 1.5, fore1 = 1.5, fore2 = 1.5, thigh = 2.25, shin = 2.35, f1 = .50, f2 = .42, f3 = .40} ML.LEN = LEN
local KN = {V3(-.225, -.66, 0), V3(-.075, -.72, -.01), V3(.080, -.70, -.01), V3(.225, -.62, 0), V3(.20, -.22, -.06)} -- 1 = little finger ... 4 = first finger, 5 = thumb
local SH, HP, SOLE, NECK = V3(1.02, 3.28, .02), V3(.45, .10, 0), .42, V3(0, 3.82, -.14) local RINGS = 15
local PLATE = CF(0, 2.0, .53) * ANG(rad(-3), 0, 0) ML.PLATE = PLATE ML.S = 1.5
ML.TINT = {skirt = C3(186, 181, 180), bodice = C3(182, 177, 176), sleeve = C3(176, 171, 170), cap = C3(188, 182, 180), skinA = C3(136, 124, 114), skinB = C3(158, 146, 136), face = C3(226, 218, 206), key = C3(196, 172, 140), walnut = C3(205, 196, 190), relic = C3(196, 190, 182)}
local cache = {}
local function images(set) if cache[set] then return cache[set] end local t = {} for k, n in {Color = "c", Normal = "n", Roughness = "r", Metalness = "m"} do t[k .. "MapContent"] = Content.fromObject(A:CreateEditableImageAsync(Content.fromUri(B .. set .. "s_" .. n .. ".png"))) end cache[set] = t return t end
local proto = {}
-- one piece of mesh. Returns the part and its place in the bone
function ML.piece(n, parent)
	local q = MF[n] local p = proto[n]
	if not p then local set = ((q[3] == "steel" or q[3] == "brass" or q[3] == "wood") and MF.box[4] or q[4]):match("^ml%d+") .. "_" .. q[3]
		p = A:CreateMeshPartAsync(Content.fromUri(B .. q[4] .. ".mesh"), {CollisionFidelity = Enum.CollisionFidelity.Box}) p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.Size = q[1] p.Name = n p.Color = C3(255, 255, 255) p.Material = Enum.Material.SmoothPlastic p.DoubleSided = false
		if q[3] == "thread" then p.Color = C3(24, 21, 20) p.Material = Enum.Material.Fabric else p.TextureID = B .. set .. "_c.png" if ML.live then local s = Instance.new("SurfaceAppearance") for k, v in images(set) do s[k] = v end if ML.TINT[q[3]] then s.Color = ML.TINT[q[3]] end s.Parent = p end end
		proto[n] = p end
	p = p:Clone() p.Parent = parent return p, CF(q[2]) end
local M, bones, eyes local F = {} ML.F = F
local function put(n, bone, scale) local p, o = ML.piece(n, M) bones[bone] = bones[bone] or {} table.insert(bones[bone], {p, o, p.Size}) return p end
local function dot(n, s, col) local e = Instance.new("Part") e.Name = n e.Shape = Enum.PartType.Ball e.Anchored = true e.CanCollide = false e.CanQuery = false e.CastShadow = false e.Material = Enum.Material.Neon e.Color = col e.Size = V3(s, s, s) e.Parent = M return e end
function ML.build(parent, live)
	ML.live = live local o = parent:FindFirstChild("Lullaby") if o then o:Destroy() end M = Instance.new("Model") M.Name = "Lullaby" bones, proto, eyes = {}, {}, {}
	for _, n in {"trunk", "bodice", "bodicestitch", "plate"} do put(n, n == "plate" and "plate" or "hips") end for _, n in {"collar", "collarstitch"} do put(n, "collar") end
	for j = 0, #HG - 1 do put("panel" .. j, "panel" .. j) put("pstitch" .. j, "panel" .. j) end
	for i = 1, RINGS do put("neck" .. i % 3, "neck" .. i) end
	for _, n in {"skull", "teethU", "wire", "facestitch", "cap", "capstitch"} do put(n, "head") end put("jaw", "jaw") put("teethL", "jaw")
	for i = 0, 4 do put("tip" .. i, "tip" .. i) if i == 0 or i == 2 or i == 3 then put("tipstitch" .. i, "tip" .. i) end end put("knot", "tip5") put("key", "key")
	for _, s in {"R", "L"} do for _, n in {"upper", "fore1", "fore2", "thigh", "shin"} do put(n, n .. s) end put("sleeve1", "sl" .. s) put("s1stitch", "sl" .. s) put("sleeve2", "dr" .. s) put("s2stitch", "dr" .. s) put("palm" .. s, "palm" .. s) put("foot" .. s, "foot" .. s) for f = 1, 5 do for j = 1, 3 do put("f" .. j, "f" .. s .. f .. j) end end end
	for i = 1, 2 do eyes[i] = dot("Eye", .058, C3(255, 255, 255)) end M.Parent = parent ML.M = M return M
end
local function aim(S, E, ref) local y = (S - E).Unit local z = -(ref - y * ref:Dot(y)) z = z.Magnitude > 1e-3 and z.Unit or V3(0, 0, 1) return CFrame.fromMatrix(S, y:Cross(z), y, z) end ML.aim = aim
local function ik(S, W, pole, a, b) local d = W - S local L = d.Magnitude local n = d.Unit if L > (a + b) * .998 then L = (a + b) * .998 W = S + n * L end if L < abs(a - b) + .2 then L = abs(a - b) + .2 W = S + n * L end
	local x = (a * a - b * b + L * L) / (2 * L) local h = math.sqrt(math.max(0, a * a - x * x)) local q = pole - n * pole:Dot(n) return S + n * x + q.Unit * h, W end
local function deg(t) t = t or {} return ANG(0, rad(t[2] or 0), 0) * ANG(rad(t[1] or 0), 0, 0) * ANG(0, 0, rad(t[3] or 0)) end ML.deg = deg
local function bez(a, b, c, d, t) local s = 1 - t return a * (s * s * s) + b * (3 * s * s * t) + c * (3 * s * t * t) + d * (t * t * t) end
local function hand(s, sg, H, h) for i = 1, 5 do local q = h.fing and h.fing[i] or h.curl or {12, 26, 22} local k = KN[i] local sp = (i == 5 and 46 or k.X * 60 * (h.splay or 1)) * sg
	local c = H * CF(k.X * sg, k.Y, k.Z) * ANG(0, 0, rad(sp)) * ANG(rad(q[1]), 0, 0) F["f" .. s .. i .. 1] = c c = c * CF(0, -LEN.f1, 0) * ANG(rad(q[2]), 0, 0) F["f" .. s .. i .. 2] = c c = c * CF(0, -LEN.f2, 0) * ANG(rad(q[3]), 0, 0) F["f" .. s .. i .. 3] = c F["tip" .. s .. i] = c * CF(0, -.48, 0) end end
function ML.unit(root, w) return root:PointToObjectSpace(w) / ML.S end
function ML.pose(root, p)
	table.clear(F) local t = p.t or 0 root = root * CF(0, p.air or 0, 0) local hp = root * p.hips F.hips = hp F.plate = hp * PLATE F.collar = hp * CF(0, 3.85, -.12)
	F.key = not p.key and HID or F.plate * CF(0, 0, .02 + (p.pull or 0)) * ANG(0, 0, rad(p.key or 0)) if p.keyAt then F.key = p.keyAt end
	-- head and the long bent neck
	local hd = root * CF(p.head.at) * deg(p.head.r) F.head = hd local J = CF(0, -.14, .12) F.jaw = hd * J * ANG(rad(-(p.jaw or 0)), 0, 0) * J:Inverse()
	local a, d = hp * NECK, hd * V3(0, .02, .42) local L = (d - a).Magnitude local c1, c2 = p.neck and p.neck[1] or 1.5, p.neck and p.neck[2] or 1.3 local b = a + hp:VectorToWorldSpace(p.neck and p.neck[3] or V3(0, 1, 0)).Unit * c1 local c = d + hd:VectorToWorldSpace(p.neck and p.neck[4] or V3(0, .25, 1)).Unit * c2
	local fine, acc = {a}, {0} for k = 1, 60 do fine[k + 1] = bez(a, b, c, d, k / 60) acc[k + 1] = acc[k] + (fine[k + 1] - fine[k]).Magnitude end ML.neckLen = acc[61] local j, fr = 1, -hp.LookVector
	for i = 1, RINGS do local w = acc[61] * (i - .6) / RINGS while j < 60 and acc[j + 1] < w do j += 1 end local q = fine[j]:Lerp(fine[j + 1], (w - acc[j]) / math.max(1e-4, acc[j + 1] - acc[j])) local up = (fine[math.min(j + 2, 61)] - fine[math.max(j - 1, 1)]).Unit fr = (fr - up * fr:Dot(up)).Unit F["neck" .. i] = CFrame.fromMatrix(q, up:Cross(fr), up, fr) end
	-- the hanging tip of the cap
	do local q = hd * V3(-1.07, .68, 0) local sw = p.swing or 1 local out = hd:VectorToWorldSpace(V3(-1, 0, 0)) for i = 0, 5 do local dir = V3(0, -1, 0) + out * (.05 + .02 * i + (p.tipOut or 0)) + V3(sin(t * 2.1 - i * .5) * .05 * sw, 0, cos(t * 1.7 - i * .45) * .05 * sw) dir = dir:Lerp(-hd.UpVector, i == 0 and .45 or i == 1 and .15 or 0).Unit F["tip" .. i] = aim(q, q + dir, hd.LookVector) q = q + dir * .36 end end
	-- arms: shoulder, elbow, one elbow too many, wrist
	for s, sg in {R = 1, L = -1} do local h = p[s] local sp = h.space == "root" and root or hp local S = hp * V3(SH.X * sg, SH.Y, SH.Z) local E1 = S + sp:VectorToWorldSpace(h.up).Unit * LEN.upper local pl = sp:VectorToWorldSpace(h.pole) local E2, W = ik(E1, sp * h.at, pl, LEN.fore1, LEN.fore2)
		F["upper" .. s] = aim(S, E1, hp.LookVector) F["fore1" .. s] = aim(E1, E2, pl) F["fore2" .. s] = aim(E2, W, -pl) local H = aim(W, W + sp:VectorToWorldSpace(h.look).Unit, sp:VectorToWorldSpace(h.palm)) F["palm" .. s] = H hand(s, sg, H, h) F["sl" .. s] = F["upper" .. s] F["E1" .. s], F["E2" .. s] = CF(E1), CF(E2) if not h.show then for _, n in {"fore1", "fore2", "palm"} do F[n .. s] = HID end for i = 1, 5 do for j = 1, 3 do F["f" .. s .. i .. j] = HID end end end
		-- the big sleeve hangs straight down from the upper arm
		local ax = (E1 - S) * V3(1, 0, 1) ax = ax.Magnitude > .2 and ax.Unit or hp.LookVector local mid = S:Lerp(E1, p.bare and p.bare > .5 and .62 or .70) + V3(0, .02, 0) local down = V3(0, -1, 0):Lerp(-hp.UpVector, .25).Unit F["dr" .. s] = aim(mid, mid + down, ax)
		-- legs
		local f = p["foot" .. s] local an = root * CF(f.at) * CF(0, SOLE, 0) * ANG(0, rad(f.yaw or 0), 0) * ANG(rad(f.pitch or 0), 0, 0) local kp = root:VectorToWorldSpace(p["knee" .. s] or V3(.12 * sg, 0, -1)) local K, T = ik(hp * V3(HP.X * sg, HP.Y, HP.Z), an.Position, kp, LEN.thigh, LEN.shin) F["thigh" .. s] = aim(hp * V3(HP.X * sg, HP.Y, HP.Z), K, kp) F["shin" .. s] = aim(K, T, kp) F["foot" .. s] = CF(T) * an.Rotation end
	-- skirt panels: they hang straight down from the waist, swing a little and give way to the knees
	local up = hp.UpVector:Lerp(V3(0, 1, 0), p.hang or .85).Unit local fw = hp.LookVector fw = (fw - up * fw:Dot(up)).Unit local sk = CFrame.fromMatrix(V3(), fw:Cross(up), up, -fw)
	for i, g in HG do local o, th = g[1], g[2] local base = CF(hp * o) * sk local n = V3(sin(th), 0, -cos(th)) local tilt = 1.4 * sin(t * 2.3 + i * .55) * (p.swing or 1) + (p.flare or 0)
		for _, s in {"R", "L"} do for _, q in {F["shin" .. s].Position, F["shin" .. s] * V3(0, -1.1, 0), F["shin" .. s] * V3(0, -2.0, 0)} do local l = base:PointToObjectSpace(q) local r = l:Dot(n) local side = abs(l:Dot(V3(cos(th), 0, sin(th)))) if side < .75 and l.Y > -4.2 and l.Y < -.3 then tilt = math.max(tilt, math.deg(math.atan2(r + .30, -l.Y)) - 11) end end end
		F["panel" .. (i - 1)] = base * CFrame.fromAxisAngle(V3(cos(th), 0, sin(th)), rad(math.min(tilt, 60))) end
	local S, rp = ML.S, root.Position for n, c in F do if not (n == "key" and p.keyAt) then F[n] = CF(rp + (c.Position - rp) * S) * c.Rotation end end hd = F.head
	for bn, l in bones do local c = F[bn] for _, q in l do local z = 1 if bn == "key" then local k = p.keyAt and (p.keyScale or 1.2) or S * 1.15 q[1].Size = q[3] * k q[1].CFrame = c * CF(q[2].Position * k) elseif bn:sub(1, 4) == "neck" then z = 1.04 - .16 * tonumber(bn:sub(5)) / RINGS q[1].Size = q[3] * V3(z, math.max(.8, ML.neckLen / RINGS / .36), z) * S q[1].CFrame = c * CF(q[2].Position * S) elseif bn:sub(1, 2) == "dr" then local y = 1.32 - .80 * (p.bare or 0) local x = .86 - .16 * (p.bare or 0) q[1].Size = q[3] * V3(x, y, x) * S q[1].CFrame = c * CF(q[2].Position * V3(x, y, x) * S) else q[1].Size = q[3] * S q[1].CFrame = c * CF(q[2].Position * S) end end end
	for i = 1, 2 do eyes[i].Size = V3(.058, .058, .058) * S eyes[i].CFrame = hd * CF(V3((i - 1.5) * .60 + (p.look and p.look[1] or 0), .20 + (p.look and p.look[2] or 0), p.eye or -.50) * S) end
	return F
end
-- the tip of the first finger of his right hand exactly on the world point w. Returns the pose that does it
function ML.touch(root, p, w) p = table.clone(p) p.R = table.clone(p.R) for _ = 1, 5 do ML.pose(root, p) p.R.at += root:VectorToObjectSpace(w - F.tipR4.Position) / ML.S end ML.pose(root, p) return p, (w - F.tipR4.Position).Magnitude end
------------------------------------------------ poses
local P = {} ML.POSES = P
local function with(b, o) local q = table.clone(b) for k, v in o do q[k] = v end return q end ML.with = with
local function mix(a, b, k) local ta, tb = typeof(a), typeof(b) if ta ~= tb then return k < .5 and a or b end if ta == "number" then return a + (b - a) * k elseif ta == "Vector3" or ta == "CFrame" then return a:Lerp(b, k) elseif ta == "table" then local q = {} for i, v in a do q[i] = mix(v, b[i], k) end for i, v in b do if a[i] == nil then q[i] = v end end return q end return k < .5 and a or b end
function ML.mix(a, b, k) return mix(a, b, k) end -- always a new table
local function both(a) local m = function(v) return V3(-v.X, v.Y, v.Z) end local q = table.clone(a) for _, n in {"up", "at", "pole", "look", "palm"} do q[n] = m(a[n]) end return a, q end
local HR, HL = both({up = V3(.64, -.34, .69), at = V3(.98, 2.1, 1.12), pole = V3(0, -1, 0), look = V3(-1, .05, -.05), palm = V3(0, 0, -1), curl = {30, 50, 40}})   -- hidden behind his back
local WR, WL = both({up = V3(.80, -.16, .58), at = V3(1.86, 1.96, 1.24), pole = V3(.55, -.55, .62), show = true, look = V3(-1, .02, -.12), palm = V3(0, 0, -1), fing = {{34, 62, 44}, {34, 62, 44}, {34, 62, 44}, {32, 60, 44}, {52, 34, 20}}, splay = .6})   -- on the key
P.stand = {hips = CF(0, 4.78, .1) * ANG(rad(-7), 0, rad(1)), head = {at = V3(-1.95, 8.85, -1.95), r = {-6, -4, -10}}, neck = {1.7, 1.5, V3(-.12, 1, -.15), V3(.75, .55, 1)}, jaw = 2, R = HR, L = HL, footR = {at = V3(1.0, 0, -.05), yaw = -14}, footL = {at = V3(-1.0, 0, -.25), yaw = 16}}
P.smile = with(P.stand, {jaw = 13, head = {at = V3(-1.90, 8.75, -2.15), r = {-10, 0, -14}}})
P.freeze = with(P.stand, {hips = CF(.25, 4.72, .1) * ANG(rad(-9), rad(-4), rad(-3)), footL = {at = V3(-.85, 1.05, -1.25), yaw = 8, pitch = -20}, jaw = 6})
P.lean_down = with(P.stand, {hips = CF(0, 4.25, 1.15) * ANG(rad(-40), 0, 0), head = {at = V3(0, 5.05, -3.55), r = {-14, 0, 9}}, neck = {1.5, 1.5, V3(0, 1, 0), V3(0, .55, 1)}, jaw = 9, footR = {at = V3(1.0, 0, .55), yaw = -14}, footL = {at = V3(-1.0, 0, .1), yaw = 14}})
P.wind = with(P.stand, {bare = 1, key = 0, R = WR, L = WL, hips = CF(0, 4.78, .1) * ANG(rad(-9), 0, 0), head = {at = V3(1.55, 8.70, -.55), r = {-6, 158, 8}}, neck = {1.5, 1.0, V3(.1, 1, -.2), V3(-.2, .5, 1)}})
P.head_round = with(P.stand, {head = {at = V3(-.35, 9.25, .75), r = {-12, 176, 10}}, neck = {1.0, .9, V3(0, 1, -.4), V3(0, .3, 1)}, jaw = 10})
P.reach = with(P.stand, {bare = 1, key = false, hips = CF(0, 4.70, .7) * ANG(rad(-20), 0, 0), head = {at = V3(-.70, 7.75, -2.6), r = {-14, 0, -10}}, jaw = 11,
	R = {show = true, space = "root", up = V3(.72, -.10, -.55), at = V3(.35, 5.55, -3.35), pole = V3(.8, .55, 0), look = V3(-.12, -.42, -.9), palm = V3(-.1, -.9, .4), fing = {{78, 84, 58}, {76, 86, 58}, {72, 84, 58}, {-3, 4, 3}, {48, 52, 34}}, splay = .5},
	L = {show = true, space = "root", up = V3(-.80, -.45, .1), at = V3(-2.9, 3.7, -.5), pole = V3(-1, .1, .3), look = V3(-.12, -.95, -.25), palm = V3(.8, 0, .3), fing = {{12, 30, 24}, {8, 26, 22}, {6, 26, 22}, {2, 24, 22}, {14, 22, 18}}, splay = 1.2}})
P.statue = with(P.reach, {jaw = 7, swing = 0, eye = -.42})
-- the walk: step, stop, step. u = 0..1 is one full cycle of two steps, STEP studs each. Returns the pose; move the root by ML.walkZ(u)
ML.STEP = 1.9
local function snap(x) x = math.clamp(x, 0, 1) return 1 - (1 - x) ^ 3 * cos(x * 5) end -- quick, with a small jolt at the end
local function phase(u) u = u % 1 local h = u < .5 and 0 or 1 local v = (u - h * .5) * 2 return h, math.clamp(v / .42, 0, 1), v end
function ML.walkZ(u) local n = math.floor(u) local h, m = phase(u) return -(n * 2 + h + snap(m)) * ML.STEP * ML.S end
function P.walk_jerk(u, t) local h, m, v = phase(u) local k = snap(m) local S = ML.STEP local lift = sin(math.clamp(m, 0, 1) * math.pi) local a, b = S * (.5 - k) + 0, S * (1.5 - 2 * k) / 1 -- standing foot goes back under him, the other swings to the front
	local st, sw = -S * .5 + S * k, S * .5 - S * k local q = with(P.stand, {t = t or u * 2}) local side = h == 0 and 1 or -1
	local A = {at = V3(1.0 * side, lift * .75, sw), yaw = -14 * side, pitch = -24 * lift} local C = {at = V3(-1.0 * side, 0, st), yaw = 14 * side} if side == 1 then q.footR, q.footL = A, C else q.footL, q.footR = A, C end
	q.hips = CF(-.22 * side * lift, 4.62 - .10 * lift, .1) * ANG(rad(-8 - 5 * lift), rad(5 * side * (1 - 2 * k)), rad(-4 * side * lift)) q.head = {at = P.stand.head.at + V3(.18 * side * lift, -.18 * lift, .1 * lift), r = {-4 - 8 * lift, -4 + 14 * side * (k - .5), -9 + 9 * side * lift}} q.swing = 1 + 3 * lift return q end
------------------------------------------------ the music box. local b = BX.new(parent, name, scale) b.pose(cframe of its underside, {lid = degrees (172 = lies open and flat, the dancers stand on it), disc, drum = degrees, on = {[1] = true, ...}, old = true, plate = false, spin = degrees})
-- the twelve little people: 1 baker, 5 mailman, 8 teacher, 9 Sam, 12 Lily, the others from the town
local BX = {} ML.Box = BX local WD = Enum.Material.Wood local SKN = C3(204, 152, 98)
BX.WHO = {{hat = "baker", top = C3(236, 226, 206), leg = C3(170, 160, 146), apron = true}, {top = C3(60, 128, 74), leg = C3(70, 60, 56), hair = C3(66, 38, 22)}, {top = C3(186, 58, 112), skirt = C3(186, 58, 112), hair = C3(112, 58, 26), bun = true}, {top = C3(210, 124, 34), leg = C3(52, 62, 96), hat = "flat", hatc = C3(96, 72, 48)}, {hat = "cap", top = C3(38, 78, 158), leg = C3(32, 46, 88), hatc = C3(32, 62, 136), bag = true}, {top = C3(120, 70, 146), skirt = C3(94, 52, 122), hair = C3(36, 26, 24)}, {top = C3(196, 48, 42), leg = C3(66, 66, 76), hair = C3(170, 82, 28)}, {top = C3(38, 122, 122), skirt = C3(38, 96, 104), hair = C3(76, 42, 26), bun = true, glass = true}, {top = C3(242, 190, 40), leg = C3(32, 34, 44), hair = C3(84, 48, 26), gloves = true, medal = true}, {top = C3(82, 146, 190), leg = C3(110, 86, 60), hat = "flat", hatc = C3(60, 60, 68)}, {top = C3(224, 206, 164), skirt = C3(172, 92, 62), hair = C3(214, 168, 84)}, {top = C3(250, 196, 214), skirt = C3(236, 106, 156), hair = C3(238, 196, 84), bow = true}}
-- one carved little person, 5.2 units tall, standing on 0. Returns {part, offset} pairs
function BX.figure(m, w, faded) local L = {} local function c(k) return faded and k:Lerp(C3(104, 90, 76), .74) or k:Lerp(C3(92, 66, 46), .20) end
	local function q(s, cf, col, sh, mat) local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.TopSurface = 0 p.BottomSurface = 0 p.Material = mat or WD p.Color = c(col) p.Size = s if sh then p.Shape = sh end p.Name = "Wood" if math.min(s.X, s.Y) > .6 and s.Z > .3 and not sh then for _, f in {"Front", "Back", "Left", "Right"} do local d = Instance.new("Decal") d.Name = "Crack" d.Texture = B .. "bf1_crack.png" d.Transparency = faded and .1 or .3 d.Face = Enum.NormalId[f] d.Parent = p end end p.Parent = m L[#L + 1] = {p, cf, s} return p end
	local Cy, Ba = Enum.PartType.Cylinder, Enum.PartType.Ball local up = ANG(0, 0, rad(90)) local leg = w.leg or SKN
	q(V3(.22, 2.1, 2.1), CF(0, .11, 0) * up, C3(150, 100, 58), Cy) for _, s in {-1, 1} do q(V3(.82, 1.95, .86), CF(s * .46, 1.2, 0), leg) q(V3(.88, .34, 1.1), CF(s * .46, .40, -.08), C3(66, 42, 28)) q(V3(.60, 1.8, .66), CF(s * 1.24, 2.92, -.10) * ANG(rad(9), 0, rad(s * 12)), w.top) q(w.gloves and V3(.95, .8, .8) or V3(.6, .55, .62), CF(s * 1.42, 1.95, -.24) * ANG(rad(9), 0, rad(s * 12)), w.gloves and C3(80, 190, 90) or SKN) end
	q(V3(1.8, 1.8, .92), CF(0, 2.95, 0), w.top) local h = q(V3(1.62, .98, .98), CF(0, 4.32, 0), SKN) local hm = Instance.new("SpecialMesh") hm.MeshType = Enum.MeshType.Head hm.Scale = V3(1.18, 1.18, 1.18) hm.Parent = h local d = Instance.new("Decal") d.Texture = B .. (faded and "face_sad.png" or w.bow and "face_worried.png" or "face_scared.png") d.Name = "Face" d.Parent = h
	if w.skirt then for i, z in {1.0, 1.25, 1.48} do q(V3(.34, z * 1.95, z * 1.6), CF(0, 2.35 - i * .30, 0) * up, w.skirt, Cy) end end if w.apron then q(V3(1.3, 2.1, .1), CF(0, 2.2, -.50), C3(248, 242, 228)) end if w.bag then q(V3(.8, .7, .4), CF(1.05, 2.1, -.2), C3(120, 72, 38)) q(V3(.18, 2.2, .06), CF(0, 2.95, -.49) * ANG(0, 0, rad(42)), C3(120, 72, 38)) end if w.medal then q(V3(.1, .5, .5), CF(0, 2.95, -.52) * ANG(0, rad(90), 0), C3(250, 206, 84), Cy) end
	if w.hair then q(V3(1.42, .5, 1.36), CF(0, 4.86, .06), w.hair) q(V3(1.42, .95, .36), CF(0, 4.42, .50), w.hair) if w.skirt then for _, s in {-1, 1} do q(V3(.24, w.bow and 1.3 or .8, .7), CF(s * .68, 4.32, .16), w.hair) end end end if w.bun then q(V3(.62, .62, .62), CF(0, 5.25, .2), w.hair, Ba) end if w.bow then for _, s in {-1, 1} do q(V3(.42, .36, .2), CF(.3 + s * .26, 5.18, -.2) * ANG(0, 0, rad(s * 16)), C3(214, 30, 40)) end end
	if w.glass then for _, s in {-1, 1} do q(V3(.06, .44, .44), CF(s * .26, 4.44, -.60) * ANG(0, rad(90), 0), C3(60, 44, 30), Cy) q(V3(.07, .32, .32), CF(s * .26, 4.44, -.61) * ANG(0, rad(90), 0), C3(240, 236, 220), Cy) end end
	if w.hat == "baker" then q(V3(.36, 1.36, 1.36), CF(0, 4.90, 0) * up, C3(244, 240, 230), Cy) q(V3(.95, 1.14, 1.14), CF(0, 5.45, 0) * up, C3(250, 246, 238), Cy) q(V3(1.45, 1.1, 1.45), CF(0, 5.95, 0), C3(252, 248, 240), Ba) elseif w.hat then q(V3(.44, 1.44, 1.40), CF(0, 4.92, 0) * up, w.hatc, Cy) q(V3(1.0, .1, .55), CF(0, 4.78, -.78), w.hatc:Lerp(C3(0, 0, 0), .3)) end
	return L end
function BX.PLATE(s) return CF(0, -.062 * s, -.775 * s) * ANG(rad(17), 0, 0) end
function BX.new(parent, name, s) s = s or 1 local o = parent:FindFirstChild(name) if o then o:Destroy() end local m = Instance.new("Model") m.Name = name local b, bp = {m = m, s = s}, {}
	for n, g in {casket = "body", cbrass = "body", comb = "comb", drum = "drum", clid = "lid", clidbrass = "lid", cdisc = "disc", pegs = "disc", nameplate = "plate"} do local p, c = ML.piece(n, m) local z = n == "nameplate" and s * 1.3 or s p.Size *= z bp[#bp + 1] = {p, g, CF(c.Position * z)} if n == "nameplate" then local sa = p:FindFirstChildOfClass("SurfaceAppearance") if sa then sa:Destroy() end p.TextureID = "" p.Color = C3(214, 166, 84) p.Reflectance = .03 local G = Instance.new("SurfaceGui") G.Face = Enum.NormalId.Bottom G.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud G.PixelsPerStud = 500 / z G.LightInfluence = 1 G.Parent = p local t = Instance.new("TextLabel") t.Size = UDim2.fromOffset(190, 88) t.Position = UDim2.fromScale(.5, .5) t.AnchorPoint = Vector2.new(.5, .5) t.Rotation = 270 t.BackgroundTransparency = 1 t.TextScaled = true t.Font = Enum.Font.Antique t.TextColor3 = C3(6, 4, 3) t.Text = "LILY" t.Parent = G b.label = t end end
	do local function q(sz, cf, col, g, mat) local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.CastShadow = false p.TopSurface = 0 p.BottomSurface = 0 p.Size = sz * s p.Color = col p.Material = mat or Enum.Material.SmoothPlastic p.Parent = m bp[#bp + 1] = {p, g, CF(cf.Position * s) * cf.Rotation} return p end
		local mi = q(V3(.02, 1.664, 1.664), CF(0, .016, -.875) * ANG(0, 0, rad(90)), C3(92, 104, 110), "lid") mi.Shape = Enum.PartType.Cylinder mi.Reflectance = .32 local d = Instance.new("Decal") d.Texture = B .. "bf1_mirror.png" d.Face = Enum.NormalId.Left d.Parent = mi b.mirror = mi
		b.ember = q(V3(1.5, .012, .10), CF(0, .378, -.16), C3(150, 70, 20), "body", Enum.Material.Neon) local l = Instance.new("PointLight") l.Color = C3(255, 150, 70) l.Range = 1.5 * s l.Brightness = 1.1 l.Parent = b.ember b.glow = l end
	b.bare = {} for i, q in {{V3(.17, .10, .10), CF(0, .085, 0) * ANG(0, 0, rad(90)), C3(226, 176, 92)}, {V3(.02, .15, .15), CF(0, .008, 0) * ANG(0, 0, rad(90)), C3(168, 118, 58)}} do local p = Instance.new("Part") p.Shape = Enum.PartType.Cylinder p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.TopSurface = 0 p.BottomSurface = 0 p.Size = q[1] * s p.Color = q[3] p.Material = Enum.Material.Metal p.Parent = m b.bare[i] = {p, CF(q[2].Position * s) * q[2].Rotation} end
	b.fig = {} for i = 1, 12 do b.fig[i] = BX.figure(m, BX.WHO[i]) end b.old = {} for i = 1, 5 do b.old[i] = BX.figure(m, BX.WHO[({7, 3, 10, 11, 2})[i]], true) end m.Parent = parent
	local function place(L, c, k) for _, q in ipairs(L) do if c == HID then q[1].CFrame = HID else q[1].Size = q[3] * k q[1].CFrame = c * CF(q[2].Position * k) * q[2].Rotation end end end b.place = place
	function b.pose(c, o) o = o or {} local function T(x, y, z) return CF(x * s, y * s, z * s) end local G = {body = c, comb = c * T(0, .47, -.02), drum = c * T(0, .50, -.42) * ANG(rad(o.drum or 0), 0, 0)} G.lid = c * T(0, .815, .895) * ANG(rad(o.lid or 0), 0, 0) G.disc = G.lid * T(0, 0, -.875) * ANG(0, rad((o.disc or 0) + 180), 0) G.plate = o.plate == false and HID or o.plateAt or G.disc * BX.PLATE(s) b.F = G
		b.glow.Enabled = c ~= HID and (o.lid or 0) > 20 for _, q in bp do q[1].CFrame = G[q[2]] * q[3] end local up = ANG(rad(180), 0, 0)
		for i, L in b.fig do local a = i * math.pi / 6 G["peg" .. i] = G.disc * T(sin(a) * .46, -.050, -cos(a) * .46) * up G["peg" .. i] = CF(G["peg" .. i].Position) * (G.lid.Rotation * up * ANG(0, (o.face or 0) + rad(o.spin or 0), 0)) place(L, o.on and o.on[i] and (o.lid or 0) > 30 and G["peg" .. i] or HID, .070 * s) end
		local bare = o.on and o.on[11] and not o.on[12] and (o.lid or 0) > 30 for _, q in b.bare do q[1].CFrame = bare and G.peg12 * q[2] or HID end for i, L in b.old do local a = i * math.pi * 2 / 3 local w = G.disc * T(sin(a) * .17, -.045, -cos(a) * .17) place(L, i <= 3 and o.old ~= false and (o.lid or 0) > 30 and CF(w.Position) * (G.lid.Rotation * up * ANG(0, -rad(o.spin or 0), 0)) or HID, .060 * s) end return G end
	b.pose(HID) return b end
return ML