"""WIDE version (the owner: "try to give more wide angle shots"): 64 of 106 takes wide, the others 20 % further back; repairs of the sample; fuller beach. Run once. Copy before it: src_v2_before_wide"""
import shutil, os
R = r"SHORT14_FOLDER" + "\\"
if not os.path.exists(R + "src_v2_before_wide"): shutil.copytree(R + "src", R + "src_v2_before_wide")
def ed(p, L):
    t = open(R + "src\\" + p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (p, a[:90], t.count(a)); t = t.replace(a, b)
    open(R + "src\\" + p, "w", encoding="utf-8", newline="\n").write(t)
wide = [1, 3, 4, 5, 6, 7, 11, 12, 14, 15, 18, 20, 21, 22, 23, 27, 29, 31, 32, 37, 38, 39, 41, 42, 44, 47, 48, 52, 56, 57, 58, 59, 60, 61, 62, 63, 65, 67, 71, 73, 74, 76, 78, 80, 81, 82, 83, 84, 85, 87, 88, 90, 92, 93, 95, 96, 97, 98, 99, 100, 103, 104, 105]
close = [26, 28, 33, 34, 46, 72, 77, 86, 101, 106]
print("wide", len(wide) + 1, "of 106")
ed("Cam12.luau", [
 ("function CM.play(s, u, dur, A, B, o)", "-- WIDE: person at most a third of the picture high (number = own share), others a fifth further back, CLOSE as planned\nlocal WIDE, CLOSE = {[51] = .40}, {} for _, n in {%s} do WIDE[n] = true end for _, n in {%s} do CLOSE[n] = true end\nfunction CM.play(s, u, dur, A, B, o)" % (", ".join(map(str, wide)), ", ".join(map(str, close)))),
 ("math.max(m.base.fov or 50, D.v2 and 56 or 0)", "(WIDE[o.n] and 66 or math.max(m.base.fov or 50, D.v2 and 58 or 0))"),
 ("if o.smin then size = math.max(size, o.smin) end local at = o.at or val(m, \"at\", u) local ps, lk = val(m, \"pos\", u),", "local at = o.at or val(m, \"at\", u) local ps = val(m, \"pos\", u) local wd = WIDE[o.n] local ey = o.py or 0 if wd then local top = 0 for i = 0, 4 do top = math.max(top, val(m, \"size\", i / 4)) end local function sh(q) return q.h < 9 and .36 or .54 end local wa, wb = A == B and sh(A) or math.min(.54, sh(A) + .06), sh(B) local w = wd == true and wa + (wb - wa) * ps or wd size = math.min(size, val(m, \"size\", u) * w / top) ey = math.max(ey, B.h < 9 and .13 or .08) else if o.smin then size = math.max(size, o.smin) end if not CLOSE[o.n] then size = size * .8 ey += .03 end end local lk ="),
 ("(val(m, \"py\", u) + (o.py or 0))", "(val(m, \"py\", u) + ey)")])
ed("Film12.luau", [("o = o or {} o.Z = K.Z", "o = o or {} o.Z = K.Z o.n = K.n")])
ed("Act12.luau", [("W -= V3(.50 * s * win, 0, 0)", "W -= V3(.92 * s * win, 0, .12 * s * win)")])
ed("T12a.luau", [
 ("local KS, SS = {.92, .77, .63, .50, .40}, {1.1, 1.25, 1.42, 1.62, 1.85}", "local KS, SS = {.95, .86, .77, .68, .60}, {1.1, 1.2, 1.32, 1.46, 1.62}"),
 ("K.mini{k = k, s = s, q = clamp(q, 0, 1), face = i < 3", "K.match{k = k, s = s, q = clamp(q, 0, 1), face = i < 3"),
 ("local h1, h2 = .98, T1 + 1.05", "local bit0 = K.bit K.bit = function(cf, ...) if CM.C and (cf.Position - CM.C).Magnitude < 8 then return end return bit0(cf, ...) end local h1, h2 = .98, T1 + 1.05"),
 ("local v = abs(t - T1) if v < .24 then local C, F", "K.bit = bit0 local v = 1 if v < .24 then local C, F"),
 ("K.cam(K.A(48.4, 3.6, 18, 4.6, 0), nil, {sizeMul = .40})", "K.cam(K.A(47.4, 3.9, 18, 5.2, 0), nil, {sizeMul = .30})")])
ed("T12b.luau", [
 ("K.cam(K.A(.4, .3, 9, 5.8, 0), nil, {azm = .4, el = 9,", "K.cam(K.A(-.1, .3, 9, 5.8, 0), nil, {azm = .4, el = 9,"),
 ("K.cam(K.A(0, h.Y + 7, h.Z, 4.4, 0), K.A(h.X, h.Y - 2.2, h.Z, 4.4, 0), {fill = .4, fcol = C3(130, 160, 255), floor = -99, sizeMul = .95})", "K.cam(K.A(0, h.Y + 5, h.Z, 3.8, 0), K.A(h.X, h.Y - 1.9, h.Z, 3.8, 0), {fill = .6, fcol = C3(130, 160, 255), floor = -99, smin = 1.0})"),
 ("K.A(1.9, 0, -.6, 5.0, -70), {sizeMul = .80, el = 4, py = .06})", "K.A(2.4, .2, -.8, 6.6, -70), {sizeMul = .72, el = 5, py = .06})"),
 ("K.cam(K.A(.4, math.max(3.8, ty - 1.4), -.3, lerp(8, 3.4, q), 0), nil, {el = -20, floor = 4.6, sizeMul = .72})", "K.cam(K.A(.6, 4.0 + .16 * (ty - 4.2), -.5, lerp(8.6, 6.4, q), 0), nil, {el = -4, floor = 4.5, azm = .3})"),
 ("nil, {sizeMul = .82, el = 12, py = .05})", "nil, {sizeMul = .82, el = 9, py = .16})")])
ed("World12.luau", [("\t\t-- footprints: two rows to the table", """\t\t-- the wide pictures look over this part: towels, sandals, books, sea stars, all flat, nothing in front of a lens
\t\tfor i, q in {{9.6, -10.6, .2, BLU}, {-12.4, -12.6, -.3, TEA}, {.8, -14.8, 1.2, YEL}, {13.2, -16.4, -.6, PNK}, {-8.6, -18.4, .5, RED}, {5.4, -20.6, -.2, GRN}, {-18.6, -20.2, .9, BLU}, {20.4, -23.4, .3, TEA}, {-3.4, -25.0, -.7, PNK}, {11.0, -28.0, .6, RED}, {-13.6, -29.0, .1, YEL}, {2.6, -33.0, .4, BLU}} do local b = CF(q[1], .035, q[2]) * ANG(0, q[3], 0) for k = -3, 3 do P(V3(3.4, .06, .9), b * CF(0, 0, k * .9), k % 2 == 0 and q[4] or W) end for _, s in {-1, 1} do El(V3(.5, .16, 1.1), b * CF(2.6 + s * .35, .06, -1.6 + .3 * s) * ANG(0, .2 * s, 0), dk(q[4], .15)) end P(V3(1.0, .14, 1.3), b * CF(-.5, .1, 1.4) * ANG(0, .4, 0), dk(q[4], .35)) P(V3(.9, .15, 1.2), b * CF(-.5, .11, 1.4) * ANG(0, .4, 0), W) if i % 3 == 0 then castle(q[1] + 5.2, q[2] + 1.4, .5) elseif i % 3 == 1 then bucket(q[1] - 3.4, q[2] + .6, ({RED, YEL, GRN})[i % 2 + 1], i) end end
\t\tfor i = 1, 16 do local x, z = (r(i, 21) - .5) * 40, -8 - 26 * r(i, 22) for k = 0, 4 do El(V3(.26, .14, .8), CF(x, .06, z) * ANG(0, k * 1.2566 + i, 0) * CF(0, 0, -.32), i % 2 == 0 and C3(244, 130, 80) or C3(240, 120, 150)) end end
\t\t-- footprints: two rows to the table""")])
print("ok")
