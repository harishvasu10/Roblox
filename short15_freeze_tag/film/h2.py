import re
s=open('A1.b12').read()
i=s.index('	S.hook2 = function'); j=s.index('	-- hook 3: the count')
new='''	S.hook2 = function(f, u, a, b) D.scene("street", "night", {clock = 9.5}) local t = f / 30 local z0 = RZ - 20 local rz = z0 + 15 local k = out(t, 0, 1.9, 2) local az = lerp(17, -14, k) - 1.4 * t
		for i, n in NB do local s = i % 2 == 0 and 1 or -1 if i > 2 then A(n, s * (8.3 + 1.7 * r(i, 3)), 0, rz + (i - 3) * 2.6 - 1.5, -s * (18 + r(i, 5) * 22), run(i * 1.9, 1, 12), PANIC[i % 6 + 1], {w = "ski", ice = 1}) end end
		local ice = ss(t, 2.0, 2.13) local tip = math.min(t, 1.95) local nz = rz - 4.0 - tip * .7 A("N1", 3.9, 0, nz, 10, {RL = {16 * sin(tip * 8), 0, 0}, LL = {-16 * sin(tip * 8), 0, 0}, RA = {60, 0, 20}, LA = {60, 0, -20}, Torso = {6, 0, 0}, Head = {0, 34 * ss(t, 1.0, 1.5), 0}, off = V3(0, .12, 0)}, t < 1.2 and "nervgrin" or "scared", {w = "ski", ice = ice})
		A("Hero", -3.6, 0, rz - 5.2 - .8 * ss(t, 1.9, 2.6), -20, {RA = {70, 0, 24}, LA = {70, 0, -24}, Torso = {-4 + 1.2 * shiver(f, 1), 0, 0}, RL = {6 + 14 * sin(6 * t) * bump(t, 1.9, 2.7), 0, 0}, LL = {-6 - 14 * sin(6 * t) * bump(t, 1.9, 2.7), 0, 0}, Head = {0, -30 * ss(t, 1.5, 1.9), 0}}, t < 1.9 and "scared" or "yell")
		local g = ss(t, 1.4, 1.95) local ry = lerp(20, -8, ss(t, .2, 1.7)) local rt = yawCF(0, 0, rz, ry) RC(f, {x = 0, z = rz, yaw = ry, lean = 4 + 7 * g, heat = ss(t, 2.1, 2.7), head = {5 * sin(t * 5) * (1 - g) - 3, -10 * g, 4 * sin(t * 4)}, L = {at = (rt * V3(5.2, 8.6 + .3 * sin(t * 6), -2.4)):Lerp(V3(4.1, 4.2, nz + 2.35), g), f = V3(.1, lerp(.5, -.3, g), -1), k = g > .5 and "point" or "open"}, R = {at = rt * V3(-4.9, 7.3 + .3 * cos(t * 6), -2.6), f = V3(-.2, .2, -1), k = "open"}, door = 1, coat = 1, teeth = .8, steam = .3 + .7 * ss(t, 2.1, 2.7)})
		local h = lerp(31, 26.5, k) + lerp(0, -1.0, ss(t, 1.6, 3.4)) local T = V3(lerp(-.4, .2, k), 4.7, rz - 2.5) local fov = 54 local d = h / (2 * math.tan(math.rad(fov / 2))) local aa, el = math.rad(az), math.rad(lerp(14, 5, k)) look(T + V3(-sin(aa) * cos(el), sin(el), -cos(aa) * cos(el)) * d, T, fov) end
'''
open('Acts1.luau','w').write(s[:i]+new+s[j:])
