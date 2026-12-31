-- Test pictures of Mr. Lullaby and his box: plain ground and grey wall. S.<name>() builds one picture
local RS = script.Parent local ST = require(RS:WaitForChild("Base")) local ML = require(RS:WaitForChild("Lullaby")) local BX = ML.Box
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad = math.rad local P, with = ML.POSES, ML.with
for _, n in {"Hall", "LockerMan", "Lullaby", "MusicBox", "TestStage"} do local o = workspace:FindFirstChild(n) if o then o:Destroy() end end
ST.People = require(RS:WaitForChild("People")) ST.People.N = 80 ST.People.init(ST) ST.ready()
ML.build(workspace, true) local MB = BX.new(workspace, "MusicBox", 1)
local T = Instance.new("Folder") T.Name = "TestStage" T.Parent = workspace
ST.part(T, V3(160, 1, 160), CF(0, -.5, 0), C3(96, 97, 102), Enum.Material.Concrete) local wall = ST.part(T, V3(160, 80, 1), CF(0, 39, 16), C3(112, 114, 120))
local S = {} local F = {S = S, ST = ST, ML = ML} local O = CF(0, 0, 0)
local function base(cam) ST.lampsBegin() ST.light{clock = 0, amb = C3(74, 78, 92), dif = .15, spec = .3, con = .10, tint = C3(250, 250, 255)} for _, n in {"Hero", "Lily"} do ST.hide(n) end MB.pose(CF(0, -600, 0)) ST.contact({}) wall.CFrame = CF(0, 39, 16) end
local function lights(k, h) h = h or V3(0, 6, 0) ST.spot("key", h + V3(9, 11, -20), h, C3(255, 238, 220), 2.0 * (k or 1), 60, 60, true) ST.spot("fill", h + V3(-14, 3, -18), h, C3(170, 190, 240), .8 * (k or 1), 60, 70) ST.spot("rim", h + V3(-10, 9, 12), h, C3(170, 195, 255), 2.2, 50, 60) end
local function done() ST.lampsEnd() F.cf = ST.cf end
local function face(b, off) local h = ML.F.head.Position ST.spot("face", h + (off or V3(4, 1, -10)), h, C3(255, 236, 220), b or .8, 24, 34) end
local calm = {RA = {4, 0, 6}, LA = {2, 0, -6}, Head = {14, 0, 0}}
local function kids(hx, hz, lx, lz, d, act, f) ST.pose("Hero", CF(hx, 0, hz) * ANG(0, rad(d or 180), 0), act or calm, f or "scared") ST.pose("Lily", CF(lx, 0, lz) * ANG(0, rad(d or 180), 0), act or calm, f or "scared") end
local function feet(l) local q = {} for _, s in {"R", "L"} do local c = ML.F["foot" .. s] if c.Position.Y < 1.2 then q[#q + 1] = {(c * CF(0, 0, -.5)).Position, 1.6, 2.6} end end for _, a in l or {} do q[#q + 1] = {a, 3.4, 2.6} end ST.contact(q) end
function S.front() base() ML.pose(O, with(P.stand, {t = .4})) lights(1.2) face() kids(4.2, -5.6, -4.4, -5.4, 0) feet{V3(4.2, 0, -5.6), V3(-4.4, 0, -5.4)} ST.aimAt(V3(0, 5, -34), ML.F.head.Position, 660, 480, 60) done() end
function S.face() base() ML.pose(O, with(P.smile, {t = .4})) lights(.8, ML.F.head.Position) face(.9) feet() local h = ML.F.head.Position ST.aimAt(h + V3(1.4, -.8, -10.8), h, 540, 700, 50) done() end
function S.side() base() ML.pose(CF(0, 0, 0) * ANG(0, rad(78), 0), with(P.stand, {t = .4})) lights(1.2) face(.7) feet() ST.aimAt(V3(0, 7.2, -27), ML.F.head.Position, 540, 480, 57) done() end
function S.lean_down() base() ML.pose(O, with(P.lean_down, {t = .4})) lights() face(.8, V3(8, 1, -7)) ST.pose("Lily", CF(0, 0, -9.4) * ANG(0, rad(215), 0), {RA = {30, 0, -20}, LA = {30, 0, 20}, Head = {22, 0, 0}}, "scared") feet{V3(0, 0, -9.4)} ST.aimAt(V3(22, 5.4, -21), ML.F.head.Position, 560, 480, 60) done() end
function S.back_wind() base() ML.pose(CF(0, 0, 0) * ANG(0, rad(180), 0), with(P.wind, {t = .4, key = 20})) lights(1.2) face(.6) feet() ST.aimAt(V3(2, 7, -27), ML.F.head.Position, 540, 480, 57) done() end
function S.reach() base() ST.pose("Hero", CF(.1, 0, -9.6), {RA = {-10, 0, 14}, LA = {-10, 0, -14}, Head = {12, 0, 0}}, "scared") local h = workspace.Cast.Hero.Head.CFrame local nose = h * V3(0, .08, -.66) local p, er = ML.touch(O, with(P.reach, {t = .4}), nose) S.err = er lights() face() feet{V3(.1, 0, -9.6)} ST.aimAt(V3(12, 6.5, -23), ML.F.head.Position, 600, 480, 60) done() end
function S.box() base() ML.pose(CF(0, -500, 0), P.stand) wall.CFrame = CF(0, 39, 40) MB.pose(CF(0, 4, 0), {lid = 172, on = {[1] = true, [4] = true, [5] = true, [8] = true, [9] = true}, drum = 20}) ST.spot("key", V3(3, 9, -5), V3(0, 4.6, 1), C3(255, 238, 214), 1.6, 20, 44, true) ST.spot("fill", V3(-5, 6, -5), V3(0, 4.6, 1), C3(180, 200, 250), .7, 20, 50) ST.lookAt(V3(.3, 6.9, -3.6), V3(0, 4.8, .9), 50) done() end
function S.lid() S.box() ST.lookAt(V3(.2, 5.9, -.5), V3(0, 4.95, 1.8), 46) done() end
function S.key() base() ML.pose(CF(0, -500, 0), with(P.stand, {key = 0, keyAt = CF(0, 5, 0) * ANG(rad(12), rad(38), 0), keyScale = 1.2})) ST.spot("key", V3(4, 9, -8), V3(0, 5, 0), C3(255, 238, 214), 1.8, 24, 44, true) ST.spot("fill", V3(-6, 5, -6), V3(0, 5, 0), C3(180, 200, 250), .9, 24, 50) ST.lookAt(V3(0, 5.6, -5.5), V3(0, 5, 0), 50) done() end
for _, n in {"walk", "head_round", "freeze", "statue"} do S["x_" .. n] = function() base() local p = n == "walk" and P.walk_jerk(.2, 1) or P[n] ML.pose(O, with(p, {t = .4})) lights() face() feet() ST.aimAt(V3(4, 5.2, -20), ML.F.head.Position, 540, 480, 55) done() end end
return F
