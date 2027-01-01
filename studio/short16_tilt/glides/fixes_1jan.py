B='/tmp/pv/new/TiltClipsB.luau.txt'; s=open(B).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# 57 the boy already waits at the gate
r('if f >= F[57] then U.gate(ss(F[57] - 6, F[57] + 4, f)) stand("Hero", -16.1, z + 2.6, -80, {Torso = {-30, 0, 0}, Head = {8, 0, 0}, R = {W(-14.75 - .8 * (1 - re), 4.05, z + 1.8), T.R():VectorToWorldSpace(V3(1, 0, -.2)), T.R().UpVector, "flat"}, LA = {-40, 0, -20}}, "smile", 0) end',
  'U.gate(1) do local zh = 196 + 13 + 3.2 + 2.6 local wv = 1 - re stand("Hero", -16.1, zh, -80 - 40 * wv, {Torso = {-30, 0, 0}, Head = {8, 0, 0}, R = {W(-14.75 - .8 * wv, 4.05 + 1.2 * wv, zh - .8 - .6 * wv), T.R():VectorToWorldSpace(V3(1, .8 * wv, -.2)), T.R().UpVector, "flat", soft = true}, LA = {-40, 0, -20}}, "smile", 0) end')
# 69-72 one camera on our boy; the pizza box falls on his face
r('{{F[69], 126, A.lin}, {F[70], 105, A.lin}, {F[71], 76, A.lin}}','{{F[69], 128, A.lin}, {F[70], 101, A.lin}, {F[71], 70, A.lin}}')
r('local bx = ss(F[70] + 12, F[70] + 17, f) local x = 12.8','local bx = 0 local x = 12.8')
r('if f >= F[70] + 6 then local h = Fr.Head TH.box(','if bx > 0 then local h = Fr.Head TH.box(')
i=s.index('if f < F[72] then local z = 310.9'); j=s.index('		else local k = lin(F[72], F[73], f) local z = 74 - 12 * k')
s=s[:i]+'do\n'+s[j+len('		else '):] if False else s[:i]+'do '+s[j+len('		else '):]
r('local k = lin(F[72], F[73], f) local z = 74 - 12 * k local off = ss(F[72] + 7, F[72] + 18, f)','local z = key(f, {{F[71], 70, A.lin}, {F[72], 63, A.lin}, {F[73], 54, A.lin}}) local bx = ss(F[71] + 1, F[71] + 7, f) local hx = 12.8 - 3.8 * ss(F[71], F[72] + 4, f) local off = ss(F[72] + 9, F[72] + 20, f)')
r('local Fr0 = T.R() * CF(12.6, 1, z) local Fr = down("Hero", 8.6, z, q, "annoyed") local h = Fr.Head local bp = (h * V3(0, 0, -.95)):Lerp(','local Fr = down("Hero", hx - .4, z, q, "annoyed") local h = Fr.Head local bp = (W(hx + 3, 11, z - 5):Lerp(h * V3(0, 0, -.95), bx)):Lerp(')
r('q.R = {h * V3(.9, -.2, -1.0), h:VectorToWorldSpace(V3(-.3, .8, 0)), h.UpVector, "flat", soft = true}','q.R = {W(hx + 1.4, .9, z - 1.2):Lerp(h * V3(.9, -.2, -1.0), bx), h:VectorToWorldSpace(V3(-.3, .8, 0)), h.UpVector, "flat", soft = true}')
r('down("Hero", 9.0, z, q, off > .3 and "annoyed" or "eyes_shut")','down("Hero", hx, z, q, off > .3 and "annoyed" or bx > .8 and "eyes_shut" or "startled")')
r('up("Lily", 12.6, z - 9.2, {Head = {46, 0, 0}, RA = {150, 0, 30}, LA','up("Lily", 11.4, z - 10.2 + 3.2 * ss(F[72], F[73], f), {Head = {46, 0, 0}, RA = {150, 0, 30}, LA')
r('view(k, -1, {c = W(9, 1.6, z - 1), h = 6.6, yaw = -20}, nil, {peak = .41, el = 8, azm = .60, xmin = -26, xmax = 12}) end end)','view(lin(F[71], F[73], f), -1, {c = W(hx, 1.6, z - .6), h = 7.4, yaw = -60}, {c = W(hx, 1.6, z - .6), h = 7.4, yaw = -24}, {peak = .42, el = 13, xmin = -26, xmax = 12}) end end)')
# 73 he really holds her hand
r('1.9 - .1 * math.min(1, 3 * q), 46 - 12 * q - 60 * q * q)','1.9 - .1 * math.min(1, 3 * q), 38 - 12 * q - 60 * q * q)')
r('local k = lin(a, F[74], f) local z = 62 - 20 * k local zl = z - 7.4 + 1.2 * ss(a + 6, a, f) local q = A.kick(t, 1) q.RA = {120, 0, 40} q.Head = {44, 0, 0} local c = ss(a + 4, a + 12, f) local J = W(12.2, 1.4, z - 4.9)','local k = lin(a, F[74], f) local z = 54 - 21 * k local c = ss(a + 3, a + 14, f) local hx = 9 + 3.2 * ss(a, a + 20, f) local zl = z - 7.0 + 7.2 * ss(a, a + 14, f) local lx = 11.4 + (hx - 2.5 - 11.4) * ss(a, a + 14, f) local q = A.kick(t, 1) q.RA = {120, 0, 40} q.Head = {44, 0, 0} local J = W(hx - 1.4, 1.0, z - .1)')
r('q.L = {J + (W(0, 2.5, 2) - W(0, 0, 0)) * (1 - c), ','q.L = {J + (W(0, 1.2, .4) - W(0, 0, 0)) * (1 - c), ')
r('down("Hero", 12.35, z, q, "straining") up("Lily", 12.6, z - 9.2, {','down("Hero", hx, z, q, "straining") up("Lily", lx, zl, {')
r('J + (W(0, .1, .5) - W(0, 0, 0)), J + (W(0, .1, -.6) - W(0, 0, 0)), 6, .25, 2)','J + (W(0, .1, .25) - W(0, 0, 0)), J + (W(0, .1, -.25) - W(0, 0, 0)), 6, .16, 2)')
r('view(u, -1, {c = W(12.4, 1.6, z - 4.6), h = 9.6}','view(u, -1, {c = W(hx - 1, 1.6, z + .4), h = 9.6}')
# 74 left hand on the lamp post, right hand holds Lily
r('local g2 = W(LX - .5, 2.2, 33.2) local d = RT(LX - 1.2 + sw * .4, 1.6, 27.4, 180 + 6 * sw)','local g2 = W(LX - .55, 1.9, 33.2) local d = RT(LX - 2.2 + sw * .15, 1.35, 33.3, 180 + 3 * sw)')
r('local J = W(LX - 3.6 + sw, 1.8, 24.4)','local J = W(LX - 4.0 + sw * .3, 1.5, 29.5)')
r('A.belly("Hero", d, {R = {g2, T.R():VectorToWorldSpace(V3(.3, .2, 1)), up_, "flat", soft = true}, L = {J, -fw, up_, "flat", soft = true}','A.belly("Hero", d, {L = {g2, T.R():VectorToWorldSpace(V3(.3, .1, 1)), up_, "flat", soft = true}, R = {J, -fw, up_, "flat", soft = true}')
r('up("Lily", LX - 3.9 + sw * 1.5, 19.4, {R = {J + (W(0, 0, -.2) - W(0, 0, 0)), fw, up_, "fist", soft = true}, LA = {120 + 20 * sin(t * 9), 0, -40}','up("Lily", LX - 5.1 + sw * .6, 29.7, {L = {J + (W(0, 0, -.12) - W(0, 0, 0)), fw, up_, "fist", soft = true}, RA = {120 + 20 * sin(t * 9), 0, 40}')
r('"panic_yell", 5 * sw, 1.0) A.sticky(J + (W(0, .1, .6) - W(0, 0, 0)), J + (W(0, .1, -.6) - W(0, 0, 0)), 6, .25, 3)','"panic_yell", 3 * sw, .55) A.sticky(J + (W(0, .1, .25) - W(0, 0, 0)), J + (W(0, .1, -.25) - W(0, 0, 0)), 6, .16, 3)')
r('view(u, -1, {c = W(LX - 2, 1.6, 23.5), h = 11, yaw = 34}','view(u, -1, {c = W(LX - 3, 1.6, 30), h = 10, yaw = 24}')
# chain: he holds the post with the hand next to it, everybody one step higher
r('local gx = LX - 1.0 local sw = .25 * sin(t * 2.2) local zc = 27.6','local gx = LX - 2.1 local sw = .25 * sin(t * 2.2) local zc = U.ZC')
r('local d = T.R() * CF(gx, 2.2, zc) * ANG(rad(-6), rad(180), 0) local Fh = A.belly("Hero", d, {R = {g, T.R():VectorToWorldSpace(V3(.2, .2, 1)), T.R().UpVector, "flat", soft = true}, LA = {150, 0, -20}','local d = T.R() * CF(gx, 2.0, zc) * ANG(rad(-6), rad(180), 0) local Fh = A.belly("Hero", d, {L = {g, T.R():VectorToWorldSpace(V3(.35, .1, 1)), T.R().UpVector, "flat", soft = true}, RA = {150, 0, 20}')
r('	U.chain = function(f, t, n, le, o)','	U.ZC = 33.0 U.chain = function(f, t, n, le, o)')
# 79 the firemen slide down and grab his legs
r('local rt = T.R() * CF(x, y, z) * ANG(rad(-bend)','local dn = i == 1 and o.slide or 1 local lift = 17 * (1 - ss(0, .75, dn)) - 1.0 * ss(.55, .75, dn) * (1 - ss(.8, 1, dn)) local ox = -5.2 * (1 - ss(.72, .95, dn)) local gr = ss(.82, 1, dn) local rt = T.R() * CF(x + ox, y, z + lift) * ANG(rad(-bend)')
r('local Fr = A.belly(nm, rt, {R = {tL - sd, fw, up_, "fist", soft = true}, L = {tR + sd, fw, up_, "fist", soft = true}','local free = rt * V3(0, 1.2, -1.2) local Fr = A.belly(nm, rt, {R = {(free - T.R().RightVector * .9):Lerp(tL - sd, gr), fw, up_, "fist", soft = true}, L = {(free + T.R().RightVector * .9):Lerp(tR + sd, gr), fw, up_, "fist", soft = true}')
r('{face = f < F[80] and "surprised" or "straining"}) soft("h", W(14, 3, 25)','{slide = lin(F[79] + 1, F[79] + 27, f), face = f < F[79] + 22 and "straining" or f < F[80] and "surprised" or "straining"}) soft("h", W(13, 3, 30)')
r('view(u, -1, {c = W(15, 2.2, 26.4), h = 9.4}, {c = W(15, 2.2, 14), h = 19}','view(u, -1, {c = W(13, 2.2, 30), h = 12}, {c = W(13.6, 2.2, 19), h = 20}')
open(B,'w').write(s)
C='/tmp/pv/new/TiltClipsC.luau.txt'; s=open(C).read()
r('U.chain(f, t, 4, 17, {face = "startled"}) U.bent(17) for i = 1, 3 do T.screw(6, i, CF(0, -80, 0)) end local gx = LX - 1.0','local le = 17 + 13 * ss(a + 12, F[92], f) + .8 * sin(f * 1.9) * ss(a + 10, a + 14, f) U.chain(f, t, 4, le, {face = "startled"}) U.bent(le) for i = 1, 3 do T.screw(6, i, CF(0, -80, 0)) end U.clods(f, a + 13) U.clods(f, a + 32) local gx = LX - 2.1')
r('local q = {R = {T.R() * CF(LX, .67, 33.6) * ANG(rad(-17), 0, 0) * V3(-.46, 1.7, -.2), dir(.2, .2, 1), dir(0, 1, 0), "flat", soft = true}, Head = {20 - 26 * k, 16 + 34 * k, 0}','local q = {L = {T.R() * CF(LX, .67, 33.6) * ANG(rad(-le), 0, 0) * V3(-.46, 1.7, -.2), dir(.35, .1, 1), dir(0, 1, 0), "flat", soft = true}, Head = {20 - 16 * k, 10 + 14 * k, 0}')
r('if Fh then q.L = {Fh.Head * V3(-.55, -.25, -1.75), Fh.Head:VectorToWorldSpace(V3(.05, 1, -.1)), Fh.Head:VectorToWorldSpace(V3(-1, 0, 0)), "flat", soft = true} else q.LA = {150, 0, -20} end','if Fh then q.R = {Fh.Head * V3(1.0, -.25, -1.6), Fh.Head:VectorToWorldSpace(V3(-.05, 1, -.1)), Fh.Head:VectorToWorldSpace(V3(1, 0, 0)), "flat", soft = true} else q.RA = {150, 0, 20} end')
r('Fh = A.belly("Hero", T.R() * CF(gx, 2.6, 27.6) * ANG(rad(-6), rad(150), rad(-24)), q, k > .7 and "proud_grin" or "curious")','Fh = A.belly("Hero", T.R() * CF(gx, 2.0, U.ZC) * ANG(rad(-6), rad(180), 0), q, k > .7 and "startled" or "curious")')
r('back(Fh, "curious") A.jam("Hero", "L")','back(Fh, "scared") A.jam("Hero", "R")')
r('U.chain(f, t, 4, 17 + 46 * k, {face = "startled", lf = "panic_yell"})','U.chain(f, t, 4, 30 + 40 * k, {face = "startled", lf = "panic_yell"})')
r('	street(57, 55,','	U.clods = function(f, a) for i = 1, 9 do local q = (f - a - i % 3) / 30 if q > 0 and q < .7 then A.blob("clod", CF(W(LX + 1.1 * cos(i * 2), 1.0, 33.6 + 1.1 * sin(i * 2)) + V3(2 * cos(i) * q, 5 * q - 16 * q * q, 3 * sin(i) * q)) * ANG(i + 5 * q, i * 2, i * 3), V3(.3, .24, .28)).Color = C3(150, 140, 128) end end end\n	street(57, 55,')
r('view(u, -1, {c = W(LX - 1, 2.4, 29.5), h = 11}, nil, {peak = .45, smin = 0.26','view(u, -1, {c = W(LX - 2.4, 2.4, 32), h = 12}, nil, {peak = .45, smin = 0.26')
# 132 people step aside for Lily
r('local b = clamp(1 - abs(zz - z) / 3, 0, 1) A.pose(n, RT((i % 2 - .5) * .9 + .5 * b, .09,','local b = clamp(1 - abs(zz - z) / 3, 0, 1) local w = ss(0, 1, 1.7 - abs(zz - z) / 3.2) A.pose(n, RT((i % 2 - .5) * .9 + 1.9 * w, .09,')
open(C,'w').write(s)
S='/tmp/pv/new/TiltStage.luau.txt'; s=open(S).read()
import re
i=s.index('E.CARRY = {'); j=s.index('}',i); s=s[:i]+'E.CARRY = {[2122] = 8, [2393] = 6, [2445] = 8, [2482] = 12, [2530] = 14, [3157] = 6, [3205] = 6, [3382] = 6, [4164] = 8, [4308] = 8'+s[j:]
open(S,'w').write(s)
