-- One picture of every place, with people in it
local RS = script.Parent local ST = require(RS:WaitForChild("Base")) local CK = require(RS:WaitForChild("Crook")) local KT = require(RS:WaitForChild("Kit12")) local PL = require(RS:WaitForChild("Places12"))
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad = math.rad
for _, n in {"Hall", "Library", "LockerMan", "Lullaby", "MusicBox", "TestStage", "Town", "Home", "Inkjaw", "SlimInkjaw", "SlimBook", "Book", "Ink", "Crookfinger", "Dog"} do local o = workspace:FindFirstChild(n) if o then o:Destroy() end end
local PE = require(RS:WaitForChild("People")) ST.People = PE PE.N = 80 PE.init(ST) require(RS:WaitForChild("Cast12"))(PE, ST, KT) ST.ready() CK.build(workspace) KT.dog.build(workspace) PL.init(ST, KT, PE)
local S = {} local F = {S = S, ST = ST} local calm = {RA = {4, 0, 6}, LA = {2, 0, -6}, Head = {3, 0, 0}}
local function base() CK.hide() KT.dog.hide() PE.none() ST.contact({}) PE.show("Hero", "Snail", false) PE.show("Hero", "Pinky", false) ST.lampsBegin() end
local function P(n, k, x, y, z, yaw, face) local Z = PL.Z PE.size(n, k * Z) ST.pose(n, CF(x * Z, y * Z, z * Z) * ANG(0, rad(yaw or 0), 0), calm, face or "smile") end
local function cam(C, T, v) local Z = PL.Z ST.lookAt(C * Z, T * Z, v or 50) PL.tick(1) PL.lamps() ST.lampsEnd() F.cf = ST.cf end
local function crook(s, x, z, hip, o) local Z = PL.Z o = o or {} o.s = s * Z o.root = CF(x * Z, 0, z * Z) * ANG(0, rad(28), 0) o.hip = hip o.t = 1 local g = o.FR == nil and {at = o.root * V3(1.5 * s * Z, 0, -3.6 * s * Z)} or o.FR o.FR = g o.FL = {at = o.root * V3(-1.5 * s * Z, 0, -3.6 * s * Z)} CK.pose(o) end
local function match(day, k, s, zoom, x, z) base() PL.use("beach", day, zoom) local Z = PL.Z local on = k < .6 P("Hero", k, on and 3.6 or 9.8, on and 4.2 or 1.7, on and .6 or 0, 70, "nervgrin") crook(s, x or -7, z or 4.6, s < 1.2 and 2.1 or 1.1, {eye = V3(6, 6, 0) * Z, jaw = .4, R = {at = V3(2.4, 5.2, .6) * Z, palm = V3(0, -1, 0), look = V3(.95, -.1, -.2)}}) if day ~= "fri" then PE.crowd({[1] = {CF(16 * Z, 0, 14 * Z) * ANG(0, rad(-20), 0), "cheer", 1, "joy"}, [2] = {CF(21 * Z, 0, 11 * Z), "worried", 1, "scared"}, [3] = {CF(26 * Z, 0, 13 * Z), "clap", 1, "smile"}}) end end
function S.mon() match("mon", 1, 1) cam(V3(4, 7, -26), V3(1, 6.6, 2), 50) end
function S.wide() match("wed", .5, 7 / 2.2, 1, -14, 14) cam(V3(30, 16, -62), V3(-4, 16, 10), 56) end
function S.fri() match("fri", .2, 18 / 2.2, 1, -46, 60) cam(V3(12, 7, -20), V3(-12, 26, 20), 62) end
function S.kiosk() base() PL.use("beach", "tue") P("Hero", 1, 50, 0, 9, 160) cam(V3(53, 6, -12), V3(48, 6.4, 18), 48) end
function S.town() base() PL.use("town", "morn") P("Post", 1, 5, 0, 4, 20) cam(V3(-8, 5.4, -14), V3(3, 7.6, 12), 56) end
function S.waltd() base() PL.use("walt", "waltd") cam(V3(1, 8, -5), V3(1.6, 5, 15), 56) end
function S.play() base() PL.use("play", "play") P("Hero", 1, 0, 0, 3, 0, "sad") P("Tod", 1, 5, 0, 1, 30) cam(V3(-4, 5, -14), V3(0, 4.6, 8), 54) end
function S.bingo() base() PL.use("bingo", "red") P("Hero", 1, 1.4, 0, 9, 0, "sad") P("Nana", 1, -1.6, 0, 9, 0) cam(V3(3, 8, -14), V3(0, 6, 9), 52) end
function S.aqua() base() PL.use("aqua", "blue") P("Hero", 1, 2.2, 0, 6, 90, "startled") PL.fish(CF(-5, 5, 6), 1) cam(V3(1, 5.6, -11), V3(-1, 5.4, 8), 52) end
function S.kitchen() base() PL.use("kitchen", "kit") PL.jar(CF(PL.O.tab), 1) P("Hero", 1, -4.2, 0, 8.9, 0) P("Mom", 1, -7.4, 0, 7.6, -40) cam(V3(-1, 6.4, -12), V3(-2.6, 5.2, 9), 52) end
function S.bath() base() PL.use("bath", "bath") P("Hero", 1, 4.4, 0, 6.4, 20, "curious") PL.set(PL.O.duck, CF(-6, 2.7, 4)) PL.hang(CF(.6, 6.4, 10.3)) cam(V3(3, 7, -11), V3(-.6, 4.8, 7), 54) end
function S.room() base() PL.use("room", "night") P("Lily", .7, -4.6, 2.4, 8, 0) P("Hero", .35, 8.6, 4.2, 4.2, 40) cam(V3(6, 8, -14), V3(-2, 5, 8), 60) end
function S.table() base() PL.use("room", "night", 8) P("Hero", .07, 8.5, 3.73, 4.7, 20, "scared") cam(V3(8.7, 3.95, 3.1), V3(8.35, 3.72, 5), 50) end
function S.house() base() PL.use("room", "night", 8) local c = PL.O.dcf PL.O.win[2].Color = C3(255, 206, 110) PL.O.win[2].Material = Enum.Material.Neon local p = c * V3(0, .24, -1.75) P("Hero", .07, p.X, p.Y, p.Z, 150) cam(c * V3(.4, 1.0, -4.6), c * V3(-.3, 1.3, -1), 50) end
function S.doll() base() PL.use("doll", "warm") P("Hero", 1, 7, 0, 2, -60) P("WaltR", 1, -8, 0, 2, 40, "proud") PL.set(PL.O.cup, CF(PL.O.tt)) cam(V3(1, 7, -14), V3(-.6, 5.6, 6), 56) end
function S.mouth() base() PL.use("mouth", "plum") PL.jaws(6.5, 1) P("Hero", .5, .8, .55, -1, 170, "scared") cam(V3(1.4, 4.2, 7), V3(0, 3, -4), 62) end
return F
