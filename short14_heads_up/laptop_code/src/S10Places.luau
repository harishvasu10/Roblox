-- Test pictures of the small places. S.<name>() builds one picture
local RS = script.Parent local ST = require(RS:WaitForChild("Base")) local IJ = require(RS:WaitForChild("Inkjaw")) local PL = require(RS:WaitForChild("Places"))
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos = math.rad, math.sin, math.cos
for _, n in {"Hall", "Library", "LockerMan", "Lullaby", "MusicBox", "TestStage", "Town", "Home", "Inkjaw", "Book", "Ink"} do local o = workspace:FindFirstChild(n) if o then o:Destroy() end end
local PE = require(RS:WaitForChild("People")) ST.People = PE PE.N = 200 PE.init(ST) ST.ready() PL.init(ST) IJ.build(workspace, true)
local S = {} local F = {S = S, ST = ST, ML = {F = {head = {Position = V3()}}, neckLen = 0}} local calm = {RA = {4, 0, 6}, LA = {2, 0, -6}, Head = {8, 0, 0}}
local function base(n) ST.lampsBegin() PL.use(n) PL.lamps() PL.tick(1) IJ.hide() for _, m in {"Hero", "Lily", "Dad", "Pip", "Jake", "Bea", "Chalk"} do ST.hide(m) end PE.crowd({}) end
local function done() ST.lampsEnd() F.cf = ST.cf end
function S.out1() base("out") local o = PL.O.out local L, Q = {}, {} for i = 1, 200 do local z = -70 + (i * 7.3) % 98 local x = ((i * 5.7) % 28 - 14) * (z < -2 and .5 or 1) local c = o * CF(x, PL.stepY(z), z) * ANG(0, rad(180), 0) L[i] = {c, "walk", i * .3, "worried"} Q[i] = c * V3(1.4, 2.4, -1) end PE.crowd(L) PL.lanterns(Q) PL.door(.0) ST.lookAt(o * V3(16, 46, -62), o * V3(-3, 24, 40), 64) done() end
function S.out2() S.out1() ST.lampsBegin() PL.lamps() local o = PL.O.out PL.door(1) IJ.pose{head = o * CF(0, 27, 41) * ANG(rad(-14), rad(180) * 0, 0), path = {o * V3(0, 26, 52), o * V3(3, 20, 58), o * V3(0, 15, 60), o * V3(-3, 14.6, 56)}, vis = 22, t = 1, eye = o * V3(0, 4, -10)} ST.lookAt(o * V3(6, 22, 8), o * V3(0, 24, 44), 66) done() end
function S.cls1() base("cls") local o = PL.O.cls PL.wipe.CFrame = CF(0, -300, 0) local L = {} for i, d in PL.desks do L[i] = {o * CF(d[1], -.2, d[2]) * ANG(0, rad(180), 0), "sit", i * .3, "laugh"} end PE.crowd(L) ST.pose("Hero", o * CF(-4.4, 0, 10.6) * ANG(0, 0, 0), calm, "joy") ST.pose("Chalk", o * CF(-11, 0, 11.4), calm, "worried") ST.lookAt(o * V3(-6, 8.6, -13), o * V3(1.4, 5.2, 12), 66) done() end
function S.hos1() base("hos") local o = PL.O.hos ST.pose("Dad", o * CF(0, .35, 9.4) * ANG(rad(-24), 0, 0), {RL = {66, 0, 0}, LL = {66, 0, 0}, Head = {4, 0, 0}, RA = {30, 0, 10}, LA = {30, 0, -10}}, "smile") ST.pose("Hero", o * CF(3.2, 0, .5) * ANG(0, rad(200), 0), calm, "smile") ST.lookAt(o * V3(-2, 6.4, -14), o * V3(0, 5, 9), 62) done() end
return F
