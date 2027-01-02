a=open('Acts1.luau').read(); b=open('Acts2.luau').read(); r=open('Rec15.luau').read()
def A(x,y,n=1):
    global a
    assert a.count(x)>=1,x; a=a.replace(x,y) if n==0 else a.replace(x,y,n)
def B(x,y,n=1):
    global b
    assert b.count(x)>=1,x; b=b.replace(x,y) if n==0 else b.replace(x,y,n)
def C(x,y):
    global r
    assert x in r,x; r=r.replace(x,y,1)
# 1-3 and hooks
A('{azk = .42, az = -14, max = 1.05, elev = 6}','{azk = .22, az = -11, max = 1.05, elev = 6}'); A('if i > 8 then x = s * 3.4 end','if i > 8 then x = s * 7.2 end')
A('or -9 - 3 * (i - 8)','or -3 - 3 * (i - 8)'); A('local hz = z - 1.4 - 9 * ss(t, 1.35, 3.0) A("Hero", -2.7,','local hz = z - 1.4 - 2.2 * ss(t, 1.35, 3.0) A("Hero", -2.9 - .5 * ss(t, 1.35, 3.0),')
A('{azk = .4, az = -16, max = 1.05, elev = 6}','{azk = .22, az = -11, max = 1.05, elev = 6}')
# 16-17: string lower, sleeper higher
A('CF(0, 4.6, -.1), {from = V3(1.1, 4.75, -.1), to = V3(-1.1, 4.7, -.1)}','CF(0, 4.05, -.1), {from = V3(1.1, 4.2, -.1), to = V3(-1.1, 4.15, -.1)}'); A('lerp(5.5, 4.55, dn)','lerp(5.2, 4.0, dn)')
# 35: shorter way from the team to our boy
A('A(n, 6.5 + s * 1.6, 0, 1.5','A(n, 3.4 + s * 1.6, 0, 1.5'); A('A("K" .. i, 5.6 + ((i - 3) % 3) * 2.4','A("K" .. i, 2.6 + ((i - 3) % 3) * 2.4'); A('A("Hero", -6.5, 0, 1.5, 10','A("Hero", -3.4, 0, 1.5, 10'); A('look(V3(lerp(4.2, -5.0, t), 4.9, -13), V3(lerp(6.5, -6.5, t)','look(V3(lerp(2.0, -2.2, t), 4.9, -14), V3(lerp(3.4, -3.4, t)')
A('V3(-.6, 4.4, 2.4), 17, {dur','V3(-1.8, 4.4, 2.4), 18, {dur')
# 37-38
A('lerp(4.2, 3.1, fe), lerp(2, .8, fe)), lerp(13.5, 9.2,','lerp(4.3, 3.9, fe), lerp(2, .8, fe)), lerp(13.5, 11.4,')
A('E.sofaCam(u) cam("wide_drift", u, V3(.3, 4.15, 2), 15.5','E.sofaCam(u, up) cam("wide_drift", u, V3(.3, 4.15 + (up or 0), 2), 15.5 + .8 * (up or 0)')
import re
i=a.index('D.prop("comic", j'); j=a.index('E.sofaCam(u)',i); a=a[:j]+'E.sofaCam(u, .9 * j)'+a[j+len('E.sofaCam(u)'):]
for m in re.finditer(r'lerp\(0, 4\.15, j\)|lerp\([^()]*, 4\.\d+, j\)[^,]*',a): print('jump',m.group(0))
A('V3(1.0, 4.45, 2.0), 10.6, {max = 1.18, azk = 1.2}','V3(.3, 4.45, 2.0), 11.6, {max = 1.15, azk = 1.0}')
# 54 the circle is the main thing
A('V3(-.4, 3.9, ZD - .4), 16.5, {max = 1.3, el = 6}','V3(-.4, 2.5, ZD - .8), 17.5, {max = 1.2, el = 8}')
# acts 2
B('V3(lerp(-1.6, -.9, g), lerp(4.0, 3.35, g), ZD - .9), lerp(15.5, 14, u)','V3(lerp(-1.4, -.6, g), lerp(4.0, 2.7, g), ZD - 1.2), lerp(17, 16, u)')
B('V3(.6, 4.0, bz - .6), 14.5','V3(1.5, 4.0, bz - .6), 16.5')
B('V3(lerp(4.8, 1.0, ss(f, a + 6, c(63) + 2)), lerp(5.0, 5.2, u), z), lerp(19, 24.5,','V3(lerp(2.6, 1.0, ss(f, a + 6, c(63) + 2)), lerp(5.0, 5.2, u), z), lerp(22.5, 24.5,')
B('RC(f, {x = x + 3.4, z = z + 6 + 7 * go','RC(f, {x = x + 6.5, z = z + 17 + 9 * go')
B('R = {at = V3(-.75, 5.55 + .12 * st, 1.55)','R = {at = V3(-.6, 4.75 + .12 * st, 1.75)'); B('V3(.8, lerp(4.75, 4.2, s2), 1.8), lerp(9.6, 10.6, s2)','V3(.2, lerp(4.6, 4.2, s2), 1.8), lerp(11, 11.4, s2)')
B('5.2, HZ - 2.2), 12.5, {max = 1.3','5.0, HZ - 2.2), 19, {max = 1.2'); B('V3(lerp(-.4, .7, ss(f, a, a + 8))','V3(lerp(-.1, .7, ss(f, a, a + 8))')
B('A("Hero", 1.6, 0, HZ - 4.5, lerp(20, -120','A("Hero", 1.0, 0, HZ + 1.0, lerp(20, -100'); B('V3(1.6, 4.6, HZ - 4.5):Lerp','V3(1.0, 4.6, HZ + 1.0):Lerp')
B('yaw = lerp(180 + 34, 180 + 12, u)','yaw = lerp(180 + 13, 180 + 5, u)'); B('11.5, {max = 1.1, az = 10, el = 4}','12.5, {max = 1.1, az = -8, el = 4}')
B('lerp(8.8, 3.6, u * 1.6), 5.0, 6.4), 9.5','lerp(8.8, 3.6, u * 1.6), 4.3, 6.4), 9.5')
B('A("Hero", SP.X - 3.6, 0, SP.Z - .4, lerp(-30, -170','A("Hero", SP.X - 2.9, 0, SP.Z - .4, lerp(-30, -170'); B('local C = V3(SP.X - 5, 4.6, SP.Z - 20)','local C = V3(SP.X - 6.6, 4.6, SP.Z - 20)')
B('A("Hero", SP.X - 1.2, 0, SP.Z - 6.4, 160','A("Hero", SP.X - 4.4, 0, SP.Z - 5.0, 175'); B('CF(x, 0, SP.Z + .2)','CF(x, 0, SP.Z + .05)')
Y='{yaw = 45, fov = 52, azk = .3, az = %s'
B('14.5, {yaw = rowYaw, max = 1.05, dur = 3, azk = 1}','15.5, {yaw = 52, fov = 48, max = 1.05, dur = 3, azk = .3}')
B('{yaw = 90, az = -10, azk = .6}','{yaw = 45, fov = 54, az = -2, azk = .3, elk = .5}')
B('{yaw = 90, dur = 2.23, max = 1.3, azk = .35, elk = .35, az = -8}','{yaw = 45, fov = 54, dur = 2.23, max = 1.08, azk = .15, elk = .3, az = -2}')
B('{yaw = 90, max = 1.04, dur = 3}','{yaw = 42, fov = 56, max = 1.04, dur = 3, azk = .3}'); B('{yaw = 90, max = 1.14}','{yaw = 42, fov = 56, max = 1.05, azk = .4}')
B('14.5, {yaw = 90, azk = 0, az = lerp(-16, 12, u), max = 1.05, elev = 6}','15.5, {yaw = 50, fov = 50, azk = 0, az = lerp(-8, 6, u), max = 1.05, elev = 6}')
B('V3(SP.X - 1.0, 4.95, SP.Z - .8), 9.5, {max = 1.45}','V3(SP.X - .8, 4.8, SP.Z - .8), 11.5, {max = 1.3}'); B('A("Hero", SP.X - 3.9, 0, SP.Z - .8, -72','A("Hero", SP.X - 3.1, 0, SP.Z - .8, -72'); B('lerp(SP.X - 3.9, SP.X - 1.55, k)','lerp(SP.X - 3.1, SP.X - 1.66, k)')
B('z = z + 26, yaw = 6, heat = 1','z = z + 32, yaw = 6, heat = 1')
B('25, {azk = .3, az = -8, mirror = true, max = 1.04, elev = 6}','25, {azk = .2, az = 6, mirror = true, max = 1.04, elev = 6}')
B('HT + V3(-.6, .35, .4), 12.5, {dur = 1.87, max = 1.5','HT + V3(.1, 1.0, .4), 20, {dur = 1.87, max = 1.2'); B('HT + V3(.3, .5, .4), 14.5, {max = 1.5}','HT + V3(.5, .9, .4), 19, {max = 1.2}')
B('V3(-.7, lerp(5.4, 4.2, sk), TZ2), lerp(23.5, 17, sk)','V3(lerp(-.7, -.4, sk), lerp(5.4, 3.0, sk), TZ2), lerp(23.5, 18.5, sk)')
B('V3(SP.X - .2, 2.2, SP.Z - 2.4), 8.6, {dur = 1.43, max = 1.7, azk = .5, elk = .8}','V3(SP.X - .2, 2.4, SP.Z - 1.6), 14.2, {yaw = 48, dur = 1.43, max = 1.3, azk = .3, elk = .6}')
B('0, z + 1 + 2.4 * (i % 3), s * -62','0, z + 1 + 2.4 * (i % 3), s * -42')
B('lerp(0, 4.15, j) + .7 * bump(j, 0, 1)','lerp(0, 3.3, j) + .5 * bump(j, 0, 1)'); i=b.index('D.prop("hiss"'); j=b.index('E.sofaCam(u)',i); b=b[:j]+'E.sofaCam(u, .9 * j)'+b[j+len('E.sofaCam(u)'):]
# walls between camera and room
C("local MAIN = {",'''local function hide() local C, p = fr.cam.C, fr.place[1] local L = {} local R = ({freezer = {-6.3, 6.3, -26, 46}, living = {-13, 13, -14, 7.5}, kitchen = {-9, 9, -12, 9}, bakery = {-12, 12, -12, 17}, barber = {-10, 9, -12, 11}, diner = {-12, 12, -12, 9}})[p] if R then if C.X < R[1] then L[#L + 1] = "E" end if C.X > R[2] then L[#L + 1] = "W" end if C.Z < R[3] then L[#L + 1] = "S" end if C.Z > R[4] then L[#L + 1] = "N" end end fr.place[4] = table.concat(L)
			if p == "street" then if abs(C.X) > 11.6 and not (C.Z < -104) then warn("CAMWALL", string.format("x %.1f z %.1f", C.X, C.Z)) end for _, q in {{9.3, 17.5}, {9.3, -43}, {-9.3, -18.3}, {-9.3, 26}, {-9.3, -48}, {-9.3, -78}, {9.3, -80}} do if math.sqrt((C.X - q[1]) ^ 2 + (C.Z - q[2]) ^ 2) < 1.5 then warn("CAMPOLE", "") end end end end
	local MAIN = {''')
C('warn("NOCAM", "") return end','warn("NOCAM", "") return end hide()')
open('Acts1.luau','w').write(a); open('Acts2.luau','w').write(b); open('Rec15.luau','w').write(r)
