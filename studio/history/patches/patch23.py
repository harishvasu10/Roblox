import re
R = "C:/Users/Admin/Downloads/roblox_studio_sample/src/"
p = R + "film2.luau"; t = open(p, encoding="utf-8").read(); assert t.count("C3(120, 226, 255)") == 2; t = t.replace("C3(120, 226, 255)", "C3(56, 112, 128)").replace(":Lerp(C3(255, 58, 48), k)", ":Lerp(C3(178, 34, 28), k)"); open(p, "w", encoding="utf-8", newline="\n").write(t)
p = R + "senslight.luau"; t = open(p, encoding="utf-8").read()
def rep(x, y):
    global t
    assert t.count(x) == 1, (t.count(x), x[:70]); t = t.replace(x, y)
rep('sky.StarCount = 0 sky.CelestialBodiesShown = false for _, f in {"Bk", "Dn", "Ft", "Lf", "Rt", "Up"} do sky["Skybox" .. f] = "rbxasset://bubbleboy/night_" .. f .. ".png" end end', '''sky.StarCount = 0 sky.CelestialBodiesShown = false end
-- night sky: five big pictures far around the shot (Studio darkens a normal night sky until it is black)
local dome
local function night(on, c)
	if not dome then dome = Instance.new("Folder") dome.Name = "SensDome"
		for f, q in {Ft = {0, 0, -1}, Bk = {0, 0, 1}, Lf = {-1, 0, 0}, Rt = {1, 0, 0}, Up = {0, 1, 0}} do local d = V3(q[1], q[2], q[3]) local p = Instance.new("Part") p.Name = f p.Size = V3(1201, 1201, 1) p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.CastShadow = false p.Material = Enum.Material.SmoothPlastic p.Color = C(12, 18, 44) p:SetAttribute("D", d)
			local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Front g.CanvasSize = Vector2.new(1024, 1024) g.LightInfluence = 0 g.Brightness = 2 g.MaxDistance = 5000 g.Parent = p local i = Instance.new("ImageLabel") i.Size = UDim2.fromScale(1, 1) i.BorderSizePixel = 0 i.BackgroundColor3 = C(12, 18, 44) i.Image = "rbxasset://bubbleboy/night_" .. f .. ".png" i.Parent = g p.Parent = dome end end
	dome.Parent = on and workspace or nil if not on then return end
	for _, p in dome:GetChildren() do local d = p:GetAttribute("D") local at = V3(c.X, 0, c.Z) + d * 600 p.CFrame = d.Y == 1 and CFrame.lookAt(at, at - d, V3(0, 0, 1)) or CFrame.lookAt(at, at - d) end
end''')
rep("if new then set(n) end", "if new then set(n) local p = SL.P[n] night(p.moon and n ~= \"bedroom\", focus) end")
def tset(n, **k):
    global t
    m = re.search(r"\n\t" + n + r" = \{(exp[^}]*)\}", t); o = dict(re.findall(r"(\w+) = (-?[\d.]+)", m[1])); o.update({a: f"{b:.3f}" for a, b in k.items()}); t = t.replace(m[0], "\n\t" + n + " = {" + ", ".join(f"{a} = {b}" for a, b in o.items()) + "}")
tset("day", exp=-.15, up=1.4); open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
