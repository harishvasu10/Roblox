def ed(p, L):
    t = open(p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
ed("../src/T12a.luau", [
 ("{{-1.6, 33.6}, {-27.6, 33}, {-24.6, 31.4}, {-20.4, 34.6}, {-6.4, 34.2}}", "{{-1.6, 33.6}, {-31.6, 33}, {-27.4, 34.4}, {-27.0, 30.0}, {-6.4, 34.2}}"),
 ("K.cam(MA(lerp(.6, -1.2, snap(t, .3, 1.3))", "K.cam(MA(lerp(.7, .1, snap(t, .3, 1.3))"),
])
# a new sky needs time to load: long rest where the hour of the day changes inside one place
ed("s12_rec.py", [("else far if not k or place(n) != place(p)  else soft)", "else far if not k or place(n) != place(p) or f in (275, 321, 679) else soft)")])
print("ok")
