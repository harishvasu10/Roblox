a=open('Acts1.luau').read(); b=open('Acts2.luau').read(); r=open('Rec15.luau').read()
def A(x,y,n=1):
    global a
    assert a.count(x)>=1,x; a=a.replace(x,y,n)
def B(x,y,n=1):
    global b
    assert b.count(x)>=1,x; b=b.replace(x,y,n)
A('local rest = V3(.2, 7.4, z + 5)','local rest = V3(4.9, 6.8, z + 5)'); A('or -3 - 3 * (i - 8)','or 3 * (i - 8)')
A('z0 + i * 3.1 - 16','z0 + i * 2.7 - 8.5'); A('math.min(d, 6.6 + 1.4 * r(i, 2)), 0, z0 - cos(an) * d * (cos(an) > 0 and 1 or 1.6)','math.min(d * 1.25, 9.4 + 1.2 * r(i, 2)), 0, z0 - cos(an) * d * (cos(an) > 0 and .5 or 1.6)')
A('V3(-.4, 2.5, ZD - .8), 17.5','V3(-.4, 2.0, ZD - .8), 18')
B('D.prop("lizard", CF(stn), {ice = 1})','D.prop("stone", CF(stn + V3(0, .78, 0))) D.prop("lizard", CF(stn + V3(0, 1.85, 0)), {ice = 1})')
B('V3(1.5, 4.0, bz - .6), 16.5','V3(1.0, 4.0, bz - .6), 17')
B('x = x + 6.5, z = z + 17 + 9 * go','x = x + 4.4, z = z + 17 + 9 * go')
B('yaw = lerp(180 + 13, 180 + 5, u)','yaw = lerp(180 + 30, 180 + 20, u)'); B('4.3, 6.4), 9.5','4.0, 6.4), 9.5')
B('V3(lerp(6.5, 1.0, ss(f, a, c(95) - 2))','V3(lerp(8.2, 1.0, ss(f, a, c(95) - 2))')
B('D.prop("can", CF(bd.X - 2.6, 3.72, bd.Z - 6.0)) D.prop("bin", CF(bd.X - 2.6, 0, bd.Z - 6.0))','D.prop("can", CF(9.6, 3.85, 4.8))')
B('V3(bd.X - lerp(5, 3.4, dv) - 1.2 * off','V3(bd.X - lerp(9, 3.4, ss(f, a, c(115) - 6)) - 1.2 * off')
B('A("Hero", BX - 4.0, 0, lerp(BZ - 17, BZ - 10.5, ss(f, a - 6, a + 14)), 190, f < a + 14 and','A("Hero", BX - 3.4, 0, lerp(BZ - 17, p.Z - 7.4, ss(f, a - 6, b - 6)), 190, f < b - 10 and'); B('A("Hero", BX - 3.8, 0, p.Z - 5.8','A("Hero", BX - 3.4, 0, p.Z - 7.4')
r=r.replace('fr.place[4] = table.concat(L)','fr.place[4] = table.concat(L) if p == "freezer" then for n, a in fr.act do local x = a.F.Torso.Position.X if (C.X < R[1] and x < -6.2) or (C.X > R[2] and x > 6.2) then fr.act[n] = nil end end end',1)
open('Acts1.luau','w').write(a); open('Acts2.luau','w').write(b); open('Rec15.luau','w').write(r)
