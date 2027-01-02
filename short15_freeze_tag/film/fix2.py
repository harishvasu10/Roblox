a=open('Acts1.luau').read(); b=open('Acts2.luau').read()
def A(x,y,n=1):
    global a
    assert a.count(x)>=1,x; a=a.replace(x,y,n)
def B(x,y,n=1):
    global b
    assert b.count(x)>=1,x; b=b.replace(x,y,n)
A('V3(lerp(-.6, 2.0, ss(t, .5, 1.3))','V3(lerp(-.6, 1.2, ss(t, .5, 1.3))'); A('A("Hero", -2.9 - .5 * ss','A("Hero", -2.5 - .3 * ss')
B('lerp(lerp(46, 26, w), 40, e2)','lerp(lerp(46, 27, w), 48, e2)')
B('R = {at = V3(-1.6, 3.7, z - 1.0), f = V3(.2, -.8, -.4), k = "hold"}, L = {at = V3(6.0, 3.7, z - 1.0), f = V3(-.2, -.8, -.4), k = "hold"}}','R = {at = hb * V3(-3.6, 3.7, -2.6), f = V3(0, -.8, -.2), k = "hold"}, L = {at = hb * V3(3.6, 3.7, -2.6), f = V3(0, -.8, -.2), k = "hold"}}')
B('RC(f, {x = 2.2, z = z + 2.0 * (1 - st * .5)','local hb = yawCF(2.2, 0, z + 2.0 * (1 - st * .5), lerp(150, 0, ss(f, bk - 6, bk + 3))) RC(f, {x = 2.2, z = z + 2.0 * (1 - st * .5)')
B('V3(bd.X - .9, 5.4, bd.Z - 3.4)','V3(bd.X - .8, 5.2, bd.Z - 4.9)'); B('V3(bd.X - .9, 5.4, bd.Z + 3.4)','V3(bd.X - .8, 5.2, bd.Z + 4.9)')
B('A("Hero", bd.X - 11.5, 0, bd.Z - 6.4, 160,','A("Hero", lerp(bd.X - 19, bd.X - 9.6, dv), 0, bd.Z + .4, lerp(-90, -14, ss(f, c(115) - 6, c(115) + 2)),')
B('A("Hero", BX - 5.6, 0,','A("Hero", BX - 4.0, 0,'); B('A("Hero", BX - 5.2, 0, p.Z - 6.4','A("Hero", BX - 3.8, 0, p.Z - 5.8')
B('SP.Z - 1.9)\n\tlocal function sitFeet','SP.Z - 2.25)\n\tlocal function sitFeet'); B('{yaw = 48, dur = 1.43','{yaw = 34, dur = 1.43')
# team: waits one behind the other outside, never in one spot
B('V3(15, 0, -.5):Lerp(V3(tx, 0, tz), k)','V3(15 + (i - 1) * 2.2 * (1 - k), 0, -.5):Lerp(V3(tx, 0, tz), k)')
B('local x = s * (1.1 + col * 1.0) if i == 11 then x = 0 end local z = pz - 3.7 - col * .95','local x = s * (1.1 + col * 1.05) if i == 11 then x = 0 end local z = pz - 3.7 - col * 1.25')
open('Acts1.luau','w').write(a); open('Acts2.luau','w').write(b)
for p in('Acts1.luau','Acts2.luau'):
    t=open(p).read(); t=t.replace('V3(.75, 6.55, 1.75)','V3(.5, 5.95, 1.7)'); open(p,'w').write(t)
