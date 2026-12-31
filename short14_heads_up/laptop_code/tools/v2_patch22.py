"""framing repairs of takes 37 to 60 after the first test pictures (run once)"""
p = r"SHORT14_FOLDER\src\T12b.luau"; t = open(p, encoding="utf-8").read()
L = [("K.cam(K.A(hx, 0, -.4, 5.6, 90), nil, {sizeMul = .98, az = -10})", "K.cam(K.A(hx, 0, -.4, 5.6, 90), nil, {sizeMul = .80, az = -10, py = .20})"),
     ("K.cam(K.A(13.5, .2, 7.4, 6.4, -14), nil, {sizeMul = .92})", "K.cam(K.A(13.0, .2, 7.4, 6.4, -14), nil, {sizeMul = .78, py = .06})"),
     ("K.cam(K.A(1.0, 1.7, 0, 6.4, 0), MA(-.6), {sizeMul = 1.04, el = 4, floor = .8})", "K.cam(K.A(1.0, 1.7, 0, 6.4, 0), MA(-.6), {sizeMul = 1.35, el = 1, py = .10, floor = .8})"),
     ("askcam(-8) end", "askcam(2) end"),
     ("K.A(-7.1, .2, 7.6, 6.2, -20), {el = 3, sizeMul = .86})", "K.A(-6.8, .2, 7.6, 6.6, -20), {el = 3, sizeMul = .74})"),
     ("K.cam(K.A(5.2, 2.6, 1.8, 4.4, 0), K.A(2.3, .4, 2.6, 5.6, 0), {sizeMul = .82})", "K.cam(K.A(5.2, 2.6, 1.8, 4.4, 0), K.A(1.5, 1.4, 2.6, 5.4, 0), {sizeMul = .86, py = .05})"),
     ("K.A(-4, 0, 4, 25, 0), {floor = 1.5, azm = .5, el = -10})", "K.A(-5.5, 0, 4, 25, 0), {floor = 1.5, azm = .5, el = -12, sizeMul = 1.12, py = .13})"),
     ("K.cam(K.A(.5, 3.9, 0, 4.4, 0), nil, {floor = 3.4, sizeMul = .78})", "K.cam(K.A(.9, 4.3, 0, 4.4, 0), nil, {floor = 4.5, sizeMul = .62, el = 5})"),
     ("K.cam(K.A(1 - 1.5 * u, .2, lerp(12, 1, u) - 6, 5.6, 6), nil, {sizeMul = 1.05})", "K.cam(K.A(1.4 - 1.5 * u, 1.4, lerp(12, 1, u) - 6, 6.4, 6), nil, {sizeMul = .82, el = 12, py = .05})"),
     ("nil, {el = -14, floor = 4.6, sizeMul = 1.1})", "nil, {el = -20, floor = 4.6, sizeMul = .72})")]
for a, b in L: assert t.count(a) == 1, a; t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
