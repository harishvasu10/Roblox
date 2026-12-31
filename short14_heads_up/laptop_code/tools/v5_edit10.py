"""one time: small changes in the shot texts for round 2 (28 Dec 14:00)"""
import math, random
T = "SHORT14_FOLDER\\tools\\"
def ed(f, L):
    t = open(T + f, encoding="utf-8-sig").read()
    for a, b in L: assert t.count(a) == 1, (f, t.count(a), a[:70]); t = t.replace(a, b)
    open(T + f, "w", encoding="utf-8", newline="").write(t); print(f, len(L))
# 93, 94: he sits with bent knees, the shoes stand flat on the bread. 96: Walt's own outline. 8: lower camera, things in front
ed("v5_shots1.lua.txt", [
 ("local q = {RL = {86 * k}, LL = {86 * k}, root = CF(0, -1.44 * k, 0)}", "local q = {RL = {116 * k, 0, 5 * k}, LL = {116 * k, 0, -5 * k}, RLe = -112 * k, LLe = -112 * k, root = CF(0, -1.42 * k, 0)}"),
 ("for i = 1, 9 do SH[i] = KT.part(", "for i = 1, 16 do SH[i] = KT.part("),
 ("for i = 1, 2 do hd[i] = KT.ell(F5,", "for i = 1, 2 do hd[i] = KT.part(F5,"),
 ("bar(2, hip, sh, .125)", "bar(2, hip, sh, .160) bar(8, foot:Lerp(hip, .42), hip + V3(.01, 0, 0), .150) bar(9, foot:Lerp(hip, .40) + V3(0, .05, 0), foot:Lerp(hip, .40) + V3(.01, -.085, 0), .035) bar(10, hip + V3(-.01, -.05, 0), hip + V3(-.01, -.135, 0), .022) bar(11, hip + V3(.02, -.05, 0), hip + V3(.035, -.115, 0), .020) bar(12, sh + V3(-.015, .06, 0), sh + V3(-.07, .02, 0), .05)"),
 ("hd[1].Size = V3(.175, .19, .012) * Z hd[1].CFrame = at * CF(hp * Z) * CF(0, 0, -.054 * Z) hd[2].Size = V3(.075, .035, .012) * Z hd[2].CFrame = at * CF((hp + V3(-.07, -.03, 0)) * Z) * CF(0, 0, -.056 * Z)",
  "hd[1].Size = V3(.165, .165, .012) * Z hd[1].CFrame = at * CF(hp * Z) * CF(0, 0, -.054 * Z) * ANG(0, 0, .10) hd[2].Size = V3(.030, .022, .012) * Z hd[2].CFrame = at * CF((hp + V3(-.095, .012, 0)) * Z) * CF(0, 0, -.056 * Z) bar(13, hp + V3(-.075, -.018, 0), hp + V3(-.128, -.040, 0), .040) bar(14, hp + V3(-.118, -.036, 0), hp + V3(-.140, -.078, 0), .026)"),
 ("K.cam(A(x + .6, -.8, lerp(42, 36, u), 12.6, 0), nil, {el = 5, az = -9, floor = 1.3}) end end",
  "for i, q in {{-17.4, 26.6, .9, 30}, {-11.2, 24.4, .8, -20}} do K.put(cas8[i], K.at(q[1], 0, q[2], q[4]), q[3]) end for i = 1, 16 do local a, b = -19 + 10 * r(i, 121), 21.5 + 9 * r(i, 122) K.put(shell8[i], CF(a, .05, b) * ANG(.2, i * 1.7, .1), .7 + .6 * r(i, 123)) end for i = 1, 4 do K.put(foam8b[i], CF(-20 + i * 3.4, .06, 31.2 + .5 * sin(i * 2 + t)) * ANG(0, i, 0), 1) end K.cam(A(x + .6, -.6, lerp(42, 36, u), lerp(12.6, 9.8, u), 0), nil, {el = -1, az = -9, floor = .9}) end end"),
 ("	do local old6 = S[6] S[6]", "	local cas8, shell8, foam8b = {}, {}, {} for i = 1, 2 do cas8[i] = K.thing{{\"S5castle\", 1, CF()}, {\"S5flag\", 1, CF(0, 2.45, 0)}} end for i = 1, 16 do local c = ({C3(250, 226, 206), C3(238, 176, 160), C3(214, 190, 160), C3(130, 126, 120)})[i % 4 + 1] shell8[i] = K.thing{{\"ell\", V3(.42, .20, .30), CF(), c}, {\"ell\", V3(.20, .16, .22), CF(.18, .02, .06), c}} end for i = 1, 4 do foam8b[i] = K.thing{{\"ell\", V3(2.6, .05, .8), CF(), C3(252, 254, 255), nil, {Transparency = .35}}, {\"ell\", V3(1.4, .06, .5), CF(1.5, 0, .4), C3(252, 254, 255), nil, {Transparency = .3}}} end\n	do local old6 = S[6] S[6]"),
])
# 29, 30: plants, stones and small fish in the lower half of the tank
ed("v5_shots2.lua.txt", [
 ("O.school = {} for i = 1, 13 do", "for i = 1, 20 do local x, z = -1.5 - 6.5 * r(i, 131), -3.4 + 7.0 * r(i, 132) if i % 4 == 0 then Ms(\"S5coral\", CF(x, .5, z) * ANG(0, i * 1.9, 0), .34 + .3 * r(i, 133), CC[i % 5 + 1]) elseif i % 4 == 1 then O.kelp[#O.kelp + 1] = {Ms(\"S5kelp\", CF(x, .5, z), .3 + .16 * r(i, 133)), CF(x, .5, z) * ANG(0, i, 0), .3 + .16 * r(i, 133), i} else E(V3(.9, .6, .8) * (.5 + .9 * r(i, 134)), CF(x, .62, z) * ANG(0, i, 0), C3(110, 116, 122):Lerp(C3(176, 160, 134), r(i, 135)), M.Slate) end end for i = 1, 14 do E(V3(.30, .12, .22), CF(-1.4 - 6 * r(i, 136), .64, -3.6 + 7 * r(i, 137)) * ANG(.2, i, 0), ({C3(250, 226, 206), C3(236, 170, 160), C3(246, 244, 236)})[i % 3 + 1]) end O.school = {} for i = 1, 20 do"),
 ("local pos = V3(cx + R * cos(a)", "if i > 13 then cx, cz, R = -4.4 - .5 * (i % 3), .4 + 2.6 * r(i, 138), 1.4 + .9 * r(i, 139) end local low = i > 13 local pos = V3(cx + R * cos(a)"),
 ("5 + 7 * r(i, 80) + .3 * sin(a * 2 + i)", "(low and 1.9 + 1.7 * r(i, 80) or 5 + 7 * r(i, 80)) + .3 * sin(a * 2 + i)"),
])
# 35, 62, 152: Mom bends at the waist, the legs stay straight up. 81: the left side stays full. 147, 148: he stays while the dog sniffs, the gulp comes last
ed("v5_shots4.lua.txt", [
 ("function K.whoAt(n, k, cf, act, face, t) local f = w0(", "function K.whoAt(n, k, cf, act, face, t) if n == \"Mom\" and type(act) == \"table\" and act.Torso and not act.RL then act = table.clone(act) act.RL = {-act.Torso[1], 0, 0} act.LL = {-act.Torso[1], 0, 0} end local f = w0("),
 ("fin5() local far5 = true", "for i = 0, 11 do local x = 6 + i * 5.2 if i % 2 == 0 then C(.95, .95, CF(x, .55, -6.1), C3(190, 110, 74), M.Slate) Ms(\"S5bush\", CF(x, 1.5, -6.1) * ANG(0, i, 0), .62, C3(86, 140, 74)) for k = 0, 5 do Ms(\"S5flower\", CF(x + .7 * cos(k * 1.05), 1.0, -6.1 + .7 * sin(k * 1.05)), 1.0, ({C3(250, 130, 170), C3(255, 214, 90), C3(255, 255, 255)})[k % 3 + 1]) end else P(V3(1.7, 1.5, 1.1), CF(x, .8, -6.3), SC[i % 4 + 1], M.WoodPlanks) P(V3(1.9, .14, 1.3), CF(x, 1.62, -6.3), C3(250, 246, 238), M.Wood) for k = 0, 4 do E(V3(.46, .46, .46), CF(x - .6 + k * .3, 1.9, -6.3 + .22 * (k % 2)), ({C3(236, 130, 50), C3(214, 52, 48), C3(246, 208, 80)})[k % 3 + 1]) end end end fin5() local far5 = true"),
 ("local a, g, up = snap(t, 0, .45), snap(t, .66, .88), snap(t, 1.0, 1.22)", "local a, g, up = snap(t, 0, .40), snap(t, .98, 1.14), snap(t, 1.24, 1.38) local sn = snap(t, .36, .5) * (1 - snap(t, .94, 1.0)) * sin(t * 30)"),
 ("local lk = t > .7 and t < .96 and 1 or t > 1.3 and .5 + .5 * sin((t - 1.3) * 18) or 0", "local lk = t > 1.02 and t < 1.24 and 1 or t > 1.46 and .5 + .5 * sin((t - 1.46) * 22) or 0"),
 ("y = ry + .02 * sin(t * 26) * a, z = rz,", "y = ry + .05 * sn, z = rz + .03 * sn,"),
 ("t < .6 and 5 * sin(t * 9) or 0}, tongue = (t > .62 and t < .98 or t > 1.3) and 1 or false", "t < .96 and 4 * sin(t * 7) or 0}, tongue = (t > .98 and t < 1.25 or t > 1.44) and 1 or false"),
 ("if t < .96 then local e = snap(t, .80, .95)", "if t > .4 and t < .96 then for i = 0, 1 do K.puff(PB + V3(.2 * (i * 2 - 1), .42, .35), (t * 2.2 + i * .5) % 1 * .6, .10, C3(255, 255, 255), 3) end end if t < 1.23 then local e = snap(t, 1.08, 1.22)"),
 ("turn = {24, 0, 7 * sin(t * 18)}", "side = 7 * sn, turn = {24, 10 * sn, 7 * sin(t * 18)}"),
 ("if t > 1.02 then local v = clamp((t - 1.05) / .42, 0, 1)", "if t > 1.27 then local v = clamp((t - 1.28) / .27, 0, 1)"),
])
# 116-125: every picture of its own
ed("v5_shots5.lua.txt", [
 ("{px = -.10, fov = 62", "{px = q[4] or -.10, fov = q[5] or 62"),
 ("return V3(-.06, .22, -1.45), V3(-.12, .22, -1.85) end)", "return V3(-.10, .11, -.90), V3(-.12, .12, -1.06) end)"),
 ("o.to = V3(-3.6, lerp(11, 8.0, u), 3.4) end, function() return V3(-.04, .24, -1.60), V3(-.02, .22, -1.35) end)", "o.to = V3(8.5, lerp(27, 17, u), 30) o.look = V3(.05, -.95, -.25) end, function() return V3(-1.10, .30, -2.30), V3(-1.04, .29, -2.15), 1, .17, 68 end)"),
 ("o.to = V3(-2.4, lerp(7.6, 6.0, u), 2.4) end, function() return V3(.02, .22, -1.30), V3(.02, .20, -1.08) end)", "o.to = V3(-6.5, lerp(11, 9.5, u), 8) end, function() return V3(-.22, .15, -.74), V3(-.18, .13, -.62) end)"),
 ("o.to = V3(-3.0, 6.0, 2.6) o.jaw = .10 end, function() return V3(-.02, .24, -1.60), V3(.0, .22, -1.30), .12 end)", "o.to = V3(-6.5, 9.5, 8) o.jaw = .10 end, function() return V3(.0, .17, -1.0), V3(.0, .16, -.84), .3 end)"),
])
# in the older parts: foam strength, small drops in 139, one soft shade
t = open(T + "v5_fix.py", encoding="utf-8-sig").read()
if "FOAMK" not in t:
    t = t.replace("q[3].Transparency = 1 - f ", "q[3].Transparency = 1 - f * (i > 2 and PL.foamk or 1) ")
    t = t.rstrip() + '''
    # FOAMK, 139: small drops out of the mouth; shade of the giant with one soft edge
    e("S12d", "K.splash(m, t, 70, 7, 8, .3, 0)", "K.splash(m + V3(0, -.7, -.5), t, 46, 5, 2.4, .10, 0)")
    e("S12c", 'local shd = K.thing{{"cyl", V3(1, .002, 0), CF(), C3(64, 92, 140), nil, {Transparency = .72}}, {"cyl", V3(1.07, .002, 0), CF(0, -.001, 0), C3(64, 92, 140), nil, {Transparency = .82}}, {"cyl", V3(1.14, .002, 0), CF(0, -.002, 0), C3(64, 92, 140), nil, {Transparency = .9}}}', 'local shd = K.thing{{"part", V3(2.5, .002, 2.5), CF(), nil, nil, {Transparency = 1, CastShadow = false}}} KT.decal(shd[1][1], "s12_q5_shade", Enum.NormalId.Top)')
'''; open(T + "v5_fix.py", "w", encoding="utf-8", newline="").write(t); print("v5_fix")
t = open(T + "v5_wire1.py", encoding="utf-8-sig").read().replace("(1, 2, 3, 4, 5)", "(1, 2, 3, 4, 5, 6)"); open(T + "v5_wire1.py", "w", encoding="utf-8", newline="").write(t)
# the soft shade: one round spot, the edge runs out smoothly and a little irregular
from PIL import Image
N = 512; im = Image.new("RGBA", (N, N)); px = im.load()
for y in range(N):
    for x in range(N):
        X, Y = (x + .5) / N * 2 - 1, (y + .5) / N * 2 - 1; a = math.atan2(Y, X); d = math.hypot(X, Y) / (.94 + .03 * math.sin(3 * a + 1) + .02 * math.sin(7 * a)); s = min(1, max(0, (1 - d) / .28)); px[x, y] = (54, 78, 122, int(112 * s * s * (3 - 2 * s)))
for d in ("SHORT14_FOLDER/assets/bubbleboy/", "HOME_FOLDER/AppData/Local/Roblox/Versions/version-f5b76192db064e09/content/bubbleboy/"): im.save(d + "s12_q5_shade.png")
