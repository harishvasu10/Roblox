import re
def ed(p, L):
    t = open(p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
A = "../src/Act12.luau"
ed(A, [("hR * V3(-.36 * s, -1.05 * s,", "hR * V3(-.36 * s, (s > 1.2 and -.72 or -1.0) * s,")])
t = open(A, encoding="utf-8").read(); m = re.search(r"K\.PLACES = \{(.*?)\}\}", t); P = re.findall(r"\{([-\d., ]+)\}", m[0] + "}")
x, z = map(float, P[10].split(",")); x6, z6 = map(float, P[5].split(",")); d = ((x - x6) ** 2 + (z - z6) ** 2) ** .5; x += (x - x6) / d * 1.3; z += (z - z6) / d * 1.3
P[10] = f"{x:.1f}, {z:.1f}"; print("place 11", P[10], "place 6", P[5]); t = t.replace(m[0], "K.PLACES = {" + ", ".join("{" + q + "}" for q in P) + "}"); open(A, "w", encoding="utf-8", newline="\n").write(t)
ed("../src/T12a.luau", [("K.match{k = .96, s = 1.3,", "K.match{k = .96, back = 1.05, up = .58, s = 1.3,")])
print("ok")
