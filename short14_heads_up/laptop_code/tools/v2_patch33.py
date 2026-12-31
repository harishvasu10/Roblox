"""Run once, only when nothing is being filmed. Clip 8: things on the sand and children at the sides; clip 80: his face behind the boy; clips 119-120: people on the sand; clip 36 further back; his feet away from the table legs.
Afterwards the pictures of these takes are filmed again: see TAKES at the end (the old ones are moved to frames_k2_old, nothing is deleted)."""
import os, json, sys
R = r"SHORT14_FOLDER" + "\\"
def ed(p, L):
    t = open(R + p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (p, a[:80], t.count(a)); t = t.replace(a, b)
    return p, t
SAND = """	local SD, SD2 = C3(236, 208, 150), C3(222, 190, 130) local function castle() local l = {{"part", V3(1.9, .8, 1.9), CF(0, .4, 0), SD}, {"cyl", V3(.42, 1.5, 0), CF(0, 1.1, 0), SD2}} for i = 0, 3 do l[#l + 1] = {"cyl", V3(.36, 1.3, 0), CF((i % 2 * 2 - 1) * .9, .65, (i // 2 * 2 - 1) * .9), SD2} end return K.thing(l) end
	local function towel(a) local l = {} for i = 0, 5 do l[#l + 1] = {"part", V3(.62, .05, 2.0), CF(-1.55 + i * .62, .04, 0), i % 2 == 0 and a or C3(252, 250, 244)} end return K.thing(l) end
	local BEACH8 = {{castle(), -9.8, 25.4, 20}, {castle(), -5.2, 27.4, 50}, {castle(), -11.8, 29.0, 8}, {towel(C3(60, 200, 196)), -5.2, 23.4, 24}, {towel(C3(240, 110, 90)), -9.6, 22.6, -30}, {towel(C3(250, 200, 70)), -4.0, 30.4, -16}, {K.thing{{"cyl", V3(.42, .8, 0), CF(0, .4, 0), C3(226, 58, 50)}}, -7.4, 25.6, 0}, {K.thing{{"cyl", V3(.42, .8, 0), CF(0, .4, 0), C3(70, 150, 236)}}, -8.8, 28.4, 0}}
	S[6] = function(t, u) for _, q in BEACH8 do K.put(q[1], K.at(q[2], 0, q[3], q[4]), .9) end """
OUT = [ed("src\\T12a.luau", [("	S[6] = function(t, u) ", SAND), ("{{-8.9, 31.6}, {-18.9, 30.8}, {-7.0, 33.2}, {-21.0, 32.0}}", "{{-5.0, 31.0}, {-13.4, 31.2}, {-4.0, 33.8}, {-15.0, 33.6}}"), ("local left = q[1] > -14", "local left = q[1] > -9"), ("local st = .22 + i * .09", "local st = .42 + i * .15"),
    ("o.FR = {at = V3(-4.9, 0, 1.9)", "o.FR = {at = V3(-6.1, 0, 2.2)"), ("o.FL = {at = V3(-5.4, 0, -1.2)", "o.FL = {at = V3(-6.5, 0, -1.6)")]),
  ed("src\\Film12.luau", [("if o.sit then q.hip = o.hip or 1.15", "if o.sit then local rc = o.reach or s < 1.35 and 1.9 or 3.3 q.hip = o.hip or 1.15"), ("V3(1.7 * s * Z, 0, -(o.reach or 3.3) * s * Z)", "V3(1.7 * s * Z, 0, -rc * s * Z)"), ("V3(-1.7 * s * Z, 0, -(o.reach or 3.3) * s * Z)", "V3(-1.7 * s * Z, 0, -rc * s * Z)")]),
  ed("src\\T12b.luau", [("K.cam(K.A(.9, 4.3, 0, 4.4, 0), nil, {floor = 4.5, sizeMul = .62, el = 5}) end", "K.cam(K.A(.5, 3.4, 0, 9, -58), nil, {floor = 4.9, sizeMul = .55, el = 3, azm = .4}) end"),
    ("K.cam(K.A(-3.0, 0, 6.6, 5.6, 8), nil, {sizeMul = .74}) end", "K.cam(K.A(-3.0, 0, 6.6, 5.6, 8), nil, {sizeMul = .59}) end"),
    ('sat() K.whoAt("Hero", TI, CF(HP) * ANG(0, rad(90), 0), {Head = {40, 0, 0}, RA = {60, 0, 0}}, "startled")', 'sat() K.people{mood = "fear", faces = {"scared", "startled"}} K.whoAt("Hero", TI, CF(HP) * ANG(0, rad(90), 0), {Head = {40, 0, 0}, RA = {60, 0, 0}}, "startled")')])]
for p, t in OUT: open(R + p, "w", encoding="utf-8", newline="\n").write(t)
print("ok: src changed. Look at pictures first, then: python v2_again.py 6 7 12 26 37 40 55 84")
