"""Run once. Second round: 48 camera inside the pipe looking down at his small eyes; 35/62/152 Mom on the floor, hall behind the door; 144 floor goes on."""
R = r"SHORT14_FOLDER\src" + "\\"
def rep(f, L):
    t = open(R + f, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (f, a[:80], t.count(a)); t = t.replace(a, b)
    open(R + f, "w", encoding="utf-8", newline="\n").write(t)
rep("T12b.luau", [
    ("fill = .8, fcol = C3(130, 170, 255)}) return end", "fill = .8, fcol = C3(130, 170, 255)}) ST.cf = CFrame.lookAt(V3(0, lerp(-3, -9, t / t1), -.4), V3(0, -22.6, -2.6), V3(0, 0, 1)) * ANG(0, 0, pi / 2) return end"),
    ("K.now, 40) kwall() askcam(2) end", "K.now, 40) kwall() askcam(6) end"),
    ("local mwall = K.thing{", 'local mwall = K.thing{{"part", V3(20, 14, .5), CF(-23, 7, 19), C3(226, 150, 110)}, {"part", V3(.5, 14, 9), CF(-17.4, 7, 15), C3(226, 150, 110)}, '),
    ("S[99] = function(t, u, D, c, x) old(143, t, u, D, c, x)", 'local rfloor = K.thing{{"part", V3(90, .2, 90), CF(0, -.3, -20), C3(112, 76, 54), Enum.Material.WoodPlanks}}\n\tS[99] = function(t, u, D, c, x) old(143, t, u, D, c, x) K.put(rfloor, CF())')])
rep("S12a.luau", [("{Torso = {-12 * b, 0, 0}, Head = {4, 3 * sin(t * 3), 4 * sin(t * 2)},", "{off = V3(0, -.30, 0), Torso = {-12 * b, 0, 0}, Head = {4, 3 * sin(t * 3), 4 * sin(t * 2)},")]); print("ok")
