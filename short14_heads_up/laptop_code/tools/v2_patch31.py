"""Run once. Bigger free space round Crookfinger: small = people are pushed away, giant = people who would stand inside him are left out."""
p = r"SHORT14_FOLDER\src\Film12.luau"; t = open(p, encoding="utf-8").read()
L = [("local B = {} if K.crFeet and (K.crS or 1) < 1.8 then for j, f in K.crFeet do B[j] = {f.X, f.Z, (j == 1 and 2.6 or 1.5) * K.crS + 1.5} end end",
      "local B, big = {}, (K.crS or 1) >= 1.8 if K.crFeet then for j, f in K.crFeet do if j <= 3 or big and f.Y < 5 then B[#B + 1] = {f.X, f.Z, (j == 1 and 3.0 or j <= 3 and 1.5 or 1.3) * K.crS + 1.6} end end end local out = {} if big then for i in P do for _, q in B do local dx, dz = P[i][1] - q[1], P[i][2] - q[2] if P[i][3] < 6 and dx * dx + dz * dz < q[3] * q[3] then out[i] = true end end end B = {} end"),
     ("if j > i then local b = P[j]", "if j > i and not out[i] and not out[j] then local b = P[j]"),
     ("if d.Magnitude > 3.5 then d = d.Unit * 3.5 end l[i][1] = c + d end end", "if d.Magnitude > 6 then d = d.Unit * 6 end l[i][1] = out[i] and CF(0, -700, 0) or c + d end end"),
     ("q.FL and q.FL.at / Z}", "q.FL and q.FL.at / Z, q.R and q.R.at and q.R.at / Z or nil, q.L and q.L.at and q.L.at / Z or nil}")]
for a, b in L: assert t.count(a) == 1, (a[:70], t.count(a)); t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
