"""Run once. Clip 118: the camera never goes under the ground after the face rule moved it back. Clip 99: straight through the open door, not into the wall beside it."""
R = r"SHORT14_FOLDER\src" + "\\"
p = R + "Film12.luau"; t = open(p, encoding="utf-8").read()
a = "* (math.min(big / .30, 1.45) - 1) * w) y, x,"; assert t.count(a) == 1; t = t.replace(a, "* (math.min(big / .30, 1.45) - 1) * w) local fl = math.min(o.floor or .5, c.Position.Y / K.Z) * K.Z if ST.cf.Position.Y < fl then ST.cf = CF(0, fl - ST.cf.Position.Y, 0) * ST.cf end y, x,"); open(p, "w", encoding="utf-8", newline="\n").write(t)
p = R + "T12b.luau"; t = open(p, encoding="utf-8").read()
a = "K.A(2.4, .2, -.8, 6.6, -70), {sizeMul = .72, el = 5, py = .06}"; assert t.count(a) == 1; t = t.replace(a, "K.A(2.4, .2, -.3, 5.4, -88), {sizeMul = .72, el = 5, py = .06}"); open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
