"""Run once, AFTER pass 2. The coordinator's list: clips 35, 62, 152 (kitchen wall behind Mom), 65, 103, 138."""
R = r"SHORT14_FOLDER\src" + "\\"
def rep(f, L):
    t = open(R + f, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (f, a[:80], t.count(a)); t = t.replace(a, b)
    open(R + f, "w", encoding="utf-8", newline="\n").write(t)
W = "C3(255, 250, 240)"; G1 = "C3(86, 164, 158)"; G2 = "C3(122, 188, 182)"
q = []
part = lambda s, c, col, ex="": q.append('{"part", V3(%s), CF(%s), %s%s}' % (s, c, col, ex)); cyl = lambda r, h, c, col: q.append('{"cyl", V3(%s, %s, 0), CF(%s), %s}' % (r, h, c, col))
part(".12, 5.2, 5.0", "-16.5, 9.0, 4.6", "C3(255, 206, 140)", ", Enum.Material.Neon")            # window with evening light
for y in (6.4, 11.6): part(".4, .4, 5.8", f"-16.4, {y}, 4.6", W)
for z in (1.9, 4.6, 7.3): part(".4, 5.4, .35", f"-16.4, 9.0, {z}", W)
part(".4, .3, 5.2", "-16.4, 9.2, 4.6", W)
cyl(".12", "7.4", "-15.9, 12.3, 4.6) * CFrame.Angles(math.pi / 2, 0, 0", "C3(190, 140, 80)")     # rod, curtains
for z in (.9, 1.6, 2.2, 7.0, 7.6, 8.3): cyl(".38", "6.6", f"-15.95, 8.9, {z}", "C3(250, 120, 110)" if round(z * 10) % 2 else "C3(240, 104, 98)")
part("2.6, 3.7, 13", "-15.2, 1.85, 3.6", G1); part("3.0, .4, 13.4", "-15.1, 3.9, 3.6", "C3(250, 240, 220)")  # low cupboard
for z in (-1.2, 2.0, 5.2, 8.4): part(".12, 2.9, 2.7", f"-13.86, 1.85, {z}", G2); part(".2, .2, .8", f"-13.76, 2.9, {z}", "C3(250, 210, 110)")
cyl(".55", ".9", "-15.0, 4.55, 7.9", "C3(214, 110, 70)"); q.append('{"ball", .85, CF(-15.0, 5.6, 7.9), C3(92, 170, 84)}'); q.append('{"ball", .55, CF(-14.7, 6.3, 7.5), C3(116, 190, 96)}')
for z, h, c in ((1.2, 1.3, "C3(236, 96, 80)"), (2.3, 1.0, "C3(250, 200, 70)"), (3.3, 1.2, "C3(90, 150, 210)")): cyl(".45", h, f"-15.2, {4.1 + h / 2}, {z}", c)
part("1.6, .25, 5.4", "-15.8, 9.4, -3.2", "C3(206, 140, 84)")                                       # shelf with jars
for i, c in enumerate(("C3(120, 190, 110)", "C3(236, 120, 130)", "C3(250, 200, 70)", "C3(90, 150, 210)")): cyl(".42", 1.0 + .3 * (i % 2), f"-15.8, {10.02 + .15 * (i % 2)}, {-5.2 + i * 1.3}", c)
wall = "local mwall = K.thing{" + ", ".join(q) + "} local function kwall() K.put(mwall, CF()) PL.jar(CF(0, -900, 0), 1) end\n\t"
rep("T12b.luau", [("local function askcam(o)", wall + "local function askcam(o)"), ("4.4, 6.2, -78 + (o or 0))", "4.4, 6.2, -62 + (o or 0))"), ("x) K.ask0(t, u) askcam(6) end", "x) K.ask0(t, u) kwall() askcam(6) end"), ("K.now, 40) askcam(2) end", "K.now, 40) kwall() askcam(2) end"), ("line = 5.72}) askcam(6) end", "line = 5.72}) kwall() askcam(6) end"),
    (":Lerp(V3(-5.6, 4.0, 7.2), w)", ":Lerp(V3(-6.5, 2.7, 6.6), w)"), ("K.A(-6.8, .2, 7.6, 6.6, -20), {el = 3, sizeMul = .74}", "K.A(-5.8, .1, 8.2, 6.6, -4), {el = 3, sizeMul = .74}"),
    ("K.cam(K.A(4.0, 2.4, -1.6, 3.6, 0), nil, {el = -10})", "K.cam(K.A(3.5, .1, -.2, 6.6, 0), nil, {el = 2, sizeMul = .60})"), ("K.cam(K.A(.2, 1.35, -5.9, 6.0, 180), nil, {sizeMul = .88, fcol = FC, fill = 3})", "K.cam(K.A(.2, 1.35, -5.9, 6.0, 180), nil, {sizeMul = .92, fcol = FC, fill = 3})")])
rep("Cam12.luau", [("92, 93, 95, 96", "92, 93, 96"), ("97, 98, 99, 100", "97, 98, 100")])
rep("T12b.luau", [
    ("S[34] = function(t, u, D, c, x) local t1 = D - CD(49) old(49,", "S[34] = function(t, u, D, c, x) local t1 = D - CD(49) if t < t1 then old(48, t, u, D, 48, t) ST.spot('pipe1', V3(0, -1, 3), V3(0, -14, 5), C3(110, 165, 255), 5, 44, 120) ST.spot('pipe2', V3(0, -3, -3), V3(0, -20, -3), C3(90, 140, 255), 4, 40, 110) for i = 1, 22 do local q = (t * .45 + r(i, 1)) % 1 local an = i * 2.4 K.ring(V3(sin(an) * (1.2 + 3.2 * r(i, 2)), -20 + 19 * q, cos(an) * (1.2 + 3.2 * r(i, 2))), V3(0, 1, 0), .10 + .22 * r(i, 3), .35) end K.cam(K.A(0, -21, 0, 8, 0), nil, {el = 76, sizeMul = .42, floor = -99, face = false, fill = .8, fcol = C3(130, 170, 255)}) return end old(49,"),
    ("old(95, t, u, D, c, x)", "old(95, .361 + t * (D - .361) / D, u, D, c, x)"),
    ("K.A(8.6, 4.0, 5.0, 2.2, 10), {el = 8, sizeMul = .86}", "K.A(8.6, 4.0, 5.0, 2.2, 10), {el = 8 + 34 * (1 - snap(u, .30, .62)), sizeMul = .86}"),
    ("K.A(5.2, 2.6, 1.8, 4.4, 0), K.A(1.5, 1.4, 2.6, 5.4, 0), {sizeMul = .86, py = .05}", "K.A(5.2, 2.6, 1.8, 4.4, -30), K.A(1.5, 1.4, 2.6, 5.4, 0), {sizeMul = .86, py = .05, el = 6}"),
    ("K.A(-12.2, 3.4, 2.8, 6.4, -8), K.A(-8.8, 0, 0, 11, -8), {sizeMul = .92}", "K.A(-12.2, 3.4, 2.8, 6.4, -8), K.A(-9.4, 1.2, 1.4, 8.6, -8), {sizeMul = .92}"),
    ("K.A(HP.X, HP.Y - .02, HP.Z, .48, 0), {floor = 3.9, sizeMul = .86", "K.A(HP.X, HP.Y - .02, HP.Z, .30, 0), {floor = 3.9, sizeMul = .86")])
rep("T12a.luau", [("K.cam(MA(-.5, .9, 10.8), nil, {sizeMul = .66, el = 8, az = 2, py = .04})", "K.cam(MA(-2.0, .9, 10.8), nil, {sizeMul = .64, el = 8, az = 2, py = .04})")]); print("ok")
