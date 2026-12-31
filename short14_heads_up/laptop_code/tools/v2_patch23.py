"""repairs of takes 61 to 87 after the first test pictures (run once)"""
p = r"SHORT14_FOLDER\src\T12b.luau"; t = open(p, encoding="utf-8").read()
L = [("K.A(3.2, 0, -.8, 5.0, -70), {sizeMul = .9, el = 4})", "K.A(1.9, 0, -.6, 5.0, -70), {sizeMul = .80, el = 4, py = .06})"),
     ("K.cam(K.A(3.7, 0, .2, 6.4, 0), nil, {azm = .5, sizeMul = .98})", "K.cam(K.A(3.6, 0, .2, 6.4, 0), nil, {azm = .4, sizeMul = .80, py = .05})"),
     ("K.cam(K.A(2.9, 0, 2.2, 5.7, 12), nil, {sizeMul = .9})", "K.cam(K.A(2.9, 0, 2.2, 5.7, 12), nil, {sizeMul = .95, py = .09})"),
     ("R = {at = V3(-16, 30, 14), look = V3(.6, -.6, -.4)}", "R = {at = V3(-14, 9, 16), look = V3(.6, -.3, -.7), palm = V3(0, -1, 0)}"),
     ("{floor = 1.2, sizeMul = .86}) end\n\t-------------------------------- 88-95", "{floor = 3.9, sizeMul = .86, py = .06}) end\n\t-------------------------------- 88-95"),
     ("K.cam(K.A(-2.0, 0, 6.6, 5.7, 2), nil, {sizeMul = .70}) end\n", "K.cam(K.A(-2.0, 0, 6.6, 5.7, 2), nil, {sizeMul = .70}) end\n\t-- no cups on the stone while he is a giant: his claw would go through them\n\tfor _, n in {40, 51, 55, 60, 81, 82, 83, 84, 85, 86, 87, 88} do local f = S[n] S[n] = function(...) K.cups = false f(...) K.cups = true end end\n")]
for a, b in L: assert t.count(a) == 1, a; t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
