-- Stage16: the one door for the acting code. All places are given in the frame of the FLAT street (x right, y up, z up the hill, studs, H = 5.6);
-- the tilt is added here. Call order for every picture: T.tilt(a) first, then things, lamps, flower, camera. Same numbers = same picture.
local V3, CF, ANG = Vector3.new, CFrame.new, CFrame.Angles local rad = math.rad
local K = require(script.Parent:WaitForChild("Kit16")) local S = require(script.Parent:WaitForChild("Street16")) local F = require(script.Parent:WaitForChild("Flower16"))
local T = {H = 5.6, PV = .67, ROAD = .07, KERB = 14, WALL = 25.2} local H = T.H
T.LAMPS = {6, 13, 20, 27, 34, 41, 48, 55} T.LAMPX = 2.9 * H
T.THINGS = {"sofa", "cushion", "tub", "binA", "binB", "binC", "bikeA", "bikeB", "car", "gnome0", "gnome1", "gnome2", "mailbox", "bench", "laundry", "scratch"}
local a0, things, posts, loose = 0, {}, {}, {}
local function group(m) local l = {} for _, p in m:GetDescendants() do if p:IsA("BasePart") then l[#l + 1] = {p, p.CFrame} end end return l end
local function move(l, cf) local P, C = {}, {} for i, q in l do P[i] = q[1] C[i] = cf * q[2] end workspace:BulkMoveTo(P, C, Enum.BulkMoveMode.FireCFrameChanged) end
function T.R() return K.tiltCF(a0) end
-- finds the standing street, lays it flat and remembers it. Returns false when the place holds no street
function T.init()
	for m, p in shared.tilt16away or {} do pcall(function() m.Parent = p end) end shared.tilt16away = {}
	local G = workspace:FindFirstChild("Street16") if not G then return false end S.G = G
	local was = -math.deg(math.asin(math.clamp(G.Road2:GetChildren()[1].CFrame.LookVector.Y, -1, 1)))
	if math.abs(was) > .01 then local r = K.tiltCF(was):Inverse() local P, C = {}, {} for _, p in G:GetDescendants() do if p:IsA("BasePart") then P[#P + 1] = p C[#C + 1] = r * p.CFrame end end workspace:BulkMoveTo(P, C, Enum.BulkMoveMode.FireCFrameChanged) end
	K.flat(G) a0 = 0 posts = {}
	for _, z in T.LAMPS do local m = G:FindFirstChild("Lamp" .. z) if m then local q = {foot = V3(T.LAMPX, T.PV, z * H), post = group(m.Post), screw = {}} for i = 1, 4 do q.screw[i] = m:FindFirstChild("Screw" .. i) and group(m["Screw" .. i]) end posts[z] = q end end
		loose = {} for n, h in {FrontDoor = S.HINGE, GardenGate = S.GHINGE} do local m = G:FindFirstChild(n) local b = G:FindFirstChild("Hall") if m and b then local home = b.hall__hallwall.CFrame * CF(V3(unpack(K.D.M.hall__hallwall, 2, 4))):Inverse() loose[n] = {l = group(m), at = home * CF(h), a = 0} end end
		local o = workspace:FindFirstChild("Stage16Things") if o then o:Destroy() end local m = Instance.new("Model") m.Name = "Stage16Things" m.Parent = workspace T.G = m things = {} T.set = nil do local w = workspace:FindFirstChild("World16") local c = w and w:FindFirstChild("Tower") if c then T.clockat = (c:GetAttribute("at") * CF(0, 24, 5.5)).Position end end F.adopt() T.rows() return true
end
local function put(q) move(q.l, K.tiltCF(a0) * q.at) end
local function lamp(q) if q.lean then move(q.post, K.tiltCF(a0) * CF(q.foot) * q.lean * CF(-q.foot)) end for i = 1, 4 do if q.off and q.off[i] then move(q.screw[i], K.tiltCF(a0) * q.off[i]) end end end
-- the street turns about its low end line; 0 flat, 45 normal, 55 from clip 77 on. Everything placed before turns with it
function T.tilt(a) if a == a0 and T.set then return end T.set = true a0 = a K.tilt(a) S.G:SetAttribute("tilt", a) for _, q in things do put(q) end for _, q in posts do lamp(q) end for _, q in loose do T.swing(q) end if T.barAt then T.bar(T.barAt) end end
function T.swing(q) if q.a ~= 0 or q.was then q.was = q.a ~= 0 move(q.l, K.tiltCF(a0) * q.at * ANG(0, rad(q.a), 0) * q.at:Inverse()) end end
-- our front door: 0 closed, 1 open (into the hall); garden gate: 0 closed, 1 open to the house, -1 to the street
function T.swingTo(n, a) local q = loose[n] if q.a == a then return end q.a = a q.was = true T.swing(q) end
function T.frontdoor(k) T.swingTo("FrontDoor", 90 * k) end T.door = T.frontdoor function T.gate(k) T.swingTo("GardenGate", 88 * k) end
-- a loose thing: name = your own name, kit = one of T.THINGS, cf = its place in the flat street (origin = middle of its underside)
function T.thing(name, kit, cf) local q = things[name] if not q then local m = K.put(kit, CF(), T.G, nil, nil, kit ~= "scratch") m.Name = name q = {m = m, l = group(m)} things[name] = q end q.at = cf put(q) return q.m end
function T.hide(name, yes) local q = things[name] if q then q.gone = yes end end
-- lamp post z (6, 13, 20 ...): lean = CFrame turn about its foot, or nil for upright
function T.lamp(z, lean) local q = posts[z] if not lean and not q.lean then return end q.lean = lean or CF() lamp(q) if not lean then q.lean = nil end end
-- screw i (1..4) of a lamp foot: move = CFrame laid on top of its resting place in the flat street
function T.screw(z, i, mv) local q = posts[z] q.off = q.off or {} q.off[i] = mv or CF() lamp(q) end
-- pothole i (1..8, low row 1..4 from left to right, high row 5..8): open or closed
local function see(m, yes) for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.Transparency = yes and 0 or 1 p.CastShadow = yes == true end end end
local isopen = {} function T.hole(i, open) open = open == true if isopen[i] == open then return end isopen[i] = open see(S.G["Lid" .. i], not open) see(S.G["Crumbs" .. i], open) end
-- cracks between the holes (clip 84 on); the pole to hang on: cf = its place (nil = on its posts)
function T.cracks(yes) yes = yes == true if isopen.c == yes then return end isopen.c = yes see(S.G.Cracks, yes) end
function T.bar(cf) T.barAt = cf S.G.Bar.bar__copper.CFrame = K.tiltCF(a0) * (cf or CF(0, 8.65, 343.5) * ANG(0, 0, rad(0))) end
-- town clock: hours and minutes (12, 0 = midnight), bell = its swing in degrees. It stands in the upright world
local clock = {} local function template(kit) local l = {} for n, d in K.D.M do local b = n:match("^" .. kit .. "__") if b then l[n] = CF(d[2], d[3], d[4]) end end return l end
local rest = {} local function kitTo(m, kit, cf, P, C) rest[kit] = rest[kit] or template(kit) for _, p in m:GetChildren() do P[#P + 1] = p C[#C + 1] = cf * rest[kit][p.Name] end end
function T.clock(h, m, bell) if type(h) == "table" then local q = h bell = q.swing h, m = q.min >= 60 and 12 or 11, q.min % 60 end local G = workspace.World16.Tower local at = G:GetAttribute("at") local P, C = {}, {} for i = 0, 3 do local f = at * ANG(0, rad(90 * i), 0) * CF(0, 24, 5.5) kitTo(G["Hour" .. i], "hourhand", f * CF(0, 0, .46) * ANG(0, 0, -rad((h % 12 + m / 60) * 30)), P, C) kitTo(G["Minute" .. i], "minhand", f * CF(0, 0, .66) * ANG(0, 0, -rad(m * 6)), P, C) end kitTo(G.Bell, "bell", at * CF(0, 37, 0) * ANG(rad(bell or 0), 0, 0), P, C) workspace:BulkMoveTo(P, C, Enum.BulkMoveMode.FireCFrameChanged) end
-- far view: the small town on its round earth, held by the giant. a = its angle, q = flower as in T.flower, hands = false: they have let go. T.FAR = place of its low end
T.FAR = CF(3000, 300, 0) T.RD = 44
local function chain(G, name, n, pts, r0, r1, P, C) local function at(s) local k = 1 - s return pts[1] * k ^ 3 + pts[2] * (3 * k * k * s) + pts[3] * (3 * k * s * s) + pts[4] * s ^ 3 end
	for i = 1, n do local a, b = at((i - 1) / n), at(i / n) local p = G[name .. i]:GetChildren()[1] local r = r0 + (r1 - r0) * (i - .5) / n local w = K.D.M.aseg__root local z = K.template("aseg__root").Size p.Size = V3(z.X * r, (b - a).Magnitude * 1.12, z.Z * r) P[#P + 1] = p C[#C + 1] = CFrame.lookAt((a + b) / 2, b) * ANG(-math.pi / 2, 0, 0) end end
local nohands local farG function T.farModel() if not farG or not farG:IsDescendantOf(game) then farG = workspace:FindFirstChild("FarTown") or farG end return farG end
T.FARVIEW = {from = V3(-250, 74, 150), to = V3(0, 26, 22), fov = 40}
function T.far(a, q, hands) local tab if type(a) == "table" then tab = a a = tab.ang q = q or {t = tab.t, open = 1, tongue = tab.o and .2 or .7, grip = 1} if tab.o then hands = false end end T.isfar = true local G = T.farModel() local O = T.FAR local R = O * K.tiltCF(a) local P, C = {}, {} kitTo(G.Town, "mini", R, P, C) q = q or {} q.frame = q.frame or R * CF(0, 21, -9) F.pose(q) nohands()
	for k, s in {"L", "R"} do local x = k == 1 and -1 or 1 local yaw = rad(x > 0 and 14 or 166) local rim = R * CF(0, 0, T.RD) * ANG(0, yaw, 0) * CF(T.RD * .965 + .3, 0, 0) if hands == false then rim = rim * CF(16, -14, 0) end kitTo(G["Hand" .. s], "bighand", rim, P, C) local f = q.frame chain(G, "Arm" .. s, 16, {(f * CF(x * 9, -17, -13)).Position, (f * CF(x * 52, -34, -26)).Position, (rim * CF(26, -34, 0)).Position, (rim * CF(8, -12, 0)).Position}, 5.2, 3.6, P, C) end
	local f = q.frame chain(G, "Stem", 12, {(f * CF(0, -6, -9)).Position, (f * CF(0, -24, -26)).Position, O * V3(0, -70, 6), O * V3(0, -130, 30)}, 6.5, 9, P, C) workspace:BulkMoveTo(P, C, Enum.BulkMoveMode.FireCFrameChanged)
	if tab and T.look then local v = T.FARVIEW local k = tab.u or 0 T.look(O * (v.from * (1 - .06 * k)), O * v.to, v.fov, 540, 900) end end
-- the flower stands at the low end; q as in Flower16.pose, places (reach, look) in the flat street. hide = away; at = its throat in the world; beg = 0..1
local armparts function nohands() if not F.G then return end if not armparts or armparts.G ~= F.G then armparts = {G = F.G, P = {}, C = {}} for _, m in F.G:GetChildren() do if m.Name:match("^arm[LR]") or m.Name:match("^hand[LR]") or m.Name:match("^finger[LR]") then for _, p in m:GetDescendants() do if p:IsA("BasePart") then table.insert(armparts.P, p) table.insert(armparts.C, CFrame.new(0, -900, 0)) end end end end end workspace:BulkMoveTo(armparts.P, armparts.C, Enum.BulkMoveMode.FireCFrameChanged) end
function T.flower(q) q = table.clone(q or {}) if q.hide then T.noflower = true return end T.noflower = false q.up = nil if q.gripAll == true then q.gripAll = {1, 1} end
	if q.at then q.frame = q.at * CF(0, -4.85, 0) else q.frame = K.tiltCF(a0) * CF(0, 21, -9) end local throat = q.frame * CF(0, 4.85, 0) for _, k in {"reach", "look"} do if q[k] then q[k] = throat:PointToObjectSpace(T.R() * q[k]) end end
	if q.beg then local b = q.beg q.beg = nil local o = {} for i, to in {.16, .16, .42, .55, .42} do o[i] = 1 + (to - 1) * b end q.open = o q.bow = 7 * b q.tongue = (q.tongue or .55) * (1 - b) + .06 * b end q.t = q.t or 0 F.pose(q) nohands() end
function T.light(n) local back = shared.tilt16away for m, p in back do m.Parent = p end shared.tilt16away = {} T.lightNow = n K.light(n) S.braces(n == "day" or n == "evening" or n == "sunrise") end
-- camera in WORLD places (it never tips); T.world(p) turns a flat street place into a world place
-- what is away in this picture: T.side(-1 | 1, true) = that row of houses; everything is put away or back in one go at the end of the picture (T.sync)
local rows, want = {[-1] = {}, [1] = {}}, {} function T.rows() rows = {[-1] = {}, [1] = {}} for _, m in S.G:GetChildren() do local s = m.Name:match("^[A-FOPT]([LR])%d+$") if s then table.insert(rows[s == "L" and -1 or 1], m) end end for _, n in {"Gate", "Hall", "Garden", "FrontDoor", "GardenGate"} do local m = S.G:FindFirstChild(n) if m then table.insert(rows[-1], m) end end end
function T.side(s, off) want[s] = off or nil end
-- a new picture of clip c begins: everything at rest. Holes: open at night until clip 96 and while the clips say so; cracks from clip 84
function T.fresh(c, light) want = {} T.isfar = false T.noflower = false T.clip = c for _, q in things do q.gone = true end for z, q in posts do if q.off then for i in q.off do q.off[i] = CF() end lamp(q) q.off = nil end end T.frontdoor(0) T.gate(0) local night = light == "midnight" for i = 1, 8 do T.hole(i, night and c <= 96) end T.cracks(night and c >= 84 and c <= 96) if T.barAt then T.bar(nil) end T.day = light ~= "midnight" end
local function away(m, yes) if not m then return end local l = shared.tilt16away if yes then if m.Parent then l[m] = m.Parent m.Parent = nil end elseif l[m] then m.Parent = l[m] l[m] = nil end end
local keep = {} local function find(n, par) local m = keep[n] if not m then m = (par or workspace):FindFirstChild(n) keep[n] = m end return m end
function T.sync(street) if not street then away(T.farModel(), true) return end if not S.G.Parent then away(T.farModel(), true) away(F.G, T.noflower == true) return end local far = T.isfar == true away(T.farModel(), not far) away(F.G, T.noflower == true and not far) for s, l in rows do for _, m in l do away(m, want[s] == true) end end
	local q = loose.FrontDoor away(find("Hall", S.G), want[-1] == true or q.a == 0) away(find("DayThings"), not T.day or T.nothings == true) away(find("Cliff", S.G), a0 == 0) away(find("railing", S.G), not T.day) for _, x in things do local p = not x.gone and T.G or nil if x.m.Parent ~= p then x.m.Parent = p end end end
T.tree = nil T.clockat = nil
function T.world(p) return K.tiltCF(a0) * p end
function T.cam(at, to, fov) K.cam(at, to, fov) end
return T
