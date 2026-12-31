"""more repairs, used by v2_fix1.py"""
LAY = """
do local n0, n1 = 0, 0 for n, list in ST.parts do local z = PE.Cast[n] and PE.Cast[n]:GetAttribute("Scale") or 1 local g = .052 * z local L = {}
	for _, q in list do local p = q[1] local R = q[3].Rotation if not q.s and p:IsA("Part") and p.Shape == Enum.PartType.Block and p.Transparency < .6 and not p:FindFirstChildOfClass("SpecialMesh") and math.abs(R.RightVector.X) > .9999 and math.abs(R.UpVector.Y) > .9999 then local c, h = q[3].Position, p.Size / 2 L[#L + 1] = {q = q, l = q[2], R = R, lo = {c.X - h.X, c.Y - h.Y, c.Z - h.Z}, hi = {c.X + h.X, c.Y + h.Y, c.Z + h.Z}, g = {0, 0, 0, 0, 0, 0}} end end
	-- every side by itself: from the inside to the outside, never past each other, always in the same order (the list comes in another order in every Studio run)
	for _, a in L do local w = a.q[1].Size a.key = string.format("%.3f %.3f %.3f %.3f %.3f %.3f %s", w.X, w.Y, w.Z, a.lo[1], a.lo[2], a.lo[3], a.q[1].Color:ToHex()) a.o = {a.hi[1], a.hi[2], a.hi[3], -a.lo[1], -a.lo[2], -a.lo[3]} a.p = table.clone(a.o) end
	-- at the elbow and knee cut (-.05) the sleeve is outside and the skin inside
	for side = 1, 6 do local cutat = side == 2 and -.05 * z * 500 or side == 5 and .05 * z * 500 or nil local k = (side - 1) % 3 + 1 local u, v = k % 3 + 1, (k + 1) % 3 + 1 for _, a in L do a.area = (a.hi[u] - a.lo[u]) * (a.hi[v] - a.lo[v]) local atcut = cutat and math.abs(a.o[side] * 500 - cutat) < 2 and (side == 2 and #a.l == 3 or side == 5 and #a.l == 2) a.eff = atcut and -a.area or a.area end
		table.sort(L, function(a, b) local x, y = math.round(a.o[side] * 500), math.round(b.o[side] * 500) if x ~= y then return x < y end if math.abs(a.eff - b.eff) > 1e-3 then return a.eff > b.eff end return a.key < b.key end)
		for i, a in L do for j = 1, i - 1 do local b = L[j] if a.l == b.l and math.min(a.hi[u], b.hi[u]) - math.max(a.lo[u], b.lo[u]) > .02 and math.min(a.hi[v], b.hi[v]) - math.max(a.lo[v], b.lo[v]) > .02 then a.p[side] = math.max(a.p[side], math.min(b.p[side] + g, a.o[side] + .30 * z)) end end end end
	for _, a in L do for k = 1, 3 do a.g[k] = a.p[k] - a.o[k] a.g[k + 3] = a.p[k + 3] - a.o[k + 3] end end
	for _, a in L do a.hi = {a.p[1], a.p[2], a.p[3]} a.lo = {-a.p[4], -a.p[5], -a.p[6]} end
	for _, a in L do local s = 0 for k = 1, 6 do s += a.g[k] end if s > 0 then n1 += 1 a.q[1].Size = Vector3.new(a.hi[1] - a.lo[1], a.hi[2] - a.lo[2], a.hi[3] - a.lo[3]) a.q[3] = CFrame.new((a.hi[1] + a.lo[1]) / 2, (a.hi[2] + a.lo[2]) / 2, (a.hi[3] + a.lo[3]) / 2) * a.R end n0 += 1 end end print("LAYERS", n0, "pieces,", n1, "moved apart") end
"""
def add(e):
    e("Film12", ANCHOR, ANCHOR + LAY)
    e("T12b", "K.dooran = 86 * over(t, -.15, .3)", "K.dooran = 86 * over(t, -.25, .12)")
    e("T12b", "K.at(4.4, .35, 1.0, -84)", "K.at(3.4, .35, 1.0, -84)")
    e("T12b", "lerp(.20, .07, g), 1.5, 4.2, -.9, 60", "lerp(.20, .07, g), 1.95, 4.2, -1.7, 60")
    e("T12b", "out(\"Baker\", 1.3, 9.4, -1.0", "out(\"Baker\", 1.3, 10.4, -1.0")
    e("T12a", "K.at(18, 0, 6.6, 60)", "K.at(19.8, 0, 8.4, 60)")
    e("T12b", "s = lerp(1.36, 1.9, g), q = q", "s = lerp(1.22, 1.6, g), hs = .74, back = 1.55, act = {Head = {0, -20, 0}}, q = q")
    e("Act12", "shape = win > .5 and \"flat\" or \"hand\", size = .9, pole = pole}", "shape = win > .5 and \"flat\" or \"hand\", size = o.hs or .9, pole = pole}")
    # real glass bends the picture behind it: the boy was cut in two while the camera crossed the tank glass
    e("Places12", "C3(150, 214, 236), M.Glass, {Transparency = .78})", "C3(150, 214, 236), M.SmoothPlastic, {Transparency = .94, CastShadow = false})")
    e("Film12", "C3(206, 240, 250), M.Glass, {Transparency = .28, CastShadow = false}", "C3(206, 240, 250), M.SmoothPlastic, {Transparency = .5, CastShadow = false}")
    # pale rings around the arms went through sleeves and hands
    e("S12a", "function K.armring(u, big) local f", "function K.armring(u, big) do return end local f")
    e("T12a", "K.ring(a:Lerp(b, v), b - a, .95 * k, .35)", "")
    # the pencil is held in the fist, in line with the arm (it floated beside the hand)
    e("S12a", "	local HX = -4.2 function K.pencil", "	local HX = -4.2 function K.penhand(n, limb, to) K.arm(n, limb, to) local a, b = K.hand(n, limb, .5), K.hand(n, limb, 1.5) local d = (b - a).Unit local m = b + d * .36 K.pencil(CFrame.lookAt(m, m - d), true) end function K.pencil")
    e("T12b", 'K.arm("Mom", "RA", p + V3(-.3, .5, -.3), V3(-.2, 1, -.2)) K.pencil(p, true) K.cam(K.A(-4.2, 2.6, 9.8, 4.4, 0)', 'K.penhand("Mom", "RA", p) K.cam(K.A(-4.2, 2.6, 9.8, 4.4, 0)')
    e("T12b", 'K.who("Mom", 1, -7.9, 0, 7.9, -66 + 16 * w,', 'K.who("Mom", 1, -7.75 - .15 * w, 0, 7.6 + .3 * w, -66 + 16 * w,')
    e("T12b", 'K.arm("Mom", "RA", p + V3(-.4, 0, -.3)) K.pencil(CF(p + V3(0, 0, .32)) * ANG(-.4, 1.0, 0) * CF(0, 0, -.68), true) end', 'K.penhand("Mom", "RA", p) end')
    # 2:26-2:29: the rings fly over his head and slide onto the finger from the front (they went through sleeve and neck)
    e("T12b", 'local p = K.pinky("Hero") local n, k = 1, 0 for g = 0, 4 do', 'local p = K.pinky("Hero") local d = (K.hand("Hero", "RA", 1.5) - K.hand("Hero", "RA", .5)).Unit local q1, q2 = p + V3(1.0, 3.0, -1.6), p + d * 1.3 + V3(0, .25, -.2) local n, k = 1, 0 for g = 0, 4 do')
    e("T12b", 'local q = st:Lerp(p, e) + V3(0, .7 * sin(e * pi), 0) K.ring(q, V3(-1, .15 + .4 * cos(e * pi), .4), lerp(.55, .14, e)', 'local h = 1 - e local q = st * (h * h * h) + q1 * (3 * h * h * e) + q2 * (3 * h * e * e) + p * (e * e * e) local tn = (q1 - st) * (h * h) + (q2 - q1) * (2 * h * e) + (p - q2) * (e * e) K.ring(q, tn, lerp(.55, .14, e)')
    e("T12b", 'local p = V3(-3.7 - 1.0 * snap(t, .1, .6), L1 + .30, 9.5)', 'local p = V3(-3.7 - 1.0 * snap(t, .1, .6), L1 + .12, 9.95)')
    e("T12b", 'K.newline(L1 + .0, snap(t, .1, .6)) K.who("Hero", .93, -4.2, 0, 9.0, 0,', 'K.newline(L1 + .0, snap(t, .1, .6)) K.who("Hero", .93, -3.85, 0, 8.6, 0,')
    # 2:35: the camera started inside the mouth's back wall for 7 pictures; it starts 8 % nearer
    e("T12b", 'old(137, t, u, D, c, x) K.cam(K.A(.2, 1.35, -5.9, 6.0, 180), nil, {sizeMul = .92,', 'old(137, t, u, D, c, x) K.cam(K.A(.2, 1.35, -5.9, 6.0, 180), nil, {sizeMul = lerp(1.0, .92, snap(t, .1, 1.1)),')
    # 0:54.7: the pipe lamps stayed on for two pictures after the cut inside the shot
    e("T12b", 'old(49, math.max(0, t - t1), u, D, 49, math.max(0, t - t1)) local h', 'old(49, math.max(0, t - t1), u, D, 49, math.max(0, t - t1)) ST.spot("pipe1", V3(0, -1, 3), V3(0, -14, 5), C3(110, 165, 255), 0, .1, 120) ST.spot("pipe2", V3(0, -3, -3), V3(0, -20, -3), C3(90, 140, 255), 0, .1, 110) local h')
    # 2:12: the rolling peanut dipped into the table with its tip; its height now follows its angle
    e("T12b", 'V3(lerp(-1.4, -.30, v), .10 + .1 * v, .02)', 'V3(lerp(-1.4, -.30, v), math.max(.095, .08 * abs(sin((1 - v) * 9)) + .2 * abs(cos((1 - v) * 9))), .02)')
    # second look, 28 Dec: 2:50 his arm swings out to the side and rests beside his hair; Mom's hand comes down with the pencil in the fist
    e("T12b", 'if q > 0 then K.arm("Hero", "RA", V3(-2.0, 2.4, 7.8):Lerp(K.head("Hero") + V3(-.1, 1.0 + .08 * sin(t * 12), -.5), snap(q, 0, .35))) end', 'if q > 0 then local f, z = K.posed.Hero, ST.sc.Hero local a = rad(10 + 154 * snap(q, 0, .4) + 2.5 * sin(t * 12) * snap(q, .4, .6)) local A = f.Torso * V3(1.5 * z, .5 * z, 0) K.arm("Hero", "RA", (A + (f.Torso.RightVector * sin(a) - f.Torso.UpVector * cos(a) + f.Torso.LookVector * 1.7 * sin(pi * snap(q, 0, .4))).Unit * 1.36 * z) / K.Z, f.Torso.RightVector) end')
    e("T12b", 'cl and "clap" or {Torso = {-7 * (1 - lo), 0, 0}, RA = {60, 0, 0}, LA = {20, 0, 0}}, "joy", t) if not cl then p = p:Lerp(V3(-6.2, 4.0, 6.8), lo) K.penhand("Mom", "RA", p) end', '{Torso = {-7 * (1 - lo), 0, 0}, RA = {60, 0, 0}, LA = {20, 0, 0}, off = V3(0, .05 * lo * abs(sin(t * 8)), 0)}, "joy", t) do local f, z = K.posed.Mom, ST.sc.Mom p = p:Lerp((f.Torso * V3(1.62 * z, -.86 * z, -.5 * z)) / K.Z, lo) + V3(-.8, .4, -.6) * sin(pi * lo) K.penhand("Mom", "RA", p) end')
    # 0:36 and 2:48: the pencil is in Mom's fist, above his head
    e("S12a", 'local p = V3(HX - .5 + .3 * sin(t * 5), 5.72, 9.3) K.arm("Mom", "RA", p + V3(-.2, .5, -.2), V3(-.2, 1, -.2)) K.pencil(p, true)', 'K.penhand("Mom", "RA", V3(-5.0 + .14 * sin(t * 5), 6.2, 9.95))')
    e("S12d", 'local p = V3(-4.7 + .3 * sin(t * 6), LAST + .12, 9.3) K.arm("Mom", "RA", p + V3(-.2, .5, -.2), V3(-.2, 1, -.2)) K.pencil(p, true)', 'K.penhand("Mom", "RA", V3(-5.0 + .14 * sin(t * 6), 6.25, 9.95))')
    # 1:59: every sugar cube falls straight down on its own free place beside the plate
    e("T12b", 'local a = i / 7 local w = snap(t, .05 + .08 * i, .55 + .08 * i) p.CFrame = CF(O.tt.X - 2.6 + (2.2 + .9 * a) * w * (.6 + .5 * r(i, 1)), O.tt.Y + z / 2 + 1.2 * a * sin(w * pi), O.tt.Z - .9 + 1.8 * (r(i, 2) - .5)) * ANG(2 * w * i, i * .5, 3 * w) end', 'local g = ({{-.75, 2.0}, {-2.55, 1.95}, {-1.5, -1.6}, {-2.85, -1.15}, {-1.6, 1.45}, {-2.95, .75}, {-1.75, -.2}})[i] local w = clamp((t - .06 * i) / .38, 0, 1) local h = 9 * (1 - w * w) + .16 * abs(sin(clamp((t - .06 * i - .38) / .16, 0, 1) * pi)) p.CFrame = CF(O.tt.X + g[1], O.tt.Y + z / 2 + h, O.tt.Z + g[2]) * ANG(0, .2 + (i % 3) * .25 * (i < 7 and 1 or 0) + 1.5 * (1 - w), 0) end')
    # mouth: seen from inside, the back wall mesh cut through the upper jaw (torn ceiling, spikes at the sides): it is left out in those shots
    e("Places12", 'KT.at(O.cave, CF(0, (open - 6.5) * .5 * Z, 0), V3(k, math.max(.2, open / 6.5) * k, k) * Z)', 'if PL.nocave then O.cave.CFrame = HID else KT.at(O.cave, CF(0, (open - 6.5) * .5 * Z, 0), V3(k, math.max(.2, open / 6.5) * k, k) * Z) end')
    e("T12b", 'S[90] = function(t, u, D, c, x) K.mouth(5.4, 3)', 'S[90] = function(t, u, D, c, x) PL.nocave = true K.mouth(5.4, 3) PL.nocave = nil')
    e("T12b", 'S[91] = function(t, u, D, c, x) old(131, t, u, D, c, x)', 'S[91] = function(t, u, D, c, x) PL.nocave = true old(131, t, u, D, c, x) PL.nocave = nil')
    e("T12b", 'S[94] = function(t, u, D, c, x) local d = CD(136) if c == 136 then old(135, x, x / d, d, c, x) else old(136, x, x / CD(137), CD(137), c, x) end', 'S[94] = function(t, u, D, c, x) local d = CD(136) PL.nocave = true if c == 136 then old(135, x, x / d, d, c, x) else old(136, x, x / CD(137), CD(137), c, x) end PL.nocave = nil')
    # 2:41: no dust through the closed roof
    e("S12d", 'for i = 1, 3 do K.puff((d * CF(-3 + i * 1.5, 4.3, -1.3)).Position, t % .6 + i * .05, .5, C3(250, 230, 236), 5) end', '')
    e("T12b", 'local ro = snap(t, .35 + .09 * i, 1.5 + .09 * i) local cf = CF(p0 + V3(q[1] + (1.4 + .5 * abs(q[1])) * ro, .36 - .06 * ro, q[2] * (1 + 1.3 * ro)))', 'local ro = snap(t, .4, 2.0) local cf = CF(p0 + V3(q[1] * (1 + .7 * ro) + 1.6 * ro, .36 - .06 * ro + .12 * abs(sin(ro * 3.1)), q[2] * (1 + 1.2 * ro)))')
    # 1:19: his fist pulls in front of his chest, not through his chin
    e("S12b", 'K.arm("Hero", "RA", jt + V3(.2, 1.9, .3)) K.cam(K.A(5.5, 2.4', 'K.arm("Hero", "RA", V3(5.75 + .04 * w, 4.0, .9)) K.cam(K.A(5.5, 2.4')
    # 2:35.3: the same torn ceiling; sleeves of Mom and the boy no longer brush each other
    e("T12b", 'S[95] = function(t, u, D, c, x) old(137, t, u, D, c, x)', 'S[95] = function(t, u, D, c, x) PL.nocave = true old(137, t, u, D, c, x) PL.nocave = nil')
    e("S12d", 'K.who("Mom", 1, -7.9, 0, 7.9, -66,', 'K.who("Mom", 1, -8.2, 0, 7.75, -66,')
    e("S12a", 'K.who("Mom", 1, -7.9, 0, 7.9, -66, {Torso = {-7, 0, 0}, Head = {-8, 0, 0}', 'K.who("Mom", 1, -8.2, 0, 7.75, -66, {Torso = {-7, 0, 0}, Head = {-8, 0, 0}')
    # 2:36.4: the dark panels behind the gums stay behind the gums, no sky above the upper and under the lower gum
    e("Places12", 'function PL.slit(y, gap) for i, p in O.lips do p.CFrame = gap and zc(CF(0, y + (i == 1 and 1 or -1) * (20 + gap / 2), -8.6)) or HID end end', 'function PL.slit(y, gap, lo, hi) for i, p in O.lips do p.CFrame = gap and zc(CF(0, i == 1 and math.min(y + gap / 2, hi or 1e9) + 20 or math.max(y - gap / 2, lo or -1e9) - 20, -8.6)) or HID end end')
    e("S12d", 'head = 6 + 8 * v, w = 1 - .6 * v}) ST.spot("gate"', 'head = 6 + 8 * v, w = 1 - .6 * v}) do local o = lerp(6.4, 9.0, v) PL.slit(o * .5 + .3, 1.35 + 22 * v, -.7, o + .7) end ST.spot("gate"')
ANCHOR = "require(RS:WaitForChild(\"Act12\"))(K)"
