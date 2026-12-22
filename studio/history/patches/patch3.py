from patch_util import edit
edit("../src/world.luau", [
    ("-- lower the birthday table", """-- our own realistic surface textures on every wall, roof, road and floor
local MAP = {Brick = {"brick", 5}, WoodPlanks = {"plank", 5}, RoofShingles = {"shingle", 7}, Cobblestone = {"cobble", 11}, Asphalt = {"asphalt", 9}, Concrete = {"concrete", 8}, Wood = {"wood", 7}, Plaster = {"plaster", 9}, Fabric = {"fabric", 3}}
local cnt = 0
for _, p in World:GetDescendants() do local m = p:IsA("BasePart") and MAP[p.Material.Name] if m and not p:FindFirstChildOfClass("SpecialMesh") and math.max(p.Size.X, p.Size.Y, p.Size.Z) > 1.4 then
	local tex, st = m[1], m[2] if tex == "plank" and math.min(p.Size.X, p.Size.Y, p.Size.Z) > 4 or p:IsA("WedgePart") and tex == "plank" then tex, st = "siding", 6 end
	for _, f in Enum.NormalId:GetEnumItems() do local t = Instance.new("Texture") t.Face = f t.Texture = TEX .. "tile_" .. (tex == "shingle" and (f == Enum.NormalId.Top or f == Enum.NormalId.Bottom) and "shingleR" or tex) .. ".png" t.StudsPerTileU = st t.StudsPerTileV = st t.Parent = p end
	cnt += 1 if cnt % 300 == 0 then task.wait() end end end
-- lower the birthday table"""),
    ("CF(x, 0, z) * ANG(0, R:NextNumber(0, 6), 0), s or R:NextNumber(.9, 1.35))", "CF(x, 0, z) * ANG(0, R:NextNumber(0, 6), 0), s or R:NextNumber(.9, 1.35)).Material = M.Fabric"),
    ("CF(x, -.1, z) * ANG(0, R:NextNumber(0, 6), 0), s or R:NextNumber(.9, 1.5))", "CF(x, -.1, z) * ANG(0, R:NextNumber(0, 6), 0), s or R:NextNumber(.9, 1.5)).Material = M.Fabric"),
    ("sl.Range = 60 sl.Angle = 110 sl.Brightness = 2.2", "sl.Range = 60 sl.Angle = 110 sl.Brightness = .7"),
    ("P(Y, V3(8, 7, .3), Q * CF(-8.5, 9.5, 15.2), C3(176, 214, 240), M.Neon)", "P(Y, V3(8, 7, .3), Q * CF(-8.5, 9.5, 15.2), C3(150, 200, 232), M.SmoothPlastic)"),
    ("P(B, V3(2, 2, .12), O * CF(1.2, 13.8, 19.3), C3(200, 60, 60), M.Cardboard, {Shape = Enum.PartType.Ball})", "Cyl(B, 2.2, .12, O * CF(1.2, 14, 19.3) * ANG(math.pi / 2, 0, 0), C3(200, 70, 60)) P(B, V3(2.6, .3, .12), O * CF(1.2, 12.3, 19.3), C3(60, 60, 80))"),
    ("C3(150, 235, 255), M.Neon", "C3(60, 185, 255), M.Neon"),
])
edit("../src/film.luau", [
    ("L.ExposureCompensation = .35 atm", "L.ExposureCompensation = -.05 atm"), ("L.ExposureCompensation = .5 cc", "L.ExposureCompensation = -.15 cc"),
    ("mix(10.2, 10.4, k), mix(584, 587.5, k)), V3(0, 10.1, 603), 38", "mix(10.6, 10.9, k), mix(575, 579.5, k)), V3(0, 10.6, 603), 38"),
    ("mix(597.5, 599, k), 3.6", "mix(597.6, 597.2, k), 3.6"),
    ("RL = {80}, LL = {80}, Head = {0, t > 14", "Head = {0, t > 14"),
    ('off = V3(0, -1.75, 0)}) face("Kid3"', 'off = V3(0, -1.0, 0)}) for _, p in parts.Kid3 do if p[2] ~= "Head" and p[2] ~= "Torso" then p[1].CFrame = CF(0, -300, 0) end end face("Kid3"'),
    ("Q + V3(0, 2.2, 5.6", "Q + V3(0, 2.7, 5.6"), ("Q + V3(0, 2.2 + .75", "Q + V3(0, 2.7 + .6"),
])
