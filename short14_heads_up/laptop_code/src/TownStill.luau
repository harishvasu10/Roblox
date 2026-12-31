-- test pictures of the places
local RS = script.Parent local ST = require(RS:WaitForChild("Base")) local ML = require(RS:WaitForChild("Lullaby"))
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad = math.rad local P, with = ML.POSES, ML.with
for _, n in {"Hall", "LockerMan", "Lullaby", "MusicBox", "TestStage", "Town", "Home"} do local o = workspace:FindFirstChild(n) if o then o:Destroy() end end
ST.People = require(RS:WaitForChild("People")) ST.People.N = 200 ST.People.init(ST) ST.ready() local PE = ST.People
ML.build(workspace, true) local MB = ML.Box.new(workspace, "MusicBox", .8)
local TN = require(RS:WaitForChild("Town")) TN.init(ST) local HM = RS:FindFirstChild("Home") and require(RS.Home) if HM then HM.init(ST) end
local L0 = game:GetService("Lighting") local S = {} local F = {S = S, ST = ST, ML = ML} local far = CF(0, -500, 0)
local function base(t) ST.lampsBegin() TN.time(t) TN.tick(3) for _, n in {"Hero", "Lily", "Dad", "Grandma", "Sam", "Baker", "Mailman", "Miss", "Mayor", "Girl", "Brother", "Rosie"} do ST.hide(n) end PE.crowd({}) MB.pose(far) ML.pose(far, P.stand) ST.contact({}) end
local function done() ST.lampsEnd() F.cf = ST.cf end F.base, F.done = base, done
local function ring(gap) local l, n = {}, 0 for _, q in {{17.6, 40}, {20.6, 48}, {23.8, 56}, {27, 56}} do for i = 1, q[2] do local a = i / q[2] * 2 * math.pi + q[1] local x, z = math.sin(a) * q[1], math.cos(a) * q[1] if not (z > 0 and math.abs(x) < gap) and n < 200 then n += 1 l[n] = {CFrame.lookAt(V3(x, 0, z), V3(0, 0, 0)), "worried", n * .37, "worried"} end end end PE.crowd(l) end F.ring = ring
local function moon(h) ST.spot("key", h + V3(-14, 18, -16), h, C3(255, 226, 190), 1.7, 60, 60, true) end
function S.night() base("night") ring(5) ML.pose(CF(0, 0, 9), with(P.stand, {t = .4})) moon(V3(0, 8, 9)) ST.lookAt(V3(8, 15, -50), V3(0, 9, 6), 62) done() end
function S.sun() local best = {} for c = 6.2, 17.8, .1 do for la = -88, 88, 2 do L0.ClockTime = c L0.GeographicLatitude = la local d = L0:GetSunDirection() local k = d:Dot(V3(-.52, .55, 1).Unit) if #best == 0 or k > best[1] then best = {k, c, la, d} end end end base("night") done() error(table.concat({tostring(best[1]), tostring(best[2]), tostring(best[3]), tostring(best[4])}, " | ")) end
function S.fount() base("night") ST.spot("key", V3(9, 9, -14), V3(0, 4, 0), C3(255, 214, 160), .9, 34, 50, true) ST.lookAt(V3(4, 4.6, -15), V3(0, 5.2, 0), 58) done() end
function S.low() base("night") ST.lookAt(V3(-3, 4, -30), V3(1, 9, 10), 72) done() end
function S.east() base("night") ST.lookAt(V3(-26, 6, -8), V3(20, 9, 6), 70) done() end
function S.west() base("night") ST.lookAt(V3(24, 6, -8), V3(-20, 10, 6), 70) done() end
function S.south() base("night") ST.lookAt(V3(4, 7, 26), V3(0, 7, -20), 70) done() end
function S.main() base("night") ML.pose(CF(0, 0, 92), with(P.stand, {t = .4})) ST.spot("key", V3(-6, 18, 78), V3(0, 9, 92), C3(255, 214, 160), 2.4, 50, 60, true) ST.aimAt(V3(1, 2.2, 66), ML.F.head.Position, 540, 480, 65) done() end
function S.day() base("day") ST.lookAt(V3(5, 8, -30), V3(0, 9, 10), 72) done() end
function S.dawn() base("dawn") ST.lookAt(V3(-9, 6, -30), V3(0, 11, 10), 72) done() end
function S.old() base("old") ST.lookAt(V3(7, 5, -28), V3(0, 9, 10), 72) done() end
function S.curb() base("night") ST.lookAt(V3(2, .8, -43), V3(0, 1.2, -33), 60) done() end
local function up(n) base(n) ST.lookAt(V3(-9, 6, -30), V3(-6, 24, -6), 90) done() end
function S.up_night() up("night") end function S.up_day() up("day") end function S.up_dawn() up("dawn") end
function S.cast() base("day") for i, n in {"Hero", "Lily", "Dad", "Grandma", "Sam", "Girl"} do ST.pose(n, CF(8.5 - (i - 1) * 3.4, 0, -20), PE.AC.idle(1, i), "smile") end for i, n in {"Baker", "Mailman", "Miss", "Mayor", "Brother", "Rosie"} do ST.pose(n, CF(8.5 - (i - 1) * 3.4, 4.6, -16), PE.AC.idle(1, i), "smile") end ST.lookAt(V3(0, 6.2, -40), V3(0, 5.2, -18), 58) done() end
local function boxlight(at) ST.spot("key", at + V3(3.4, 4.6, -4.2), at, C3(255, 214, 160), .62, 16, 50, true) ST.spot("fill", at + V3(-5, 2.4, -3), at, C3(130, 160, 255), .5, 16, 60) ST.spot("rim", at + V3(-2, 3.4, 4.4), at, C3(255, 190, 110), .55, 14, 60) end
function S.mb_closed() base("night") MB.pose(CF(0, 0, -20) * ANG(0, rad(26), 0), {}) boxlight(V3(0, .5, -20)) ST.contact({{V3(0, 0, -20), 2.6, 2.4}}) ST.lookAt(V3(.6, 1.6, -23.6), V3(.0, .95, -20), 58) done() end
function S.mb_open() base("night") MB.pose(CF(0, 0, -20), {lid = 172, on = {[1] = true, [4] = true, [5] = true, [8] = true, [9] = true}, drum = 20}) boxlight(V3(0, .8, -19.4)) ST.contact({{V3(0, 0, -20), 2.6, 2.4}}) ST.lookAt(V3(.25, 2.25, -23.0), V3(0, .80, -19.4), 56) done() end
function S.mb_held() base("night") local c = CF(0, 0, -19) * ANG(0, rad(10), 0) ST.pose("Hero", c, {RA = {66, 0, -17}, LA = {66, 0, 17}, Head = {-20, 0, 0}}, "worried") MB.pose(c * CF(0, 2.52, -1.62), {}) boxlight(V3(0, 3.6, -20)) ST.contact({{V3(0, 0, -19), 3.4, 2.6}}) ST.lookAt(V3(1.6, 4.6, -28), V3(0, 3.3, -19), 50) done() end
if HM then HM.stills(F, S) end
return F
