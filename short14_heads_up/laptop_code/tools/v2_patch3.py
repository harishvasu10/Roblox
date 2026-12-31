def ed(p,L):
    t=open(p,encoding="utf-8").read()
    for a,b in L: assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
    open(p,"w",encoding="utf-8",newline="\n").write(t)
ed("../src/Act12.luau",[
 ('local lk, pal = R * V3(.46, .89, 0).Unit,','local lk, pal = R * V3(.14, .99, 0).Unit,'),
 ('hR * V3(.42 * s, -1.30 * s, -(.20 * s + .46 * sc))','hR * V3(-.36 * s, -1.05 * s, -(.18 * s + .46 * sc))'),
 ('palm = pal, shape = "hand", pole = pole}, L = o.L or','palm = pal, shape = "hand", size = .9, pole = pole}, L = o.L or'),
 ('K.grip, K.elb, K.seat = H, E, V3(x, y, z) return H end','K.grip, K.elb, K.seat = H, E, V3(x, y, z) if n == "Hero" then K.hook(H, R, sc, o.free) end return H end'),
 ('\t-- small boy on the table','''	-- his little finger: a hook over the claw, or stretched out beside three closed fingers
	local hk = {} for i = 1, 9 do hk[i] = K.thing{{"ball", 1, CF(), C3(238, 238, 236)}} end local kn = K.thing{{"ell", V3(.24, .36, .62), CF(-.34, -1.0, -.12), C3(236, 236, 234)}, {"ell", V3(.24, .40, .64), CF(-.11, -1.0, -.12), C3(236, 236, 234)}, {"ell", V3(.24, .36, .62), CF(.11, -1.0, -.12), C3(236, 236, 234)}, {"ell", V3(.30, .24, .70), CF(-.10, -.80, -.50) * ANG(0, .5, 0), C3(230, 230, 228)}}
	function K.hook(H, R, sc, free) if free and free < .75 then local f = K.posed.Hero.RAx K.put(kn, CF(f.Position / K.Z) * f.Rotation, sc) return end PE.show("Hero", "Pinky", false) for i, b in hk do local a = (i - 1) / 8 * rad(205) - .3 K.put(b, CF(H + R * V3(-.62 + .27 * cos(a), .40 + .27 * sin(a), -.26) * sc), .125 * sc) end end
	-- small boy on the table'''),
 ('K.grip = H return H end','K.grip = H K.hook(H, ANG(q * .5, 0, 0), k) return H end'),
 ('L = {at = V3(cx + 1.4 * s, math.max(TOP + .3 * s, .4), -2.2 * s), look = V3(.7, -.3, -.6), palm = V3(0, -1, 0), shape = "flat", pole = V3(-.6, .4, -.8)}','L = {at = V3(cx + .7 * s, 2.9 * s, -1.9 * s), look = V3(.5, -.8, -.2), palm = V3(-.5, -.3, .8)}'),
 ('for i = 1, 9 do local an = i * .698 + .3 local L = (.7 + .8 * r(i, 3)) * g * a','for i = 1, 7 do local an = i * .898 + .3 + .3 * sin(i * 4) local L = (.45 + .75 * r(i, 3)) * g * a'),
 ('V3(L * .8, .02, .07 - .03 * j)','V3(L * .8, .02, .045 - .02 * j)'),
])
ed("../src/T12a.luau",[
 ('K.cam(MA(-1.2, .8, 10.6), nil, {azm = .62, az = 2, el = 3, sizeMul = 1.0,','K.cam(MA(-.5, .9, 10.6), nil, {azm = .52, az = 1, el = 4, sizeMul = .84,'),
 ('{1.15, 1.36, 1.62, 1.92, 2.25}','{1.1, 1.25, 1.42, 1.62, 1.85}'),
 ('K.cam(MA(-1.7, .8, 10.8), nil, {sizeMul = .92, el = 4 + 5 * u','K.cam(MA(lerp(-1.6, -2.8, u), lerp(1.4, 2.6, u), 11.4), nil, {sizeMul = lerp(.96, .76, u), el = 4 + 5 * u'),
 ('{sizeMul = .92, el = 2, py = .06}','{sizeMul = lerp(.92, .84, u), el = 2 + 17 * snap(t, .5, 1.25), py = .05}'),
 ('{sizeMul = .82, el = 3, py = .06}','{sizeMul = .82, el = 16, py = .05}'),
])
