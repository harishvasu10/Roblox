# second part of the v3 changes, run by v3patch.py (S, P, C, D, F, X are the open files)
FI = T("Film.luau")
# the wet floor showed the lamp a second time: dry floor everywhere
FI.r('ST.dry(k == 1 or k == 71 or k == 140 or k == 75 or k == 80 or k == 87 or k == 106 or K.dryTake and K.dryTake[k])', 'ST.dry(true)')
FI.r('b or 1.05, 28, 42) end', '(b or 1.05) * (K.FL or 1.5), 34, 44) end')      # he stands farther from the camera now, so his face gets more light
FI.r('function F.at(t) local k = 1', 'function F.at(t) K.now = t local k = 1')
FI.r('K.endFingers() ', 'K.endFingers() PL.quiet() ')
wr(R + "src/Film.luau", FI.t)
# the loudspeaker: the box stays still on the wall, only the cone in front pulses with his voice, thin rings come out
P.r('function PL.shake(sp, t, a) for i, q in sp do q[1].CFrame = q[2] * CF(a * .10 * sin(t * 71), a * .10 * sin(t * 83 + 1), 0) * ANG(0, 0, a * .05 * sin(t * 64)) end end',
'''local LOUD = script.Parent:FindFirstChild("Loud") and require(script.Parent.Loud) or "" local SPK = {} PL.loud = function(t) local i = math.floor((t or 0) * 30 + 1e-3) + 1 return (tonumber(LOUD:sub(i, i)) or 0) / 9 end
function PL.shake(sp, t, a) local s = SPK[sp] local b0, kk = sp[1][2], sp[1][1].Size.X / 3 if not s then s = {disc = {}, ring = {}} SPK[sp] = s local par = sp[1][1].Parent
		for i, q in {{.98, .16, C3(52, 48, 46)}, {.84, .22, C3(22, 21, 22)}, {.52, .28, C3(66, 62, 60)}, {.24, .36, C3(150, 140, 122)}} do local p = Instance.new("Part") p.Shape = Enum.PartType.Cylinder p.Anchored = true p.CanCollide = false p.CanQuery = false p.CastShadow = false p.TopSurface = 0 p.BottomSurface = 0 p.Material = M.SmoothPlastic p.Color = q[3] p.Parent = par s.disc[i] = {p, q[1] * kk, q[2] * kk} end
		local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.CanQuery = false p.CastShadow = false p.Transparency = 1 p.Size = V3(6.4 * kk, 6.4 * kk, .02) p.CFrame = b0 * CF(0, 0, -.95 * kk) p.Parent = par local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Front g.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize = Vector2.new(640, 640) g.LightInfluence = 0 g.Parent = p s.gui = g
		for i = 1, 3 do local f = Instance.new("Frame") f.AnchorPoint = Vector2.new(.5, .5) f.Position = UDim2.fromScale(.5, .5) f.BackgroundTransparency = 1 f.Parent = g local c = Instance.new("UICorner") c.CornerRadius = UDim.new(.5, 0) c.Parent = f local k = Instance.new("UIStroke") k.Thickness = 4 k.Color = C3(255, 250, 236) k.Parent = f s.ring[i] = {f, k} end end
	s.used = true local T = PL.filmNow and PL.filmNow() or t local l = math.min(1, PL.loud(T) * math.min(1.3, .7 + a * .5)) local w = sin(T * 97) for i, q in s.disc do local up = l * (i == 1 and 0 or .10 + .05 * i) local r = q[2] * 2 * (1 + (i > 1 and .10 * l * (.6 + .4 * w) or 0)) q[1].Size = V3(q[3], r, r) q[1].CFrame = b0 * CF(0, 0, -.44 * kk - (i - 1) * .05 * kk - up * kk * (.65 + .35 * w)) * ANG(0, rad(90), 0) end
	for i = 3, #sp do sp[i][1].CFrame = sp[i][2] * CF(.012 * l * sin(T * 131 + i), .012 * l * sin(T * 149 + i * 2), 0) end
	s.gui.Enabled = l > .08 for i, q in s.ring do local h = (T * 1.7 + i / 3) % 1 local d = .34 + .62 * h q[1].Size = UDim2.fromScale(d, d) q[2].Transparency = 1 - (1 - h) * .62 * math.min(1, l * 1.6) end if PL.dust and l > .1 then PL.dust((b0 * CF(0, -1.2 * kk, -.3 * kk)).Position, T % .8, 5) end end
function PL.quiet() for _, s in SPK do if not s.used then s.gui.Enabled = false for i, q in s.disc do q[1].Size = V3(q[3], q[2] * 2, q[2] * 2) end end s.used = false end end''')
C.r('function K.speak(t, a)', 'PL.filmNow = function() return K.now end PL.dust = function(at, t, n) K.crumbs(at, t, n, DUST, .5, .1, false, .07) end\nfunction K.speak(t, a)')
# which lockers shut in which order: every second one of the back wall first (65), the others in one row (74)
C.r('and i % 3 == 0 then G1[#G1 + 1] = n end end K.G1 = G1', 'and (i <= #ST.NAMES and i % 2 == 0 or i > #ST.NAMES and i % 3 == 0) then G1[#G1 + 1] = n end end K.G1 = G1 local ROW = {} K.ROW = ROW for i, n in ST.ALL do if not table.find(NINE, n) and n ~= "MAX" and not table.find(G1, n) then ROW[#ROW + 1] = {n, i <= #ST.NAMES and (17 - i) * 2.35 or nil} end end')
E = T("Clips2.luau")
E.r('for i, n in K.G1 do K.bang(n, t, .12 + i / #K.G1 * .9) end', 'K.bangs = {} for i, n in K.G1 do local q = table.find(ST.NAMES, n) local x = q and (17 - q) * 2.35 local c = x and clamp((12 - x) / 38 * D + (x > 12 and 2 * (x - 12) / 38 * D or 0), 0, D - .2) + .13 or .2 + i * .05 if n == "NORA" then c = .13 end K.bang(n, t, c - .10) if x and D > 0 then K.shake(t, c, .10) end end')
E.r('K.shake(t, .06, .5) K.shake(t, .72, .12) K.crumbs((LM.F.door', 'K.shake(t, .13, .4) K.crumbs(V3(16.4, 1.2, 14.4), t - .13, 12, DUST, 2.4, 1.4, false, .12) K.crumbs((LM.F.door')
E.r('K.bang("MAX", t, .06)', 'K.bang("MAX", t, .03) K.crumbs(V3(7, .8, 14.4), t - .13, 16, DUST, 2.6, 1.6, false, .13)'); E.r('K.shake(t, .12, .3) end}', 'K.shake(t, .13, .4) end}')
# 73: his own door bangs shut on each of the three words
a = E.t.index('C[73] = {"hall"'); b = E.t.index('C[74] = {"hall"')
E.t = E.t[:a] + '''K.S73 = {.13, .50, 1.10} -- the three times his door hits
C[73] = {"hall", none, function(t, u, D) local n, from = 1, -.35 for i, c in K.S73 do if t > c + .06 then n = i + 1 from = c + .06 end end local c = K.S73[n] or D + .35 local op = 1 if t > c - .10 then op = 1 - clamp((t - c + .10) / .10, 0, 1) ^ 2 elseif n > 1 then op = ss(from, from + .13, t) end manp(with(P.crawl, {leaf = 150 * op, door = 44 * op, t = t * 2, swing = 3, jaw = 40}))
	local xs = {-3, 1.5, -5} if n <= 3 then local k = clamp((t - from - (n > 1 and .04 or 0)) / (c - .08 - from), 0, 1) local q = K.pull(V3(xs[n], 0, -14.5), k) if k < .97 then K.kids{{({5, 11, 16})[n], q.X, q.Z, 0, {off = V3(0, q.Y, 0), Torso = {-12, 0, 6 * sin(t * 24)}, Head = {14, 12 * sin(t * 25), 0}, RA = {120 + 20 * sin(t * 28), 0, 16}, LA = {120 + 20 * sin(t * 27 + 1), 0, -16}, RL = {-26 + 14 * sin(t * 26)}, LL = {-20 - 14 * sin(t * 26)}}, t, "yell"}} end K.reach(op > .05 and (1 - .74 * k) * op or 0, t, V3(q.X, 0, q.Z + .6), 0) end
	for _, e in K.S73 do K.shake(t, e, .5) K.crumbs(K.gap(), t - e, 14, DUST, 4, 2, false, .13) end for _, r in K.ROW do ST.locker(r[1], 1) end end}
''' + E.t[b:]
a = E.t.index('C[74] = {"hall"'); b = E.t.index('local NP = {')
E.t = E.t[:a] + '''-- 74: his chest door slams, then the name lockers on the wall behind him slam one after the other
local WR = {} for _, r in K.ROW do if r[2] then WR[#WR + 1] = r end end table.sort(WR, function(p, q) return p[2] > q[2] end) K.C74 = {} for i, r in WR do K.C74[i] = .27 + (i - 1) * .078 end
C[74] = {"hall", none, function(t, u, D) local op = t < .13 and 1 - clamp((t - .03) / .10, 0, 1) ^ 2 or 0 manp(with(P.crawl, {leaf = 150 * op, door = 44 * op, t = t * 2, swing = 2, jaw = 34})) K.shake(t, .13, .5) K.crumbs(K.gap(), t - .13, 16, DUST, 4, 2, false, .14) for i, r in WR do K.bang(r[1], t, K.C74[i] - .10) if t > K.C74[i] and t < K.C74[i] + .3 then K.crumbs(V3(r[2], .6, 14.3), t - K.C74[i], 5, DUST, 2, 1.2, false, .12) end end for i, r in K.ROW do if not r[2] then K.bang(r[1], t, .3 + i * .03) end end end}
''' + E.t[b:]
E.r('for i, n in SEVEN do K.bang(n, t, .03 + i * .05) end', 'for i, n in SEVEN do local c = K.C86[i] K.bang(n, t, c - .08) K.crumbs(V3((17 - table.find(ST.NAMES, n)) * 2.35, .6, 14.3), t - c, 6, DUST, 2, 1.2, false, .12) end'); E.r('for i = 1, 7 do K.shake(t, .1 + i * .05, .12) end', 'for i = 1, 7 do K.shake(t, K.C86[i], .12) end')
E.r('local SEVEN = {', 'K.C86 = {.10, .16, .22, .28, .34, .40, .46} local SEVEN = {')
# 105: his chest door on the word, then LILY
E.r('local s = 1 - ss(.10, .24, u) manp(', 'local s = 1 - clamp((t - .03) / .10, 0, 1) ^ 2 manp('); E.r('K.bang("LILY", t, .24 * D)', 'K.bang("LILY", t, .16) K.crumbs(V3(4.7, .8, 14.3), t - .26, 12, DUST, 2.4, 1.5, false, .13)'); E.r('K.shake(t, .24 * D, .5) K.crumbs(K.gap(), t - .2 * D, 10, RUST, 3, 2) end}', 'K.shake(t, .13, .5) K.shake(t, .26, .25) K.crumbs(K.gap(), t - .13, 14, DUST, 4, 2, false, .13) end}')
wr(R + "src/Clips2.luau", E.t)
# 144: his own door
D.r('local s = 1 - ss(0, .22, u) manp(with(box', 'local s = 1 - clamp((t - .03) / .10, 0, 1) ^ 2 manp(with(box'); D.r('K.shake(t, .22 * D, .5) K.crumbs(V3(0, .2, -3), t - .2 * D, 20', 'K.shake(t, .13, .5) K.crumbs(V3(0, .2, -3), t - .13, 20')
# 145, 146: Lily hugs him, he falls flat on his back, she lands on him; then she sits up. One movement
a = D.t.index('C[145] = {"hall"'); b = D.t.index('------------------------------------------------ 147 to 153')
D.t = D.t[:a] + '''local HB = CF(-1.2, 0, HZ - 1) * ANG(0, rad(90), 0) local function hugAll(s, face1, face2) -- s = seconds since clip 145
	local f = clamp((s - .42) / .42, 0, 1) f = f * f local bo = s > .84 and .05 * math.exp(-(s - .84) * 9) * abs(sin((s - .84) * 16)) or 0 local e = ss(.42, .80, s) local up = ss(1.42, 1.86, s) local zL = ST.Cast.Lily:GetAttribute("Scale") or 1
	local H = (HB * CF(0, 0, .5) * ANG(rad(90 * f), 0, 0) * CF(0, 0, -.5)) + V3(0, .12 * f + bo, 0) K.seen("Hero") K.seen("Lily")
	ST.pose("Hero", H, {Head = {-6 * (1 - e) - 20 * up * e, 0, 0}, RA = {24 * (1 - e), 0, 34 + 20 * e}, LA = {24 * (1 - e), 0, -34 - 20 * e}, RL = {10 * e * (1 - f), 0, 5 * e}, LL = {-6 * e * (1 - f), 0, -5 * e}}, face1)
	local a = clamp(s / .42, 0, 1) local at = H * CF(0, -.60 * e, -1.24 + .14 * e - 11 * (1 - a)) * ANG(0, pi, 0) local hug = {Head = {4 + 24 * e - 16 * up, 26 * up, 0}, RA = {178, 0, 0}, LA = {178, 0, 0}, RL = {0, 0, 0}, LL = {0, 0, 0}} local q = K.mix(AC.run(s, 1, 16), hug, ss(.55, 1, a)) if a >= 1 then q = hug end
	if up > 0 then local b = 62 * up at = at * CF(0, 2 * zL, 0) * ANG(rad(b), 0, 0) * CF(0, -2 * zL, 0) q = {Head = {28 - 20 * up, 30 * up, 0}, RA = {178 - 148 * up, 0, 0}, LA = {178 - 148 * up, 0, 0}, RL = {-b, 0, 0}, LL = {-b, 0, 0}} end
	ST.pose("Lily", at, q, face2) if s > .84 then for i = -1, 1 do K.crumbs(V3(1.4 + i * 1.6, .1, HZ - 1), s - .84, 7, DUST, 3, 1.2, false, .12) end end end
C[145] = {"hall", function() K.kidsLight(2.6) K.front(0, HZ, 1, 1.35) end, function(t, u, D, st) hugAll(t, t < .7 and startled or "joy", "joy") K.hall300(st, function(i, p) if abs(p.X) < 14 and p.Z > -21 then return nil end return "cheer", t, "joy" end) cam(u, {V3(0, 3, HZ), 12, 180, 6}, {V3(0, 3, HZ), 12, 180, 8}, "out", 50) K.shake(t, .84, .2) end}
C[146] = {"hall", function() K.kidsLight(2.6) K.front(0, HZ, 1, 1.35) end, function(t, u, D, st) hugAll(t + 1.3, "smile", t < .3 and "joy" or "curious") manp(box, 0, 4) cam(u, {V3(0, 3, HZ), 12, 180, 8}, {V3(0, 3, HZ), 12, 180, 8}, "out", 45) end}
''' + D.t[b:]
# 147 to 151: more room between the five, smaller shrug
D.r('K.lily(lq, t, lf, 6, -3.4, MZ0 + .4) who("Max", 3.8, MZ0 + .4', 'K.lily(lq, t, lf, 6, -4.5, MZ0 + .4) who("Max", 5.0, MZ0 + .4'); D.r('who("Teacher", 7.9, MZ0 + 1.6', 'who("Teacher", 10.0, MZ0 + 1.6'); D.r('who("Principal", -7.6, MZ0 + 1.6', 'who("Principal", -9.4, MZ0 + 1.6')
D.r('RA = {34 * k, 0, 6 + 52 * k}, LA = {34 * k, 0, -6 - 52 * k}', 'RA = {52 * k, 0, 6 + 30 * k}, LA = {52 * k, 0, -6 - 30 * k}'); D.r('holes = {{0, 3, 8, 8}, {-13, -40, .1}}', 'holes = {{0, 3, 8, 8}, {-13, -40, .1}, {0, MZ0 + 1, 13, 3.6}}')
wr(R + "src/Clips3.luau", D.t)
################################ takes
F.r('{V3(6, 5.5, -4), 0, 99, 1.2}}, wash = 1.1}', '{V3(6, 5.5, -4), 0, 99, 1.2}}, wash = 1.1, far = 15}'); F.r('ST.main(on, 2.0) if seenHim', 'ST.main(on, seenHim and 2.0 or 1.1) if seenHim then ST.bellLight.Brightness = 0 end if seenHim')
F.r('C3(150, 176, 246), 1.5, 90, 110) ST.up(V3(-6, 29, -44), V3(0, 0, -30), C3(150, 176, 246), 1.2, 60, 140) end', 'C3(150, 176, 246), .7, 90, 110) ST.up(V3(-6, 29, -44), V3(0, 0, -30), C3(150, 176, 246), .75, 60, 140) end'); a = F.t.index('each(33, 34'); b = F.t.index('TAKE 7'); s = F.t[a:b]; assert s.count('.95, nil, 18') == 1; F.t = F.t[:a] + s.replace('.95, nil, 18', 'dark and 1.2 or .95, nil, 18') + F.t[b:]
X.r('l[2] = l[12] l[12] = nil', 'l[2] = l[12] l[12] = nil l[6] = l[11] l[11] = nil')
B0 = T("takes_base.luau")
B0.r('LM.pose = function(root, p) if rec and root.Position.Y > -100 then', 'LM.pose = function(root, p) local ht = rec and T0 and T0.o.headTurn if type(ht) == "function" then ht = ht(K.now) end if ht and not searching and root.Position.Y > -100 then p = with(p, {head = {(p.head[1] or 0) + (ht[2] or 0), (p.head[2] or 0) + ht[1], (p.head[3] or 0) + (ht[3] or 0)}}) end if rec and root.Position.Y > -100 then')
B0.r('K.faceLight(o.fb or 1.0, o.fo) end end', 'K.faceLight(o.fb or 1.0, o.fo) if o.lamp ~= false then local hd = LM.F.head.Position local at = cf.Position:Lerp(hd, .35) + V3(0, 3, 0) lit.key(at, hd - V3(0, 4, 0), C3(236, 228, 230), o.kb or 1.15, 60, 62) end end end')
wr(R + "tools/v2parts/takes_base.luau", B0.t)
F.r('d < (T.near or 3)', '(d < 5.5 or d < (T.far or 9) and V3(p.X - c.X, 0, p.Z - c.Z):Dot(V3(lk.X - c.X, 0, lk.Z - c.Z)) > 0)'); F.r('local c = view(T, t) for i, p in K.R300', 'local c, lk = view(T, t) for i, p in K.R300')     # nobody stands right in front of the lens
X.r('{q(15, .28), V3(7.2, 3.6, 3), V3(0, 3.4, 12), 70, -2}', '{q(15, .28), V3(7.0, 3.9, -2.5), V3(-.8, 3.4, 12), 70, -2}'); X.r('{q(15), V3(7, 4.4, 26), V3(0, 3.8, 35), 70, -4}', '{q(15), V3(5.6, 4.4, 21), V3(-2.6, 3.8, 34), 70, -4}')
# 17 to 20: the hand comes up between Max and Lag, near the middle
X.r('RA = {168, 0, 14}, LA = {16, 0, 34}}, T, "proud") K.fingers(1, F, 1, up5(T), C3(204, 142, 105), false, 1.25)', 'LA = {166, 0, -16}, RA = {16, 0, -30}}, T, "proud") K.fingers(1, F, 1, up5(T), C3(204, 142, 105), true, 1.35)')
X.r('hero = {-1.8, 3.8, -10}, max = maxAt', 'hero = {-3.0, 2.6, -14}, max = maxAt'); X.r('{q(18, .2), V3(-3.4, 4.0, -8.6), V3(1.2, 3.6, 2.4), 68, -1}, {q(19, .1), V3(2.6, 5.4, -10), V3(1.2, 3.4, 2.6), 68, 0}, {q(20), V3(6, 6.6, -8.6), V3(1, 3.3, 3), 68, 1}, {q(21), V3(7.4, 7, -6.4), V3(.8, 3.4, 3.2), 66, 2}', '{q(18, .2), V3(-3.4, 4.0, -8.8), V3(.9, 4.0, 2.4), 68, -1}, {q(19, .1), V3(2.6, 5.4, -10.4), V3(.4, 3.9, 2.6), 68, 0}, {q(20), V3(6, 6.6, -9.4), V3(-.1, 3.8, 3), 68, 1}, {q(21), V3(7.4, 7, -7.6), V3(-.2, 3.8, 3.2), 68, 2}')
X.r('hero = {1.5, -16, 180}, lily = {-2.4, -16, 180}, hb = .6})', 'hero = {1.5, -16, 180}, lily = {-2.4, -16, 180}, hb = .45, headTurn = {62, 30, 0}, kids = .8, lamp = 1.0, fb = .8, kb = .7})')     # 54: his face turned to the side
# 70: the camera is already at the MAX locker when the word comes
X.r('{q(70), V3(-19, 6.8, -7), V3(-5, 6, -3), 68, 1}, {q(70, .35), V3(-13.5, 6.4, 8.8), V3(4, 3.8, 15.4), 68, 0}, {q(71), V3(-.6, 5, 8), V3(6.6, 2.4, 14.4), 68, 0}', '{q(69, .74), V3(-19, 6.8, -9), V3(-5, 6, -5), 68, 1}, {q(70), V3(-9.6, 6.2, 7.0), V3(6, 4.6, 15), 66, 0}, {q(71), V3(1.6, 5.0, 4.6), V3(7.0, 4.2, 15), 64, 0}')
# 65: no slamming door behind somebody's back. 74 and 73 in front of him, 86 from the side
X.r('do local old = C[74][3] C[74][3] = function(t, u, D, st) old(t, u, D, st) local T = t + CUT[74] K.kids{{6, -12.6, 12.8, -60, "scared", T, startled}, {12, -17.2, 13.0, -70, "scared", T, scared}, {15, -21.6, 12.7, -60, "scared", T, startled}} K.hero(AC.worried(T, 1), T, startled) K.lily("scared", T, scared) end end\n', '')
X.r('{q(73, .6), V3(18, 5.8, -9), V3(1, 7.4, -4), 72, 1}, {q(74, .1), V3(17, 6.6, 7.6), V3(5, 6.6, 16), 72, -2}, {q(74, .72), V3(-9, 7, 9), V3(-20, 6.6, 15), 72, -1}, {q(75), V3(-15, 8.6, 9.2), V3(-29, 7, 4), 72, 0}, {q(75, .32), V3(-20.5, 12.5, 8.6), V3(-16, 5, -8), 72, 1}, {q(75, .7), V3(-23, 17, 7), V3(-3, 2, -16), 71, 1}, {q(76), V3(-23.6, 19, 6.4), V3(1, 1, -17), 70, 0}', '{q(73, .6), V3(17.6, 5.8, -21.5), V3(0, 7.6, -3), 72, 1}, {q(74), V3(14, 6.6, -27), V3(1.4, 8, 3), 72, 0}, {q(74, .6), V3(1.5, 7.4, -33), V3(-.4, 8, 6), 72, -1}, {q(75), V3(-13, 9, -31), V3(-.8, 7, 2), 72, 0}, {q(75, .5), V3(-25, 14, -17), V3(-1, 4, -13), 72, 1}, {q(76), V3(-27, 19, -3), V3(1, 1, -17), 70, 0}')
X.r('hero = function(T, n) return n == 74 and {4.4, 12.7, -50} or {5, -15.4, 180} end, lily = function(T, n) return n == 74 and {.4, 12.9, -60} or {8.8, -14.6, 180} end', 'hero = {5, -15.4, 180}, lily = {8.8, -14.6, 180}')
X.r('if n == 74 then local x = 20 - 40 * u ST.key(V3(x + 4, 12, -8), V3(x - 9, 4, 14), C3(226, 230, 248), 1.3, 60, 100) ST.heroL(V3(9, 9, 4), V3(2.4, 3.6, 12.8), C3(255, 232, 210), 1.1, 26, 60) end end})', 'if n == 74 then ST.key(V3(0, 13, -16), V3(0, 4.5, 15), C3(222, 228, 250), 1.5, 60, 130) end end})')
X.r('{q(86), V3(9.4, 7, 5.4), V3(2, 6.6, 16.4), 72, -2}, {q(86, .5), V3(12.5, 7.4, 2.4), V3(2, 6.4, 16), 72, -1}, {q(87), V3(18, 8, -10), V3(2, 6, 2), 71, 0}, {q(87, .5), V3(15, 10, -25), V3(.4, 5.6, -10), 70, 1}', '{q(86), V3(22, 7.4, -14.5), V3(1.4, 7.4, 12), 72, -2}, {q(87), V3(20.6, 8.0, -19.5), V3(.8, 7, 7), 72, 0}, {q(87, .5), V3(16, 9.2, -27), V3(.3, 6, -7), 70, 1}')
X.r('ST.key(V3(4, 11, 0), V3(1, 6, 16), C3(226, 230, 248), 1.1, 50, 90)', 'ST.key(V3(6, 13, -9), V3(4, 4.5, 15), C3(222, 228, 250), 1.6, 50, 110)')
X.r('from = V3(6, 6, -11), focus = V3(1.6, 4, -21), hb = 1.1})', 'from = V3(6, 6, -11), focus = V3(1.6, 4, -21), hb = 1.1, run = function(T, n) if n == 105 then ST.key(V3(8, 11, -5), V3(4.7, 4.5, 15), C3(226, 230, 248), 1.6, 44, 60) end end})')
# 77: hero stands clear of the hand
X.r('hero = {2.4, -15, 0}, lily = {-7, -13.8, 170}', 'hero = {3.4, -17.6, 0}, lily = {-7, -15.4, 170}')
# 145, 146: from the side, in one flight
X.r('{q(145), V3(-8.4, 3.8, -8.6), V3(-7, 3.6, -15.4), 70, -3}, {q(145, .3), V3(-4, 3.6, -6.4), V3(-1, 3.4, -15.4), 70, -1}, {q(146), V3(.4, 2.6, -6), V3(.6, 2.2, -15.6), 68, 0}, {q(147), V3(6.4, 3.4, -5), V3(.4, 2, -15.6), 66, 1}', '{q(145), V3(-8.4, 3.8, -6.6), V3(-6, 3.4, -15.4), 70, -3}, {q(145, .3), V3(-4, 3.6, -5.4), V3(-1.4, 3.2, -15.4), 70, -1}, {q(146), V3(.2, 4.4, -5.6), V3(.7, 1.9, -15.4), 66, 0}, {q(147), V3(3.4, 4.6, -5.8), V3(.7, 2.0, -15.4), 64, 1}')
wr(R + "tools/v2parts/film_takes.luau", X.t); wr(R + "src/Flights.luau", F.t); wr(R + "src/Places.luau", P.t); wr(R + "src/Clips1.luau", C.t)
if '"Loud"' not in open(R + "tools/filmio.py", encoding="utf-8").read(): f = open(R + "tools/filmio.py", encoding="utf-8").read(); wr(R + "tools/filmio.py", f.replace('"Cuts", "Aim"', '"Cuts", "Aim", "Loud"'))
