"""python v3patch.py: writes the v3 film code. Always starts from src/before_review_v3 (the code of review v2), so it can be run again and again. Then it builds Takes.luau (fix49.py)."""
import subprocess, sys
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; B = R + "src/before_review_v3/"
def rd(n): return open(B + n, encoding="utf-8").read()
def wr(p, t): open(p, "w", encoding="utf-8", newline="\n").write(t)
class T:
    def __init__(s, n): s.n = n; s.t = rd(n)
    def r(s, a, b, k=1):
        assert s.t.count(a) == k, (s.n, s.t.count(a), a[:90]); s.t = s.t.replace(a, b)
    def lines(s, start, new):   # replace the whole line that begins with start
        l = s.t.split("\n"); i = [j for j, x in enumerate(l) if x.startswith(start)]; assert len(i) == 1, (s.n, start, i); l[i[0]] = new; s.t = "\n".join(l)
################################ one round light only
S = T("Stage.luau")
S.r('B .. "gym_window1.png"', 'B .. "lm_window_nomoon.png"')
S.r('local lx, ly, lz = 2.5, 27, 8 ', 'local lx, ly, lz = 0, 27.6, 8 ')
S.r('CF(1, 30, -4) * ANG', 'CF(0, 30, -4) * ANG')
S.r('q[1].Color = on and C3(255, 236, 204) or', 'q[1].Color = on and C3(214, 142, 66) or')   # the rows glow warm, they are no white moons
wr(R + "src/Stage.luau", S.t)
################################ classroom: higher desk, wide frosted window
P = T("Places.luau")
P.r('P(V3(8.4, .34, 3.4), CF(7.4, 3.7, 14.6), WOOD, M.Wood) for _, s in {-1, 1} do P(V3(.4, 3.5, 3.2), CF(7.4 + s * 3.9, 1.78, 14.6), DW, M.Wood) end P(V3(7.6, 3.2, .2), CF(7.4, 1.9, 16.1), DW, M.Wood)',
    'P(V3(9.4, .34, 4.6), CF(7.4, 4.5, 14.7), WOOD, M.Wood) for _, s in {-1, 1} do P(V3(.4, 4.3, 4.4), CF(7.4 + s * 4.4, 2.18, 14.7), DW, M.Wood) end P(V3(8.6, 4.0, .2), CF(7.4, 2.3, 16.8), DW, M.Wood)')
P.r('CF(9.6, 4 + i * .25, 14.8)', 'CF(9.8, 4.8 + i * .25, 14.8)'); P.r('CF(5, 4.2, 14.2)', 'CF(5, 5.0, 14.2)'); P.r('CF(5, 4.66, 14.2)', 'CF(5, 5.46, 14.2)')
P.r('PL.seats = {} for r = 0, 3 do for q = 0, 4 do ', 'PL.seats = {} PL.deskOf = {} for r = 0, 3 do for q = 0, 4 do local n0 = #G:GetChildren() ')
P.r('PL.seats[#PL.seats + 1] = O * d * CF(0, 0, -.1) * ANG(0, pi, 0)', 'PL.seats[#PL.seats + 1] = O * d * CF(0, 0, -.1) * ANG(0, pi, 0) do local l = {} for i, w in G:GetChildren() do if i > n0 then l[#l + 1] = w end end PL.deskOf[#PL.seats] = l end')
P.r('PL.classDoor = frost(CF(-18.9, 0, 10) * ANG(0, rad(-90), 0)) PL.classDoorAt = O * CF(-18.9, 6.6, 10) * ANG(0, rad(-90), 0)',
    'frost(CF(-18.9, 0, 17.6) * ANG(0, rad(-90), 0)) do local cf = CF(-18.9, 5.9, 9.0) * ANG(0, rad(-90), 0) PL.classDoor = P(V3(10, 7.6, .2), cf * CF(0, 0, -.2), C3(222, 236, 238), M.Neon, {CastShadow = false}) for _, s in {-1, 1} do P(V3(.4, 8.3, .5), cf * CF(s * 5.15, 0, -.25), DW, M.Wood) P(V3(10.7, .4, .5), cf * CF(0, s * 3.95, -.25), DW, M.Wood) end P(V3(11.2, .3, 1), cf * CF(0, -4.2, -.5), WOOD, M.Wood) PL.classDoorAt = O * cf end')
wr(R + "src/Places.luau", P.t)
################################ clips 1 to 52
C = T("Clips1.luau")
C.r('for q = 1, 5 do local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.CanQuery = false p.CastShadow = false p.TopSurface = 0 p.BottomSurface = 0 p.Parent = workspace s[q] = {p} end', 'for q = 1, 6 do local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.CanQuery = false p.CastShadow = false p.TopSurface = 0 p.BottomSurface = 0 p.CFrame = CF(0, -400, 0) p.Parent = workspace s[q] = {p} end')
C.r('function K.fingers(i, F, z, n, col, left)', 'function K.fingers(i, F, z, n, col, left, big)')
C.r('* CF(0, -.24 * z, 0) end end\n', '''* CF(0, -.24 * z, 0) end
	-- a big hand for a phone screen: a palm and five blocks with air between them
	if big then local g = big * z local m = s[6][1] m.Color = col m.Size = V3(1.26, .62, .60) * g m.CFrame = a * CF(0, -1.22 * z, 0) for q = 1, 5 do local up = clamp(n - (q - 1), 0, 1) local p = s[q][1] local L = ({.86, .98, .92, .76, .74})[q] p.Size = V3(.25, L, .30) * g local base = q == 5 and a * CF(0, -1.22 * z, 0) * CF((left and .60 or -.60) * g, .05 * g, 0) * ANG(0, 0, rad(left and 52 or -52)) or a * CF(0, -1.22 * z, 0) * CF((-.495 + (q - 1) * .33) * g, -.28 * g, 0) p.CFrame = base * ANG(rad(-150 * (1 - up)), 0, 0) * CF(0, -(L / 2) * g, 0) end end end
''')
C.r('for q = 1, 5 do s[q][1].CFrame = CF(0, -400, 0) end', 'for q = 1, 6 do s[q][1].CFrame = CF(0, -400, 0) end')
C.r('if i ~= skip then local a, tt, face, ex = f(i) set[i]', 'if i ~= skip then local a, tt, face, ex = f(i) if not a then continue end set[i]')
# 8: he sits under the higher desk; two pupils' places are left out, they stood in front of him
C.r('C[8] = {"class", function() daylight(7.4, 12) end, function(t, u) local s = sin(t * 44) who("Principal", 7.4, 14.9, 0, {off = V3(0, -1.98, 0), Torso = {-46, 0, s * .8}, Head = {40, 12 * sin(t * 3), s}, RA = {128 + s, 0, -40}, LA = {84 + s, 0, 26}, RL = {136 + 3 * s, 0, 3 * s}, LL = {136 - 3 * s, 0, 3 * s}}, t, "scared")',
    'local AWAY = {[2] = true, [7] = true} K.desks = {} local function desks(on) for i in AWAY do for _, q in PL.deskOf[i] or {} do if not K.desks[q] then K.desks[q] = q.CFrame end q.CFrame = on and K.desks[q] or CF(0, -400, 0) end end end\nC[8] = {"class", function() daylight(7.4, 12) desks(false) end, function(t, u) local s = sin(t * 44) class(function(i) if AWAY[i] then return nil end local q = AC.sit(t, i) q.Head = {4, clamp(-16 + 5 * sin(i), -30, 0), 0} return q, t, i % 2 == 0 and "curious" or "startled" end) who("Principal", 7.4, 14.6, 0, {off = V3(0, -1.98, 0), Torso = {-20, 0, s * .8}, Head = {22, 12 * sin(t * 3), s}, RA = {62 + s, 0, -30}, LA = {66 + s, 0, 30}, RL = {112 + 3 * s, 0, 4}, LL = {112 - 3 * s, 0, -4}}, t, "scared")')
C.r('{V3(7.4, 2.6, 14), 5.8, 3, 1}, "out", 80) end}', '{V3(7.4, 2.6, 14), 5.8, 3, 1}, "out", 80) end, function() desks(true) end}')
# 9: the outline of the real monster, side on, on all fours (12 pictures of his walk)
a, b = C.t.index('local strips = {} local function shadow('), C.t.index('C[9] = {"class"')
C.t = C.t[:a] + '''local SHP = nil local function shadow(x, ph) if not SHP then local p = Instance.new("Part") p.Name = "ShadowPane" p.Anchored = true p.CanCollide = false p.CanQuery = false p.CastShadow = false p.Transparency = 1 p.Size = V3(10, 7.6, .02) p.Parent = workspace local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Front g.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize = Vector2.new(1000, 760) g.LightInfluence = 0 g.ClipsDescendants = true g.Parent = p SHP = {p = p, l = {}} for i = 0, 11 do local q = Instance.new("ImageLabel") q.BackgroundTransparency = 1 q.BorderSizePixel = 0 q.Image = "rbxasset://bubbleboy/lm_shadow_" .. i .. ".png" q.AnchorPoint = Vector2.new(.5, 1) q.Size = UDim2.fromScale(.86, .86 * 1000 / 760) q.ImageTransparency = 1 q.Parent = g SHP.l[i] = q end end
	if not x then SHP.p.CFrame = CF(0, -400, 0) return end SHP.p.CFrame = PL.classDoorAt * CF(0, 0, -.34) local k = math.floor(ph * 12) % 12 for i, q in SHP.l do q.ImageTransparency = i == k and .1 or 1 q.Position = UDim2.fromScale(x, 1) end end K.shadow = shadow
''' + C.t[b:]
C.r('L.OutdoorAmbient = L.Ambient shadow(-3 + 5.2 * u, true) class(', 'L.OutdoorAmbient = L.Ambient shadow(.42 + .16 * u, .05 + 1.1 * u) class(')
C.r('function() shadow(0, false) end}', 'function() shadow(nil) end}')
# 24: her back stays in front of the doors
C.r('who("Teacher", 9.2, 2, 90,', 'who("Teacher", 8.35, 2, 90,'); C.r('Head = {12 + 5 * b, 0, 6}, RA = {40 + 6 * b, 0, 30 * k}', 'Head = {6 + 4 * b, 0, 6}, RA = {40 + 6 * b, 0, 30 * k}')
wr(R + "src/Clips1.luau", C.t)
################################ clips 53 to 105: nothing new inside the clips
wr(R + "src/Clips2.luau", rd("Clips2.luau"))
D = T("Clips3.luau")
D.r('C[120] = {"hall", none, tick(-1, 4, 9, 12)}', 'C[120] = {"hall", none, tick(4, 4, 9, 12)}')
D.r('who("Teacher", 9.2, 2, 90,', 'who("Teacher", 8.35, 2, 90,'); D.r('Head = {12 + 5 * b, 0, -6}, RA = {40', 'Head = {6 + 4 * b, 0, -6}, RA = {40')
wr(R + "src/Clips3.luau", D.t)
################################ flights
F = T("Flights.luau")
F.r('{3.0, .5, -.06, C3(206, 200, 180)}', '{3.0, .5, -.06, C3(92, 84, 68)}')   # the old clock is no second moon
F.r('local function view(f, t) if type(f[3]) == "function" then return f[3](t) end return val(f[3], 2, t), val(f[3], 3, t), val(f[3], 4, t), val(f[3], 5, t) end', '''local function view0(f, t) if type(f[3]) == "function" then return f[3](t) end return val(f[3], 2, t), val(f[3], 3, t), val(f[3], 4, t), val(f[3], 5, t) end K.view0 = view0
-- Aim: for every picture a small step back (studs) and a small turn (degrees), so that his whole head stays inside the part of a phone screen everybody can see
local AIM = script.Parent:FindFirstChild("Aim") and require(script.Parent.Aim) or {}
local function view(f, t) local p, l, v, r = view0(f, t) if K.noaim then return p, l, v, r end local x = t * 30 local i = math.floor(x + 1e-4) local a = AIM[i] if not a then return p, l, v, r end local b = AIM[i + 1] local w = math.max(0, x - i) if b and w > .001 and i + 1 < math.floor(CUT[f[2] + 1] * 30 + .5) then a = {a[1] + (b[1] - a[1]) * w, a[2] + (b[2] - a[2]) * w, a[3] + (b[3] - a[3]) * w, a[4] + (b[4] - a[4]) * w} end
	local d = l - p local L = d.Magnitude local yaw, pt = math.atan2(d.X, d.Z) + rad(a[2]), math.asin(d.Y / L) + rad(a[3]) local q = p - d.Unit * a[1] return q, q + V3(sin(yaw) * cos(pt), sin(pt), cos(yaw) * cos(pt)) * L, v + a[4], r end''')
F.r('-- from all fours up on two legs', 'K.gallop = gallop\n-- from all fours up on two legs')
# 32: hero and Lily readable from the camera side
F.r('K.kidsLight(1.0) end, function(T, n)\n\tlocal a = (T - T31)', 'K.kidsLight(1.5) end, function(T, n)\n\tK.heroL(-.3, 3.6, HZ, 2, HZ + 11, 1.0, nil, 26) local a = (T - T31)')
# 33, 34: the lamp shows an empty floor, everything goes black, on "behind" the one light shows him
F.r('local on if n == 33 then on = lampOn(u) else on = t > .13 and not (t > .20 and t < .26) end ST.main(on, 2.0) if n == 34 then K.kidsLight(1.7) end local tr = n == 34 and ss(.45, .72, u) or 0',
    'local B0, B1 = 41.51, 42.02 local dark, seenHim = n == 34 and T >= B0 and T < B1, n == 34 and T >= B1 K.dark(dark, light34) local on = not dark if n == 33 then on = lampOn(u) end ST.main(on, 2.0) if seenHim then K.kidsLight(1.5) end local tr = n == 34 and ss(B1 + .06, B1 + .40, T) or 0')
F.r('local k = n == 34 and ss(.35 + a, .62 + a, u) or 0 return {Head = {4 + 6 * k', 'local k = n == 34 and ss(B1 + a, B1 + .3 + a, T) or 0 return {Head = {4 + 6 * k')
F.r('K.heroL(-.3, 4, HZ, 3, HZ - 13, n == 33 and .55 or .9)', 'K.heroL(-.3, 4, HZ, 3, HZ - 13, .95, nil, 18)')
F.r('if n == 34 and t > .10 then local s = t - .10 local p = mix(P.crawl, P.stand, ss(.12, 1.1, s)) p.t = T p.swing = 2 p.jaw = 14 + 18 * ss(.3, .9, s) K.manp(p) K.faceLight(.7) end end)',
    'if seenHim then local s = T - B1 local p = K.loom(T) p.jaw = 16 + 26 * ss(.05, .4, s) K.manp(p, 0, -1.5) K.faceLight(1.0) end end)')
F.r('each(33, 34, function() ST.main(false) ST.fill(V3(-20, 30, -64), V3(2, 0, -16), C3(150, 176, 246), 1.5, 90, 110) ST.up(V3(-6, 29, -44), V3(0, 0, -30), C3(150, 176, 246), 1.2, 60, 140) end,',
    '''function K.loom(T) return with(P.crouch, {chest = CF(0, 7.4, .4) * ANG(rad(-24), rad(2), rad(3)), neck = {{14, 0, 2}, {16, 0, 4}, {16, 0, 4}, {14, 0, 2}}, head = {-12, 2, 9}, t = T, swing = 1.2}) end
local LG = game:GetService("Lighting") local isdark = false
-- everything behind hero and Lily is black: no lamps, no windows, no wall. relight = the light of the clip
function K.dark(on, relight) if on == isdark then return end isdark = on if on then for _, f in {ST.moon, ST.key, ST.rim, ST.fill, ST.up, ST.face} do ST.off(f) end ST.main(false) ST.rows(false) for _, l in ST.pools do l.Brightness = 0 end ST.exit[2].Brightness = 0 ST.exit[1].Color = C3(0, 0, 0) ST.bellLight.Brightness = 0 LG.Ambient = C3(0, 0, 0) LG.OutdoorAmbient = C3(0, 0, 0) LG.EnvironmentDiffuseScale = 0 LG.EnvironmentSpecularScale = 0 for _, q in ST.panes do q[2].Enabled = false q[1].Color = C3(0, 0, 0) end else ST.exit[1].Color = C3(255, 206, 96) ST.night() if relight then relight() end end end
function K.isdark() return isdark end
local function light34() ST.main(false) ST.fill(V3(-20, 30, -64), V3(2, 0, -16), C3(150, 176, 246), 1.5, 90, 110) ST.up(V3(-6, 29, -44), V3(0, 0, -30), C3(150, 176, 246), 1.2, 60, 140) end
each(33, 34, function() K.dark(false) light34() end,''')
F.r('setWash(PL.now == "hall" and (f.wash or 1) or 0)', 'setWash(PL.now == "hall" and not (K.isdark and t >= 41.51 and t < 42.02 - 1e-4) and (f.wash or 1) or 0)')
# 35 to 37: he straightens up out of that pose; hero and Lily keep their light
F.r('p.chest = p.chest * CF(0, -.9 * (1 - g), 0) p.leaf = 128', 'if g < 1 then p = mix(K.loom(T), p, g) end p.leaf = 128')
F.r('p.head = {-10 + 5 * sin(T * 1.5), 30 - 34 * g, 14 - 4 * g} p.jaw = 24 + 6 * sin(T * 2) K.manp(p) K.faceLight(1.05)', 'p.head = {-10 + 5 * sin(T * 1.5) * g, -4 + 6 * (1 - g), 10} p.jaw = 24 + 6 * sin(T * 2) + 18 * (1 - g) K.manp(p, 0, -1.5 * (1 - g)) K.faceLight(1.05) K.heroL(-.3, 4, HZ, 3, HZ - 13, .95, nil, 18)')
wr(R + "src/Flights.luau", F.t)
################################ the takes 6 to 28 and 47 to 153
X = T("film_takes.luau")
X.r('{q(9), V3(1.6, 3.4, 9.4), V3(6.4, 3.2, 15), 66, 0}, {q(9, .35), V3(1.4, 4.8, 9.6), V3(-12, 6, 10.4), 68, 1}, {q(10), V3(-4.2, 5.4, 9.4), V3(-18.4, 6.5, 10), 66, 2}})',
    '{q(9), V3(1.6, 3.4, 9.4), V3(6.4, 3.2, 15), 66, 0}})\ntake(9, 9, {{q(9), V3(.6, 5.2, 9.2), V3(-18.4, 5.6, 9.0), 66, 0}, {q(10), V3(-4.4, 5.5, 9.1), V3(-18.4, 5.8, 9.0), 66, 1}})'); X.r('take(8, 9, {', 'take(8, 8, {')
# 15, 16: Max runs past with a wide gap, then steps in front of hero
X.r('local hop = 1.5 * sin(clamp((u - .28) / .3, 0, 1) * pi) K.hero(calm, t, u > .4 and "curious" or bored, 0, 2.2, 5.8) K.who("Max", .1, 1.4, 180 * k - 10,', 'local hop = 1.5 * sin(clamp((u - .28) / .3, 0, 1) * pi) K.hero(calm, t, u > .4 and "curious" or bored, 24 * k, 3.4, 6.2) K.who("Max", -1.4, .8, -10 - 126 * k,')
X.r('take(15, 16, {', '''do local old = C[15][3] local who0 = K.who C[15][3] = function(t, u, D, st) K.who = who0 local k = 1 - (1 - clamp(u / .62, 0, 1)) ^ 2 local z = 34 - 32 * k K.laneX = -4.2 + 2.8 * ss(3.4, 2.0, z) old(t, u, D, st) end end
take(15, 16, {''')
# 17 to 20: the big hand, one finger down on every word
X.r('take(17, 20, {', '''local function up5(T) local n = 5 for _, c in {22.64, 23.18, 23.62, 24.06} do n -= clamp((T - c + .04) / .10, 0, 1) end return n end K.up5 = up5
for n = 18, 20 do C[n][3] = function(t, u, D) local T = t + CUT[n] local tw = n == 20 and (t % .24) < .10 and u > .25 local F = K.who("Max", 0, 0, 0, {Head = {4, 0, 5}, Torso = {0, 0, 0}, RA = {168, 0, 14}, LA = {16, 0, 34}}, T, "proud") K.fingers(1, F, 1, up5(T), C3(204, 142, 105), false, 1.25) K.hero({Head = {2, 0, tw and 3 or 0}, RA = {3, 0, 6}, LA = {2, 0, -6}}, T, tw and "strain" or bored) end end
local MAXP = V3(2.6, 0, .4) local function maxAt(T, n) local k = ss(q(17, .55), q(18), T) local x, z = 3.2 + (MAXP.X - 3.2) * k, .9 + (MAXP.Z - .9) * k local c = K.view(K.takeOf(18), T) local a = math.deg(math.atan2(-(c.X - x), -(c.Z - z))) return {x, z, -48 + (a + 48) * k} end
take(17, 20, {''')
X.r('hero = {-.8, 3.4, 0}, max = {3.2, .9, -48}, cast = ring', 'hero = {-1.8, 3.8, -10}, max = maxAt, cast = ring')
# 23, 24: nobody lies under the teacher
X.r('cast = fall(q(23) - .15, 20)})', 'cast = function(T) local l = fall(q(23) - .15, 20)(T) l[2] = l[12] l[12] = nil return l end})')
X.r('hero = {1.7, 6, 20}, lily = {-1.6, 6, -20}', 'hero = {2.25, 6, 14}, lily = {-2.15, 6, -14}')
# 63, 64 / 68 to 70: brighter on the people
X.r('hero = {9.6, -16.6, 170}, lily = {13, -17.4, 170}})', 'hero = {6.2, -16.2, 176}, lily = {9.8, -16.6, 172}, focus = V3(6.5, 3.6, -16.4), from = V3(-3, 6, -12), hb = 1.2, hr = 30, kids = 1.75, light = function() ST.key(V3(5, 11, -40), V3(-1, 2, -17), C3(226, 224, 238), 1.0, 56, 84) end})')
X.r('hero = {3.6, -14.6, 180}, lily = {7.2, -14.8, 180}, see = {{V3(-5.6, 2, -15), 0, 99, 2}}})', 'hero = {3.6, -14.6, 180}, lily = {7.4, -14.8, 180}, see = {{V3(-5.6, 2, -15), 0, 99, 2}}, focus = V3(-4, 3.6, -15), from = V3(-9, 6, -7), hb = 1.25, hr = 34, kids = 1.75})')
# 65: hero still hops, Lily and other kids stand in front of the slamming doors
X.r('take(65, 65, {', '''do local old = C[65][3] C[65][3] = function(t, u, D, st) old(t, u, D, st) local T = t + CUT[65] K.hero("hop", T, worried, 30, nil, nil, .5) K.lily("scared", T, scared, 20) end end
take(65, 65, {''')
X.r('{q(66), V3(-13, 7, 8.8), V3(-26, 6.6, 16.4), 72, 0}})', '''{q(66), V3(-13, 7, 8.8), V3(-26, 6.6, 16.4), 72, 0}}, {hero = {-2.4, 12.6, -40}, lily = {-6.2, 12.9, -50}, focus = V3(-4.4, 3.6, 12.8), from = V3(8, 6, -8), hb = 1.2, hr = 34,
	cast = function(T) local l = {} for i, p in {{13.6, 12.7, -70}, {9.6, 13.0, -60}, {5.4, 12.6, -75}, {-13, 12.9, -60}, {-19.4, 12.6, -70}, {-23.8, 13.0, -60}} do l[i + 3] = {i + 3, p[1], p[2], p[3], i % 2 == 0 and "hop" or "scared", T, i % 2 == 0 and startled or scared, i % 2 == 0 and .5 or nil} end return l end, light = function(T, n, t, u) local x = 22 - 40 * u ST.key(V3(x + 4, 12, -8), V3(x - 9, 4, 14), C3(226, 230, 248), 1.3, 60, 100) end})''')
# 74: Lag, Lily and two others before the wall
X.r('take(73, 75, {', '''do local old = C[74][3] C[74][3] = function(t, u, D, st) old(t, u, D, st) local T = t + CUT[74] K.kids{{6, -12.6, 12.8, -60, "scared", T, startled}, {12, -17.2, 13.0, -70, "scared", T, scared}, {15, -21.6, 12.7, -60, "scared", T, startled}} K.hero(AC.worried(T, 1), T, startled) K.lily("scared", T, scared) end end
take(73, 75, {''')
X.r('hero = {5, -15.4, 180}, lily = {8.8, -14.6, 180}, from = FACE, hr = 34, hb = 1.2})', 'hero = function(T, n) return n == 74 and {4.4, 12.7, -50} or {5, -15.4, 180} end, lily = function(T, n) return n == 74 and {.4, 12.9, -60} or {8.8, -14.6, 180} end, from = FACE, hr = 34, hb = 1.2, light = function(T, n, t, u) if n == 74 then local x = 20 - 40 * u ST.key(V3(x + 4, 12, -8), V3(x - 9, 4, 14), C3(226, 230, 248), 1.3, 60, 100) ST.heroL(V3(9, 9, 4), V3(2.4, 3.6, 12.8), C3(255, 232, 210), 1.1, 26, 60) end end})')
X.r('local bored, worried, scared = "bored", "worried", "scared"', 'local bored, worried, scared, startled = "bored", "worried", "scared", "startled"')
wr(R + "tools/v2parts/film_takes.luau", X.t)
# Max's lane in clip 15
C.r('who("Max", 0, z, 0, q, t, "proud") for i = 0, 3 do K.crumbs(PL.nowO * V3(.8 - i * .5, .1, z - 1)', 'local lx = K.laneX or 0 who("Max", lx, z, 0, q, t, "proud") for i = 0, 3 do K.crumbs(PL.nowO * V3(lx + .8 - i * .5, .1, z - 1)'); wr(R + "src/Clips1.luau", C.t)
exec(open("v3b.py", encoding="utf-8").read())
exec(open("v3c.py", encoding="utf-8").read())
exec(open("v3d.py", encoding="utf-8").read())
exec(open("v3e.py", encoding="utf-8").read())
exec(open("v3f.py", encoding="utf-8").read())
################################ clip 21 begins on the scream (frame 734)
import json
c = json.load(open(R + "source/cuts.json")); c[20] = 734 / 30; c = [NEWCUT[i + 1] / 30 if i + 1 in NEWCUT else x for i, x in enumerate(c)]; json.dump(c, open(R + "source/cuts.json", "w"))
wr(R + "src/Cuts.luau", "return {" + ",".join(f"{x:.6f}" for x in c) + "}\n")
f = open(R + "src/Film.luau", encoding="utf-8").read()
print(subprocess.run([sys.executable, "fix49.py"], capture_output=True, text=True).stdout)
import os
if not os.path.exists(R + "src/Aim.luau"): wr(R + "src/Aim.luau", "return {}\n")
p = R + "tools/filmio.py"; f = open(p, encoding="utf-8").read()
if '"Aim"' not in f: f = f.replace('"Cuts", "Clips1"', '"Cuts", "Aim", "Clips1"'); wr(p, f)
print("v3 code in")
