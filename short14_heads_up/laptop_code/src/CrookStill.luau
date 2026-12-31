-- Test pictures of Crookfinger on plain ground. S.<name>() builds one picture
local RS = script.Parent local ST = require(RS:WaitForChild("Base")) local CK = require(RS:WaitForChild("Crook"))
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos = math.rad, math.sin, math.cos
for _, n in {"Hall", "Library", "LockerMan", "Lullaby", "MusicBox", "TestStage", "Town", "Home", "Inkjaw", "SlimInkjaw", "SlimBook", "Book", "Ink", "Crookfinger"} do local o = workspace:FindFirstChild(n) if o then o:Destroy() end end
ST.People = require(RS:WaitForChild("People")) ST.People.N = 80 ST.People.init(ST) ST.ready() CK.build(workspace)
local T = Instance.new("Folder") T.Name = "TestStage" T.Parent = workspace ST.part(T, V3(160, 1, 160), CF(0, -.5, 0), C3(176, 180, 188)) ST.part(T, V3(160, 80, 1), CF(0, 39, 26), C3(186, 190, 198))
local S = {} local F = {S = S, ST = ST, ML = {F = {head = {Position = V3()}}, neckLen = 0}} local calm = {RA = {4, 0, 6}, LA = {2, 0, -6}, Head = {8, 0, 0}}
local function base() ST.lampsBegin() ST.light{clock = 0, amb = C3(128, 128, 136), dif = .35, spec = .8, con = .10, tint = C3(255, 253, 250)} for _, n in {"Hero", "Lily", "Dad"} do ST.hide(n) end end
local function lights(h, k) ST.spot("key", h + V3(9, 11, -20), h, C3(255, 240, 220), 1.9 * (k or 1), 80, 60, true) ST.spot("fill", h + V3(-15, 2, -18), h, C3(206, 214, 250), .9 * (k or 1), 80, 70) ST.spot("rim", h + V3(-8, 9, 14), h, C3(214, 200, 255), 2.2, 60, 60) end
local function done() ST.lampsEnd() F.cf = ST.cf end
local function A(o) o = o or {} o.t = .4 o.jaw = o.jaw or .2 o.R = o.R or {at = V3(4.75, 4.75, -.2), look = V3(.62, -.78, 0), palm = V3(0, 0, -1), pole = V3(0, 1, .2)} o.L = o.L or {at = V3(-4.75, 4.75, -.2), look = V3(-.62, -.78, 0), palm = V3(0, 0, -1), pole = V3(0, 1, .2)} return CK.pose(o) end
function S.front() base() A{eye = V3(0, 8, -40)} lights(V3(0, 7, 0)) ST.aimAt(V3(0, 7.2, -40), V3(0, 6.6, 0), 540, 960, 38) done() end
function S.side() base() CK.pose{t = .8, jaw = .3, root = CF(1.4, 0, 1) * ANG(0, rad(62), 0), turn = {-14, 10, 0}, eye = V3(-3, 4, -2)} ST.pose("Hero", CF(-3.4, 0, -1.2) * ANG(0, rad(-62), 0), calm, "scared") lights(V3(0, 7, 0)) ST.aimAt(V3(0, 6.2, -31), V3(-.4, 6.6, 0), 540, 900, 33) done() end
function S.face() base() A{eye = V3(0, 10, -40)} lights(V3(0, 10.6, 0), .85) ST.aimAt(V3(.3, 10.9, -11), V3(0, 10.7, 0), 540, 900, 33) done() end
function S.hand() base() A{R = {at = V3(2.6, 8.6, -2.2), look = V3(.35, .92, 0), palm = V3(0, 0, -1), pole = V3(1, -.8, .3)}, eye = V3(0, 10, -40)} lights(V3(2.6, 9.4, -2), .8) ST.aimAt(V3(2.4, 9.6, -13), V3(2.2, 9.5, -2.2), 540, 900, 36) done() end
function S.open() base() A{jaw = 1, turn = {-10, 0, 6}} lights(V3(0, 10.6, 0), .85) ST.aimAt(V3(2.5, 10.4, -11), V3(0, 10.4, 0), 540, 900, 36) done() end
return F
