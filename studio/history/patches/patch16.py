S = r"C:\Users\Admin\Downloads\roblox_studio_sample\src" + "\\"
for f, L in {"film.luau": [("V3(0, mix(26, 4, fall) + cos(t * 83) * sh, -64), 50, 0)", "V3(0, mix(31, 9.5, fall) + cos(t * 83) * sh, -64), 50, 0)")],
  "film2.luau": [("H = 24, y = 180, p = 7, f = .3, v = 44}, {H = 18.5, p = 6, f = .3})", "H = 24, y = 180, p = 7, f = .36, v = 44}, {H = 18.5, p = 6, f = .36})"), ("H = 66, y = 180, p = 4, f = .4}", "H = 66, y = 180, p = 4, f = .47}"), ("H = 16.6, y = 3, p = 0, f = .19, v = 40}", "H = 16.6, y = 3, p = 0, f = .265, v = 40}")]}.items():
    s = open(S + f, encoding="utf-8").read()
    for a, b in L: assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
    open(S + f, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
