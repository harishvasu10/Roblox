from ed import Ed
e=Ed()
# 1 chase: the two last on the right wider apart
e(1,'if i > 8 then x = s * 7.2 end if i <= 2','if i > 8 then x = s * (s < 0 and 10.6 or 7.2) end if i <= 2')
# 5 lanes
e(1,'0, z + 2.5 + 2.2 * (i % 3), -90 * s + 14 * s','0, z + 1.6 + 3.7 * (i % 3), -90 * s + 8 * s')
# 12 wife hugs lower
e(1,'R = {at = V3(lerp(-2.4, 1.0, k), lerp(4.4, 4.55, k), lerp(5.4, 6.05, k)), f = V3(1, 0, .2), t = UPV, k = "flat"}, L = {at = V3(lerp(-2.4, 1.0, k), 4.35, lerp(7.6, 8.75, k)), f = V3(1, 0, -.4)','R = {at = V3(lerp(-2.6, .15, k), lerp(4.4, 4.5, k), lerp(5.4, 5.9, k)), f = V3(1, 0, .2), t = UPV, k = "flat"}, L = {at = V3(lerp(-2.6, .5, k), lerp(4.35, 3.5, k), lerp(7.6, 9.3, k)), f = V3(1, 0, -.4)')
e(1,'A("Wife", lerp(-3.6, -.55, k)','A("Wife", lerp(-3.8, -1.0, k)')
# 14 pair
e(1,'''A("Baker", FX, .6, z - .95, 180, {R = {at = V3(FX - 1.0, 4.5, z + .6), f = V3(.2, 0, 1), t = UPV, k = "flat"}, L = {at = V3(FX + 1.0, 4.5, z + .6), f = V3(-.2, 0, 1), t = UPV, k = "flat"}''','''A("Baker", FX, .6, z - 1.35, 180, {R = {at = V3(FX - 1.75, 3.25, z + .55), f = V3(.1, 0, 1), t = UPV, k = "flat"}, L = {at = V3(FX + 1.75, 3.25, z + .55), f = V3(-.1, 0, 1), t = UPV, k = "flat"}''')
e(1,'''A("Wife", FX, .6, z + .95, 0, {R = {at = V3(FX - 1.35, 4.0, z - .6), f = V3(.3, 0, -1), t = UPV, k = "flat"}, L = {at = V3(FX + 1.35, 4.0, z - .6), f = V3(-.3, 0, -1), t = UPV, k = "flat"}''','''A("Wife", FX, .6, z + 1.35, 0, {R = {at = V3(FX - .85, 4.45, z - .15), f = V3(.1, .1, -1), t = UPV, k = "flat"}, L = {at = V3(FX + .85, 4.45, z - .15), f = V3(-.1, .1, -1), t = UPV, k = "flat"}''')
# 15 row of kids
e(1,'A("K" .. i, 10.2 - i * 2.5, 0, z, 0, with(idle(f, i)','A("K" .. i, 17.0 - i * 3.75, 0, z, 0, with(idle(f, i)')
e(1,'A("Hero", -5.2, 0, z, 0, {Torso = {2, 0, 0}, Head = {2, lerp(-24, 6, g)','A("Hero", -5.4, 0, z, 0, {Torso = {2, 0, 0}, Head = {2, lerp(-24, 6, g)')
e(1,'{{a, 3.6}, {c(30) + 6, -4.6}}','{{a, 3.9}, {c(30) + 6, -4.8}}')
# 17
e(1,'A("Hero", FX - .5, .6, GZ - 1.75, 180','A("Hero", FX - .6, .6, GZ - 2.35, 180')
# 20
e(1,'A(n, 3.4 + s * 1.6, 0, 1.5, s * 10','A(n, 3.4 + s * 2.1, 0, 1.5, s * 10')
e(1,'A("K" .. i, 2.6 + ((i - 3) % 3) * 2.4, 0, 4.6 + math.floor((i - 3) / 3) * 2.4, -10 + 8 * (i % 3)','A("K" .. i, 1.4 + ((i - 3) % 3) * 3.9 - (i > 5 and 1.9 or 0), 0, 4.8 + math.floor((i - 3) / 3) * 2.6, -4 + 4 * (i % 3)')
# 21
e(1,'local x = row == 0 and (6.2 - (i - 1) * 2.55) or (7.2 - (i - 6) * 2.5)','local x = row == 0 and (6.9 - (i - 1) * 3.9) or (8.7 - (i - 6) * 3.9)')
e(1,'local z = 3 + row * 2.6 local h = V3(x + .2, 4.25 + .3 * row, z - 1.75)','local z = 3 + row * 3.0 local h = V3(x + .55, 3.55 + .35 * row, z - 1.7)')
# 24
e(1,'sofaMom(f, {turn = .8, hx = 4 * cl','sofaMom(f, {dx = .85, turn = .8, hx = 4 * cl')
e(1,'R = {at = V3(-.35, 2.95 + .25 * pt, .6), f = V3(-1, -.2, -.1), t = UPV, k = "flat"}, LA = {12, 0, -6}}}) A("Hero", SX.boy, .02','R = {at = V3(.1, 3.5 + .25 * pt, .3), f = V3(-1, -.2, -.1), t = UPV, k = "flat"}, LA = {12, 0, -6}}}) A("Hero", SX.boy - .55, .02')
# 27
e(1,'{{"N4", 6.6, "scared"}, {"N8", 4.4, "startled"}, {"N9", 1.1, "worried"}, {"N10", -1.1, "scared"}, {"N11", -4.4, "startled"}, {"N12", -6.6, "scared"}}','{{"N4", 6.2, "scared"}, {"N8", 4.75, "startled"}, {"N9", .75, "worried"}, {"N10", -.7, "scared"}, {"N11", -4.75, "startled"}, {"N12", -6.2, "scared"}}')
e(1,'A(q[1], q[2], .55, 2.25, 0, {off','local bk = i % 2 == 0 A(q[1], q[2], bk and 1.35 or .55, bk and 4.6 or 2.55, 0, {off')
e(1,'RA = {i % 3 == 0 and 6 or 60, 0, 14}, LA = {i % 3 == 1 and 6 or 60, 0, -14}}, pz and','RA = {6, 0, 2}, LA = {6, 0, -2}}, pz and')
# 29/39
e(1,'A("Mom", 2.55, 0, 2.5, 58','A("Mom", 3.1, 0, 2.6, 62')
# 36 crowd
e(2,'local x = s * (6.8 + 2.1 * (math.floor((i - 1) / 2) % 2))','local x = s * (6.8 + 4.1 * (math.floor((i - 1) / 2) % 2))')
e(2,'z + 3.5 + row * 3.2, s * 24, {RA = {lerp(10, 160 + 14 * sin(f * .5 + i), up), 0, 10}, LA = {lerp(10, 150 - 14 * sin(f * .5 + i), up), 0, -10}','z + 3.5 + row * 3.6, s * 12, {RA = {up < 1 and 14 or 172 + 9 * sin(f * .5 + i), 0, up < 1 and 3 or 0}, LA = {up < 1 and 14 or 170 - 9 * sin(f * .5 + i), 0, up < 1 and -3 or 0}')
# 41
e(2,'o = {feet = 1, cold = 1 + j}, dx = .45 * j}) A("Hero", SX.boy, .02','o = {feet = 1, cold = 1 + j}, dx = .6 * p + .25 * j}) A("Hero", SX.boy - .35, .02')
e(2,'D.prop("blanket", CF(SX.boy, 2.9, 2.4), {on = "lap"}) E.sofaCam(u) end','D.prop("blanket", CF(SX.boy - .35, 2.9, 2.4), {on = "lap"}) E.sofaCam(u) end')
# 42: her hand on his shoulder, not in his face
e(2,'R = {at = V3(-.6, 4.75 + .12 * st, 1.75):Lerp(V3(1.0, 3.1 + .12 * st, .35), s2), f = V3(-1, .1, 0):Lerp(V3(0, -.4, -1), s2)','R = {at = V3(.2, 4.25 + .08 * st, 1.7):Lerp(V3(1.1, 4.1 + .12 * st, .2), s2), f = V3(-1, -.05, .1):Lerp(V3(0, -.4, -1), s2)')
e(2,'L = {at = V3(2.9, 3.0, 1.0):Lerp(V3(2.2, 3.1 + .12 * st, .35), s2)','L = {at = V3(3.3, 3.3, .9):Lerp(V3(2.7, 4.1 + .12 * st, .3), s2)')
e(2,'E.sofaMom(f, {turn = lerp(.55, .15, s2)','E.sofaMom(f, {dx = .55 - .15 * s2, turn = lerp(.55, .15, s2)')
e(2,'A("Hero", SX.boy, .02, 2.6, 0, sit(1.95, {Head = {-10, -26, 0}, RA = {34, 0, -6}, LA = {34, 0, 6}}), "sad", {pale = 1}) D.prop("blanket", CF(SX.boy, 2.9','A("Hero", SX.boy - .35, .02, 2.6, 0, sit(1.95, {Head = {-10, -26, 0}, RA = {34, 0, -6}, LA = {34, 0, 6}}), "sad", {pale = 1}) D.prop("blanket", CF(SX.boy - .35, 2.9')
# 54 team
e(2,'local tx, tz = 6.0 - ((i - 1) % 4) * 3.3 - (i > 8 and 1.6 or 0)','local tx, tz = 6.0 - ((i - 1) % 4) * 4.0 - (i > 8 and 2 or 0)')
e(2,'local h = V3(tx, 4.1, tz - 1.5)','local h = V3(tx, 3.2, tz - 1.55)')
# 55 pushing in three lines
e(2,'if col >= 2 then A(n, x, 0, z, 180 - s * 10,','local Q = ({{1.95, 3.8}, {-1.95, 3.8}, {5.9, 4.3}, {-5.9, 4.3}, {0, 7.3}, {3.9, 7.3}, {-3.9, 7.3}, {1.95, 10.8}, {-1.95, 10.8}, {5.85, 10.8}, {-5.85, 10.8}})[i] x, z, s = Q[1], pz - Q[2], Q[1] < 0 and -1 or 1 if true then A(n, x, 0, z, 180,')
# 56, 68, 69, 78 the row
e(2,'BZ - 15 + i * 2.7, 100 + 10 * sin(i * 3)','BZ - 22 + i * 3.7, 94 + 4 * sin(i * 3)')
e(2,'local k = i <= 7 and i or i + 2.6 local n = TEAM[i] A(n, BX + .7 * (i % 2), 0, BZ - 15 + k * 2.55, 100 + 10 * sin(i * 3)','local n = TEAM[i] A(n, BX + .7 * (i % 2), 0, BZ - 22.8 + i * 3.7 + (i > 7 and 7.2 or 0), 94 + 4 * sin(i * 3)')
e(2,'local zi = BZ - 15 + i * 2.7','local zi = BZ - 22 + i * 3.7')
e(2,'zi, 100 + 10 * sin(i * 3), {Torso = {-20 * (1 - af)','zi, 94 + 4 * sin(i * 3), {Torso = {-20 * (1 - af)')
e(2,'local z = lerp(BZ - 14, BZ + 15, u) for i = 1, 11','local z = lerp(BZ - 19, BZ + 17, u) for i = 1, 11')
e(2,'local hx = BX - 2.9 A("Hero", hx','local hx = BX - 4.6 A("Hero", hx')
e(2,'L = {at = V3(BX - 1.3, 4.1, z + .9)','L = {at = V3(hx + 1.3, 4.1, z + .9)')
# 61-63 hug
e(2,'V3(SP.X + .2, 3.7, SP.Z + .95), k)','V3(SP.X - .1, 3.6, SP.Z + 1.55), k)')
e(2,'lerp(SP.X - 3.1, SP.X - 1.66, k), 0, SP.Z - lerp(.8, .35, k), -86','lerp(SP.X - 3.1, SP.X - 2.0, k), 0, SP.Z - lerp(.8, .25, k), -86')
# 81, 83
e(2,'0, z + 1 + 2.4 * (i % 3), s * -42','0, z + 1 + 3.0 * (i % 3), s * -42')
e(2,'z - .5 + 2.4 * (i % 3)), f = V3(0, .8, -.5)','z - .5 + 3.0 * (i % 3)), f = V3(0, .8, -.5)')
e(2,'A(n, 3.0 + i * 2.3, 0, z + 3.0','A(n, 1.2 + i * 3.9, 0, z + 3.0')
# 85
e(2,'A("Hero", 1.55, 0, 2.6, 58, sit(1.95','A("Hero", 2.45, 0, 2.6, 58, sit(1.95')
e(2,'R = {at = V3(-.35, 3.0 + .22 * pt, .55), f = V3(-1, -.2, -.1), t = UPV, k = "flat"}, LA = {14, 0, -6}}), cl','R = {at = V3(.6, 3.6 + .22 * pt, .3), f = V3(-1, -.2, -.1), t = UPV, k = "flat"}, LA = {14, 0, -6}}), cl')
e(2,'A("Mom", -1.7, .02, 2.6, 0, sit(2.17','A("Mom", -2.2, .02, 2.6, 0, sit(2.17')
e(2,'V3(-2.9, 3.5, .9):Lerp(V3(-2.3, 3.9, .3), bl)','V3(-3.4, 3.7, .7):Lerp(V3(-3.0, 3.9, .3), bl)')
e(2,'V3(-.4, 3.3, .9):Lerp(V3(.4, 3.9, .2), bl)','V3(-1.0, 3.7, .7):Lerp(V3(-1.2, 3.9, .2), bl)')
# hooks
e(1,'A("Hero", -1.5, 0, z0 + 6.2, -24','A("Hero", -2.3, 0, z0 + 6.2, -24')
e(1,'px, pz = sin(an) * 6.2 + s * 10.5 * t, z0 - cos(an) * 5 - .8 * t','px, pz = sin(an) * 6.2 + s * (3.2 + 10.5 * t), z0 - cos(an) * 6.5 - .8 * t')
e.save()
