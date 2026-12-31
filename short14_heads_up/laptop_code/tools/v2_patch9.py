import re, math
def ed(p, L):
    t = open(p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
A = "../src/Act12.luau"; T = "../src/T12a.luau"
t = open(A, encoding="utf-8").read(); m = re.search(r"K\.PLACES = \{(.*?)\}\}", t); P = [list(map(float, q.split(","))) for q in re.findall(r"\{([-\d., ]+)\}", m[0] + "}")]
for _ in range(600):
    for i in range(26):
        for j in range(i):
            dx, dz = P[i][0] - P[j][0], P[i][1] - P[j][1]; d = math.hypot(dx, dz) or .01
            if d < 4.8: k = (4.8 - d) / 2 / d; P[i][0] += dx * k; P[i][1] += dz * k; P[j][0] -= dx * k; P[j][1] -= dz * k
    for q in P: q[1] = max(q[1], 9.2 if q[0] < 9 else 6.0)
t = t.replace(m[0], "K.PLACES = {" + ", ".join("{%.1f, %.1f}" % tuple(q) for q in P) + "}"); open(A, "w", encoding="utf-8", newline="\n").write(t)
ed(A, [
 ("local E = V3(LEFT - .34 * sc, TOP + .48 * sc,", "local E = V3(LEFT - .34 * sc, TOP + (o.up or .48) * sc,"),
 ("local g = E + V3(.80, .44, .06) * sc - A", "local g = E + V3(o.back or .80, .44, .06) * sc - A"),
 ("local low = q >= 0 and TOP + .46 * s", "local low = q >= 0 and TOP + (s > 1.2 and .74 or .5) * s"),
])
ed(T, [
 ('n = "Coach", s = 1.2,', 'n = "Coach", back = 1.15, s = 1.2,'), ('n = "Walt", s = 1.3,', 'n = "Walt", back = 1.0, up = .72, s = 1.3,'),
 ("lerp(6.2, 4.6, si), 1.7)", "lerp(6.2, 4.85, si), 1.7)"), ("lerp(6.2, 4.6, si), -1.8)", "lerp(6.2, 4.85, si), -1.8)"),
 ("R = {at = V3(-2.9, 4.55, 1.7)", "R = {at = V3(-2.9, 4.8, 1.7)"),
 ("RA = {60, 0, 40}, LA = {150 + 20 * sin(t * 11), 0, -20}", "RA = {168, 0, -4}, LA = {150 + 20 * sin(t * 11), 0, -20}"),
 ("LA = {150 - 12 * sin(t * 10), 0, -20}, Head = {6, -14, 0}", "LA = {168, 0, 4}, Head = {6, -14, 0}"),
])
print("ok")
