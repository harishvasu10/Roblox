-- test bench: the reused people in front of a plain wall
local RS = script.Parent local ST = require(RS:WaitForChild("Base")) local KT = require(RS:WaitForChild("Kit12")) local PE = require(RS:WaitForChild("People"))
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad = math.rad
ST.People = PE PE.N = 80 PE.init(ST) require(RS:WaitForChild("Cast12"))(PE, ST, KT) ST.ready() PE.show("Hero", "Snail", false) PE.show("Hero", "Pinky", false)
local F = {ST = ST} local G = Instance.new("Folder") G.Name = "TestStage" G.Parent = workspace
KT.part(G, V3(200, 1, 200), CF(0, -.5, 0), C3(214, 216, 222)) KT.part(G, V3(200, 120, 1), CF(0, 50, 30), C3(224, 226, 232))
local SETS = {family = {"Hero", "Mom", "Lily", "Dad"}, mom = {"Mom"}, town = {"Baker", "Post", "Miss", "Grandma"}, more = {"Mayor", "Teacher", "Principal", "Girl"}, kids1 = {1, 2, 3, 4}, kids2 = {5, 6, 7, 8}, kids3 = {9, 10, 11, 12}, kids4 = {13, 14, 15, 16}, kids5 = {17, 18, 19, 20}, kids6 = {21, 22, 23, 24}}
function F.test(n)
	for k in ST.parts do ST.hide(k) end local l = SETS[n] local miss = ""
	for i, q in l do local nm = type(q) == "number" and "Kid" .. q or q local x = (i % 2 == 1 and 2.6 or -2.6) if #l == 1 then x = 0 end local z, y = 0, 0 if #l == 4 and i < 3 then y = 8.2 end
		if not ST.parts[nm] then miss ..= nm .. " " else ST.pose(nm, CF(x, y, z) * ANG(0, rad(-24), 0), {RA = {4, 0, 5}, LA = {4, 0, -5}}, "smile") end end
	
	ST.light{lat = -20, clock = 13.2, sun = 2.2, amb = C3(140, 146, 156), out = C3(140, 146, 156), dif = .3, spec = .4, con = .08, sat = .1, tint = C3(255, 253, 250)}
	local h = #l == 4 and 17 or 8 ST.lookAt(V3(0, #l == 4 and 9 or 4, -h * 2.4), V3(0, #l == 4 and 7.4 or 3.2, 0), 30, 0) F.cf = ST.cf F.fov = workspace.CurrentCamera.FieldOfView
	local m = PE.Cast.Mom.Hair:FindFirstChildOfClass("SpecialMesh") return miss .. " mom hair " .. m.TextureId end
return F
