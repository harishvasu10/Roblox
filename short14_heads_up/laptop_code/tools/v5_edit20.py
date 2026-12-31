"""the 25 % rule comes in slowly where his face enters the picture during a camera travel. One time only."""
T = "SHORT14_FOLDER\\tools\\"; p = T + "v5_wire1.py"; t = open(p, encoding="utf-8-sig").read()
def rep(a, b):
    global t; assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
rep("function K.line(n) if K.ghost", "local RAMP = {[51] = {.20, .80}, [59] = {.27, .97}, [81] = {.40, 1.10}, [87] = {.85, 1.38}} function K.line(n, tt) if K.ghost")
rep("* sm(big, .012, .02) if w <= 0", "* sm(big, .012, .02) local rp = RAMP[n] if rp then w = sm(tt or 9, rp[1], rp[2]) end if w <= 0")
rep("for _ = 1, 4 do a += math.atan((.5 - y) * 2 * t2) - want", "for _ = 1, 4 do if rp then y = math.clamp(y, -1.2, 1.8) end a += math.atan((.5 - y) * 2 * t2) - want")
rep("on = false f(...) K.line(n) end", "on = false f(...) K.line(n, (...)) end")
open(p, "w", encoding="utf-8", newline="").write(t)
q = T + "v5_jump.py"; t = open(q, encoding="utf-8").read(); rep('import sys, json\n', 'import sys, json, os\nFO = os.environ.get("FO", "frames_k2")\n'); rep('f"frames_k2/{n:04d}.jpg"', 'f"{FO}/{n:04d}.jpg"'); rep('print(out[:70])', 'print(out[:70]); FO != "frames_k2" and [print(CUT.index(a) + 1, [(int(q[0]), int(q[2]), int(q[3])) for q in S]) for (a, b), S in zip(J, D)]')
open(q, "w", encoding="utf-8", newline="").write(t); print("ok")
