"""framing repairs of takes 20, 21, 25, 32, 36 after the first test pictures (run once)"""
p = r"SHORT14_FOLDER\src\T12b.luau"; t = open(p, encoding="utf-8").read()
L = [("K.cam(K.A(.9, .3, 9, 5.8, 0), nil, {azm = .4, el = 5, sizeMul = .86, smin = .36})", "K.cam(K.A(.4, .3, 9, 5.8, 0), nil, {azm = .4, el = 9, sizeMul = 1.1, smin = .46, py = .17})"),
     ("K.cam(K.A(-1.0, 1.2, 6, 5.4, 0), nil, {azm = .5, sizeMul = .92, fcol", "K.cam(K.A(-1.5, .6, 6, 6.4, 0), nil, {azm = .5, sizeMul = .66, fcol"),
     ("K.cam(K.A(-6.8, .1, 4.4, 6.2, -100 + (o or 0)), nil, {sizeMul = .82, px = .06, el = 1})", "K.cam(K.A(-6.8, .1, 4.4, 6.2, -78 + (o or 0)), nil, {sizeMul = .74, px = .04, el = 3})"),
     ("K.cam(K.A(-2.4, .4, 4, 7.6, 0), nil, {sizeMul = 2.1, el = 3})", "K.cam(K.A(-1.2, .4, 4, 7.6, 0), nil, {sizeMul = 1.7, el = 3})"),
     ("K.cam(K.A(-.6, 1.3, 1.3, 5.2, 0), nil, {el = 3, sizeMul = .84})", "K.cam(K.A(.1, .9, 1.3, 5.6, 0), nil, {el = 3, sizeMul = .78})")]
for a, b in L: assert t.count(a) == 1, a; t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
