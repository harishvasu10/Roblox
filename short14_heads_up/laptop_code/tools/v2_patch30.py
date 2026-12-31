"""Run once. Nobody in the crowd stands inside another or inside Crookfinger's legs: people who are too near are pushed apart softly, on the ground only (same result for the same picture)."""
p = r"SHORT14_FOLDER\src\Film12.luau"; t = open(p, encoding="utf-8").read()
L = [("function K.crowd(l) for i in l do", """function K.spread(l) local P = {} for i in l do local c = l[i][1] P[i] = {c.Position.X, c.Position.Z, c.Position.Y, 0, 0} end local B = {} if K.crFeet and (K.crS or 1) < 1.8 then for j, f in K.crFeet do B[j] = {f.X, f.Z, (j == 1 and 2.6 or 1.5) * K.crS + 1.5} end end
	for _ = 1, 5 do for i in P do local a = P[i] for j in P do if j > i then local b = P[j] if abs(a[3] - b[3]) < 1.5 then local dx, dz = b[1] - a[1], b[2] - a[2] local d = math.sqrt(dx * dx + dz * dz) if d < 4.15 and d > .05 then local k = (4.15 - d) / d * .5 a[1] -= dx * k a[2] -= dz * k b[1] += dx * k b[2] += dz * k end end end end if abs(a[3]) < .6 then for _, q in B do local dx, dz = a[1] - q[1], a[2] - q[2] local d = math.sqrt(dx * dx + dz * dz) if d < q[3] and d > .05 then a[1] += dx / d * (q[3] - d) a[2] += dz / d * (q[3] - d) end end end end end
	for i in l do local c = l[i][1] local d = V3(P[i][1] - c.Position.X, 0, P[i][2] - c.Position.Z) if d.Magnitude > 3.5 then d = d.Unit * 3.5 end l[i][1] = c + d end end
	function K.crowd(l) if not K.nospread then K.spread(l) end for i in l do"""),
 ("local f = CK.pose(q) K.crF = f", "local rt = q.root.Position / Z K.crFeet = {V3(rt.X, 0, rt.Z), q.FR and q.FR.at / Z, q.FL and q.FL.at / Z} local f = CK.pose(q) K.crF = f"),
 ("used, crOn, dogOn = false, false, false bn, qn, pn, rn = 0, 0, 0, 0 K.shk = nil for _, a in all", "used, crOn, dogOn = false, false, false K.crFeet = nil bn, qn, pn, rn = 0, 0, 0, 0 K.shk = nil for _, a in all")]
for a, b in L: assert t.count(a) == 1, (a[:70], t.count(a)); t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
