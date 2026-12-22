S = r"C:\Users\Admin\Downloads\roblox_studio_sample\src" + "\\"
for f, L in {"film.luau": [('elseif m == "maze" then', 'elseif m == "maze" or m == "mazetop" then'), ("L.ExposureCompensation = 0 atm.Density = .1 cc.Saturation = .02 cc.Contrast = .05", 'L.ExposureCompensation = m == "mazetop" and -1.35 or 0 atm.Density = .1 cc.Saturation = .02 cc.Contrast = .05')],
  "film2.luau": [('local function maze(t) light("maze")', 'local function maze(t, m) light(m or "maze")'), ("S[60] = function(t, u, f, a) maze(t)", 'S[60] = function(t, u, f, a) maze(t, "mazetop")'), ("fly(u, {T = V3(0, 6, FZ - 44), H = 38, y = 180, p = 3, f = .33, v = 44}", "fly(u, {T = V3(0, 6, FZ - 44), H = 35, y = 180, p = 3, f = .33, v = 44}")]}.items():
    s = open(S + f, encoding="utf-8").read()
    for a, b in L: assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
    open(S + f, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
