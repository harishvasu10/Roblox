-- Always Wrong cast list. build.py puts the rig() function from Bubble Boy's cast.luau in front of this.
local W = C3(247, 247, 245)
local HERO = {hero = true, skin = W, tee = C3(20, 20, 22), jacket = C3(0, 186, 176), sleeve = C3(0, 186, 176), cuff = C3(0, 122, 118), pants = C3(14, 14, 15), stripes = true, hair = {"hero", "gold"}}
local function extra(m, limb, size, off, col, mat, ex) local s = m:GetAttribute("Scale") local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 p.Size = size * s p.Color = col p.Material = mat or M.SmoothPlastic p:SetAttribute("Limb", limb) p:SetAttribute("Off", CF(off.Position * s) * off.Rotation) if ex then for k, v in ex do p[k] = v end end p.Name = limb == "Head" and "HeadX" or limb p.Parent = m return p end
local hero = rig("Hero", HERO)
-- with contestant number 100
local show = rig("HeroShow", HERO)
extra(show, "Torso", V3(.78, .70, .05), CF(0, .22, -.70), C3(30, 32, 40)) local bib = extra(show, "Torso", V3(.73, .65, .05), CF(0, .22, -.73), C3(255, 255, 255)) do local d = Instance.new("Decal") d.Texture = TEX .. "aw_num.png" d.Face = Enum.NormalId.Front d.Parent = bib end
-- with sunglasses
local sun = rig("HeroSun", HERO) for _, x in {-1, 1} do local g = extra(sun, "Head", V3(.5, .36, .08), CF(x * .29, .12, -.66), C3(18, 20, 28), nil, {Reflectance = .12}) g.Name = "Glasses" extra(sun, "Head", V3(.58, .1, .1), CF(x * .29, .3, -.67), C3(245, 190, 60)).Name = "Glasses" extra(sun, "Head", V3(.07, .09, .7), CF(x * .64, .24, -.36), C3(245, 190, 60)).Name = "Glasses" end extra(sun, "Head", V3(.16, .1, .1), CF(0, .26, -.67), C3(245, 190, 60)).Name = "Glasses"
rig("Lily", {scale = .88, skin = W, shirt = C3(250, 214, 226), sleeve = C3(250, 214, 226), pants = W, skirt = C3(238, 120, 168), shoe = C3(240, 120, 165), sole = C3(250, 250, 250), hair = {"lily", "blonde"}})
local DAD = {scale = 1.12, skin = W, shirt = C3(250, 250, 248), vest = C3(44, 74, 160), sleeve = C3(44, 74, 160), pants = C3(26, 26, 30), belt = C3(70, 46, 34), shoe = C3(48, 34, 28), hair = {"dad", "dark"}}
local dad = rig("Dad", DAD)
-- apron and oven gloves
extra(dad, "Torso", V3(1.5, 1.35, .08), CF(0, .12, -.70), C3(246, 240, 226)) extra(dad, "Torso", V3(1.9, .95, .1), CF(0, -.62, -.71), C3(246, 240, 226)) extra(dad, "Torso", V3(1.92, .14, .12), CF(0, -.16, -.72), C3(214, 70, 62)) extra(dad, "Torso", V3(.9, .5, .06), CF(0, -.62, -.77), C3(214, 70, 62)) for _, x in {-1, 1} do extra(dad, "Torso", V3(.16, .5, .1), CF(x * .55, .95, -.67), C3(214, 70, 62)) extra(dad, "Torso", V3(.1, .14, 1.5), CF(x * 1.09, -.16, -.02), C3(214, 70, 62)) end extra(dad, "Torso", V3(2.2, .14, .1), CF(0, -.16, .66), C3(214, 70, 62))
for _, a in {"RA", "LA"} do extra(dad, a, V3(1.2, .85, 1.2), CF(0, -.72, 0), C3(222, 82, 70)) extra(dad, a, V3(1.24, .2, 1.24), CF(0, -.28, 0), C3(250, 244, 232)) extra(dad, a, V3(.4, .5, .42), CF(a == "RA" and -.68 or .68, -.6, -.2), C3(222, 82, 70)) end
-- teacher: plain cardigan, normal skin
local te = rig("Teacher", {scale = 1.16, skin = C3(226, 176, 138), shirt = C3(250, 246, 236), sleeve = C3(150, 112, 146), pants = C3(74, 66, 92), shoe = C3(92, 60, 44), hair = {"mom", "brown"}})
for _, x in {-1, 1} do extra(te, "Torso", V3(.72, 2.1, .12), CF(x * .7, -.03, -.60), C3(150, 112, 146)) extra(te, "Torso", V3(.07, 2.1, 1.2), CF(x * 1.065, -.03, 0), C3(150, 112, 146)) for k = 0, 2 do if x == 1 then extra(te, "Torso", V3(.12, .12, .05), CF(.43, .4 - k * .5, -.68), C3(240, 220, 180)) end end extra(te, "Head", V3(.46, .05, .05), CF(x * .29, .3, -.655), C3(120, 60, 50)) extra(te, "Head", V3(.46, .05, .05), CF(x * .29, -.04, -.655), C3(120, 60, 50)) extra(te, "Head", V3(.05, .38, .05), CF(x * .52, .13, -.65), C3(120, 60, 50)) extra(te, "Head", V3(.05, .38, .05), CF(x * .07, .13, -.665), C3(120, 60, 50)) end extra(te, "Torso", V3(2.18, 2.1, .1), CF(0, -.03, .60), C3(150, 112, 146))
-- firefighter
local ff = rig("Fire", {scale = 1.12, skin = C3(204, 142, 105), shirt = C3(196, 146, 60), sleeve = C3(196, 146, 60), pants = C3(150, 108, 46), shoe = C3(30, 30, 34), zip = C3(40, 40, 46), belt = C3(40, 40, 46)})
extra(ff, "Torso", V3(2.12, .22, 1.12), CF(0, -.35, 0), C3(240, 236, 120)) extra(ff, "Torso", V3(2.12, .22, 1.12), CF(0, .45, 0), C3(240, 236, 120)) for _, a in {"RA", "LA"} do extra(ff, a, V3(1.1, .2, 1.1), CF(0, -.1, 0), C3(240, 236, 120)) end for _, a in {"RL", "LL"} do extra(ff, a, V3(1.04, .2, 1.04), CF(0, -.3, 0), C3(240, 236, 120)) end
extra(ff, "Head", V3(1.7, .62, 1.62), CF(0, .66, .02), C3(206, 34, 34)) extra(ff, "Head", V3(2, .14, 2.2), CF(0, .4, .14), C3(176, 26, 28)) extra(ff, "Head", V3(.3, .2, 1.5), CF(0, 1.02, .02), C3(176, 26, 28)) extra(ff, "Head", V3(.5, .5, .08), CF(0, .7, -.84), C3(240, 200, 90), M.Metal)
-- kids
local sk = {C3(234, 184, 146), C3(160, 104, 72), C3(204, 142, 105), C3(108, 70, 48), C3(245, 205, 175)}
local ha = {{"dad", "brown"}, {"mom", "dark"}, {"hero", "brown"}, {"lily", "brown"}, {"dad", "blonde"}, {"mom", "ginger"}, {"hero", "ginger"}, {"lily", "dark"}, {"dad", "dark"}, {"mom", "brown"}}
local jean, navy, khaki, grey, black, wht = C3(66, 98, 150), C3(38, 48, 78), C3(176, 146, 104), C3(118, 122, 130), C3(34, 34, 38), C3(248, 248, 244)
--FIT
for i = 1, 20 do local f = FIT[i] f.scale = .9 + (i * 7 % 5) * .03 f.skin = sk[(i * 3) % 5 + 1] f.hair = ha[(i - 1) % 10 + 1] if f.skirt then f.pants = f.skin end rig("Kid" .. i, f) end
-- stagehand: black tee, headset
local sh = rig("Stagehand", {scale = .95, skin = C3(204, 142, 105), shirt = C3(52, 56, 68), print = "star", sleeve = C3(52, 56, 68), short = true, pants = jean, shoe = C3(230, 180, 60), hair = {"mom", "ginger"}}) for _, x in {-1, 1} do extra(sh, "Head", V3(.18, .5, .5), CF(x * .72, .1, 0), C3(30, 32, 40)) end extra(sh, "Head", V3(.08, .08, .7), CF(.7, -.12, -.4), C3(30, 32, 40))
-- crowd
for i = 21, 110 do local a, b = FIT[(i * 7) % 20 + 1], FIT[(i * 11 + 3) % 20 + 1] local h, sa, v = a.shirt:ToHSV() local col = Color3.fromHSV((h + (i * .137)) % 1, math.min(sa, .72), v)
	rig("Kid" .. i, {few = true, shirt = col, pat = a.pat ~= "pin" and a.pat or nil, st = a.st, print = a.print, ink = a.ink, sleeve = i % 3 == 0 and C3(244, 243, 238) or col, short = i % 2 == 0, pants = b.skirt and C3(66, 98, 150) or b.pants, shoe = b.shoe, scale = .88 + (i * 7 % 6) * .03, skin = sk[(i * 3) % 5 + 1], hair = ha[(i * 3) % 10 + 1]}) if i % 12 == 0 then task.wait() end end
--CAST2
Cast.Parent = workspace
return #Cast:GetDescendants()
