-- test bench: new cast and new props of Egg Hunt
local RS = script.Parent local ST = require(RS:WaitForChild("Base")) local KT = require(RS:WaitForChild("Kit12")) local PE = require(RS:WaitForChild("People"))
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad = math.rad
ST.People = PE PE.N = 80 PE.init(ST) require(RS:WaitForChild("Cast12"))(PE, ST, KT) require(RS:WaitForChild("Cast13"))(PE, ST, KT) ST.ready() PE.show("Hero", "Snail", false) PE.show("Hero", "Pinky", false)
local F = {ST = ST} local G = Instance.new("Folder") G.Name = "TestStage" G.Parent = workspace
KT.part(G, V3(300, 1, 300), CF(0, -.62, 0), C3(150, 156, 150)) KT.part(G, V3(300, 160, 1), CF(0, 60, 60), C3(176, 190, 206))
local function E(n, x, y, z, s, yaw, col) return KT.mesh(G, "E_" .. n, CF(x, y, z) * ANG(0, rad(yaw or 0), 0), s or 1, col) end
-- eggs row at x = 100, street things at x = 200, trees and animals at x = 300, bridge x = 400, playground x = 500
for i = 0, 8 do E("egg" .. i, 100 + (i % 5 - 2) * 1.15, 3.2 - (i // 5) * 1.4, 0, 1, i * 30) end E("eggblue", 102.3, 1.8, 0, 1) for i, n in {"shellA", "shellB", "shellC", "shellD"} do E(n, 100 + (i - 2.5) * 1.2, .35, 0, 1, i * 60) end E("basket", 98, 4.4, 0, 1.4) E("basketB", 100, 4.4, 0, 1.4) E("basketC", 102, 4.4, 0, 1.4)
E("bench", 197, 0, 4, 1, 20) E("lamp", 201.6, 0, 6) E("birdbath", 203.6, 0, 2) E("mailbox", 200.6, 0, 0, 1, 24) E("tub", 197.4, 0, -1.6) E("fountain", 200, 0, 15) for i = 0, 2 do for j = 0, 2 do E((i + j) % 2 == 0 and "cobble" or "cobbleB", 188 + i * 12, 0, j * 12 - 6, 1, (i * 3 + j) % 4 * 90) end end
local function tree(x, z, c, tr, k) E(tr, x, 0, z, k, x * 40) for i, q in {{0, 7.6, 0, 1.7}, {1.9, 6.6, .4, 1.25}, {-1.9, 6.8, -.3, 1.3}, {.3, 6.5, 1.8, 1.2}, {-.2, 6.4, -1.8, 1.25}, {.8, 8.9, -.3, 1.1}} do E(c, x + q[1] * k, q[2] * k, z + q[3] * k, q[4] * k, i * 71 + x) end end tree(296, 6, "blossom", "trunk", 1.2) tree(304.5, 8, "leaves", "trunkB", 1.2) E("hedge", 300, 1, 12, 1.4)
for i, x in {298.4, 301.4} do local c = CF(x, 0, -1) * ANG(0, rad(i * 40 - 90), 0) KT.mesh(G, "E_lambbody", c, 1) KT.mesh(G, "E_lambhead", c * CF(0, 2.1, -1.0), 1) for _, a in {-1, 1} do for _, b in {-1, 1} do KT.mesh(G, "E_lambleg", c * CF(a * .36, .98, b * .56), 1) end end end
E("bridge", 400, 2.7, 12) KT.part(G, V3(60, .3, 6), CF(400, .2, 12), C3(80, 140, 160)) E("slide", 497, 0, 4, 1, -40) E("climb", 504, 0, 8, 1, 24)
local SET = {cast = {0, 3.6, 0, 19}, cast2 = {0, 3.6, 0, 19}, eggs = {100, 2.6, 0, 9}, street = {200, 3.4, 2, 18}, trees = {300, 5, 2, 24}, bridge = {400, 4, 8, 26}, play = {500, 4, 4, 24}}
local CASTS = {cast = {{"Ruby", 3.2, 0}, {"TwinA", -.4, 0}, {"TwinB", -3.4, 0}, {"Girl0", 3.0, 8.4}, {"Boy0", 0, 8.4}, {"Max", -3, 8.4}}, cast2 = {{"Brock", 3.3, 0}, {"Mom", -.2, 0}, {"Dad", -4, 0}, {"Hero", 2.2, 9.2}, {"Hero2", 0, 0}}}
function F.test(n) for k in ST.parts do ST.hide(k) end local c = SET[n] for _, q in CASTS[n] or {} do if ST.parts[q[1]] then ST.pose(q[1], CF(q[2], q[3], 0) * ANG(0, rad(-20), 0), {RA = {4, 0, 5}, LA = {4, 0, -5}}, "smile") end end PE.show("Hero", "Zip", true) PE.show("Hero", "Lump", true) PE.setLump(1)
	ST.light{lat = -20, clock = 13.6, sun = 2.3, amb = C3(128, 134, 146), out = C3(128, 134, 146), dif = .3, spec = .4, con = .1, sat = .12, tint = C3(255, 252, 248)} local w = c[4] local d = w / 2 / math.tan(rad(17)) * .98 ST.lookAt(V3(c[1] + w * .12, c[2] + (CASTS[n] and 4 or 0) + d * .16, c[3] - d), V3(c[1], c[2] + (CASTS[n] and 3.4 or 0), c[3]), 34, 0) F.cf = ST.cf F.fov = workspace.CurrentCamera.FieldOfView return "" end
return F
