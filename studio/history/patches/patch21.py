P = "C:/Users/Admin/Downloads/roblox_studio_sample/src/film2.luau"; t = open(P, encoding="utf-8").read(); x = "if t >= 950 then pose("
assert t.count(x) == 1
t = t.replace(x, 'if t >= 960 then if t >= 980 then light("dusk") place(TV, CF(0, -300, -64)) fly(0, {T = V3(-50, 14, 6), H = 46, y = 74, p = 6, f = .5, v = 46}) elseif t >= 970 then light("night") place(TV, CF(0, 0, -64)) screen("rays", 0) fly(0, {T = V3(30, 12, -10), H = 74, y = -140, p = 9, f = .5, v = 46}) else light("day") fly(0, {T = V3(640, 12, 14), H = 52, y = -72, p = 4, f = .5, v = 46}) end return end ' + x)
open(P, "w", encoding="utf-8", newline="\n").write(t)
