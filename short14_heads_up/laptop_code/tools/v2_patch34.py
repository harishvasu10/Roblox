"""Run once. Two errors found by the test pictures: his size was unknown when the crowd is placed before him; the grip point of an older take was used (now every picture starts with the same one, so both passes match)."""
p = r"SHORT14_FOLDER\src\Film12.luau"; t = open(p, encoding="utf-8").read()
L = [("(K.crS or 1) >= 1.8", "(K.crFeetS or 1) >= 1.8"), ("or 1.3) * K.crS + 1.6}", "or 1.3) * (K.crFeetS or 1) + 1.6}"), ("K.crFeet = {V3(rt.X", "K.crFeetS = s K.crFeet = {V3(rt.X"), ("K.crFeet = nil bn,", "K.crFeet = nil K.crFeetS = nil K.grip = V3(1.3, 4.3, -1.6) bn,")]
for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
