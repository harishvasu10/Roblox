T = "SHORT14_FOLDER\\tools\\"
f = T + "v5_fix.py"; t = open(f, encoding="utf-8-sig").read()
a = "V3(ox, 0, oz), v) + V3(0, (n == 'Baker' and 9 or 5) * sin(v * pi), 0)"; assert t.count(a) == 1
t = t.replace(a, "V3(ox, 0, oz), n == 'Baker' and math.min(1, v * 1.7) or v) + V3(0, (n == 'Baker' and 8.5 or 5) * sin(v * pi), 0)").rstrip() + '''
    # 144: he waits low in the house until the roof is off. 99: hands on the rug. 103: robe clear of the round table
    e("S12d", "local v = over(t, 0, .3, 2) roof(", "local v = over(t, .07, .40, 1.6) roof(")
    e("S12d", "local c = d * CF(0, lerp(-.2, .42, v), 0) K.whoAt(\\"WaltS\\"", "local c = d * CF(0, lerp(-2.5, .42, v), 0) K.whoAt(\\"WaltS\\"")
    e("T12b", "K.at(3.4, .35, 1.0, -84)", "K.at(3.4, .58, 1.0, -84)")
    e("S12c", "two{hx = 5.9, hz = -2.8, hy = 56, wx = 1.4, wz = -2.0,", "two{hx = 5.9, hz = -2.8, hy = 56, wx = 1.4, wz = -2.3,")
'''; open(f, "w", encoding="utf-8", newline="").write(t)
g = T + "v5_shots6.lua.txt"; t = open(g, encoding="utf-8").read(); a = "Lerp(V3(2.35, 6.0, .1), up)"; assert t.count(a) == 1
t = t.replace(a, "Lerp(V3(2.75, 4.9, -.5), up)"); open(g, "w", encoding="utf-8", newline="").write(t)
