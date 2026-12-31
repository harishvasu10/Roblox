-- Test pictures of the slim Inkjaw on plain ground
local RS = script.Parent local ST = require(RS:WaitForChild("Base")) local SL = require(RS:WaitForChild("Slim"))
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos = math.rad, math.sin, math.cos
for _, n in {"Hall", "LockerMan", "Lullaby", "MusicBox", "TestStage", "Town", "Home", "Inkjaw", "SlimInkjaw", "SlimBook", "Book"} do local o = workspace:FindFirstChild(n) if o then o:Destroy() end end
ST.People = require(RS:WaitForChild("People")) ST.People.N = 80 ST.People.init(ST) ST.ready() SL.build(workspace, true)
local T = Instance.new("Folder") T.Name = "TestStage" T.Parent = workspace ST.part(T, V3(160, 1, 160), CF(0, -.5, 0), C3(110, 92, 84), Enum.Material.Slate) ST.part(T, V3(160, 80, 1), CF(0, 39, 26), C3(74, 48, 36), Enum.Material.WoodPlanks)
local S = {} local F = {S = S, ST = ST, ML = {F = {head = {Position = V3()}}, neckLen = 0}} local calm = {RA = {4, 0, 6}, LA = {2, 0, -6}, Head = {14, 0, 0}}
local function base() ST.lampsBegin() ST.light{clock = 0, amb = C3(96, 88, 104), dif = .3, spec = .8, con = .10, tint = C3(255, 250, 244)} for _, n in {"Hero", "Lily", "Dad"} do ST.hide(n) end end
local function lights(h, k) ST.spot("key", h + V3(9, 9, -18), h, C3(255, 226, 184), 2.3 * (k or 1), 70, 60, true) ST.spot("fill", h + V3(-14, 1, -16), h, C3(176, 188, 250), 1.1 * (k or 1), 70, 70) ST.spot("rim", h + V3(-8, 7, 14), h, C3(255, 190, 120), 2.2, 60, 60) end
local function done() ST.lampsEnd() F.cf = ST.cf end
function S.front() base() SL.pose{root = CF(), t = .4} lights(V3(0, 6, 0)) ST.aimAt(V3(0, 6.6, -25), V3(0, 6.2, 0), 540, 960, 40) done() end
function S.three() base() SL.pose{root = CF() * ANG(0, rad(38), 0), t = .4} lights(V3(0, 6, 0)) ST.aimAt(V3(0, 6.6, -25), V3(0, 6.2, 0), 540, 960, 40) done() end
function S.three2() base() SL.pose{root = CF() * ANG(0, rad(-40), 0), t = 1.2} lights(V3(0, 6, 0)) ST.aimAt(V3(0, 6.6, -25), V3(0, 6.2, 0), 540, 960, 40) done() end
function S.side() base() SL.pose{root = CF() * ANG(0, rad(88), 0), t = .4} lights(V3(0, 6, 0)) ST.aimAt(V3(0, 6.6, -25), V3(0, 6.2, 0), 540, 960, 40) done() end
function S.face() base() SL.pose{root = CF(), t = .4} lights(V3(0, 9, 0), .8) ST.aimAt(V3(.4, 9.2, -10.5), V3(0, 9.2, 0), 540, 900, 40) done() end
function S.shut() base() SL.pose{root = CF(), t = .4, jaw = {0, 0, 0}} lights(V3(0, 9, 0), .8) ST.aimAt(V3(.4, 9.2, -10.5), V3(0, 9.2, 0), 540, 900, 40) done() end
function S.people() base() SL.pose{root = CF(.4, 0, 3), t = .4, turn = {-10, 0, 4}} ST.pose("Hero", CF(2.6, 0, -4.4) * ANG(0, rad(8), 0), calm, "scared") ST.pose("Dad", CF(-2.9, 0, -4.0) * ANG(0, rad(-8), 0), calm, "scared") lights(V3(0, 6, 0)) ST.aimAt(V3(.6, 4.6, -24), SL.F.headAt, 540, 480, 48) done() end
function S.reach() base() SL.pose{root = CF(.8, 0, 3), t = .4, lean = 1.6, low = 1.4, turn = {-16, 4, 5}, R = {at = V3(2.3, 5.6, -2.2), look = V3(.05, -.25, -1), palm = V3(0, -1, .2), curl = {6, 10, 8}, arm = 1.35}} ST.pose("Hero", CF(1.4, 0, -6.6) * ANG(0, rad(150), 0), calm, "scared") lights(V3(0, 6, 0)) ST.aimAt(V3(-9, 5.0, -19), V3(.8, 6.4, -1), 540, 800, 46) done() end
return F
