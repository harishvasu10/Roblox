def ed(p,L):
    t=open(p,encoding="utf-8").read()
    for a,b in L: assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
    open(p,"w",encoding="utf-8",newline="\n").write(t)
ed("../src/T12a.luau",[
 ('K.A(-7.6, 0, 17.5, 38, 0), {sizeMul = 1.0, el = 3, floor = .7})','K.A(-5.6, 0, 17.5, 38, 0), {sizeMul = lerp(.80, .60, snap(u, .1, .6)), look = lerp(0, .36, snap(u, .08, .55)), el = 3, floor = .7})'),
 ('\t\tfor i, q in {{-9.6, 33.6, C3(226, 64, 58)}, {-18.6, 34.4, C3(250, 200, 60)}} do K.bit(CF(q[1], .4, q[2]), V3(.9, .8, .9), q[3]) K.bit(CF(q[1], .86, q[2]), V3(1.0, .12, 1.0), q[3]:Lerp(C3(0, 0, 0), .15)) end K.cam(','\t\tK.cam('),
 ('lerp(-11.6, -6.3, e), lerp(13, .3, e)','lerp(-8.8, -6.3, e), lerp(12, .3, e)'),
 ('{az = 4, el = 2, sizeMul = .92, floor = 1}','{az = 4, el = 2, sizeMul = lerp(.74, .92, u), floor = 1}'),
 ('{K.at(6.6, .55, 9.9, -40)','{K.at(5.0, 0, 8.2, -60)'),
 ('{az = -10 * (1 - e) - 4, el = 1, sizeMul = .84}','{az = -10 * (1 - e) - 4, el = 3, sizeMul = .78, py = .04}'),
 ('{az = -22, el = 1, sizeMul = .74}','{az = 4, el = 3, sizeMul = .74}'),
 (', {K.at(9, 0, 1, 170), K.VACT.point(t, 1), t, "worried"}} K.crowd(l)','} K.crowd(l)'),
 ('K.cam(MA(lerp(-1.2, -5.2, g), .8, lerp(11, 10.4, g)), nil, {sizeMul = lerp(1.06, 1.1, g)','K.cam(MA(lerp(-1.5 + 3.4 * u, -5.0, g), .8, lerp(11, 10.4, g)), nil, {sizeMul = lerp(.94, 1.04, g)'),
])
ed("../src/World12.luau",[
 (' P(V3(1.0, 1.0, .1), CF(x + 1.35, 8.3, 11.68), W) end for _, x in {16',' end for _, x in {16'),
 ('for _, s in {-1, 1} do end end for i = -5, 5 do local x = i * 11 P(V3(3.2','for _, s in {-1, 1} do end end for i = 0, 11 do local a = sin(i * 12.9898) * 43758.5453 % 1 local x, h = -66 + i * 12, 17 + a * 6 for k = 0, 7 do local f = (k + .5) / 8 P(V3(12.02, .13, .30), CF(x, h + 6 * f, 26 + 6 * f - .04) * ANG(rad(-45), 0, 0), dk(C3(184 + 20 * a, 84, 70), .16)) end end for i = -5, 5 do local x = i * 11 for k = 0, 7 do local f = (k + .5) / 8 P(V3(11.42, .13, .26), CF(x, 14.85 + 5.5 * f, 10.8 + 4.2 * f - .04) * ANG(rad(-52), 0, 0), C3(168, 74, 58)) end P(V3(3.2'),
])
