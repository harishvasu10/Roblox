"""python build.py world,cast   puts the sets and characters of Always Wrong into the open place (Edit mode)"""
import sys, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
B = "../src/bubble_boy/"; rd = lambda f: open(f, encoding="utf-8").read()
def world():
    w = rd(B + "world.luau"); pre = w[:w.index("---------------------------------------------------------------- town square")].replace('{"World", "Lib", "Ground", "Part"}', '{"World", "Lib", "Ground", "Part", "Baseplate"}')
    T = '''local n = 0 local T = workspace.Terrain T:Clear() T.Decoration = true
T:FillBlock(CF(600, -4, 0), V3(360, 8, 420), M.Grass) task.wait() T:FillBlock(CF(600, -4, 0), V3(56, 12, 420), M.Air) T:FillBlock(CF(600, -8, 0), V3(56, 8, 420), M.Concrete)
T:SetMaterialColor(M.Grass, C3(116, 152, 72)) pcall(function() T.GrassLength = .2 end)
T:ReplaceMaterial(Region3.new(V3(552, -4, -48), V3(576, 4, 44)):ExpandToGrid(4), 4, M.Grass, M.LeafyGrass) T:SetMaterialColor(M.LeafyGrass, C3(116, 152, 72))
local cd = T:FindFirstChildOfClass("Clouds") or Instance.new("Clouds") cd.Cover = .62 cd.Density = .55 cd.Color = C3(255, 255, 255) cd.Enabled = true cd.Parent = T
'''
    st = w[w.index('local D = group("Street") local X = 600'):w.index('local bus = Instance.new("Model")')]
    # one garden without fence, tree and bushes: clips 11 and 14 play there
    a = "Tree(D, X + s * 30, z + 17, .8) Tree(D, X + s * 76, z + 8, 1.4) Bush(D, X + s * 28, z + 8) Bush(D, X + s * 28, z - 9)"; assert a in st
    st = st.replace(a, "Tree(D, X + s * 76, z + 8, 1.4) local open = s == -1 and (z == 0 or z == 34) if not open then Tree(D, X + s * 30, z + 17, .8) Bush(D, X + s * 28, z + 8) Bush(D, X + s * 28, z - 9)")
    b = "C3(236, 235, 230), M.WoodPlanks) end end end task.wait() end"; assert b in st; st = st.replace(b, "C3(236, 235, 230), M.WoodPlanks) end end end end task.wait() end")
    w2 = rd(B + "world2.luau"); hall = w2[w2.index('do local H = group("Hall")'):w2.index("---------------------------------------------------------------- Lily's room")].replace("WELCOME BACK", "HAVE A NICE DAY").replace("lamp(H, O * CF(0, 13, z), C3(255, 246, 228), 26, .16)", "").replace("l.Shadows = true", "l.Shadows = false")
    hall = hall.replace('P(H, V3(24, 1, 110), O * CF(0, 16, 40), C3(238, 236, 228), M.Plaster)', 'P(H, V3(24, 1, 110), O * CF(0, 16, 40), C3(238, 236, 228), M.Plaster).CastShadow = false').replace('P(H, V3(1, 16, 110), O * CF(s * 12, 8, 40), C3(214, 206, 186), M.Plaster)', 'P(H, V3(1, 16, 110), O * CF(s * 12, 8, 40), C3(214, 206, 186), M.Plaster).CastShadow = false')
    s = rd("../src/aw_sets.luau") + rd("../src/aw_sets2.luau"); i = s.index("---------------------------------------------------------------- LEFT OR RIGHT"); post = w[w.index("local MAP = {"):w.index("-- lower the birthday table")]
    return pre + T + st + s[:i] + "\n" + hall + s[i:] + post + "\nworkspace.StreamingEnabled = false\nreturn #World:GetDescendants()"
def cast():
    c = rd(B + "cast.luau"); f = c[c.index("local FIT = {"):c.index("for i = 1, 20 do local f = FIT[i]")]
    return c[:c.index("local W = C3(247, 247, 245)")] + rd("../src/aw_cast.luau").replace("--FIT", f).replace("--CAST2", rd("../src/aw_cast2.luau"))
if __name__ == "__main__":
    s = Studio()
    for f in sys.argv[1].split(","):
        t = time.time(); print(f, s.luau({"world": world, "cast": cast}[f](), timeout=600)[:1800], round(time.time() - t, 1), "s")
    s.close()
