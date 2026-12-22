F = "../src/film2.luau"; s = open(F, encoding="utf-8").read()
def rp(a, b):
    global s
    assert s.count(a) >= 1, a[:100]; s = s.replace(a, b)
rp('if n == "Hero" then x = 0 end', 'if r == 0 then x = (c - 4) * 4.6 end')
rp("local x = mix(-17, -4.2, ss(.0, .4, a))", "local x = mix(-18, -5.6, ss(.0, .4, a))"); rp("CF(MX + mix(-.5, 4, h), .02, HZ - 30.6)", "CF(MX + mix(-1.4, 1.3, h), .02, HZ - 30.6)"); rp("burst(V3(MX + 2, 5, HZ - 31.5)", "burst(V3(MX, 5, HZ - 31.5)")
rp("{T = E(MX + 1, 0, HZ - 31), H = 13, y = 26, p = 7, f = .34, v = 50}, {H = 11, y = 18, p = 5}", "{T = E(MX, 0, HZ - 31), H = 15, y = 12, p = 7, f = .34, v = 50}, {H = 12, y = 4, p = 5}")
rp("H = 40, y = 168, p = 66, f = .4, v = 46}, {H = 92, y = 180, p = 74, f = .42}", "H = 60, y = 168, p = 66, f = .38, v = 46}, {H = 104, y = 180, p = 74, f = .42}")
rp("4.05 * s + rise", "4.3 * s + rise")
open(F, "w", encoding="utf-8").write(s)
F = "../src/world.luau"; s = open(F, encoding="utf-8").read(); rp("C3(206, 232, 255), M.Neon).Name = \"Portal\"", "C3(96, 74, 196), M.Neon).Name = \"Portal\""); open(F, "w", encoding="utf-8").write(s)
