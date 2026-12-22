"""python snap.py out.jpg x y z lx ly lz [x y z lx ly lz ...]   edit-mode pictures, tiled"""
import sys, time
from PIL import Image
from studio import Studio
from filmio import awake
s = Studio(); awake(); R = "C:/Users/Admin/Downloads/roblox_studio_sample/"; v = list(map(float, sys.argv[2:])); n = len(v) // 6; c = min(2, n)
print(s.luau('''local o={} for _,g in game:GetService("CoreGui"):GetChildren() do if g:IsA("ScreenGui") and g.Enabled then o[#o+1]=g.Name end end return table.concat(o,", ").." playing="..tostring(game:GetService("RunService"):IsRunning())''')[:600])
o = Image.new("RGB", (960 * c, 540 * ((n + c - 1) // c)))
for i in range(n):
    p, l = v[i * 6:i * 6 + 3], v[i * 6 + 3:i * 6 + 6]
    for w in (2.5, 1, 0): s.shot(R + "p.jpg", p, l); time.sleep(w)
    o.paste(Image.open(R + "p.jpg").convert("RGB").resize((960, 540)), (i % c * 960, i // c * 540))
o.save(R + sys.argv[1]); s.close()
