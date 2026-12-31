"""Run once. Clips 119-120: people running, towels and umbrellas on the far sand too."""
p = r"SHORT14_FOLDER\src\T12b.luau"; t = open(p, encoding="utf-8").read(); import random; random.seed(4)
C = ["C3(236, 90, 80)", "C3(60, 160, 220)", "C3(250, 190, 70)", "C3(70, 190, 160)", "C3(240, 130, 170)"]; q = []; pts = []
while len(pts) < 34:
    x, z = random.uniform(-46, 40), random.uniform(-72, -12)
    if all((x - a) ** 2 + (z - b) ** 2 > 64 for a, b in pts): pts.append((x, z))
for i, (x, z) in enumerate(pts):
    c = C[i % 5]; a = random.uniform(-.8, .8); f = f"CF({x:.1f}, %s, {z:.1f}) * CFrame.Angles(0, {a:.2f}, 0)"
    if i % 4 == 0:
        q.append('{"cyl", V3(.12, 6, 0), %s, C3(240, 236, 226)}' % (f % "3"))
        for k, (r, y) in enumerate(((3.4, 5.6), (2.7, 5.85), (2.0, 6.1), (1.2, 6.35))): q.append('{"cyl", V3(%s, .26, 0), %s, %s}' % (r, f % y, c if k % 2 == 0 else "C3(252, 250, 244)"))
    else:
        q.append('{"part", V3(3.0, .1, 5.6), %s, C3(252, 250, 244)}' % (f % ".08"))
        for k in (-1.9, 0, 1.9): q.append('{"part", V3(3.02, .12, .95), %s * CF(0, 0, %s), %s}' % (f % ".09", k, c))
far = [(-30, -14), (-19, -19), (-8, -15), (3, -21), (13, -17), (23, -23), (-24, -31), (-12, -29), (0, -34), (12, -32), (-33, -42), (-17, -44), (6, -47), (22, -41)]
a = 'S[84] = function(t, u, D, c, x) sat() K.people{mood = "fear", faces = {"scared", "startled"}}'; assert t.count(a) == 1
t = t.replace(a, "local farsand = K.thing{" + ", ".join(q) + "} local FAR = {} for i = 1, 12 do FAR[i] = K.PLACES[i] end for _, q in {" + ", ".join("{%s, %s}" % f for f in far) + '} do FAR[#FAR + 1] = q end\n\tS[84] = function(t, u, D, c, x) sat() K.put(farsand, CF()) K.people{mood = "fear", faces = {"scared", "startled"}, places = FAR}')
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok", len(q), "parts")
