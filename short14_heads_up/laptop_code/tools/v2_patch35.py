"""Run once. Clip 8: low things on the empty wet sand (towels, bucket, starfish, shells, footprints), all flat enough that he is never covered. Clip 20: camera a little to the left and further back, the sign is whole."""
p = r"SHORT14_FOLDER\src\T12a.luau"; t = open(p, encoding="utf-8").read()
star = lambda c: "K.thing{" + ", ".join(f'{{"part", V3(.13, .06, .42), CFrame.Angles(0, {i * 1.2566:.3f}, 0) * CF(0, .05, -.2), {c}}}' for i in range(5)) + "}"
shell = lambda c: '{"ell", V3(.3, .12, .24), CF(0, .05, 0), %s}' % c
pail = lambda c: '{"cyl", V3(.24, .46, 0), CF(0, .23, 0), %s}, {"cyl", V3(.2, .05, 0), CF(0, .46, 0), C3(214, 178, 128)}' % c
foot = '{"ell", V3(.3, .03, .62), CF(-.3, .02, .5), C3(150, 112, 78)}, {"ell", V3(.3, .03, .62), CF(.3, .02, -.5), C3(150, 112, 78)}'
N = [("towel(C3(250, 120, 150))", -15.9, 24.6, 34), ("towel(C3(70, 160, 230))", -19.6, 25.0, -20), ("towel(C3(255, 170, 60))", -11.6, 21.6, 16), ("K.thing{" + pail("C3(250, 200, 50)") + "}", -15.7, 21.6, 0), ("K.thing{" + pail("C3(230, 70, 60)") + "}", -20.6, 22.6, 0), ("K.thing{" + pail("C3(60, 180, 170)") + "}", -11.7, 19.9, 0),
     (star("C3(240, 110, 60)"), -14.4, 20.4, 20), (star("C3(236, 80, 120)"), -18.9, 22.0, 50), (star("C3(250, 150, 60)"), -12.6, 18.9, 5), (star("C3(240, 110, 60)"), -16.9, 18.8, 40),
     ("K.thing{" + shell("C3(255, 236, 220)") + "}", -13.3, 19.6, 0), ("K.thing{" + shell("C3(250, 190, 190)") + "}", -17.6, 20.6, 40), ("K.thing{" + shell("C3(255, 236, 220)") + "}", -20.1, 20.7, 70), ("K.thing{" + shell("C3(240, 214, 170)") + "}", -15.9, 18.5, 20), ("K.thing{" + shell("C3(250, 190, 190)") + "}", -12.9, 22.2, 10)]
N += [("K.thing{" + foot + "}", x, z, y) for x, z, y in ((-13.4, 18.6, 8), (-13.7, 20.9, 8), (-14.0, 23.2, 6), (-14.2, 25.5, 4), (-17.4, 22.9, 30), (-18.6, 24.9, 30))]
a = "C3(70, 150, 236)}}, -8.8, 28.4, 0}}"; assert t.count(a) == 1; t = t.replace(a, a[:-1] + ", " + ", ".join("{%s, %s, %s, %s}" % n for n in N) + "}")
a = "K.cam(K.A(47.4, 3.9, 18, 5.2, 0), nil, {sizeMul = .30})"; assert t.count(a) == 1; t = t.replace(a, "K.cam(K.A(48.3, 3.9, 18, 5.2, 0), nil, {sizeMul = .265})")
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
