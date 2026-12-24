-- cast for the full film; build.py puts this after aw_cast.luau's crowd
local function addf(m, l) local h = m.Head for _, n in l do local d = Instance.new("Decal") d.Name = n d.Texture = TEX .. "aw_face_" .. (({oneeye = "oneeye2", strain = "strain2", peek = "peek2"})[n] or n) .. ".png" d.Face = Enum.NormalId.Front d.Transparency = 1 d.Parent = h end end
local function bib(m, num, z, w) local w = w or .74 extra(m, "Torso", V3(w + .06, .62, .05), CF(0, .24, z + .03), C3(30, 32, 40)).Name = "Bib" local b = extra(m, "Torso", V3(w, .56, .05), CF(0, .24, z), C3(255, 255, 255)) b.Name = "Bib"
	local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Front g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud g.PixelsPerStud = 120 g.LightInfluence = 1 g.Parent = b local l = Instance.new("TextLabel") l.Size = UDim2.fromScale(.9, .94) l.Position = UDim2.fromScale(.05, .03) l.BackgroundTransparency = 1 l.TextScaled = true l.Font = Enum.Font.GothamBlack l.TextColor3 = C3(24, 26, 34) l.Text = tostring(num) l.Parent = g end
for i = 1, 66 do bib(Cast["Kid" .. i], i + 1, i <= 20 and -.72 or -.63) end
local EX = {"bored", "angry", "oneeye", "sleep", "cry", "yawn", "strain", "dizzy", "side", "peek"}
local LILY = {scale = .88, skin = W, shirt = C3(250, 214, 226), sleeve = C3(250, 214, 226), pants = W, skirt = C3(238, 120, 168), shoe = C3(240, 120, 165), sole = C3(250, 250, 250), hair = {"lily", "blonde"}}
local ls = rig("LilyShow", LILY) for _, n in {"Hero", "HeroShow", "Lily", "LilyShow"} do addf(Cast[n], EX) end
-- 99 on her chest (stays on, she is only used on the stage)
do bib(ls, 99, -.74) for _, p in ls:GetChildren() do if p.Name == "Bib" then p.Name = "Num" end end end
-- Jake: glasses, three quiz medals, number 1
local jk = rig("Jake", {scale = .98, skin = C3(234, 184, 146), shirt = C3(250, 250, 246), tie = C3(38, 98, 76), vest = C3(38, 98, 76), sleeve = C3(250, 250, 246), pants = C3(66, 60, 56), shoe = C3(70, 46, 34), hair = {"dad", "brown"}}) addf(jk, {"dizzy", "strain"})
for _, x in {-1, 1} do for _, q in {{.52, .06, 0, .36}, {.52, .06, 0, -.06}, {.06, .46, .26, .15}, {.06, .46, -.26, .15}} do extra(jk, "Head", V3(q[1], q[2], .06), CF(x * .3 + q[3], q[4], -.66), C3(24, 26, 34)) end extra(jk, "Head", V3(.06, .07, .7), CF(x * .64, .2, -.34), C3(24, 26, 34)) end extra(jk, "Head", V3(.12, .06, .06), CF(0, .2, -.665), C3(24, 26, 34))
for k = -1, 1 do local y = -.42 - (k == 0 and .16 or 0) extra(jk, "Torso", V3(.1, .5 + (k == 0 and .16 or 0), .05), CF(k * .44, y + .36, -.70), k == 0 and C3(206, 44, 52) or C3(44, 90, 190)) local d = extra(jk, "Torso", V3(.08, .42, .42), CF(k * .44, y, -.72) * CFrame.Angles(0, math.pi / 2, 0), C3(250, 200, 70), M.Metal, {Shape = Enum.PartType.Cylinder}) extra(jk, "Torso", V3(.14, .14, .03), CF(k * .44, y, -.775), C3(255, 236, 160), M.Metal) end
bib(jk, 1, -.70, .6) for _, p in jk:GetChildren() do if p.Name == "Bib" then p:SetAttribute("Off", p:GetAttribute("Off") * CF(0, .32 * .98, -.02)) p.Name = "Num" end end
-- Miss Smiles: grown-up, gold suit, gold hair in a high bun
local GD, GD2 = C3(232, 178, 58), C3(196, 140, 34)
local ms = rig("Miss", {scale = 1.4, skin = C3(240, 196, 164), shirt = C3(252, 250, 244), sleeve = GD, cuff = GD2, pants = GD, shoe = C3(250, 246, 236), sole = GD2, hair = {"mom", "blonde"}})
for _, x in {-1, 1} do extra(ms, "Torso", V3(.74, 2.12, .14), CF(x * .68, -.03, -.58), GD) extra(ms, "Torso", V3(.08, 2.12, 1.24), CF(x * 1.065, -.03, 0), GD) extra(ms, "Torso", V3(.3, 1.15, .08), CF(x * .4, .36, -.67) * CFrame.Angles(0, 0, x * -.24), C3(255, 214, 110)) for k = 0, 1 do extra(ms, "Torso", V3(.13, .13, .05), CF(x * .46, -.45 - k * .34, -.67), C3(255, 240, 180), M.Metal) end extra(ms, "Head", V3(.16, .3, .16), CF(x * .7, -.16, -.05), C3(255, 214, 90), M.Metal) end
extra(ms, "Torso", V3(2.2, 2.12, .12), CF(0, -.03, .60), GD) extra(ms, "Torso", V3(.5, .3, .14), CF(0, .82, -.66), C3(206, 36, 56)) extra(ms, "Torso", V3(.16, .2, .18), CF(0, .82, -.68), C3(150, 22, 40)) extra(ms, "Torso", V3(2.24, .16, 1.3), CF(0, -.72, 0), GD2)
for _, q in {{0, 1.02, .12, 1}, {0, 1.42, .14, .72}} do extra(ms, "Head", V3(1, 1, 1) * q[4], CF(q[1], q[2], q[3]), C3(236, 190, 92), nil, {Shape = Enum.PartType.Ball}).Name = "Bun" end extra(ms, "Head", V3(.9, .16, .9), CF(0, .8, .12), C3(206, 36, 56)).Name = "Bun"
addf(ms, {"ms_smile", "ms_half", "ms_flat", "ms_frown", "ms_scheme", "ms_side", "ms_furious", "ms_yell", "ms_scared", "ms_startled"})

for _, n in {"Hero", "HeroShow", "HeroSun"} do for _, p in Cast[n]:GetChildren() do if p.Name == "Hair" then p:FindFirstChildOfClass("SpecialMesh").TextureId = TEX .. "aw_hair_hero.png" end end end
