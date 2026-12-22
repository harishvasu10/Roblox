"""fixes after the light sample (22 Dec, 8:50 PM)"""
import re
R = "C:/Users/Admin/Downloads/roblox_studio_sample/src/"; T = {}
def rd(n): T[n] = open(R + n, encoding="utf-8").read()
def rep(n, x, y): assert T[n].count(x) == 1, (n, T[n].count(x), x[:80]); T[n] = T[n].replace(x, y)
for n in ("world.luau", "world2.luau", "cast.luau", "senslight.luau"): rd(n)
rep("world.luau", 'C3(62, 50, 104), M.Neon).Name = "Portal"', 'C3(40, 24, 80), M.SmoothPlastic).Name = "Portal" do local pg = Instance.new("SurfaceGui") pg.Face = Enum.NormalId.Back pg.LightInfluence = 0 pg.Brightness = 1.1 pg.CanvasSize = Vector2.new(1320, 1000) pg.Parent = TVPORTAL local il = Instance.new("ImageLabel") il.Size = UDim2.fromScale(1, 1) il.BorderSizePixel = 0 il.BackgroundColor3 = C3(40, 24, 80) il.Image = TEX .. "stage.png" il.Parent = pg end')
T["world.luau"] = re.sub(r'tv\(V3\(33, 25, \.2\), CF\(-3\.6, 24, 5\.08\)', 'local TVPORTAL = tv(V3(33, 25, .2), CF(-3.6, 24, 5.08)', T["world.luau"])
T["world.luau"] = T["world.luau"].replace('M.SmoothPlastic).Name = "Portal"', 'M.SmoothPlastic) TVPORTAL.Name = "Portal"')
rep("cast.luau", 'C3(120, 226, 255), M.Neon) scr.Name', 'C3(62, 132, 154), M.Neon) scr.Name')
# school: darker tiles and less light on the floor, warm fill in front of the cake
rep("world2.luau", 't.Color3 = C3(176, 170, 160)', 't.Color3 = C3(132, 127, 119)'); rep("world2.luau", 'l.Range = 24 l.Brightness = .8', 'l.Range = 24 l.Brightness = .5')
rep("world.luau", 'for i = 1, 40 do Spr(Y, "Star"', 'do local q = P(Y, V3(.2, .2, .2), Q * CF(-3, 6.5, -8), C3(255, 255, 255), nil, {Transparency = 1, CastShadow = false}) local l = Instance.new("PointLight") l.Color = C3(255, 226, 190) l.Range = 13 l.Brightness = .7 l.Parent = q end\nfor i = 1, 40 do Spr(Y, "Star"')
s = "senslight.luau"
def tset(n, **k):
    m = re.search(r"\n\t" + n + r" = \{(exp[^}]*)\}", T[s]); o = dict(re.findall(r"(\w+) = (-?[\d.]+)", m[1])); o.update({a: f"{b:.3f}" for a, b in k.items()}); T[s] = T[s].replace(m[0], "\n\t" + n + " = {" + ", ".join(f"{a} = {b}" for a, b in o.items()) + "}")
tset("day", exp=0.05, up=1.7, key=.7, fill=1.5); tset("hall", exp=-.3, fill=1.5); tset("party", exp=-1.0, fill=2.4); tset("lily", exp=-.75); tset("night", exp=.45, fill=1.6); tset("stars", exp=-.55, fill=3); tset("maze", exp=-1.25); tset("lava", exp=-.95); tset("final", exp=-1.1)
rep(s, 'sky.StarCount = 4000 sky.MoonAngularSize = 14 end', 'sky.StarCount = 0 sky.CelestialBodiesShown = false for _, f in {"Bk", "Dn", "Ft", "Lf", "Rt", "Up"} do sky["Skybox" .. f] = "rbxasset://bubbleboy/night_" .. f .. ".png" end end')
for n in T: open(R + n, "w", encoding="utf-8", newline="\n").write(T[n])
print("ok")
