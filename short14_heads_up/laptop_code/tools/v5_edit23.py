"""third step of the nine repairs. One time only."""
T = "SHORT14_FOLDER\\tools\\"
def rd(n): return open(T + n, encoding="utf-8-sig").read()
def wr(n, t): open(T + n, "w", encoding="utf-8", newline="").write(t)
def rep(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:90]); return t.replace(a, b)
f = rd("v5_fix.py")
f = rep(f, "V3(s.X + .30 * TI, h.Y, s.Z - .30 * TI), V3(1, 0, .4), .32)", "V3(s.X + .10 * TI, h.Y, s.Z - .42 * TI), V3(1, 0, .4), .32)")
f = rep(f, "Ba(.030, (c * CF(-.155, .43, -1.500)).Position", "Ba(.024, (c * CF(-.155, .43, -1.490)).Position")
f = rep(f, "Cy(.036, .014, c * CF(-.155, .43, -1.446)", "Cy(.027, .010, c * CF(-.155, .43, -1.444)")
f = rep(f, "Cy(.012, .05, c * CF(-.155, .43, -1.47)", "Cy(.009, .04, c * CF(-.155, .43, -1.465)")
for a, b in ((".04, .345", ".08, .345"), ("-.025, .345", ".015, .345"), (".105, .345", ".145, .345"), (".04, .357", ".08, .357")): f = f.replace("CF(" + a, "CF(" + b)
f = rep(f, "(.95 + .06 * sin(t * 14)) * s, 6.3 * s", "(1.55 + .06 * sin(t * 14)) * s, 6.2 * s"); f = rep(f, "(.95 + .06 * sin(t * 14)) * s, 4.7 * s", "(1.55 + .06 * sin(t * 14)) * s, 4.9 * s")
f = rep(f, "CF(0, 5, -58), C3(150, 200, 230), M.SmoothPlastic)", "CF(0, 5, -58), C3(150, 200, 230), M.SmoothPlastic) O.out.Color = C3(120, 190, 226)")
f = rep(f, "Sh(V3(67.5, 120, .4)", "Sh(V3(150, 56, .4)"); f = rep(f, "Vector2.new(576, 1024)", "Vector2.new(1024, 384)")
f = f.rstrip() + '\n    e("T12b", "c >= 123 and .012 or .05 + .008 * sin(t * 12)", "lerp(.05 + .008 * sin(t * 12), .006, c >= 123 and snap(x, 0, .10) or 0)")\n'
wr("v5_fix.py", f)
t = rd("v5_shots6.lua.txt")
a = t.index("local G9 = {} for i = 1, 420"); b = t.index("for _, g in G9 do", a)
t = t[:a] + "local G9 = {{2.6, -33, 5}, {-13.6, -29, 5}, {11, -28, 5}, {-3.4, -25, 5}, {20.4, -23.4, 5}} for i = 1, 2200 do local x, z = -85 + 215 * r9(i % 47 + 3, i // 47 + 31), -136 + 130 * r9(i % 53 + 5, i // 53 + 90) local k, a = r9(i % 61, i // 61 + 3), r9(i % 71, i // 71 + 14) * 6.28 local R = k < .36 and 4.2 or 2.2 local ok = (z < -33 or x > 50) and sin(x * .075 + 1) * cos(z * .085) > -.80 " + t[b:]
t = rep(t, "< (g[3] + R + .6) ^ 2", "< (g[3] + R + .3) ^ 2")
t = t.rstrip() + '''
	for _, n in {85, 86} do local s0 = S[n] S[n] = function(...) PE.show("Hero", "Pinky", false) s0(...) PE.show("Hero", "Pinky", false) end end
	-- behind the teeth: the real beach, always seen through the middle of the gap, more of it the wider the mouth
	for n = 90, 95 do local s0 = S[n] S[n] = function(...) s0(...) local O = PL.O if O.view and O.view.Parent then local c, L = ST.cf.Position / K.Z, ST.cf.LookVector local a, b = O.lips[1].Position.Y / K.Z - 20, O.lips[2].Position.Y / K.Z + 20 if a > -50 and a < 200 and b > -200 and L.Z < -.2 then local f = (c.Z + 58) / (c.Z + 8.6) local g = (a - b) * f local h = clamp(g * 1.25, 20, 60) O.view.Size = V3(150, h, .4) * K.Z O.view.CFrame = CF(V3(c.X - L.X / L.Z * (c.Z + 58), c.Y + ((a + b) / 2 - c.Y) * f, -58) * K.Z) end end end end
	--TEMP
	S[106] = function(t) K.beach("sat", 1, false) local a = ({-42, -14, 14, 42})[math.floor(t * 6) + 1] or 42 local d = CF(V3(4, 7, 7)) * ANG(0, rad(a + 13), 0) * V3(0, 0, 60) K.free(V3(4, 7, 7), V3(4, 7, 7), d, d, {fov = 58, drift = 0, px = 0, py = 0, r0 = 0, r1 = 0}) end
	--TEMPEND
'''; wr("v5_shots6.lua.txt", t); print("ok")
