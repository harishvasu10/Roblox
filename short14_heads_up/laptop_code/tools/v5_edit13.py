f = "SHORT14_FOLDER\\tools\\v5_fix.py"; t = open(f, encoding="utf-8-sig").read()
a = "for i = 1, 9 do local a = K.now * 1.1 + i * .7 local rr = 13 + i % 3 * 3 K.bit(CF(-70 + cos(a) * rr, 66 + 2 * (i % 4) + sin(a * 2), 96 + sin(a) * rr) * ANG(0, -a, .7 * sin(K.now * 13 + i)), V3(2.6, .12, .8), C3(252, 252, 255)) end"
b = "for i = 1, 7 do local a = K.now * 1.1 + i * .9 local rr = 13 + i % 3 * 3 K.bird(i, V3(-70 + cos(a) * rr, 66 + 2 * (i % 4) + sin(a * 2), 96 + sin(a) * rr), V3(-sin(a), .1 * cos(a * 2), cos(a)), 1.8, K.now * .5 + i) end"
t = t.rstrip() + f'\n    e("S12c", {a!r}, {b!r})\n'; open(f, "w", encoding="utf-8", newline="").write(t)
