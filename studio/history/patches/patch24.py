"""after the final video of 22 Dec: brighter dark-arena clips (107-112) and sunnier street clips (12-14, 22). Only these clips change."""
p = "C:/Users/Admin/Downloads/roblox_studio_sample/src/senslight.luau"; t = open(p, encoding="utf-8").read()
def rep(x, y):
    global t
    assert t.count(x) == 1, (t.count(x), x[:70]); t = t.replace(x, y)
rep("\nlocal function ss(a, b, x)", "\n-- extra exposure (in stops) for single clips\nSL.CLIP = {[12] = .7, [13] = .7, [14] = .7, [22] = .5, [107] = .8, [108] = .8, [109] = 1.1, [110] = .8, [111] = .8, [112] = .8}\nlocal function ss(a, b, x)")
rep("\tlocal p, F = SL.P[n], cf.LookVector local flat", "\tL.ExposureCompensation = SL.P[n].exp + ((SL.T[n] or {}).exp or 0) + (SL.CLIP[i] or 0)\n\tlocal p, F = SL.P[n], cf.LookVector local flat")
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
