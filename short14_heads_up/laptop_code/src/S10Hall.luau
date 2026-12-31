-- Test pictures of the round library. S.<name>() builds one picture
local RS = script.Parent local ST = require(RS:WaitForChild("Base")) local IJ = require(RS:WaitForChild("Inkjaw")) local LB = require(RS:WaitForChild("Library"))
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos = math.rad, math.sin, math.cos
for _, n in {"Hall", "LockerMan", "Lullaby", "MusicBox", "TestStage", "Town", "Home", "Inkjaw", "Book"} do local o = workspace:FindFirstChild(n) if o then o:Destroy() end end
local PE = require(RS:WaitForChild("People")) ST.People = PE PE.N = 200 PE.init(ST) ST.ready() LB.init(ST, IJ) IJ.build(workspace, true)
local S = {} local F = {S = S, ST = ST, ML = {F = {head = {Position = V3()}}, neckLen = 0}}
local function base(n) ST.lampsBegin() LB.time(n or "night") LB.ink(0) LB.tick(1) LB.lights() IJ.hide() for _, m in {"Hero", "Lily", "Dad"} do ST.hide(m) end end
local function crowd(t, act, face) local L = {} local i = 0 for ring = 0, 2 do local r = 27.5 + ring * 3.2 local n = 34 + ring * 4 for k = 0, n - 1 do local a = (k + (ring % 2) * .5) / n * 360 if math.abs(a - 180) > 28 then i += 1 local q = rad(a) L[(i * 37) % 107 + 1] = {CF(sin(q) * r, 0, cos(q) * r) * ANG(0, q, 0), act, t + i * .3, face} end end end
	for st = 1, 3 do for b = 0, 19 do for x = -1, 1 do i += 1 if i % 4 ~= 0 and LB.free(b, st) then L[107 + (i * 11) % 93 + 1] = {LB.seat(b, st, x * 3.4 + (i % 3 - 1) * .6, 0), act, t + i * .3, face} end end end end return L end
local calm = {RA = {4, 0, 6}, LA = {2, 0, -6}, Head = {8, 0, 0}}
local function key(h) ST.spot("key", h + V3(8, 12, -24), h, C3(255, 236, 210), 2.0, 60, 50, true) ST.spot("fill", h + V3(-12, 4, -20), h, C3(170, 190, 250), .8, 60, 60) end
local function done() ST.lampsEnd() F.cf = ST.cf end
local function hero() ST.pose("Hero", CF(1.2, 0, -2), calm, "worried") ST.pose("Dad", CF(-1.6, 0, .4), calm, "worried") key(V3(0, 4, -2)) end
function S.hall() base() hero() PE.crowd(crowd(1, "worried", "worried")) ST.lookAt(V3(10, 6, -31), V3(-1, 14, 6), 74) done() end
function S.up() base() hero() PE.crowd(crowd(1, "worried", "scared")) ST.lookAt(V3(-4, 3, -14), V3(4, 24, 20), 74) done() end
function S.out() base("out") hero() LB.ink(1) PE.crowd(crowd(1, "scared", "scared")) ST.lookAt(V3(10, 6, -31), V3(-1, 14, 6), 74) done() end
function S.sun() base("sunrise") hero() PE.crowd(crowd(1, "cheer", "joy")) ST.lookAt(V3(-12, 7, -30), V3(1, 13, 6), 74) done() end
function S.back() base() hero() PE.crowd(crowd(1, "worried", "worried")) ST.lookAt(V3(8, 5, 22), V3(-3, 9, -10), 74) done() end
function S.high() base() hero() PE.crowd(crowd(1, "cheer", "joy")) ST.lookAt(V3(-14, 40, -30), V3(0, 3, 4), 70) done() end
local function row(a, z, dx, act, face) local L = {} for i = 1, 10 do L[a + i] = {CF((i - 5.5) * -dx, 0, z), act, i * .4, face} end return L end
function S.cast() base() ST.lampsBegin() for i, q in {{"Pip", "scared"}, {"Jake", "sure"}, {"Bea", "yell"}, {"Chalk", "worried"}, {"Hero", "worried"}} do ST.pose(q[1], CF((i - 3) * -3.6, 0, -4), calm, q[2]) end key(V3(0, 3, -4)) PE.crowd({}) LB.lights() ST.lookAt(V3(0, 4.2, -20), V3(0, 3.4, -4), 72) done() end
for k = 0, 3 do S["fam" .. (k + 1)] = function() base() ST.lampsBegin() for _, n in {"Pip", "Jake", "Bea", "Chalk"} do ST.hide(n) end local L = {} for i = 1, 10 do L[k * 10 + i] = {CF(((i - 1) % 5 - 2) * -3.7, 0, i > 5 and .8 or -5), "idle", i * .4, ({"worried", "smile", "curious", "scared"})[i % 4 + 1]} end PE.crowd(L) key(V3(0, 3, -3)) LB.lights() ST.lookAt(V3(0, 9.5, -21), V3(0, 2.6, -2), 66) done() end end
return F
