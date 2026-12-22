def edit(p, reps):
    t = open(p, encoding="utf-8-sig").read()
    for a, b in reps:
        assert a in t, (p, a); t = t.replace(a, b)
    open(p, "w", encoding="utf-8").write(t)
edit("../src/cast.luau", [
    ("p.Material = mat or M.SmoothPlastic", "p.Material = M.SmoothPlastic if mat and mat ~= M.Fabric then p.Material = mat end"),
    ("t.Transparency = tr or 0", "t.Transparency = tr or .5"),
    ("hero = V3(-.06, .34, 0)", "hero = V3(-.06, .45, 0)"),
])
edit("../src/world.luau", [
    ("for _, z in {-8, 20, 48}", "for _, z in {82, 97}"),
    ("workspace.StreamingEnabled = false", """-- lower the birthday table so the kid shows above the cake
for _, p in Y:GetDescendants() do if p:IsA("BasePart") then local d = p.Position - V3(-600, 0, 0) if V3(d.X, 0, d.Z).Magnitude < 5.6 and d.Y > .5 and d.Y < 9 then p.CFrame = p.CFrame - V3(0, 1.9, 0) if p.Name == "Flame" then p:SetAttribute("Home", p.Position) end end end end
workspace.StreamingEnabled = false"""),
])
edit("../src/film.luau", [
    ("L.ClockTime = 17.75 L.Brightness = 2.2 L.Ambient = C3(92, 88, 112) L.OutdoorAmbient = C3(128, 122, 150) L.ExposureCompensation = .25 atm.Color = C3(236, 186, 160) atm.Decay = C3(120, 96, 140)",
     "L.ClockTime = 17.1 L.Brightness = 3 L.Ambient = C3(120, 114, 128) L.OutdoorAmbient = C3(160, 152, 170) L.ExposureCompensation = .35 atm.Color = C3(255, 206, 176) atm.Decay = C3(190, 130, 130)"),
    ("L.Brightness = 1.2 L.Ambient = C3(78, 84, 112) L.OutdoorAmbient = C3(90, 98, 132) L.ExposureCompensation = .15", "L.Brightness = 1.6 L.Ambient = C3(120, 126, 156) L.OutdoorAmbient = C3(130, 138, 172) L.ExposureCompensation = .5"),
    ("x.Color = ev and C3(255, 205, 130)", "x.Color = ev and C3(226, 160, 84)"),
    ("off = V3(0, abs(cos(ph)) * a * .004, 0)}", "off = V3(0, -2 * (1 - cos(rad(a * s))) * .85 + abs(cos(ph)) * .12, 0)}"),
    ("mix(5.6, 21, k), mix(37.5, 74, k)), V3(0, mix(4.1, 9, k), mix(26, -8, k)), mix(40, 52, k)", "mix(5.6, 14, k), mix(37.5, 58, k)), V3(0, mix(4.1, 7, k), mix(26, 4, k)), mix(40, 50, k)"),
    ("local y = 95 * (1 - fall * fall)", "local y = 46 * (1 - fall * fall)"),
    ("V3(0, mix(24, 15, fall)", "V3(0, mix(33, 15, fall)"),
    ("p.Transparency = .35 + .65 * u", "p.Transparency = .1 + .9 * u * u"), ("a, 1.1, 7)", "a, 1.0, 4)"),
    ("cam(V3(mix(-4.5, 7.4, k), mix(5.4, 5, k), mix(-22, -20.2, k)), V3(mix(-2.5, 6.4, k), 3.75, -8), 42", "cam(V3(mix(-5, 7.2, k), mix(5.4, 5, k), mix(-22, -25, k)), V3(mix(-3, 6.6, k), 3.75, -8), mix(44, 47, k)"),
    ('x.Visible = mode == "title" end end', 'x.Visible = mode == "title" or mode == "rays" end end'),
    ('light("dusk") screen("title", f) place(TV, CF(0, 0, -64)) end', 'light("dusk") screen("rays", f) place(TV, CF(0, 0, -64)) end'),
    ("{mix(10, 98, up) + press * 9, -16 * up, 0}", "{mix(10, 104, up) + press * 9, 0, 34 * up}"),
    ("Q + V3(0, .1, 7.4 - .8 * a)", "Q + V3(0, 2.2, 5.6 - .6 * a)"), ("Q + V3(0, .1 + .75 * on + .1 * sin(t * 6), 6.9)", "Q + V3(0, 2.2 + .75 * on + .1 * sin(t * 6), 5)"),
    ("mix(11, 8.7, k), mix(-13, -9.8, k)), Q + V3(0, mix(5.8, 6.6, k), 1.5)", "mix(10, 7.6, k), mix(-15, -12, k)), Q + V3(0, mix(5, 5.7, k), 2)"),
    ("mix(8, 7.7, k), mix(-13.5, -8.6, k)), Q + V3(0, mix(6.2, 6.9, k), 6.6)", "mix(7.6, 7.2, k), mix(-14.5, -10.5, k)), Q + V3(0, mix(5.9, 6.7, k), 5)"),
    ("4.6 + ((h", "3.6 + ((h"), ("V3(cos(a) * r, 3.6", "V3(cos(a) * r, 3.6"), ("6.7 + sin(a) * r * .8", "5 + sin(a) * r * .8"),
    ("g.PointLight.Brightness = 2.2 * on", "g.PointLight.Range = 9 g.PointLight.Brightness = .5 * on"),
    ("local rz = 44 - 46 * a", "local rz = 33 - 46 * a"), ("- 26 * ss(13.62, 14.5, t)", "- 20 * ss(13.62, 14.5, t)"),
])
edit("render.py", [("frame(t, 1.2)", "frame(t, 4)"), ("1.5 if k != last", "5 if k != last")])
