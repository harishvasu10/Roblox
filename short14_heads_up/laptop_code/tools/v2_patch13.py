import re, math
def ed(p, L):
    t = open(p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
A = "../src/Act12.luau"; T = "../src/T12a.luau"
# crowd: left and back, a free lane behind the hands
props = [(8.2, 5.4), (6.2, 7.4), (19.5, 6.6), (30, 7), (-10.8, -6.2), (-13.6, 6.4), (-17.8, 5.4), (-19.6, 10.6), (14, 33), (21, 26), (11.6, 21), (24, 13), (27, 17.4), (29.2, 18), (-17, 25), (-22.6, 15)]
C = []
for row in range(6):
    z = 6.5 + row * 3.6
    for c in range(9):
        for g in (1, -1):
            x = g * ((6.8 if g > 0 else 6.4) + .16 * z + c * 4.8 + (row % 2) * 2.2)
            if (g > 0 and x < 30 or g < 0 and x > -17) and z < 23 - .1 * abs(x) and all(math.hypot(x - a, z - b) > 2.7 for a, b in props) and all(math.hypot(x - a, z - b) > 4.1 for a, b in C): C.append((x, z))
C.sort(key=lambda q: abs(q[0] - 2) + .8 * q[1]); C = C[:26]; print(len(C), "places, closest", round(min(math.dist(C[i], C[j]) for i in range(len(C)) for j in range(i)), 2))
t = open(A, encoding="utf-8").read(); m = re.search(r"K\.PLACES = \{(.*?)\}\}", t); t = t.replace(m[0], "K.PLACES = {" + ", ".join("{%.1f, %.1f}" % q for q in C) + "}"); open(A, "w", encoding="utf-8", newline="\n").write(t)
ed(A, [
 ("local TX, TW, TD, TOP = -.9, 6.2, 5.5, 4.2", "local TX, TW, TD, TOP = 0, 4.4, 5.5, 4.2"),
 ("local E = V3(LEFT - .34 * sc,", "local E = V3(LEFT - .62 * sc,"),
 ("local ph = q * pm + (1", "local win = math.max(0, q) local ph = math.min(0, q) * pm + (1"),
 ("local H = E + V3(-sin(tl), cos(tl) * cos(ph), cos(tl) * sin(ph)) * Lf", "local H = E + V3(-sin(tl), cos(tl) * cos(ph), cos(tl) * sin(ph)):Lerp(V3(-.88, .42, -.20), win).Unit * Lf"),
 ("0, -9 * q}, Head = {12, -34,", "0, -9 * math.min(0, q)}, Head = {12, -34,"),
 ("RL = {4, 0, 3}, RLe = -14, LL = {4, 0, -3}, LLe = -22}", "RL = {13, 0, 4}, RLe = -1, LL = {13, 0, -4}, LLe = -1}"),
 ("local g = E + V3(o.back or .80, .44, .06) * sc - A", "local g = E + V3(o.back or .98, .66, .06) * sc - A"),
 ("K.crate(x + .15, z, y - .02, 2.5 * math.max(1, sc))", "local f1, f2 = K.hand(n, \"RL\", 1.0), K.hand(n, \"LL\", 1.0) K.crate(math.max((f1.X + f2.X) / 2, LEFT + .1 + 1.2 * math.max(1, sc)), (f1.Z + f2.Z) / 2, math.min(f1.Y, f2.Y), 2.4 * math.max(1, sc))"),
 ("local R = ANG(ph, 0, 0) local lk, pal = R * V3(.14, .99, 0).Unit, R * V3(0, 0, -1)", "local R = ANG(ph, 0, 0) * ANG(0, 0, win * rad(52)) local lk, pal = (ANG(ph, 0, 0) * V3(.14, .99, 0)):Lerp(V3(.93, -.10, -.25), win).Unit, (ANG(ph, 0, 0) * V3(0, 0, -1)):Lerp(V3(-.1, .99, -.2), win).Unit local Hc = H + R * V3(0, .20 * sc, 0)"),
 ("local W = H - hR * V3(-.36 * s, (s > 1.2 and -.72 or -1.0) * s,", "local W = Hc - hR * V3(-.36 * s * (1 - win), (s > 1.2 and -.80 or -1.0) * s,"),
 ("o.el = o.el or s > 1.2 and 1.3 or 1.05 local cx", "if W.Y < TOP + .34 * s then W = V3(W.X, TOP + .34 * s, W.Z) end o.el = (o.el or s > 1.2 and 1.3 or 1.05) * (1 - win) + .9 * win local cx"),
 ("turn = o.turn or {-le + 4 + 2", "turn = o.turn or {-le - 4 + 2"),
 ("L = o.L or {at = V3(LEFT - TW + .9, TOP + .28 * s, -1.75)", "L = o.L or {at = V3(LEFT - TW + .55, TOP + .30 * s, -1.9)"),
 ('if n == "Hero" then K.hook(H, R, sc, o.free) end return H end', 'if not (o.free and o.free < .75) then K.fist(n, Hc, R, sc) end if n == "Hero" then K.hook(H, R, sc, o.free) end return H end'),
 ("\t-- his little finger: a hook", '''	-- the human hand in front of the claw: closed fingers and thumb in the colour of his skin
	local fs = {} function K.fist(n, H, R, k) if not fs[n] then fs[n] = K.thing((function() local c = PE.Cast[n].Head.Color local d = c:Lerp(C3(120, 60, 40), .10) local l = {{"part", V3(.70, .60, .40), CF(0, -.06, -.04), c}, {"ell", V3(.24, .52, .30), CF(-.34, .02, -.22) * ANG(0, 0, -.5), d}} for i = 0, 3 do l[#l + 1] = {"ell", V3(.185, .40, .52), CF(-.27 + .18 * i, .24, .08), i % 2 == 0 and c or d} end return l end)()) end K.put(fs[n], CF(H) * R, 1.12 * k) end
	-- his little finger: a hook'''),
 ("K.put(b, CF(H + R * V3(-.62 + .27 * cos(a), .40 + .27 * sin(a), -.26) * sc), .125 * sc)", "K.put(b, CF(H + R * V3(-.50 + .32 * cos(a), .58 + .32 * sin(a), -.30) * sc), .15 * sc)"),
])
t = open(A, encoding="utf-8").read(); assert "PE" in t[:1500] and "C3" in t[:1500], "names"
# soft light into his eye sockets
t = t.rstrip(); assert t.endswith("end"); t = t[:-3] + '\tlocal cam0 = K.cam function K.cam(A, B, o) local C = cam0(A, B, o) if K.crS and K.crHead then local h = K.crHead local d = (C - h).Unit ST.spot("crookeye", (h + (d * 4.2 + V3(0, -.9, 0)) * K.crS) * K.Z, h * K.Z, C3(255, 236, 214), .85, 9 * K.crS * K.Z, 60) end return C end\nend\n'
open(A, "w", encoding="utf-8", newline="\n").write(t)
ed("../src/Film12.luau", [("K.shk = nil K.hit = nil fn(t0", "K.shk = nil K.hit = nil K.crS = nil fn(t0"), ("crOn = true local Z, s = K.Z, o.s or 1 local q", "crOn = true local Z, s = K.Z, o.s or 1 K.crS = s local q")])
t = open(T, encoding="utf-8").read(); t = t.replace("V3(K.crR.X + 1.2, 4.3, 1.4)", "V3(K.grip.X - .3, 4.3, K.grip.Z)"); open(T, "w", encoding="utf-8", newline="\n").write(t)
ed(T, [
 ("K.bit(CF(-.9, 4.215,", "K.bit(CF(0, 4.215,"),
 ("K.cam(MA(-.5, .9, 10.6)", "K.cam(MA(.2, .9, 10.6)"),
 ("MA(lerp(-2.3, -1.7, u)", "MA(lerp(-1.5, -1.2, u)"), ("{.92, .76, .60, .46, .34}", "{.92, .77, .63, .50, .40}"),
 ("K.cam(MA(lerp(.7, .1, snap(t, .3, 1.3)), .9, 10.6), nil, {sizeMul = lerp(.92, .84, u)", "K.cam(MA(lerp(.8, .3, snap(t, .3, 1.3)), .9, 10.8), nil, {sizeMul = lerp(.92, .68, u)"),
 ("K.cam(MA(-.1, .9, 10.4), nil, {azm = .5", "K.cam(MA(.5, .9, 10.4), nil, {azm = .5"),
 ("lerp(-1.5 + 5.0 * u, -5.0, g)", "lerp(-.8 + 4.2 * u, -3.2, g)"),
 ("K.cam(MA(-.1, .9, 10.8), nil, {sizeMul = .66, el = 17, az = 10,", "K.cam(MA(.3, .9, 10.8), nil, {sizeMul = .66, el = 8, az = 2,"),
 # he sits closer to the shorter table
 ("x = -5.7, z = 1.4, yaw = -34", "x = -3.9, z = 1.4, yaw = -34"), ("R = {at = V3(-2.6, 4.2 + .32 * s, 1.5)", "R = {at = V3(-.8, 4.2 + .36 * s, 1.5)"), ("L = {at = V3(-3.5, 4.6, -1.9)", "L = {at = V3(-1.7, 4.6, -1.9)"),
 ("FR = {at = V3(-6.6, 0, 3.0)", "FR = {at = V3(-4.8, 0, 3.0)"), ("FL = {at = V3(-7.6, 0, -.6)", "FL = {at = V3(-5.8, 0, -.6)"), ("K.A(-5.3, .3, 1.0, 11.6, 0)", "K.A(-3.5, .3, 1.0, 11.6, 0)"),
 ("lerp(-8.8, -6.3, e)", "lerp(-7.4, -4.5, e)"), ("FR = {at = V3(-6.7, 0, 1.9)", "FR = {at = V3(-4.9, 0, 1.9)"), ("FL = {at = V3(-7.2, 0, -1.2)", "FL = {at = V3(-5.4, 0, -1.2)"),
 ("lerp(-4.6, -2.9, si)", "lerp(-2.8, -1.1, si)"), ("lerp(-5, -3.4, si)", "lerp(-3.2, -1.6, si)"), ("K.A(-2.2, 0, .6, 10.6, 0)", "K.A(-1.2, 0, .6, 10.6, 0)"),
 ("x = -5.8, z = .8, yaw = -52", "x = -4.0, z = .8, yaw = -52"), ("R = {at = V3(-2.9, 4.8, 1.7)", "R = {at = V3(-1.1, 4.8, 1.7)"), ("L = {at = V3(-3.5, 4.6, -1.8)", "L = {at = V3(-1.7, 4.6, -1.8)"),
 ("FR = {at = V3(-6.7, 0, 2.7)", "FR = {at = V3(-4.9, 0, 2.7)"), ("FL = {at = V3(-7.2, 0, -.8)", "FL = {at = V3(-5.4, 0, -.8)"),
])
ed("s12_clip.py", [("K.wc(CFrame.new(-.9,3.80,0)),V3(5.9,.66,5.2)*Z", "K.wc(CFrame.new(0,3.80,0)),V3(4.2,.66,5.2)*Z"), ("CFrame.new(1.17,1.7,0)", "CFrame.new(1.47,1.7,0)"), ("CFrame.new(-2.97,1.7,0)", "CFrame.new(-1.47,1.7,0)")])
print("ok")
