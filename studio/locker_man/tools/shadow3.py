"""python shadow3.py: 12 sharp black outlines of the real monster walking on all fours, side on, with clear spike teeth -> bubbleboy/lm_shadow3_0..11.png and ../shadow3.jpg"""
import re, json
src = open("shadow.py", encoding="utf-8").read(); a, b = src.index("def pic("), src.index("try:\n    if sys.argv")
import sys; sys.argv = ["shadow3.py", "none"]
head = src[:a].replace("p.jaw=44", "p.jaw=56"); exec(head)
from PIL import ImageDraw
PTS = '''local LMf=workspace.LockerMan local c=workspace.CurrentCamera local function box(names,base) local lo,hi=Vector3.new(1e9,1e9,1e9),Vector3.new(-1e9,-1e9,-1e9) for _,p in LMf:GetDescendants() do if p:IsA("BasePart") and table.find(names,p.Name) then for x=-1,1,2 do for y=-1,1,2 do for z=-1,1,2 do local w=base:PointToObjectSpace(p.CFrame*(Vector3.new(x,y,z)*p.Size/2)) lo=lo:Min(w) hi=hi:Max(w) end end end end end return lo,hi end
local o={} for _,q in {{"skull","teethU",-1},{"jaw","teethL",1}} do local s=LMf:FindFirstChild(q[1],true) local lo,hi=box({q[2]},s.CFrame) local gum,tip=q[3]<0 and hi.Y or lo.Y,q[3]<0 and lo.Y or hi.Y for i=0,1 do for _,y in {gum,tip} do local v=c:WorldToViewportPoint(s.CFrame*Vector3.new((lo.X+hi.X)/2,y,lo.Z+(hi.Z-lo.Z)*i)) o[#o+1]=string.format("[%.2f,%.2f]",v.X/c.ViewportSize.X,v.Y/c.ViewportSize.Y) end end end return "["..table.concat(o,",").."]"'''
def spikes(m, P, w, h):
    d = ImageDraw.Draw(m); P = [(x * w, y * h) for x, y in P]
    for g0, t0, g1, t1 in (P[:4], P[4:]):
        n = 6
        for i in range(n):
            f = lambda p, q, u: (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)
            u = (i + .5) / n * .92; a, b = f(g0, g1, u - .062), f(g0, g1, u + .062); g, t = f(g0, g1, u), f(t0, t1, u); k = 1.35 if i in (0, 2) else 1.1; d.polygon([a, b, (g[0] + (t[0] - g[0]) * k, g[1] + (t[1] - g[1]) * k)], fill=255)
try:
    # the teeth of the model melt into one block from the side: hide them and draw spikes of the same length at the same place
    M = []
    for i in range(12):
        s.luau(f'shared.pose("hunch",{i / 12}) task.wait(.25) return "ok"', "Client"); P = json.loads(s.luau(PTS, "Client"))
        if i == 0: s.luau('for _,p in workspace.LockerMan:GetDescendants() do if p:IsA("BasePart") and (p.Name=="teethU" or p.Name=="teethL" or p.Name=="skullin" or p.Name=="jawin") then p.LocalTransparencyModifier=1 p.Transparency=1 end end task.wait(.3) return "ok"', "Client")
        s.shot("../f.jpg", None, None, "Client"); im = Image.open("../f.jpg").convert("L"); w, h = im.size; k = 3
        m = im.resize((w * k, h * k), Image.LANCZOS).point(lambda v: 255 if v < 226 else 0); spikes(m, P, w * k, h * k); M.append(m)
    b = [m.getbbox() for m in M]; x0, y0, x1, y1 = min(q[0] for q in b), min(q[1] for q in b), max(q[2] for q in b), max(q[3] for q in b); n = max(x1 - x0, y1 - y0) + 12; print("box", x0, y0, x1, y1, n)
    D = os.path.dirname(max(glob.glob(os.environ["LOCALAPPDATA"] + "/Roblox/Versions/*/content/bubbleboy/gym_window1.png"), key=os.path.getmtime)); sh = Image.new("RGB", (1800, 600), (140, 160, 180))
    for i, m in enumerate(M):
        c = Image.new("L", (n, n)); c.paste(m.crop((x0, y0, x1, y1)), ((n - (x1 - x0)) // 2, n - (y1 - y0))); c = c.resize((1024, 1024), Image.LANCZOS); im = Image.new("RGBA", (1024, 1024), (4, 5, 8, 0)); im.putalpha(c); im.save(f"{D}/lm_shadow3_{i}.png")
        if i % 4 == 0: q = im.resize((600, 600)); sh.paste(q, (i // 4 * 600, 0), q)
    sh.save("../shadow3.jpg"); print("made")
finally: stop(s); s.close()
