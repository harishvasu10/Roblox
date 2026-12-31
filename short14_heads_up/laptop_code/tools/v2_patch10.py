def ed(p, L):
    t = open(p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
ed("../src/T12a.luau", [
 ("K.cam(MA(-1.1, .9, 10.8), nil, {sizeMul = .82, el = 12, az = -8, py = .05})", "K.cam(MA(-.1, .9, 10.8), nil, {sizeMul = .66, el = 5, az = -4, py = .04})"),
 ("K.cam(MA(-1.0, .9, 10.4), nil, {azm = .5, sizeMul = .98", "K.cam(MA(-.1, .9, 10.4), nil, {azm = .5, sizeMul = .86"),
 ("{{-3.4, 29.0}, {-27.6, 33}, {-23.8, 29.4}, {-20.4, 34}, {-6.8, 33}}", "{{-1.6, 33.6}, {-27.6, 33}, {-24.6, 31.4}, {-20.4, 34.6}, {-6.4, 34.2}}"),
 ("< 16 then bad = true", "< 13.5 then bad = true"), ("for i = 1, 60 do local a = i * 2.39996", "for i = 1, 170 do local a = i * 2.39996"),
])
ed("s12_rec.py", [('record(L, R + "look/f2", True, .6, .7, 3.5)', 'record(L, R + "look/f2", True, .8, .9, 4.5)')])
print("ok")
