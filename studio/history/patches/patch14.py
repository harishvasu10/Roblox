import re
F = "../src/film2.luau"; s = open(F, encoding="utf-8").read()
def rp(a, b):
    global s
    assert s.count(a) >= 1, a[:100]; s = s.replace(a, b)
rp("{T = p + V3(0, 1.6, 0), H = 9, y = 200, p = 4, f = .42}, {T = p + V3(0, 6.6, 0), H = 14, y = 186, p = 3, f = .33}", "{T = p + V3(0, 2 * r * (1 - squ * 1.4) + 4.5, 0), H = 10.5, y = 200, p = 4, f = .34}, {H = 14, y = 186, p = 3, f = .33}")
rp("CF(19, -3.4 - 1.4 * b, 44)", "CF(21.6, -3.4 - 1.4 * b, 45)")
a = s.index("local g = cl(a / .5) for i = 1, 26 do"); b = s.index("fly(", a); s = s[:a] + s[b:]
rp("T = V3(-1.6, 9.1, -40)", "T = V3(-1.1, 9.1, -40)")
open(F, "w", encoding="utf-8").write(s)
