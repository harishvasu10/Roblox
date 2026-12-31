"""Run once. The camera is turned 90 degrees (the film is recorded lying): the 25 % rule must work in the upright picture. Clip 8: he starts deeper in the sea, children in the picture who run away."""
R = r"SHORT14_FOLDER" + "\\"
def ed(p, L):
    t = open(R + p, encoding="utf-8").read()
    for a, b, *n in L: assert t.count(a) == (n[0] if n else 1), (p, a[:90], t.count(a)); t = t.replace(a, b)
    return p, t
OUT = [ed("src\\Film12.luau", [("local c = ST.cf local v = c:PointToObjectSpace(e)", "local c = ST.cf * ANG(0, 0, -pi / 2) local v = c:PointToObjectSpace(e)"),
    ("ST.cf = c * CF(0, 0, dep *", "ST.cf = c * ANG(0, 0, pi / 2) * CF(0, 0, dep *"), ("ST.cf = c * ANG((now - want) * w, 0, 0)", "ST.cf = c * ANG((want - now) * w, 0, 0) * ANG(0, 0, pi / 2)"),
    ("local v = ST.cf:PointToObjectSpace((f.eyeR", "local v = (ST.cf * ANG(0, 0, -pi / 2)):PointToObjectSpace((f.eyeR"), (".5 + v.Y / v.Z / t2 / 2", ".5 + v.Y / v.Z / t2 / 2", 2)]),
  ed("src\\T12a.luau", [("lerp(48.5, 36.5, e)", "lerp(52, 38, e)"), ("lerp(44, 37, u)", "lerp(44, 38, u)"),
    ("{{-1.6, 30.6}, {-29.6, 30}, {-25.4, 27.4}, {-32.0, 26.0}, {-4.4, 26.2}, {2.6, 27.4}, {-35, 30.4}, {5.4, 31}}", "{{-9.4, 29.4}, {-18.8, 27.4}, {-20.8, 25.2}, {-17.6, 23.4}, {-7.2, 27.6}, {-10.2, 25.4}, {-22.6, 28.0}, {-5.0, 30.4}}")])]
for p, t in OUT: open(R + p, "w", encoding="utf-8", newline="\n").write(t)
print("ok")
