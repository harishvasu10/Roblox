def ed(p, L):
    t = open(p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
# the men sit more upright, so the claws are in front of their chest and not at their face
ed("../src/Act12.luau", [
 ("local act = {Torso = {-21 - 3 * sin(now * 6.3) * eff, 0, -9 * q}, Head = {15, -20, 5 * sin(now * 5) * eff}, RL = {30, 0, 3}", "local act = {Torso = {-13 - 3 * sin(now * 6.3) * eff, 0, -9 * q}, Head = {12, -20, 5 * sin(now * 5) * eff}, RL = {18, 0, 3}"),
])
ed("../src/T12a.luau", [
 ("Torso = {-21, 0, 9 * -q}", "Torso = {-13, 0, 9 * -q}"),
 ("Torso = {-21 - 6 * snap(t, h1, h1 + .1), 0, -9 * q}", "Torso = {-13 - 6 * snap(t, h1, h1 + .1), 0, -9 * q}"),
 ("MA(lerp(-2.5, -3.6, u), lerp(1.4, 3.2, u), 11.4), nil, {sizeMul = lerp(.96, .76, u)", "MA(lerp(-2.3, -1.7, u), lerp(1.4, 2.6, u), 11.4), nil, {sizeMul = lerp(.94, .64, u)"),
])
print("ok")
