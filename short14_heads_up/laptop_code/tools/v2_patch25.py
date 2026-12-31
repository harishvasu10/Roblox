"""repairs of takes 88 to 106 after the first test pictures (run once)"""
p = r"SHORT14_FOLDER\src\T12b.luau"; t = open(p, encoding="utf-8").read()
L = [("6.2, -70), nil, {sizeMul = 1.05, floor = .8})", "6.2, -70), nil, {sizeMul = .78, floor = .8})"),
     ("{azm = .6, smin = .34, sizeMul = .9, floor = .6})", "{azm = .6, smin = .34, sizeMul = .72, floor = .6})"),
     ("S[101] = function(t, u, D, c, x) old(145, t, u, D, c, x)", "local function tears(n, ...) local d = K.drop K.drop = function(p, z, ...) return d(p, (z or .1) * .4, ...) end old(n, ...) K.drop = d end\n\tS[101] = function(t, u, D, c, x) tears(145, t, u, D, c, x)"),
     ("K.cam(K.A(PT.X + .15, PT.Y - .02, PT.Z, .5, 0), nil, {floor = PT.Y + .08, el = -4, sizeMul = 1.25})", "K.cam(K.A(PT.X - .06, PT.Y - .02, PT.Z, .5, 0), nil, {floor = PT.Y + .08, el = 2, sizeMul = .85})"),
     ("S[102] = function(t, u, D, c, x) old(146, t, u, D, c, x)", "S[102] = function(t, u, D, c, x) tears(146, t, u, D, c, x)")]
for a, b in L: assert t.count(a) == 1, a; t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
