import re, math
def ed(p, L):
    t = open(p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
A = "../src/Act12.luau"; T = "../src/T12a.luau"
# crowd: nobody closer than 4.1 to the next one
t = open(A, encoding="utf-8").read(); m = re.search(r"K\.PLACES = \{(.*?)\}\}", t); P = [list(map(float, q.split(","))) for q in re.findall(r"\{([-\d., ]+)\}", m[0] + "}")]
assert len(P) == 26, len(P)
for _ in range(400):
    for i in range(26):
        for j in range(i):
            dx, dz = P[i][0] - P[j][0], P[i][1] - P[j][1]; d = math.hypot(dx, dz) or .01
            if d < 4.1: k = (4.1 - d) / 2 / d; P[i][0] += dx * k; P[i][1] += dz * k; P[j][0] -= dx * k; P[j][1] -= dz * k
    for q in P: q[1] = max(q[1], 9.2 if q[0] < 9 else 6.0)
print("closest", min(math.dist(P[i], P[j]) for i in range(26) for j in range(i)))
t = t.replace(m[0], "K.PLACES = {" + ", ".join("{%.1f, %.1f}" % tuple(q) for q in P) + "}"); open(A, "w", encoding="utf-8", newline="\n").write(t)
ed(A, [
 ("q[1] + .5 * sin(i * 7), q[2] + .4 * cos(i * 5)", "q[1] + .1 * sin(i * 7), q[2] + .1 * cos(i * 5)"),
 # shorter table, his knees beside it; the man looks straight over it with his chest at the edge
 ("local TX, TW, TD, TOP = -1.4, 7.2, 5.5, 4.2", "local TX, TW, TD, TOP = -.9, 6.2, 5.5, 4.2"),
 ("local mx = LEFT - TW - .75 * s", "local mx = LEFT - TW - 1.1 * s"),
 ("local E = V3(LEFT - .62 * sc,", "local E = V3(LEFT - .34 * sc,"),
 ("local tw = o.yaw or 74", "local tw = o.yaw or 88"),
 ("Head = {12, -20, 5 * sin(now * 5) * eff}, RL = {18, 0, 3}", "Head = {12, -34, 5 * sin(now * 5) * eff}, RL = {4, 0, 3}"),
 ("knee = {V3(1, .3, .5), V3(1, .3, -.5)}}\n\t\tK.grip", "knee = {V3(-.1, .3, 1), V3(-.1, .3, -1)}}\n\t\tK.grip"),
 ("local cx, hip, le, pole = lean(o, W, s) local hd = K.posed[n]", "o.el = o.el or s > 1.2 and 1.3 or 1.05 local cx, hip, le, pole = lean(o, W, s) local hd = K.posed[n]"),
 ("L = {at = V3(cx + .7 * s, 2.9 * s, -1.9 * s)", "L = {at = V3(cx - .3 * s, 2.7 * s, -2.1 * s)"),
 ("if W.Y < TOP + .42 * s then W = V3(W.X, TOP + .42 * s, W.Z) end", "if W.Y < TOP + .62 * s then W = V3(W.X, TOP + .62 * s, W.Z) end"),
])
t = open(T, encoding="utf-8").read(); t = t.replace("{15 + 6 * lk, -20 + 26 * lk,", "{15 + 6 * lk, -34 + 26 * lk,").replace("Head = {15, -20", "Head = {15, -34"); open(T, "w", encoding="utf-8", newline="\n").write(t)
ed(T, [
 ("K.bit(CF(-1.4, 4.215,", "K.bit(CF(-.9, 4.215,"),
 ("L = {at = V3(-5.0, 4.55, -2.0)", "L = {at = V3(-3.5, 4.6, -1.9)"),
 ("L = {at = V3(-4.4, 4.55, -1.9)", "L = {at = V3(-3.5, 4.6, -1.8)"),
 ("FR = {at = V3(-6.4, 0, 2.5), dir = V3(.8, 0, -.4)}", "FR = {at = V3(-6.7, 0, 2.7), dir = V3(.6, 0, -.6)}"),
 ("V3(2.2, 4.4 + .5 * sin(t * 17)", "V3(2.4, 5.2 + .4 * sin(t * 17)"), ("V3(-2.2, 4.4 - .5 * sin(t * 17)", "V3(-2.4, 5.2 - .4 * sin(t * 17)"),
 ("V3(lerp(-5, -3.2, si), lerp(6, 4.5, si), 1.7)", "V3(lerp(-4.6, -2.9, si), lerp(6.2, 4.6, si), 1.7)"),
 ("V3(lerp(-6, -4.2, si), lerp(6, 4.5, si), -1.9)", "V3(lerp(-5, -3.4, si), lerp(6.2, 4.6, si), -1.8)"),
 # clip 8: the outer ones run first
 ("{{-6.6, 32.4}, {-21, 34}, {-23.8, 30.4}, {-26.4, 33}, {-4, 29.4}}", "{{-3.4, 29.0}, {-27.6, 33}, {-23.8, 29.4}, {-20.4, 34}, {-6.8, 33}}"),
 # clips 9-10: free places in the ring
 ("if not bad then L[#L + 1] = {xx, zz} end end", "for _, q in L do if (q[1] - xx) ^ 2 + (q[2] - zz) ^ 2 < 16 then bad = true end end if not bad then L[#L + 1] = {xx, zz} end end"),
 ("for i = 1, 38 do local a = i / 38 * 2 * pi local R = 15.5", "for i = 1, 60 do local a = i * 2.39996 local R = 15.5"),
 # clip 13: one behind the other
 ('K.who("Baker", 1, .1, .55, 15.4, 0', 'K.who("Baker", 1, .1, .55, 17.2, 0'), ('K.who("Miss", 1, -1.35, .55, 13.4, -8', 'K.who("Miss", 1, -1.1, .55, 15.0, -8'), ('K.who("Girl", 1, 1.3, .55, 13.2, 6', 'K.who("Girl", 1, 1.0, .55, 12.9, 6'),
 # clip 20: magic push on the biggest photo, the hero small in front of it
 ('K.who("Hero", 1, 49.4, 0, 9.2, 176', 'K.who("Hero", 1, 50.3, 0, 12.8, 172'),
 ("[8] = {K.at(39.4, 0, 11, 170)", "[8] = {K.at(37.2, 0, 11, 170)"),
 ('K.cam(K.of("Hero", 180), K.A(48, 4.6, 17.6, 7.0, 180), {sizeMul = .62})', "K.cam(K.A(48.4, 3.6, 18, 4.6, 0), nil, {sizeMul = .40})"),
 # clip 21: room for two in the boat
 ("c * CF(0, -.35, 1.25)", "c * CF(0, -.35, 1.95)"), ("c * CF(0, -.35, -1.25)", "c * CF(0, -.35, -1.95)"), ("K.put(boat, c, 1.05)", "K.put(boat, c, 1.3)"),
])
ed("s12_data.py", [("moves = {k:", 'for s in shots: # the emotion decides the move (the owner, 27 Dec 2026)\n    if s["clips"] == [20, 20]: s["move"] = "magic_push"; s.pop("part", 0)\n    if s["clips"] == [22, 22]: s["move"] = "crash_in"; s["part"] = "short"\nmoves = {k:')])
ed("s12_clip.py", [("K.wc(CFrame.new(-1.4,3.80,0)),V3(6.9,.66,5.2)*Z", "K.wc(CFrame.new(-.9,3.80,0)),V3(5.9,.66,5.2)*Z"), ("CFrame.new(1.0,1.7,0)", "CFrame.new(1.17,1.7,0)"), ("CFrame.new(-3.8,1.7,0)", "CFrame.new(-2.97,1.7,0)")])
print("ok")
