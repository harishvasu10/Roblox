"""cups: K.world draws them after the take, so each take sets K.cups itself and leaves it (run once)"""
p = r"SHORT14_FOLDER\src\T12b.luau"; t = open(p, encoding="utf-8").read()
L = [("for _, n in {40, 51, 55, 60, 81, 82, 83, 84, 85, 86, 87, 88} do local f = S[n] S[n] = function(...) K.cups = false f(...) K.cups = true end end", "local NOCUP = {[40] = 1, [51] = 1, [55] = 1, [60] = 1, [81] = 1, [82] = 1, [83] = 1, [84] = 1, [85] = 1, [86] = 1, [87] = 1, [88] = 1} for n = 19, 106 do local f = S[n] S[n] = function(...) K.cups = not NOCUP[n] f(...) end end"),
     ("el = -12, sizeMul = 1.12, py = .13}) K.cups = true end", "el = -12, sizeMul = 1.12, py = .13}) end")]
for a, b in L: assert t.count(a) == 1, a; t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
