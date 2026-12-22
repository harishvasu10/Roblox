import sys, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from PIL import Image
s = Studio()
def source(f):
    t = open(f"../src/{f}.luau", encoding="utf-8").read()
    if f != "world2": return t
    w = open("../src/world.luau", encoding="utf-8").read(); pre = w[:w.index("local WALLS =")].replace('{"World", "Lib", "Ground", "Part"}', '{"Sets"}').replace('World.Name = "World"', 'World.Name = "Sets"')
    post = w[w.index("local MAP = {"):w.index("-- lower the birthday table")]; t, _, after = t.partition("--AFTER"); return pre + t + post + after + "\nreturn #World:GetDescendants()"
for f in (sys.argv[1].split(",") if len(sys.argv) > 1 else ["world", "cast"]):
    t = time.time(); print(f, s.luau(source(f), timeout=600)[:1500], round(time.time() - t, 1))
V = [([0, 8, -1518], [0, 6, -1480]), ([300, 8, -1516], [300, 6, -1490]), ([600, 9, -1480], [600, 6, -1530]), ([0, 14, 2030], [0, 8, 1950]), ([500, 5, 1985], [500, 4, 2000]), ([1000, 130, -1499], [1000, 0, -1500])] if "2" in "".join(sys.argv[1:]) else [([20, 30, 90], [0, 12, -40]), ([590, 8, 60], [606, 5, 0]), ([0, 12, 570], [0, 11, 600]), ([-603, 8, -13], [-600, 6, 2]), ([-10, 5, -8], [0, 22, -62]), ([580, 40, 90], [610, 0, 0])]
o = Image.new("RGB", (1920, 1620))
for i, (p, l) in enumerate(V):
    s.shot("../p.jpg", p, l); time.sleep(1); s.shot("../p.jpg", p, l); o.paste(Image.open("../p.jpg").resize((960, 540)), ((i % 2) * 960, (i // 2) * 540))
o.save("../peek.jpg"); s.close()
