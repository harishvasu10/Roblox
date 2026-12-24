# third part of the v3 changes, run by v3patch.py after v3b.py (S, P, C, D, F, X, FI, E, B0 are the open files)
import re
################################ Lag and Lily never touch: more room between their places
C.r('K.HX, K.LX = 1.5, -2.2', 'K.HX, K.LX = 1.9, -2.7')
def apart(t, least=4.6):
    """hero = {x, z}, lily = {x, z} that stand side by side: at least 4.6 studs from middle to middle"""
    def f(m):
        hx, hz, lx, lz = map(float, (m[2], m[3], m[6], m[7])); d = abs(hx - lx)
        if abs(hz - lz) > 2.5 or d >= least: return m[0]
        e = (least - d) / 2 * (1 if hx > lx else -1); return f"{m[1]}{hx + e:.2f}, {m[3]}{m[4]}{m[5]}{lx - e:.2f}, {m[7]}"
    return re.sub(r'(hero = \{)(-?[\d.]+), (-?[\d.]+)([^}]*\}, )(lily = \{)(-?[\d.]+), (-?[\d.]+)', f, t)
X.t = apart(X.t)
################################ 8: microphone and hands in the air before his chest, legs flat on the floor
C.r('RA = {62 + s, 0, -30}, LA = {66 + s, 0, 30}, RL = {112 + 3 * s, 0, 4}, LL = {112 - 3 * s, 0, -4}', 'RA = {146 + s, 0, -12}, LA = {138 + s, 0, 14}, RL = {88 + 2 * s, 0, 7}, LL = {88 - 2 * s, 0, -7}'); C.r('Torso = {-20, 0, s * .8}, Head = {22, 12 * sin(t * 3), s}', 'Torso = {-48, 0, s * .8}, Head = {44, 12 * sin(t * 3), s}')
X.r('{q(9), V3(1.6, 3.4, 9.4), V3(6.4, 3.2, 15), 66, 0}}', '{q(9), V3(2.0, 2.4, 7.4), V3(7.3, 2.7, 14.4), 66, 0}}')
################################ 9: near black outline with teeth and claws on a pale grey-blue pane, all of it over the window sill, two steps across
P.r('CF(-18.9, 5.9, 9.0)', 'CF(-18.9, 7.0, 9.0)'); P.r('PL.classDoor = P(V3(10, 7.6, .2), cf * CF(0, 0, -.2), C3(222, 236, 238)', 'PL.classDoor = P(V3(10, 7.6, .2), cf * CF(0, 0, -.2), C3(150, 160, 172)')
C.r('g.Parent = p SHP = {p = p, l = {}}', 'g.Parent = p local bg = Instance.new("Frame") bg.Size = UDim2.fromScale(1, 1) bg.BorderSizePixel = 0 bg.BackgroundColor3 = C3(112, 136, 160) bg.Parent = g SHP = {p = p, l = {}}'); C.r('lm_shadow_', 'lm_shadow3_'); C.r('UDim2.fromScale(.86, .86 * 1000 / 760)', 'UDim2.fromScale(.72, .72 * 1000 / 760)'); C.r('i == k and .1 or 1 q.Position = UDim2.fromScale(x, 1)', 'i == k and .02 or 1 q.Position = UDim2.fromScale(x, .985)')
C.r('shadow(.42 + .16 * u, .05 + 1.1 * u)', 'shadow(.33 + .22 * u, .05 + 1.9 * u)')
X.r('{q(9), V3(.6, 5.2, 9.2), V3(-18.4, 5.6, 9.0), 66, 0}, {q(10), V3(-4.4, 5.5, 9.1), V3(-18.4, 5.8, 9.0), 66, 1}', '{q(9), V3(1.6, 5.8, 9.2), V3(-18.4, 6.4, 9.0), 66, 0}, {q(10), V3(-3.0, 6.2, 9.1), V3(-18.4, 6.7, 9.0), 66, 1}')
################################ 15: both whole in the picture while Max runs past
X.r('{q(15, .28), V3(7.0, 3.9, -2.5), V3(-.8, 3.4, 12), 70, -2}, {q(15, .62), V3(5.4, 3.4, -7.5), V3(.2, 3.4, 2.6), 68, 0}, {q(16, .3), V3(-4.5, 3.8, -8), V3(1, 3.5, 3.4), 66, 1}', '{q(15, .28), V3(5.2, 4.0, -10), V3(.2, 3.5, 7), 70, -2}, {q(15, .62), V3(3.6, 3.7, -12.5), V3(.3, 3.5, 3.4), 68, 0}, {q(16, .3), V3(-3.6, 3.8, -9.4), V3(1, 3.5, 3.4), 66, 1}')
################################ 18 to 20: the arm goes straight up from the shoulder; folded fingers lie flat in the palm, the thumb first
X.r('LA = {166, 0, -16}, RA = {16, 0, -30}', 'LA = {177, 0, -3}, RA = {14, 0, 12}')
C.r('p.CFrame = base * ANG(rad(-150 * (1 - up)), 0, 0) * CF(0, -(L / 2) * g, 0) end end end', '''if up < 1 then local w = 1 - up if q == 5 then p.CFrame = (base * CF(0, -(L / 2) * g, 0)):Lerp(a * CF(0, -1.22 * z, 0) * CF((left and .10 or -.10) * g, .16 * g, .37 * g) * ANG(0, 0, rad(left and 84 or -84)), w) else local L2 = L + (.36 - L) * w p.Size = V3(.29, L2, .30) * g p.CFrame = base * CF(0, 0, .36 * g * w) * ANG(rad(-178 * w), 0, 0) * CF(0, -(L2 / 2) * g, 0) end else p.CFrame = base * CF(0, -(L / 2) * g, 0) end end end end''')
################################ 24: one cup. It leaves her hand, falls, and lies beside the coffee
FI.r(', {V3(.62, .52, .52), CF(-.9, .27, -.6) * ANG(0, .7, 0), C3(250, 250, 246), nil, {Shape = Enum.PartType.Cylinder}}})', '}) K.cup = thing({{V3(.62, .52, .52), CF(), C3(250, 250, 246), nil, {Shape = Enum.PartType.Cylinder}}})\nlocal cupHid = false function K.cupOn(on) if on == not cupHid then return end cupHid = not on for _, q in ST.parts.Teacher do if q[1].Name == "Cup" then q[1].Transparency = on and 0 or 1 end end for _, p in ST.Cast.Teacher:GetDescendants() do if p:IsA("BasePart") and p.Name == "Cup" then p.Transparency = on and 0 or 1 end end end')
FI.r('K.endFingers() PL.quiet() ', 'K.endFingers() PL.quiet() if not K.cupOut then K.cupOn(true) end K.cupOut = nil ')
i = C.t.index('C[24] = {'); a, b = C.t[:i], C.t[i:]
b = b.replace('t, "joy") if u > .35 then K.put(K.coffee, PL.nowO * CF(5.2, 0, -.6) * ANG(0, 1.2, 0), clamp((u - .35) * 4, .15, 1)) end', '''t, "joy") local T0 = .30 * D if t >= T0 then K.cupOut = true K.cupOn(false) local w = clamp((t - T0) / .30, 0, 1) local to = PL.nowO * V3(4.5, .27, -1.0) if not K.cupFrom or K.cupN ~= t and t - T0 < .05 then K.cupFrom = (FT.RA * CF(0, -1.0, -.66)).Position end local from = K.cupFrom local r = clamp((t - T0 - .30) / .35, 0, 1) local at = from:Lerp(to, w) + V3(0, (from.Y - to.Y) * (w - w * w) * .9, 0) + PL.nowO:VectorToWorldSpace(V3(-.7 * (1 - (1 - r) ^ 2), 0, .1 * r)) K.put(K.cup, CF(at) * PL.nowO.Rotation * ANG(0, .5 + .6 * r, 0) * ANG(r * 2.4, 0, (1 - w) * 2.2)) end if t > T0 + .24 then K.put(K.coffee, PL.nowO * CF(5.2, 0, -.6) * ANG(0, 1.2, 0), clamp((t - T0 - .24) * 4, .15, 1)) end''', 1)
b = b.replace('local b = sin(t * 21) who("Teacher"', 'local b = sin(t * 21) local FT = who("Teacher"', 1).replace('t - .25 * D, 14, C3(96, 58, 34)', 't - .30 * D, 14, C3(96, 58, 34)', 1)
assert 'K.cupOut' in b and 'local FT' in b; C.t = a + b
# she sits ON the floor in 24 and 126
C.r('off = V3(0, -2 * k, 0)', 'off = V3(0, -1.5 * k, 0)'); D.r('off = V3(0, -2 * k, 0)', 'off = V3(0, -1.5 * k, 0)')
################################ 33 to 35: the same light on Lag and Lily all the time; in 34 the one lamp hangs right over him
S.r('ST.beam = bm', 'ST.beam = bm for _, o in {e0} do o.Name = "LampTop" end local LB = {} for _, o in H:GetDescendants() do if o:IsA("BasePart") and (o == e0 or o == ST.disc or math.abs(o.Position.X - lx) < .3 and math.abs(o.Position.Z - lz) < .3 and o.Position.Y > 25) then LB[#LB + 1] = {o, o.CFrame} end end local lz0 = 0 function ST.lampAt(d) if d == lz0 then return end lz0 = d for _, q in LB do q[1].CFrame = q[2] + V3(0, 0, d) end end')
FI.r('function F.at(t) K.now = t', 'function F.at(t) K.now = t ST.lampAt(t >= 42.02 - 1e-4 and t < CUT[38] - 1e-4 and -21 or 0)')
################################ 56 to 58: kids near the lens keep their arms down
i = X.t.index('take(56, 58, {'); X.t = X.t[:i] + X.t[i:].replace('0, 99, 2}}, near = 4})', '0, 99, 2}}, near = 4, calm = 20})', 1)
B0.r('if not a then a, b, c, d = T0.o.act(T, i, p) end return a, b, c,', 'if not a then a, b, c, d = T0.o.act(T, i, p) end if T0.o.calm and (p - ST.cf.Position).Magnitude < T0.o.calm then a, b, d, e = {Torso = {0, 3 * sin(T * 2 + i), 0}, Head = {2, 10 * sin(T * 1.3 + i * 2), 0}, RA = {6, 0, 3}, LA = {6, 0, -3}}, T, nil, nil end return a, b, c,')
################################ 70: the picture starts at the MAX locker, the door is seen shutting; its own short take
X.r('{q(69, .74), V3(-19, 6.8, -9), V3(-5, 6, -5), 68, 1}, {q(70), V3(-9.6, 6.2, 7.0), V3(6, 4.6, 15), 66, 0}, {q(71), V3(1.6, 5.0, 4.6), V3(7.0, 4.2, 15), 64, 0}}', '{q(70), V3(-19, 6.8, -10), V3(-5, 6, -6), 68, 1}}')
X.r('take(68, 70, {', 'take(68, 69, {'); X.r('gone = function(w, T) return w == "Max" and T >= q(70) end, run = function(T, n) if n == 70 then ST.key(V3(-4, 10, 4), V3(7, 4, 16), C3(226, 230, 248), 1.2, 44, 80) end end, ', '')
X.r('take(71, 72, {', 'take(70, 70, {{q(70), V3(13.6, 5.2, .5), V3(6.8, 4.6, 15), 62, 0}, {q(71), V3(11.4, 4.9, 2.6), V3(7.0, 4.3, 15), 60, 0}}, {lone = true, man = false, nohero = true, nolily = true, run = function() ST.key(V3(12, 11, 2), V3(7, 4, 16), C3(226, 230, 248), 1.5, 44, 70) end})\ntake(71, 72, {')
################################ 77: his arms come down beside them, not through them; nobody near the lens
X.r('hero = {3.4, -17.6, 0}, lily = {-7, -15.4, 170}, manAt', 'hero = {3.2, -19.4, 0}, lily = {-4.6, -20.2, 170}, far = 16, manAt')
################################ 105: Lag stands beside the path of the camera
X.r('hero = {2.3, -24, 176}, from = V3(6, 6, -11)', 'hero = function(T, n) return n == 105 and {5.6, -14.6, 200} or {2.3, -24, 176} end, from = V3(6, 6, -11)')
################################ 145, 146: Lily is in the picture from the start, his arms lie close, both faces in the free part of the screen
D.r('- 11 * (1 - a)', '- 6.6 * (1 - a)'); D.r('RA = {24 * (1 - e), 0, 34 + 20 * e}, LA = {24 * (1 - e), 0, -34 - 20 * e}', 'RA = {24 * (1 - e), 0, 34 - 14 * e}, LA = {24 * (1 - e), 0, -34 + 14 * e}')
X.r('{q(145), V3(-8.4, 3.8, -6.6), V3(-6, 3.4, -15.4), 70, -3}, {q(145, .3), V3(-4, 3.6, -5.4), V3(-1.4, 3.2, -15.4), 70, -1}, {q(146), V3(.2, 4.4, -5.6), V3(.7, 1.9, -15.4), 66, 0}, {q(147), V3(3.4, 4.6, -5.8), V3(.7, 2.0, -15.4), 64, 1}', '{q(145), V3(-7.0, 4.0, -4.4), V3(-4.6, 3.4, -15.4), 70, -3}, {q(145, .3), V3(-4, 4.0, -4.4), V3(-1.6, 3.2, -15.4), 70, -1}, {q(146), V3(.6, 5.0, -5.0), V3(1.3, 2.3, -15.4), 66, 0}, {q(147), V3(3.8, 5.2, -5.2), V3(1.3, 2.4, -15.4), 64, 1}')
wr(R + "src/Film.luau", FI.t); wr(R + "src/Stage.luau", S.t); wr(R + "src/Clips3.luau", D.t); wr(R + "tools/v2parts/takes_base.luau", B0.t)
wr(R + "tools/v2parts/film_takes.luau", X.t); wr(R + "src/Places.luau", P.t); wr(R + "src/Clips1.luau", C.t)
# somebody a clip only looked up for the flow of movement must not stay in the picture
FI.r('if not seen[n] and sc[n] ~= false then', 'if not seen[n] and (sc[n] ~= false or ST.Cast[n]:FindFirstChildWhichIsA("BasePart", true).Position.Y > -60) then')
# legs and shoes throw a shadow too, or a body seems to float
FI.r('local FAR = CF(0, -500, 0)', 'for _, n in {"Hero", "HeroShow", "HeroSun", "Lily", "Max", "Teacher", "Principal"} do local m = ST.Cast:FindFirstChild(n) if m then for _, p in m:GetDescendants() do if p:IsA("BasePart") and p.Transparency < 1 and p.Size.Magnitude > .9 then p.CastShadow = true end end end end local FAR = CF(0, -500, 0)')
wr(R + "src/Film.luau", FI.t)
# 33, 34: one light for Lag and Lily before, in and after the dark
F.r('C3(150, 176, 246), .7, 90, 110)', 'C3(150, 176, 246), .42, 90, 110)'); F.r('C3(150, 176, 246), .75, 60, 140) end', 'C3(150, 176, 246), .5, 60, 140) end')
F.r('if seenHim then K.kidsLight(1.5) end ', '')
wr(R + "src/Flights.luau", F.t)
################################ the owner's notes on clip 19: Lily's small hand for everybody who counts; no arm goes into the own body
X.r('K.fingers(1, F, 1, up5(T), C3(204, 142, 105), true, 1.35)', 'K.fingers(1, F, .98, up5(T), C3(204, 142, 105), true)')
S.r("function ST.pose(n, root, q, f) q = q or {}", "local function inward(a, s) if not a then return a end local x, z = a[1] or 0, a[3] or 0 local m = math.clamp((x - 45) * .58, 0, 45) if z * s < -m then return {x, a[2] or 0, -m * s} end return a end\nfunction ST.pose(n, root, q, f) q = q or {} if q.RA and typeof(q.RA) == 'table' or q.LA and typeof(q.LA) == 'table' then local o = {} for k, v in q do o[k] = v end o.RA, o.LA = inward(q.RA, 1), inward(q.LA, -1) q = o end")
wr(R + "src/Stage.luau", S.t)
# the hug: her head beside his, her hands on his shoulders when she sits up
D.r('Head = {4 + 24 * e - 16 * up, 26 * up, 0}', 'Head = {4 - 8 * e, 26 * up, 0}'); D.r('q = {Head = {28 - 20 * up, 30 * up, 0}, RA = {178 - 148 * up, 0, 0}, LA = {178 - 148 * up, 0, 0}', 'q = {Head = {-4 + 12 * up, 30 * up, 0}, RA = {178 - 74 * up, 0, 6 * up}, LA = {178 - 74 * up, 0, -6 * up}')
# 112, 113: his teeth stop just before Lag
D.r('HZ + .78 + 1.0 * (1 - k)', 'HZ + 1.12 + 1.0 * (1 - k)')
wr(R + "src/Clips3.luau", D.t); wr(R + "tools/v2parts/film_takes.luau", X.t)