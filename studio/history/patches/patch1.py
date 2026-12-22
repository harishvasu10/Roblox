import re
p = "../src/world.luau"; t = open(p, encoding="utf-8").read()
def r(a, b, n=1):
    global t
    assert a in t, a; t = t.replace(a, b)
r("ANG(0, s * math.pi / 2, 0), wl[2], wl[1]) end end", "ANG(0, -s * math.pi / 2, 0), wl[2], wl[1]) end end")
r("T:SetMaterialColor(M.Grass, C3(98, 128, 62))", """T:FillBlock(CF(0, -4, -5), V3(80, 12, 152), M.Air) T:FillBlock(CF(0, -8, -5), V3(80, 8, 152), M.Concrete) task.wait()
T:FillBlock(CF(600, -4, 0), V3(56, 12, 420), M.Air) T:FillBlock(CF(600, -8, 0), V3(56, 8, 420), M.Concrete)
for _, z in {-62, -28, 6, 40, 74} do for _, s in {-1, 1} do T:FillBlock(CF(s * 66, -2, z), V3(24, 8, 28), M.Concrete) end end
T:SetMaterialColor(M.Grass, C3(104, 138, 66)) pcall(function() T.GrassLength = .2 end)""")
r("P(S, V3(76, 1, 150), CF(0, -.4, -5)", "P(S, V3(84, 5, 156), CF(0, -2.62, -5), C3(120, 112, 100), M.Concrete) P(S, V3(76, 1, 150), CF(0, -.4, -5)")
r("P(D, V3(34, .6, 420), CF(X, -.25, 0)", "P(D, V3(60, 5, 420), CF(X, -2.75, 0), C3(120, 132, 84), M.LeafyGrass) P(D, V3(34, .6, 420), CF(X, -.25, 0)")
r("sg.PixelsPerStud = 40", "sg.PixelsPerStud = 13"); r("us.Thickness = 16", "us.Thickness = 6"); r("for _, z in {-36, -8, 20, 48}", "for _, z in {-8, 20, 48}")
r("rp.Range = 50 rp.Brightness = 1.5", "rp.Range = 46 rp.Brightness = .85"); r("cp.Brightness = 1.4", "cp.Brightness = .8")
open(p, "w", encoding="utf-8").write(t)
p = "make_meshes.py"; t = open(p, encoding="utf-8-sig").read(); r("n // len(C), 1.15, rnd)", "n // len(C), .92, rnd)"); r("n=6400", "n=8800"); open(p, "w", encoding="utf-8").write(t)
p = "make_assets.py"; t = open(p, encoding="utf-8-sig").read()
r("int(v * .34)", "int(v * .20)"); r("int(v * .30)", "int(v * .17)")
r("save(im.resize((512, 512), Image.LANCZOS), f\"face_{name}.png\")", "im = im.crop((112, 150, 912, 950)); save(im.resize((512, 512), Image.LANCZOS), f\"face_{name}.png\")")
open(p, "w", encoding="utf-8").write(t)
