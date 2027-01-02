a=open('Acts1.luau').read(); b=open('Acts2.luau').read()
def A(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x); a=a.replace(x,y)
def B(x,y):
    global b
    assert b.count(x)==1,(b.count(x),x); b=b.replace(x,y)
A('A(n, x, 0, z + dz - 11 * ss(t, 1.3, 3.2)','if i ~= 10 then A(n, x, 0, z + dz - 11 * ss(t, 1.3, 3.2)') if 0 else None
import re
m=re.search(r'A\(n, x, 0, z \+ dz.*?\) end(?=\n)',a); assert m; a=a.replace(m.group(0),'if i ~= 10 then '+m.group(0)+' end',1)
# hook 2
A('for i, n in NB do local s = i % 2 == 0 and 1 or -1 A(n, s * (4.7 + 2.6 * r(i, 3)), 0, z0 + i * 2.7 - 8.5, r(i, 5) * 40 - 20, run(i * 1.9, 1, 12), PANIC[i % 6 + 1], {w = "ski", ice = 1}) end','for i, n in NB do local s = i % 2 == 0 and 1 or -1 if i > 2 then A(n, s * (4.7 + 2.6 * r(i, 3)), 0, z0 + i * 2.7 - 8.5, r(i, 5) * 40 - 20, run(i * 1.9, 1, 12), PANIC[i % 6 + 1], {w = "ski", ice = 1}) end end')
A('A("Hero", M.bus.x + 1.5, 0, M.bus.z + 3, -60, {off = V3(0, -1.1, 0), RL = {70, 0, 0}, LL = {-30, 0, 0}}, "scared")','A("Hero", -1.5, 0, z0 + 6.2, -24, {RA = {70, 0, 24}, LA = {70, 0, -24}, Torso = {-4 + 1.2 * shiver(f, 1), 0, 0}, RL = {6, 0, 0}, LL = {-6, 0, 0}, Head = {0, 34 * ss(t, 1.0, 1.4), 0}}, "scared")')
# hook 3
A('if i ~= 5 then A(n, sin(an) * math.min(d * 1.25, 9.4 + 1.2 * r(i, 2)), 0, z0 - cos(an) * d * (cos(an) > 0 and .5 or 1.6), math.deg(-an) ,','if i ~= 5 then local back = cos(an) <= 0 local s = sin(an) > 0 and 1 or -1 local px, pz = sin(an) * math.min(d * 1.25, 9.4 + 1.2 * r(i, 2)), z0 - cos(an) * d * 1.6 if not back then px, pz = sin(an) * 6.2 + s * 10.5 * t, z0 - cos(an) * 5 - .8 * t end A(n, px, 0, pz, back and math.deg(-an) or -s * 82,')
A('A("Hero", -4.4 - t * .9, 0, z0 - 5 - 9 * t, 18, run(t * 13, 1, 12), "nervgrin")','local hk = ss(t, 0, 1.2) A("Hero", lerp(-2.6, -3.7, hk), 0, lerp(z0 - 2.2, z0 - 5.4, hk), lerp(10, -26, ss(t, 1.0, 1.5)), t < 1.15 and run(t * 11, 1, 12) or {RA = {60, 0, 22}, LA = {60, 0, -22}, RL = {8, 0, 0}, LL = {-8, 0, 0}, Torso = {-5, 0, 0}, Head = {0, 46 * ss(t, 1.4, 1.7), 0}}, t < 1.4 and "nervgrin" or "scared")')
A('lerp(-.8, 1.6, ss(t, 1.3, 2)), 5.6, z0 + 1), 25','lerp(-.8, .3, ss(t, 1.3, 2)), 5.4, z0 + 1), 25')
A('V3(FX - 1.3, 5.0, GZ - .5), 9.5','V3(FX - 1.3, 4.72, GZ - .5), 9.8')
# 54
i=b.index('local st = a - 14 + i * 3.2'); j=b.index('local g = ss(f, c(95) - 2',i)
b=b[:i]+'local st = a - 16 + (4 - i) * 5 local dv = V3(tx - 16, 0, tz + .5) local k = i > 4 and 1 or clamp((f - st) * .75 / dv.Magnitude, 0, 1) k = k < 1 and k * (1.18 - .18 * k) or 1 local p = V3(16, 0, -.5) + dv * k '+b[j:]
B('V3(0, 5.5, pz - 1.5), 24, {max = 1.15, el = 5}','V3(0, 5.15, pz - 1.5), 24, {max = 1.15, el = 5}')
B('E.iceMom(f) local h = V3(x + .1, 4.55, z - 1.75)','local h = V3(x + .1, 4.55, z - 1.75)')
B('{max = 1.6, dur = 1.27, azk = .6, elk = .4}','{max = 1.35, dur = 1.27, azk = .6, elk = .4}')
B('{"Baker", 4.4, 24}, {"Wife", 6.4, 20}','{"Baker", 3.9, 24}, {"Wife", 5.6, 20}'); B('cam("fly_in_settle", u, V3(2.6, 4.9, GZ), 14.5','cam("fly_in_settle", u, V3(2.6, 4.7, GZ), 16.5')
open('Acts1.luau','w').write(a); open('Acts2.luau','w').write(b)
