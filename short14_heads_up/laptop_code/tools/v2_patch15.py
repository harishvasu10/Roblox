import re, math
def ed(p, L):
    t = open(p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
A = "../src/Act12.luau"; T = "../src/T12a.luau"
t = open(A, encoding="utf-8").read(); m = re.search(r"K\.PLACES = \{(.*?)\}\}", t); P = [list(map(float, q.split(","))) for q in re.findall(r"\{([-\d., ]+)\}", m[0] + "}")]
print("before", P[:8]); P[2][0] -= 1.9; P[2][1] += .8
for _ in range(300):
    for i in range(len(P)):
        for j in range(i):
            dx, dz = P[i][0] - P[j][0], P[i][1] - P[j][1]; d = math.hypot(dx, dz)
            if d < 4.7: k = (4.7 - d) / 2 / d; P[i][0] += dx * k; P[i][1] += dz * k; P[j][0] -= dx * k; P[j][1] -= dz * k
    for q in P:
        q[1] = max(q[1], 6)
        lo, hi = -(7.4 + .13 * q[1]), 6.2 + .13 * q[1]
        if lo < q[0] < hi: q[0] = lo if q[0] < 0 else hi
print("after", [[round(a, 1) for a in q] for q in P[:8]]); t = t.replace(m[0], "K.PLACES = {" + ", ".join("{%.1f, %.1f}" % tuple(q) for q in P) + "}"); open(A, "w", encoding="utf-8", newline="\n").write(t)
ed(A, [("Lerp(V3(.93, -.10, -.25), win)", "Lerp(V3(.30, -.08, -.95), win)"), ("o.la or V3(LEFT - .15, TOP + .22 * sc,", "o.la or V3(LEFT - .10, TOP + .46 * sc,")])
ed(T, [("x = -4.0, z = .8, yaw = -52", "x = -4.5, z = .8, yaw = -52")])
print("ok")
