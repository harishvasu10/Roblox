"""third look, second try. One time only."""
T = "SHORT14_FOLDER\\tools\\"
def rd(n): return open(T + n, encoding="utf-8-sig").read()
def wr(n, t): open(T + n, "w", encoding="utf-8", newline="").write(t)
def rep(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:90]); return t.replace(a, b)
t = rd("v5_shots6.lua.txt")
t = rep(t, "{more = .30 * snap(t, 1.28, 1.46), ", "{")
t = rep(t, "to = V3(2.5, lerp(35, 14, f), 10)", "to = V3(3.0, lerp(31, 13, f), 7)")
t = rep(t, "K.free(V3(7, 5.7, -20), V3(6.6, 5.6, -18.4), V3(-14, 24, 30), V3(-14, 24, 30), {fov = 66, px = .34, drift = .012})", "K.free(V3(2.4, 5.4, -18.5), V3(2.3, 5.3, -17), V3(-10.5, 24, 30), V3(-10.5, 24, 30), {fov = 68, drift = .012})")
t = rep(t, "local p = PB:Lerp(mo - V3(0, .10, .10), e) tiny5(p, 1 - .18 * e,", "local on = (K.dogHead * V3(0, -1.12, -1.42)):Lerp(mo, .55 * snap(t, 1.20, 1.30)) local p = PB:Lerp(on, e) tiny5(p, 1 - .10 * e,")
t = rep(t, "lerp(.62, -.30, v), lerp(-1.78, -2.04, v)", "lerp(.95, .18, v), lerp(-1.62, -1.72, v)")
wr("v5_shots6.lua.txt", t)
f = rd("v5_fix.py").rstrip() + '''
    # 139: both of them inside the picture
    e("T12b", "local b = lerp(.24, .40, w)", "local b = .42")
    e("T12b", "lerp(6.8, 14, w), -70), nil, {sizeMul = .78, floor = .8})", "lerp(8.4, 14, w), -70), nil, {sizeMul = .70, floor = .8})")
'''; wr("v5_fix.py", f + "\n"); print("texts written")
