import re, math
def ed(p, L):
    t = open(p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
A = "../src/Act12.luau"; T = "../src/T12a.luau"
props = [(8.2, 5.4), (6.2, 7.4), (19.5, 6.6), (30, 7), (-10.8, -6.2), (-13.6, 6.4), (-17.8, 5.4), (-19.6, 10.6), (14, 33), (21, 26), (11.6, 21), (24, 13), (27, 17.4), (29.2, 18), (-17, 25), (-22.6, 15)]
C = []
for iz in range(0, 60):
    z = 6 + iz * .3
    for ix in range(0, 90):
        for g in (1, -1):
            x = g * ((6.2 if g > 0 else 5.6) + .13 * z + ix * .3)
            if -17 < x < 27 and z < 21 and all(math.hypot(x - a, z - b) > 2.6 for a, b in props) and all(math.hypot(x - a, z - b) > 4.2 for a, b in C): C.append((x, z))
C.sort(key=lambda q: abs(q[0] - 3) + .6 * q[1]); C = C[:26]; print(len(C), "places")
t = open(A, encoding="utf-8").read(); m = re.search(r"K\.PLACES = \{(.*?)\}\}", t); t = t.replace(m[0], "K.PLACES = {" + ", ".join("{%.1f, %.1f}" % q for q in C) + "}"); open(A, "w", encoding="utf-8", newline="\n").write(t)
ed(A, [("L = o.L or {at = V3(LEFT - TW + .55, TOP + .30 * s, -1.9), look = V3(.75, -.10, -.55)", "L = o.L or {at = V3(LEFT - TW + .35, TOP + .32 * s, -.95), look = V3(.30, -.12, -.94)")])
ed("../src/Film12.luau", [('"Coach", "Ice", "Tod", "Nana"} do local h = PE.Cast', '"Coach", "Ice", "Tod", "Nana", "Baker"} do local h = PE.Cast')])
ed(T, [("lerp(-.8 + 4.2 * u, -3.2, g)", "lerp(-1.7 + 3.8 * u, -3.2, g)"), ("K.cam(MA(.3, .9, 10.8), nil, {sizeMul = .66", "K.cam(MA(-.5, .9, 10.8), nil, {sizeMul = .66"), ("K.cam(MA(.5, .9, 10.4), nil, {azm = .5", "K.cam(MA(.0, .9, 10.4), nil, {azm = .5")])
print("ok")
