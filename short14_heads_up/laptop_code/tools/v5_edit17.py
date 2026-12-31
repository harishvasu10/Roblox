"""third look of the coordinator: 121, 138, 147-148, 139, 117, 94, 8, 130-131. One time only. Texts only, src is written later by v5_wire1 + v2_fix1"""
T = "SHORT14_FOLDER\\tools\\"
def rd(n): return open(T + n, encoding="utf-8-sig").read()
def wr(n, t): open(T + n, "w", encoding="utf-8", newline="").write(t)
def rep(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:90]); return t.replace(a, b)
t = rd("v5_shots5.lua.txt")
t = rep(t, "o.jaw = .22 end, function(t, u, D, c) return V3(.03, .11, -.92), V3(.01, .12, -1.08) end)", "o.jaw = .22 end, function(t, u, D, c) return V3(.03, .11, -1.02), V3(.01, .12, -1.18), nil, .16 end)")
wr("v5_shots5.lua.txt", t)
t = rd("v5_shots6.lua.txt")
# 94: he sits further inside the picture
t = rep(t, "h - d * .92 + sd * .145 + up * .30, h - d * .84 + sd * .145 + up * .29, h + d * 2 + sd * .22 + up * .12, h + d * 2 + sd * .22 + up * .12", "h - d * 1.0 + sd * .10 + up * .30, h - d * .92 + sd * .10 + up * .29, h + d * 2 + sd * .14 + up * .12, h + d * 2 + sd * .14 + up * .12")
# 138: the palms stay under the teeth until the jaw is open, camera goes back
t = rep(t, "lerp(.55, 1.26, p)", "lerp(.55, 1.26, p) + (o.more or 0)")
t = rep(t, "local fly = 2.0 * over(t, 1.36, 1.60)", "local fly = 0")
t = rep(t, "local open = push6(p, {", "local open = push6(p, {more = .30 * snap(t, 1.28, 1.46), ")
t = rep(t, "K.shake(t, 1.30, .12) pcam(4.5, 4.9) end end", "K.shake(t, 1.30, .12) K.free(V3(-1.1, 5.1, 6.6), V3(-1.0, 5.6, 8.6), V3(-.05, 4.5, PZ), V3(-.05, 4.9, PZ), {fov = 50, fcol = FC, fill = .9, drift = .02}) end end")
t = rep(t, "local PY, PZ, FC = 1.93,", "local PY, PZ, FC = 1.84,")
# 130, 131: rings like clear water, the tongue less shiny
t = rep(t, "lerp(.52, .13, v) * snap(v, 0, .12), .55)", "lerp(.54, .15, v) * snap(v, 0, .12), 1.0)")
t = t.rstrip() + '''
	-------------------------------- third look
	do local w0 = K.world function K.world(...) w0(...) local O = PL.O if O.lo and O.lo.Parent then for _, p in {O.lo, O.up, O.cave} do p.Material = Enum.Material.Rubber end for _, r in O.rings or {} do r.Color = C3(206, 240, 250) r.Transparency = .15 end end end end
	-- 121: his open hand falls from high above through the whole clip, long empty air under it, the table and the tiny boy below
	S[85] = function(t, u, D) K.sat(1) K.table() K.crumbs() K.whoAt("Hero", TI, CF(1.6, 4.21, -.9) * ANG(0, rad(40), 0), {Torso = {-46, 0, 0}, RL = {40, 0, 8}, LL = {-60, 0, -6}, root = CF(0, -1.25, 0), LA = {60, 0, -34}, Head = {50, 0, 0}}, "nervgrin") K.arm("Hero", "RA", V3(1.4, 4.27, -1.06)) local f = u ^ 1.25
		K.giant{s = 8.18, x = -34, z = 64, yaw = -16, hip = 2.0, lean = 6, to = V3(2.5, lerp(35, 14, f), 10), look = V3(.25, -.62, -.6), palm = V3(.1, -.75, -.6), jaw = .5, turn = {-14, 12, 3 * sin(t * 2)}, eye = V3(1.6, 4.2, -.9), L = {at = V3(-62, 7, 40), look = V3(-.2, -.3, -.9), palm = V3(0, -1, 0)}}
		K.free(V3(7, 5.7, -20), V3(6.6, 5.6, -18.4), V3(-14, 24, 30), V3(-14, 24, 30), {fov = 66, px = .34, drift = .012}) end
	-- 147, 148: camera low and near. He is licked up and lies on the tongue; then mouth shut and one clear gulp
	S[102] = function(t, u, D, c, x) K.beach("sat", 6) K.table() local a, g, up = snap(t, 0, .34), snap(t, .74, .90), snap(t, 1.27, 1.36) local sn = snap(t, .30, .42) * (1 - snap(t, .68, .74)) * sin(t * 30) local ry, rz = lerp(.7, 2.05, a) + .25 * up, lerp(8.4, 6.7, a) - .82 * g * (1 - .3 * up) + .3 * up local pit = lerp(lerp(-4, -20, g), 20, up)
		K.dog{x = PB.X, y = ry + .05 * sn, z = rz + .03 * sn, yaw = 0, s = 1, gait = "stand", head = {pit, 0, t < .70 and 4 * sin(t * 7) or 0}, tongue = t > .74 and t < 1.30 and 1 or false, lick = t > .78 and t < 1.30 and 1 or 0}
		local mo = K.dogHead * V3(0, -.20, -1.02) if t > .34 and t < .70 then for i = 0, 1 do K.puff(PB + V3(.2 * (i * 2 - 1), .42, .35), (t * 2.2 + i * .5) % 1 * .6, .10, C3(255, 255, 255), 3) end end
		if t < 1.30 then local e = snap(t, .86, 1.02) local p = PB:Lerp(mo - V3(0, .10, .10), e) tiny5(p, 1 - .18 * e, {jaw = .7, yaw = 14 + 40 * snap(t, .2, .42) * (1 - e), side = 7 * sn, turn = {24 - 20 * e, 10 * sn, 7 * sin(t * 18)}, eye = PB + V3(.3, 1.4, 3 - 7 * e), R = {at = p + V3(.24, .60 + .03 * sin(t * 30), 0)}, L = {at = p + V3(-.26, .60 - .03 * sin(t * 30), 0)}}) end
		if t > 1.33 then local v = clamp((t - 1.34) / .22, 0, 1) if v < 1 then K.lumpon = true lump.Size = V3(1.0, .72, .80) * K.Z * (.5 + .5 * sin(pi * clamp(v * 1.1 + .05, 0, 1))) lump.CFrame = K.wc(K.dogBody * CF(0, lerp(.62, -.30, v), lerp(-1.78, -2.04, v))) end end
		K.free(PB + V3(.50, .20, -2.5), PB + V3(.60, .26, -3.1), PB + V3(.05, .45, 0), PB + V3(0, 1.0, .9), {fov = 54, drift = .02, tpow = 2.2, ft = PB + V3(0, .7, .6), fr = 7}) end
'''; wr("v5_shots6.lua.txt", t)
f = rd("v5_fix.py").rstrip() + '''
    # 139: he flies out in front of the face, not over the eye: first forward, lower arc. Both places of the same way
    e("S12d", "local v = clamp(t / .82, 0, 1) local e = V3(1.6, 0, -6.5) local p = m:Lerp(e, v) + V3(0, 6.5 * sin(v * pi) * (1 - v * .3), 0)", "local v = clamp(t / .82, 0, 1) local e = V3(1.6, 0, -6.5) local p = m:Lerp(e, 1 - (1 - v) ^ 1.8) + V3(0, 3.4 * sin(v * pi), 0)")
    e("T12b", "return m:Lerp(V3(1.6, 0, -6.5), v) + V3(0, 6.5 * sin(v * pi) * (1 - v * .3), 0) end", "return m:Lerp(V3(1.6, 0, -6.5), 1 - (1 - v) ^ 1.8) + V3(0, 3.4 * sin(v * pi), 0) end")
    # 8: one towel per place
    e("T12a", "{towel(C3(255, 170, 60)), -11.6, 21.6, 16}", "{towel(C3(255, 170, 60)), -11.0, 17.2, 16}")
    e("T12a", "{towel(C3(70, 160, 230)), -19.6, 25.0, -20}", "{towel(C3(70, 160, 230)), -21.4, 25.6, -20}")
'''; wr("v5_fix.py", f + "\n"); print("texts written")
