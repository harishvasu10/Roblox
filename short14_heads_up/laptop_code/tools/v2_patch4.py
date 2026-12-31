def ed(p,L):
    t=open(p,encoding="utf-8").read()
    for a,b in L: assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
    open(p,"w",encoding="utf-8",newline="\n").write(t)
ed("../src/Act12.luau",[('{-le + 4 + 2 * sin(now * 2), 24,','{-le + 4 + 2 * sin(now * 2), 33,')])
ed("../src/T12a.luau",[
 ('MA(lerp(-1.6, -2.8, u), lerp(1.4, 2.6, u), 11.4)','MA(lerp(-2.5, -3.6, u), lerp(1.4, 3.2, u), 11.4)'),
 ('el = 2 + 17 * snap(t, .5, 1.25), py = .05','el = 2 + 11 * snap(t, .5, 1.25), az = -13 * snap(t, .5, 1.25), py = .05'),
 ('sizeMul = .82, el = 16, py = .05}','sizeMul = .82, el = 12, az = -8, py = .05}'),
])
ed("../src/World12.luau",[
 ('P(V3(.62, .03, 1.1), CF(26 - i','El(V3(.62, .05, 1.2), CF(26 - i'),('* ANG(0, rad(90), 0), C3(224, 200, 150), nil, {CastShadow = false}) P(V3(.62, .03, 1.1), CF(3','* ANG(0, rad(90), 0), C3(226, 203, 154)) El(V3(.62, .05, 1.2), CF(3'),
 ('-24 + i * 1.3), C3(224, 200, 150), nil, {CastShadow = false}) end for i = 0, 7','-24 + i * 1.3), C3(226, 203, 154)) end for i = 0, 7'),
 ('\t\t-- footprints','\t\t-- in front of the table, near the lens\n\t\tfor i, q in {{3.6, -7.0, .35, TEA}, {-6.0, -8.4, -.5, C3(244, 120, 90)}} do for k = -3, 3 do P(V3(3.4, .06, .9), CF(q[1], .035, q[2]) * ANG(0, q[3], 0) * CF(0, 0, k * .9), k % 2 == 0 and q[4] or W) end end bucket(-1.8, -7.4, RED, 2) castle(-1.2, -10.4, .62) El(V3(.9, .5, .34), CF(4.0, .32, -8.4) * ANG(0, .5, 0), YEL) shell(1.0, -6.4, PNK, .6) shell(-3.2, -6.0, C3(250, 190, 130), 2) shell(.4, -9.4, W, 1)\n\t\t-- footprints'),
])
