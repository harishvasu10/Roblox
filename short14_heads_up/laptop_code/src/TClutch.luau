-- test bench: Clutchmaw in his states beside the hero
local RS = script.Parent local ST = require(RS:WaitForChild("Base")) local KT = require(RS:WaitForChild("Kit12")) local CK = require(RS:WaitForChild("Clutch"))
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad = math.rad
ST.ready() CK.build(workspace) local F = {ST = ST} local G = Instance.new("Folder") G.Name = "TestStage" G.Parent = workspace
KT.part(G, V3(300, 1, 300), CF(0, -.5, 0), C3(168, 158, 148)) KT.part(G, V3(300, 160, 1), CF(0, 60, 60), C3(206, 200, 196))
local EYE = V3(8, 5, -26) local W = {}
local SET = {
	design = {yaw = -28, lean = 0, door = 1, teeth = 1, ramp = 1, lid = {.95, 1, .95, 1, .95}, cam = {V3(1, 6.4, 0), 0, 6, 31}},
	front = {yaw = 0, door = 0, lid = {1, .8, 1, .45, 1}, cam = {V3(1, 6.6, 0), 0, 4, 31}},
	pretend = {yaw = -28, y = 1.0, legs = false, door = 0, lid = 0, cam = {V3(1, 5, 0), 0, 6, 31}},
	hungry = {yaw = 8, y = 4.4, lean = 13, door = 1, teeth = 1, ramp = .8, rampA = 26, curl = 6, lid = 1, cam = {V3(1, 6, 0), 0, 8, 31}},
	side = {yaw = -90, door = 0, lid = 1, cam = {V3(0, 6, 0), 0, 6, 17}},
	walk = {yaw = -50, door = 0, lid = 1, step = .62, cam = {V3(1, 6.6, 0), 0, 6, 32}},
	eyes = {yaw = -14, door = 0, lid = {1, .8, 1, .4, 1}, cam = {V3(0, 8.4, 0), 0, 3, 7}},
	foot = {yaw = -28, door = 0, lid = 1, cam = {V3(2, 1.6, 0), 0, 8, 6}},
	mouth = {yaw = -10, door = 1, teeth = 1, ramp = 1, lid = 1, cam = {V3(0, 5.2, 0), 0, 4, 7}},
}
function F.test(nm) local q = SET[nm] local root = CF(0, 0, 0) * ANG(0, rad(q.yaw), 0) local o = table.clone(q) o.root = root o.eye = EYE o.t = 1 if q.step then for k, v in CK.walk(root, q.step, 4, 1) do o[k] = v end end local f = CK.pose(o)
	ST.pose("Hero", CF(8.6, 0, -4) * ANG(0, rad(0), 0), {RA = {4, 0, 5}, LA = {4, 0, -5}}, "worried") if q.cam[4] < 10 then ST.hide("Hero") end
	ST.light{lat = 24, clock = 15.4, sun = 2.4, amb = C3(120, 122, 134), out = C3(120, 122, 134), dif = .25, spec = .5, con = .12, sat = .12, top = C3(40, 26, 10), tint = C3(255, 250, 244)}
	local c = q.cam local a, e = rad(c[2]), rad(c[3]) local dir = V3(math.sin(a) * math.cos(e), math.sin(e), -math.cos(a) * math.cos(e)) ST.spot("fill", c[1] + dir * 24 + V3(8, 6, 0), c[1], C3(255, 236, 214), .7, 60, 70) local d = c[4] / 2 / math.tan(rad(17)) * 1.15 ST.lookAt(c[1] + dir * d, c[1], 34 * 1.0, 0) F.cf = ST.cf F.fov = workspace.CurrentCamera.FieldOfView local g1, g2, lo = CK.gaps() local w1, w2, w3, wr = 9, 9, 9, 0 if q.step then for i = 0, 40 do local o2 = {root = root, eye = EYE, t = 1} for k, v in CK.walk(root, i / 20, 4, 1) do o2[k] = v end local f2 = CK.pose(o2) local a, b, c = CK.gaps() w1 = math.min(w1, a) w2 = math.min(w2, b) w3 = math.min(w3, c) wr = math.max(wr, f2.reachR, f2.reachL) end CK.pose(o) end return string.format("eye row %.1f, leg gap R %.2f L %.2f | foot-foot %.2f foot-body %.2f lowest %.2f | whole walk: %.2f %.2f %.2f leg gap %.2f", f.headAt.Y, f.reachR or -1, f.reachL or -1, g1, g2, lo, w1, w2, w3, wr) end
return F
