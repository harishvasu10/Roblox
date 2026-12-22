# cast for the full film + build.py knows world2
F = "../src/cast.luau"; s = open(F, encoding="utf-8").read(); open("../src/cast_before_full.luau", "w", encoding="utf-8").write(s)
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
rep('"proud","joy","blink"}', '"proud","joy","blink","evil","sure","sad","shy","hiccup"}\nlocal FEW = {"smile","worried","startled","joy","amazed","scared","proud","curious"}')
rep("for _, f in FACES do local d", "for _, f in (o.few and FEW or FACES) do local d")
rep('local d = Instance.new("Decal") d.Texture = TEX .. "face_host.png" d.Face = Enum.NormalId.Front d.Parent = scr', 'for _, f in {"host", "hosthappy", "hostyell", "evil"} do local d = Instance.new("Decal") d.Name = f d.Texture = TEX .. "face_" .. f .. ".png" d.Face = Enum.NormalId.Front d.Transparency = f == "host" and 0 or 1 d.Parent = scr end\n\t\tlocal mh = part("LA", V3(.3, .8, .3), CF(0, -1.2, -.3) * CFrame.Angles(.5, 0, 0), C3(30, 30, 34), M.Metal) mh.Name = "Mic" local mb = part("LA", V3(.55, .55, .55), CF(0, -.85, -.55), C3(200, 204, 212), M.Metal, {Shape = Enum.PartType.Ball}) mb.Name = "Mic"')
rep("local sk = {", '''local HERO = {hero = true, skin = W, tee = C3(20, 20, 22), jacket = C3(0, 186, 176), sleeve = C3(0, 186, 176), cuff = C3(0, 122, 118), pants = C3(14, 14, 15), stripes = true, hair = {"hero", "gold"}}
local h2 = table.clone(HERO) h2.scale = .5 rig("HeroMini", h2)
rig("LilyMini", {scale = .5, skin = W, shirt = C3(250, 214, 226), sleeve = C3(250, 214, 226), pants = W, skirt = C3(238, 120, 168), shoe = C3(240, 120, 165), sole = C3(250, 250, 250), hair = {"lily", "blonde"}})
rig("Mia", {scale = .98, skin = C3(150, 98, 68), shirt = C3(244, 122, 52), print = "bolt", ink = C3(255, 240, 200), sleeve = C3(244, 122, 52), short = true, cuff = C3(255, 236, 200), pants = C3(44, 50, 84), stripes = true, shoe = C3(250, 210, 80), hair = {"mom", "dark"}})
rig("Leo", {scale = .96, skin = C3(234, 184, 146), shirt = C3(116, 84, 176), hood = C3(94, 66, 150), sleeve = C3(116, 84, 176), pants = C3(120, 124, 134), shoe = C3(220, 44, 50), hair = {"hero", "dark"}})
rig("Mom", {scale = 1.05, skin = W, shirt = C3(252, 236, 226), pat = "dots", st = 1.2, sleeve = C3(252, 236, 226), pants = W, skirt = C3(150, 178, 146), shoe = C3(122, 84, 62), hair = {"mom", "blonde"}})
rig("Dad", {scale = 1.12, skin = W, shirt = C3(250, 250, 248), vest = C3(44, 74, 160), sleeve = C3(44, 74, 160), pants = C3(26, 26, 30), belt = C3(70, 46, 34), shoe = C3(48, 34, 28), hair = {"dad", "dark"}})
local sk = {''')
rep("-- the kid as static blocks", '''-- 76 more kids so there really are a hundred, with mixed clothes
for i = 21, 96 do local a, b = FIT[(i * 7) % 20 + 1], FIT[(i * 11 + 3) % 20 + 1] local h, sa, v = a.shirt:ToHSV() local col = Color3.fromHSV((h + (i * .137)) % 1, math.min(sa, .72), v)
	local f = {few = true, shirt = col, pat = a.pat ~= "pin" and a.pat or nil, st = a.st, print = a.print, ink = a.ink, sleeve = i % 3 == 0 and C3(244, 243, 238) or col, short = i % 2 == 0, pants = b.skirt and C3(66, 98, 150) or b.pants, shoe = b.shoe, scale = .88 + (i * 7 % 6) * .03, skin = sk[(i * 3) % 5 + 1], hair = ha[(i * 3) % 10 + 1]} rig("Kid" .. i, f) if i % 12 == 0 then task.wait() end end
-- grown-ups of the town
for i, f in {{shirt = C3(90, 120, 90), pat = "plaid", st = 1, pants = C3(70, 60, 52), hair = {"dad", "brown"}}, {shirt = C3(190, 80, 96), pants = navy, hair = {"mom", "ginger"}}, {shirt = C3(236, 234, 226), tie = C3(48, 80, 140), pants = C3(80, 82, 92), hair = {"dad", "dark"}}, {shirt = C3(230, 190, 110), skirt = C3(120, 84, 66), hair = {"mom", "brown"}},
	{shirt = C3(70, 90, 120), zip = C3(220, 220, 220), pants = khaki, hair = {"hero", "brown"}}, {shirt = C3(150, 190, 210), pat = "stripe", st = .8, pants = jean, hair = {"mom", "dark"}}, {shirt = C3(120, 70, 60), vest = C3(60, 50, 46), pants = black, hair = {"dad", "blonde"}}, {shirt = C3(206, 170, 200), pants = C3(94, 80, 110), hair = {"lily", "brown"}}} do
	f.sleeve = f.shirt f.scale = 1.1 + (i % 3) * .03 f.skin = sk[(i * 2) % 5 + 1] f.shoe = C3(70, 48, 38) if f.skirt then f.pants = f.skin end rig("Adult" .. i, f) end
-- the kid as static blocks''')
open(F, "w", encoding="utf-8").write(s)
F = "build.py"; b = open(F, encoding="utf-8").read()
if "def source" not in b:
    b = b.replace("s = Studio()\n", '''s = Studio()
def source(f):
    t = open(f"../src/{f}.luau", encoding="utf-8").read()
    if f != "world2": return t
    w = open("../src/world.luau", encoding="utf-8").read(); pre = w[:w.index("local WALLS =")].replace('{"World", "Lib", "Ground", "Part"}', '{"Sets"}').replace('World.Name = "World"', 'World.Name = "Sets"')
    post = w[w.index("local MAP = {"):w.index("-- lower the birthday table")]; return pre + t + post + "return #World:GetDescendants()"
''', 1).replace('open(f"../src/{f}.luau", encoding="utf-8").read()', "source(f)", 1).replace("def source(f):\n    t = source(f)", 'def source(f):\n    t = open(f"../src/{f}.luau", encoding="utf-8").read()')
    b = b.replace('V = [', 'V = [([0, 8, -1518], [0, 6, -1480]), ([300, 8, -1516], [300, 6, -1490]), ([600, 9, -1480], [600, 6, -1530]), ([0, 14, 2030], [0, 8, 1950]), ([500, 5, 1985], [500, 4, 2000]), ([1000, 130, -1499], [1000, 0, -1500])] if "2" in "".join(sys.argv[1:]) else [')
    open(F, "w", encoding="utf-8").write(b)
print(open(F).read()[:900])
