# corrections after the test sheets n5, n6
R = "SHORT14_FOLDER\\tools\\"
def go(f, L):
    t = open(R + f, encoding="utf-8-sig").read()
    for a, b in L:
        if t.count(a) != 1: print("NOT PLACED", f, t.count(a), a[:70]); continue
        t = t.replace(a, b)
    open(R + f, "w", encoding="utf-8", newline="").write(t)
go("v5_shots1.lua.txt", [
 ("local at = d * CF(-.03, .272, -1.575)", "local at = d * CF(-.03, .272, -1.582)"),
 ("Torso = {-3 - 4 * n, 0, 0}}, \"sure\") local go", "Torso = {-4 - 10 * n, 0, 0}}, \"sure\") local go"),
 ("(d * CF(.055, lerp(.46, .575, go), lerp(-1.53, -1.492 + .040 * n, go))).Position, V3(0, -.35, -1), .1)", "(d * CF(.055, lerp(.46, .556, go), lerp(-1.545, -1.520 + .068 * n, go))).Position, V3(0, -1, 0), .16)"),
 ("K.cam(K.of(\"Hero\", 66), nil, {floor = 2.95, sizeMul = .72", "K.cam(K.of(\"Hero\", 80), nil, {floor = 2.95, sizeMul = .72"),
])
go("v5_shots3.lua.txt", [
 ("10) * K.Z, C3(255, 226, 170), 1.0", "10) * K.Z, C3(255, 226, 170), .55"),
 ("eb:Lerp(V3(7.7, ty + .32, 0), v)", "eb:Lerp(V3(8.5, ty + .32, 0), v)"), ("V3(8.0, ty + .3, 0):Lerp(V3(7.7, ty + .32, 0), v)", "V3(8.0, ty + .3, 0):Lerp(V3(8.5, ty + .32, 0), v)"), ("V3(lerp(10.3, 9.2, v), ty + .2, 0)", "V3(lerp(10.3, 10.1, v), ty + .2, 0)"),
 ("C3(50, 66, 108), M.SmoothPlastic, {Transparency = .5", "C3(50, 66, 108), M.SmoothPlastic, {Transparency = .64"),
 (".60 + .17 * abs(v * 2 - 1), .06 + .06 * v, C3(255, 255, 255), 6) end", ".66 + .12 * abs(v * 2 - 1), .13 + .10 * v, C3(255, 255, 255), 5) end"),
 ("V3(cos(a) * v * q * .9, 1.02", "V3(cos(a) * (.14 + v * q * 1.1), .98"), ("sin(a) * v * q * .9) if q > .05", "sin(a) * (.14 + v * q * 1.1)) if q > .05"),
])
go("v5_shots4.lua.txt", [
 ("for i = 1, 6 do local x = i * 12.5 - 10", "for _, q in G:GetChildren() do if q:IsA(\"BasePart\") and (q.Position / Z - V3(-8, q.Position.Y / Z, 6.2)).Magnitude < .3 and (q.Size.Y > 8 * Z or q.Position.Y > 9 * Z) then q:Destroy() end end for i = 2, 6 do local x = i * 12.5 - 10"),
 (" 1.9, 4.21, -1.7, 30, {Head", " 2.3, 4.21, -1.8, 30, {Head"),
 ("m * CF(0, -1.30, -.10)", "m * CF(0, -1.62, -.10)"), ("m * CF(.16 * a, -.42, -.02) * ANG(0, 0, .30 * a), V3(.11, .92, .04)", "m * CF(.17 * a, -.58, -.02) * ANG(0, 0, .26 * a), V3(.12, 1.24, .04)"),
 ('{LA = {8, 0, -10}, Head = {4, 0, 0}}, q > .1 and "smile"', '{RA = {8, 0, 10}, LA = {8, 0, -10}, Head = {4, 0, 0}}, q > .1 and "smile"'), ('K.arm("WaltR", "RA", V3(-6.6, 5.2', 'K.arm("WaltR", "LA", V3(-6.8, 5.2'),
 ("K.free(V3(-1.0, 4.9, -17.4), V3(-1.0, 4.7, -16.2), V3(-1.2, 2.9, -2), V3(-1.2, 3.1, -2), {fov = 50", "K.free(V3(-1.0, 4.9, -17.4), V3(-1.0, 4.7, -16.4), V3(-1.1, 2.9, -2), V3(-1.1, 3.1, -2), {fov = 60"),
 ("HID, C3(206, 192, 172), M.Fabric, {CastShadow = false})", "HID, C3(214, 200, 182), nil, {CastShadow = false})"),
 ("local f = PB + V3(0, .50 + .02 * sin(t * 24), -.17)", "local f = PB + V3(.10, .27 + .02 * sin(t * 24), -.20)"),
])
print("done")
