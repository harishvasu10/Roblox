"""second step of the nine repairs. One time only."""
import re
from PIL import Image, ImageFilter
T = "SHORT14_FOLDER\\tools\\"
def rd(n): return open(T + n, encoding="utf-8-sig").read()
def wr(n, t): open(T + n, "w", encoding="utf-8", newline="").write(t)
def rep(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:90]); return t.replace(a, b)
f = rd("v5_fix.py")
f = rep(f, "local s, q = .020 + r1(i) * .022,", "local s, q = .010 + r1(i) * .013,")
f = rep(f, "bt + V3((r1(i * 3) - .5) * 1.2, .325, (r1(i * 5) - .5) * .9) for k = 1, 4", "bt + V3((r1(i * 3) - .5) * 1.2, .294 + s * .3, (r1(i * 5) - .5) * .9) for k = 1, 4")
f = rep(f, "C3(240, 212, 158):Lerp(C3(186, 126, 74), r1(z + 8) * .85)", "C3(255, 232, 184):Lerp(C3(214, 158, 98), r1(z + 8) * .8)")
a = f.index("Cy(.036, .014, c * CF(.155"); b = f.index("} O.dcf = c\")", a)
f = f[:a] + "Cy(.036, .014, c * CF(-.155, .43, -1.446) * ANG(rad(90), 0, 0), C3(214, 168, 74), M.Metal), Cy(.012, .05, c * CF(-.155, .43, -1.47) * ANG(rad(90), 0, 0), C3(214, 168, 74), M.Metal), Ba(.030, (c * CF(-.155, .43, -1.500)).Position, C3(236, 190, 88), M.Metal), P(V3(.13, .052, .012), c * CF(.04, .345, -1.445), C3(206, 162, 78), M.Metal), Cy(.026, .012, c * CF(-.025, .345, -1.445) * ANG(rad(90), 0, 0), C3(206, 162, 78), M.Metal), Cy(.026, .012, c * CF(.105, .345, -1.445) * ANG(rad(90), 0, 0), C3(206, 162, 78), M.Metal), Sh(V3(.115, .020, .006), c * CF(.04, .345, -1.453), C3(46, 34, 30)), Sh(V3(.118, .005, .010), c * CF(.04, .357, -1.456), C3(240, 204, 120))" + f[b:]
f = rep(f, "5.9 * s, z - 2.15 * s)", "6.3 * s, z - 2.15 * s)"); f = rep(f, "5.3 * s, z - 2.25 * s)", "4.7 * s, z - 2.2 * s)")
a = f.index('"K.whoAt(\\"Hero\\", TI, CF(HP) * ANG(0, rad(16), 0)'); b = f.index("K.crouch = crouch\")", a)
f = f[:a] + '"local s for _, w in {13, -13} do K.whoAt(\\"Hero\\", TI, CF(HP) * ANG(0, rad(12), 0), {Torso = {-38, 0, w}, RL = {100, 0, 20}, LL = {100, 0, -20}, RLe = -100, LLe = -100, root = CF(0, -1.05, 0), LA = {56, 0, -8}, Head = {30, 6, 0}}, face) s = K.posed.Hero.Torso * V3(1.5 * ST.sc.Hero, .5 * ST.sc.Hero, 0) / K.Z local l = K.posed.Hero.Torso * V3(-1.5 * ST.sc.Hero, .5 * ST.sc.Hero, 0) / K.Z if s.Y < l.Y then break end end return K.arm(\\"Hero\\", \\"RA\\", V3(s.X + .30 * TI, h.Y, s.Z - .30 * TI), V3(1, 0, .4), .32) end ' + f[b:]
wr("v5_fix.py", f)
t = rd("v5_shots6.lua.txt")
t = rep(t, "local a = .86 + .10 * sin(i * 2.3) W5[i]", "local a = .72 + .13 * sin(i * 2.3) W5[i]")
t = rep(t, '{"ell", V3(a, .40, .90), CF(0, .07, 0)', '{"ell", V3(a, .30, .76 + .08 * sin(i * 3.1)), CF(0, .04, 0)')
t = rep(t, '{"ell", V3(a * .62, .30, .56), CF(.05, .08, .06)', '{"ell", V3(a * .6, .22, .44), CF(.05, .05, .05)')
t = rep(t, '{"ell", V3(.17, .05, .11), CF(-.17, .235, -.16)', '{"ell", V3(.13, .04, .08), CF(-.13, .165, -.13)')
t = rep(t, '{"cyl", V3(.47, .012, 0), CF(.05, .004, .05)', '{"cyl", V3(.39, .012, 0), CF(.05, .004, .05)')
a = t.index("local n = 0 for iz = 0, 10 do"); b = t.index("local l\n", a)
t = t[:a] + "local n = 0 local G9 = {} for i = 1, 420 do local x, z = -85 + 215 * r9(i, 31), -132 + 126 * r9(i, 47) local k, a = r9(i, 3), r9(i, 4) * 6.28 local R = k < .36 and 4.2 or 2.4 local ok = (z < -38 or x > 50) and sin(x * .075 + 1) * cos(z * .085) > -.45 for _, g in G9 do if (g[1] - x) ^ 2 + (g[2] - z) ^ 2 < (g[3] + R + .6) ^ 2 then ok = false break end end if ok then G9[#G9 + 1] = {x, z, R} n += 1 local c = TW[(n * 5 + n // 4) % 6 + 1] local l\n" + t[b + 8:]
t = rep(t, "if k < .42 then l = tw(c, n % 2 == 0) a = (r9(n, 4) - .5) * 1.4 elseif k < .56", "if k < .36 then l = tw(c, n % 2 == 0) a = (r9(n, 4) - .5) * 2.6 elseif k < .47")
t = rep(t, "elseif k < .68 then l = {{\"cyl\", V3(.62", "elseif k < .60 then l = {{\"cyl\", V3(.62")
t = rep(t, "elseif k < .76 then l = {{\"ell\", V3(1.7", "elseif k < .68 then l = {{\"ell\", V3(1.7")
a = t.index("\t--TEMP"); t = t[:a].rstrip() + "\n"; wr("v5_shots6.lua.txt", t)
# the beach behind the teeth: a bit soft
R = "SHORT14_FOLDER/"
i = Image.open(R + "look/f2/5215.jpg").convert("RGB").resize((576, 1024), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2))
for p in (R + "assets/bubbleboy/", "HOME_FOLDER/AppData/Local/Roblox/Versions/version-f5b76192db064e09/content/bubbleboy/"): i.save(p + "s12_q5_mouthview.png")
print("ok")
