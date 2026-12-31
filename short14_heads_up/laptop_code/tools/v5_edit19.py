"""third look, third try. One time only."""
T = "SHORT14_FOLDER\\tools\\"
def rd(n): return open(T + n, encoding="utf-8-sig").read()
def wr(n, t): open(T + n, "w", encoding="utf-8", newline="").write(t)
def rep(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:90]); return t.replace(a, b)
t = rd("v5_shots6.lua.txt")
t = rep(t, "K.free(V3(2.4, 5.4, -18.5), V3(2.3, 5.3, -17), V3(-10.5, 24, 30), V3(-10.5, 24, 30), {fov = 68, drift = .012})", "K.free(V3(2.6, 6.5, -14.5), V3(2.5, 6.4, -13.2), V3(-10.5, 24, 34), V3(-10.5, 24, 34), {fov = 68, drift = .012})")
t = rep(t, "local on = (K.dogHead * V3(0, -1.12, -1.42)):Lerp(mo, .55 * snap(t, 1.20, 1.30))", "local on = KT.P5tongue and V3() or (K.dogHead * V3(.03, -.30, -2.30) + V3(0, -.72 + .16 * snap(t, 1.18, 1.30), 0))")
t = t.replace("KT.P5tongue and V3() or ", "")
t = rep(t, "lerp(.95, .18, v), lerp(-1.62, -1.72, v)", "lerp(1.02, .34, v), lerp(-1.80, -2.0, v)")
wr("v5_shots6.lua.txt", t)
f = rd("v5_fix.py")
f = rep(f, '"local b = .42")', '"local b = lerp(.29, .40, w)")'); f = rep(f, "{sizeMul = .70, floor = .8}", "{sizeMul = lerp(.60, .78, w), floor = .8}")
wr("v5_fix.py", f); print("texts written")
