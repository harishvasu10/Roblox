# corrections after the test sheets n1-n4, 28 Dec
R = "SHORT14_FOLDER\\tools\\"
def rd(f): return open(R + f, encoding="utf-8-sig").read()
def wr(f, t): open(R + f, "w", encoding="utf-8", newline="").write(t)
def go(f, L):
    t = rd(f)
    for a, b in L:
        if t.count(a) != 1: print("NOT PLACED", f, t.count(a), a[:70]); continue
        t = t.replace(a, b)
    wr(f, t)
go("v5_props.py", [
 ("sgn = np.sign((N * rr).sum(1)); c0 = Mesh(); c0.add(P, N, U, F); c0.add(P, -N, U, F[:, ::-1])", "k5 = (v > .30) & (v < .50); g5 = np.sign((N * rr).sum(1)[k5].mean()); c0 = Mesh(); c0.add(P, N * g5, U, F if g5 > 0 else F[:, ::-1]); a5 = np.linspace(0, 2 * np.pi, 41)[:40]; tea = Mesh(); tea.add(np.r_[A3([0, 1.13, 0]), np.c_[.925 * np.sin(a5), 1.13 + 0 * a5, .925 * np.cos(a5)]], np.tile(A3(0, 1., 0), (41, 1)), np.zeros((41, 2)), np.array([(0, 1 + i, 1 + (i + 1) % 40) for i in range(40)]))"),
 ('write("cup", [(c0, ccol), (hd, CR)])', 'write("cup", [(c0, ccol), (hd, CR), (tea, (134, 74, 36))])'),
 ("P, N, U, F = sa.all(); q = Mesh(); q.add(P, N, U, F); q.add(P, -N, U, F[:, ::-1])", "P, N, U, F = sa.all(); g5 = np.sign(N[U[:, 1] < .35, 1].mean()); q = Mesh(); q.add(P, N * g5, U, F if g5 > 0 else F[:, ::-1])"),
])
go("v5_shots3.lua.txt", [
 ("O.haze5 = P(", "O.wade5 = {E(V3(2.3, .75, .16), HID, C3(42, 66, 104), M.Neon, N), E(V3(1.75, .13, .2), HID, C3(150, 176, 206), M.Neon, N)} O.haze5 = P("),
 ("O.haze5.CFrame = O.hazeon and", "for i, p in O.wade5 or {} do p.CFrame = O.hazeon and K.wc(CF(3.1, i == 1 and 7.02 or 7.34, i == 1 and 14.02 or 13.95)) or HID end O.haze5.CFrame = O.hazeon and"),
 ("local s, X, Y, zz = .20, 3.1, 7.55, 14.4", "local s, X, Y, zz = .20, 3.1, 6.95, 14.4"),
 # tea table
 ("C(2.5, .03, CF(-1.6, 3.505, 1.6), C3(252, 246, 236), M.Fabric)", "C(2.5, .03, CF(-1.6, 3.505, 1.6), C3(252, 246, 236))"),
 ("C(.30, .026, CF(-1.6 + 2.5 * cos(a), 3.503, 1.6 + 2.5 * sin(a)), C3(252, 246, 236), M.Fabric)", "C(.30, .026, CF(-1.6 + 2.5 * cos(a), 3.503, 1.6 + 2.5 * sin(a)), C3(252, 246, 236))"),
 ("if p.Y > cp.Y + .98 or", "if q > .05 and p.Y > cp.Y + 1.02 or"),
 ("K.ring(cp + V3(0, 1.0, 0)", "K.ring(cp + V3(0, .90, 0)"),
 (".08 + .5 * math.min(q * 1.5, .8), .25)", ".08 + .42 * math.min(q * 1.5, 1), .10)"),
 ("for i = 0, 2 do local v = (t * .55 + i / 3) % 1 K.puff(cp + V3(.16 * sin(v * 5 + i * 2), 1.15 + 1.5 * v, .05), .15 + v * .95, .10 + .07 * v, C3(255, 255, 255), 2) end", "for i = 0, 5 do local v = (t * .5 + i / 6) % 1 K.puff(cp + V3(.12 * sin(v * 6 + t), 1.15 + 1.7 * v, .05), .60 + .17 * abs(v * 2 - 1), .06 + .06 * v, C3(255, 255, 255), 6) end"),
 # shadow play in the middle of the picture
 ("local function bar(a, b, th) nb += 1", "local function bar(a, b, th) nb += 1 a += V3(1.2, 0, 0) b += V3(1.2, 0, 0)"),
 ("local function dot(p, sx, sy, rot) ne += 1", "local function dot(p, sx, sy, rot) ne += 1 p += V3(1.2, 0, 0)"),
 ("eb:Lerp(V3(6.75, ty + .32, 0), v)", "eb:Lerp(V3(7.7, ty + .32, 0), v)"),
 ("V3(8.0, ty + .3, 0):Lerp(V3(6.75, ty + .32, 0), v)", "V3(8.0, ty + .3, 0):Lerp(V3(7.7, ty + .32, 0), v)"),
 ("V3(9.4, 7.6, 10) * K.Z, C3(255, 226, 170), 1.4", "V3(10.2, 7.4, 10) * K.Z, C3(255, 226, 170), 1.0"),
 ("K.free(V3(9.4, 5.2, -5.4), V3(9.4, 5.6, -4.2), V3(9.5, 6.0, 10), V3(9.5, 6.3, 10), {fov = 50", "K.free(V3(9.8, 5.2, -6.2), V3(9.8, 5.6, -5.2), V3(9.9, 5.6, 10), V3(9.9, 5.9, 10), {fov = 54"),
 # mirror: waist-up, both of them readable
 ("K.who(\"Hero\", 1, X + .55, .05, z0 + 2.3, 0, act(1), face)", "K.who(\"Hero\", 1, X + .75, .05, z0 + 2.3, 0, act(1), face)"),
 ("K.who(\"Hero\", 1, X + .55, .05, z0 - 2.3, 180, act(-1), face)", "K.who(\"Hero\", 1, X + .75, .05, z0 - 2.3, 180, act(-1), face)"),
 ("C3(255, 238, 214), 1.6, 22, 60) K.free(V3(X - 1.8, 5.6, z0 - 8.4), V3(X - 1.5, 5.4, z0 - 7.4), V3(X + .35, 4.0, z0 + 1.6), V3(X + .35, 4.2, z0 + 1.6), {fov = 44, drift = .02})", "C3(255, 238, 214), .5, 22, 60) K.free(V3(X - 4.4, 5.3, z0 - 12.6), V3(X - 4.2, 5.2, z0 - 11.4), V3(X + .45, 3.5, z0 - .6), V3(X + .45, 3.7, z0 - .6), {fov = 48, fill = .6, drift = .02})"),
])
go("v5_shots1.lua.txt", [
 ("local at = d * CF(-.03, .272, -1.545)", "local at = d * CF(-.03, .272, -1.575)"),
 ("(d * CF(.055, lerp(.44, .535, go), lerp(-1.53, -1.492 + .040 * n, go))).Position, V3(0, -1, 0), .1)", "(d * CF(.055, lerp(.46, .575, go), lerp(-1.53, -1.492 + .040 * n, go))).Position, V3(0, -.35, -1), .1)"),
])
t = rd("v5_shots4.lua.txt")
import re
i = t.index("	do local bt = built.town"); j = t.index("	do local s56 = S[56]"); s = t[i:j]
for a, b in (("local x = -22 + i * 15.5 local c = CF(x, 0, -17.5)", "local x = 9 + i * 12.5 local c = CF(x, 0, -11.6)"), ("for _, x in {-14, 17.6, 33, 49} do", "for _, x in {3.4, 15.4, 28, 40.4} do"), ("for i = -2, 5 do local x = i * 16 - 3", "for i = 1, 6 do local x = i * 12.5 - 10"), ("local x, z = i * 13 + 6, -25", "local x, z = i * 12.5 + 2.6, -15.4"), ("-20.5", "-8.9"), ("-13.6)", "-8.0)"), ("-13.6, C3", "-8.0, C3"), ("-13.4)", "-7.8)"), ("-14.0)", "-8.4)"), ("-13.5)", "-7.9)")):
    if a not in s: print("town not placed", a)
    s = s.replace(a, b)
s = s.rstrip(); assert s.endswith("end end end"); s = s[:-len("end end")].rstrip() + ''' -- the street ends at a square with houses and a hill
		for i = 0, 6 do local z = -34 + i * 8.5 local h = 11 + 4 * r(i, 114) local x = 118 + 5 * r(i, 115) P(V3(8, h, 8.3), CF(x, h / 2, z), Color3.fromHSV((i * .19 + .05) % 1, .22, .94)) for _, a in {-1, 1} do KT.wedge(G, V3(9, 4.4, 4.4) * Z, T.zc(CF(x, h + 2.2, z - a * 2.2) * ANG(0, a == 1 and 0 or pi, 0)), C3(190, 88, 70)) end for k = -1, 1, 2 do for y = 0, 1 do P(V3(.2, 2.2, 1.6), CF(x - 4.05, 3.4 + y * 4.4, z + k * 1.9), C3(120, 160, 190)) end end end E(V3(120, 60, 190), CF(230, -6, -30), C3(112, 146, 112), M.Grass) end end
'''
t = t[:i] + s + t[j:]
for a, b in ((", 14.5, 0, -12.2, 172", ", 12.5, 0, -7.4, 172"), ('"Nana", 1, 29, 0, -11.8', '"Nana", 1, 21, 0, -7.0'), ('"Baker", 1, 41, 0, -12.4', '"Baker", 1, 33, 0, -7.6'),
 # clip 86: his claws stand beside the boy, the face looks over them
 ("s = 5.45, x = -24, z = 34, yaw = -30, to = V3(-1.6, ty, 1.2)", "s = 5.45, x = -9, z = 40, yaw = -6, to = V3(-4.6, ty, 1.0)"), ("turn = {-26, -4, 4 * sin(t * 2)}", "turn = {-24, 0, 4 * sin(t * 2)}"), ("L = {at = V3(-34, 5.6, 8)", "L = {at = V3(-31, 5.6, 12)"),
 ("K.puff(V3(-1.6, 4.2, 1.2)", "K.puff(V3(-4.4, 4.2, .6)"), ("K.burst(V3(-1.6, 4.2, 1.2)", "K.burst(V3(-4.4, 4.2, .6)"), ("K.free(V3(3.7, 4.72, -6.2), V3(3.3, 4.62, -5.2), h, h, {fov = 72", "K.free(V3(3.4, 4.75, -7.4), V3(3.2, 4.65, -6.4), h, h, {fov = 66"),
 # clip 112: medal between the two, both of them whole
 ('K.who("Hero", 1, 1.0, 0, -2.6, 4, {LA = {30, 0, 6 - 30 * w}, RA = {40, 0, 30 * w}', 'K.who("Hero", 1, 2.2, 0, -2.6, -4, {RA = {4, 0, 8 + 10 * w}, LA = {40, 0, -30 * w}'),
 ('K.arm("Hero", "RA", V3(3.2, 3.6 + 1.2 * v, -4.5):Lerp(V3(3.5, 6.5 + .1 * sin(t * 9), -4.0), w), V3(.6, -1, 0), .1)', 'K.arm("Hero", "LA", V3(-.6, 3.6 + 1.0 * v, -3.6):Lerp(V3(-.5, 5.6 + .1 * sin(t * 9), -3.4), w), V3(-.4, -1, 0), .1)'),
 ('K.who("WaltR", 1, -3.7, 0, -1.4, -24', 'K.who("WaltR", 1, -4.0, 0, -1.4, -16'), ('V3(-2.1, 6.0 + .3 * sin(t * 6), -4.0))', 'V3(-6.6, 5.2 + .2 * sin(t * 6), -3.0))'), ("PL.set(PL.O.cup2, CF(g + V3(.1, .30, -.5)))", "PL.set(PL.O.cup2, CF(g + V3(0, .32, -.1)) * CF(0, 0, 0)) for _, q in PL.O.cup2 do q[1].Size = q[1].Size end"),
 ("K.free(V3(-.2, 4.9, -13.4), V3(-.3, 4.7, -12.4), V3(-.7, 3.6, -2), V3(-.7, 3.8, -2), {fov = 50", "K.free(V3(-1.0, 4.9, -17.4), V3(-1.0, 4.7, -16.2), V3(-1.2, 2.9, -2), V3(-1.2, 3.1, -2), {fov = 50"),
 ("{fov = 52, fcol = C3(236, 246, 255), fill = 3, drift", "{fov = 52, fcol = C3(236, 246, 255), fill = 1.5, drift"),
 # the dog, low camera, the lump is fur
 ("HID, C3(238, 222, 196), nil, {CastShadow = false})", "HID, C3(206, 192, 172), M.Fabric, {CastShadow = false})"), ("lerp(.60, -.35, v), lerp(-1.95, -2.22, v))", "lerp(.62, -.30, v), lerp(-1.74, -1.98, v))"),
 ("K.free(PB + V3(1.15, .95, -4.9), PB + V3(1.3, 1.25, -5.6), PB + V3(0, -.16, .2), PB + V3(0, 1.25, 1.6), {fov = 50", "K.free(PB + V3(.75, .42, -3.5), PB + V3(1.1, .60, -4.8), PB + V3(.05, .22, 0), PB + V3(0, 1.75, 1.6), {fov = 50"),
 ("K.free(PB + V3(.35, .52, -2.0), PB + V3(.28, .50, -1.75), PB + V3(0, .34, 0), PB + V3(0, .34, 0), {fov = 48", "K.free(PB + V3(.35, .34, -1.85), PB + V3(.28, .32, -1.55), PB + V3(0, .34, 0), PB + V3(0, .34, 0), {fov = 48")):
    if t.count(a) < 1: print("shots4 not placed", a[:70])
    t = t.replace(a, b)
wr("v5_shots4.lua.txt", t); print("done")
