def ed(p,L):
    t=open(p,encoding="utf-8").read()
    for a,b in L: assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
    open(p,"w",encoding="utf-8",newline="\n").write(t)
ed("../src/T12a.luau",[
 ('K.A(48, 4.8, 18, 7.0, 0), {sizeMul = .62}','K.A(48, 4.6, 17.6, 7.0, 180), {sizeMul = .62}'),
 ('CF(47, h.Y + 1.02, h.Z)','CF(47, h.Y + 1.95, h.Z)'),
 ('{c * CF(0, -1.55, 1.2) * ANG(0, -pi / 2, 0), {RA = {150 + 20 * sin(t * 12), 0, 20}, LA = {150 - 12 * sin(t * 10), 0, -20}, RL = {85}, LL = {85}, Head = {6, -14, 0}}','{c * CF(0, -.35, 1.25) * ANG(0, -pi / 2, 0), {RA = {150 + 20 * sin(t * 12), 0, 20}, LA = {150 - 12 * sin(t * 10), 0, -20}, Head = {6, -14, 0}}'),
 ('{c * CF(0, -1.55, -1.2) * ANG(0, -pi / 2, 0), {RA = {60, 0, 40}, LA = {150 + 20 * sin(t * 11), 0, -20}, RL = {85}, LL = {85}, Head = {4, 12, 0}}','{c * CF(0, -.35, -1.25) * ANG(0, -pi / 2, 0), {RA = {60, 0, 40}, LA = {150 + 20 * sin(t * 11), 0, -20}, Head = {4, 12, 0}}'),
 ('lerp(-1.5 + 3.4 * u, -5.0, g)','lerp(-1.5 + 5.0 * u, -5.0, g)'),
 ('sizeMul = lerp(.94, 1.04, g)','sizeMul = lerp(.88, 1.04, g)'),
])
ed("s12_rec.py",[('record(L, R + "look/f2", True, .4, .7, 3.5)','record(L, R + "look/f2", True, .6, .7, 3.5)')])
