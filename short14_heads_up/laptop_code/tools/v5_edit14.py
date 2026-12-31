T = "SHORT14_FOLDER\\tools\\"
def ed(f, L):
    t = open(T + f, encoding="utf-8-sig").read()
    for a, b in L: assert t.count(a) == 1, (f, t.count(a), a[:70]); t = t.replace(a, b)
    open(T + f, "w", encoding="utf-8", newline="").write(t); print(f, len(L))
ed("v5_shots1.lua.txt", [("K.match{k = lerp(1, .93, g), s = lerp(1.21, 1.42, g), q = q,", "K.match{roll = true, k = lerp(1, .93, g), s = lerp(1.21, 1.42, g), q = q,"), ("act = {Torso = {-13 + 20 * q, 0, 4 * q}}", "act = {Torso = {-13 + 4 * q, 0, 4 * q}}")])
ed("v5_shots6.lua.txt", [("K.match{k = k, s = s,", "K.match{roll = true, k = k, s = s,"), ("{-7.6, 2.0}, {-.4, 2.0}, {-5.9, 4.4}, {-2.1, 4.4}", "{-8.3, 1.5}, {.3, 1.5}, {-6.2, 5.0}, {-1.8, 5.0}")])
f = T + "v5_fix.py"; t = open(f, encoding="utf-8-sig").read().rstrip() + '''
    # the loser's arm goes down sideways on the stone, never over the body of the winner (clips 4, 58, 59)
    e("Act12", "local win = math.max(0, q)", "local win = o.roll and 0 or math.max(0, q)")
    e("Act12", "local ph = math.min(0, q) * pm", "local ph = (o.roll and q or math.min(0, q)) * pm")
    e("T12b", "V3(ox, 0, oz), v) + V3(0, 5 * sin(v * pi), 0)", "V3(ox, 0, oz), v) + V3(0, (n == 'Baker' and 9 or 5) * sin(v * pi), 0)")
'''; open(f, "w", encoding="utf-8", newline="").write(t)
