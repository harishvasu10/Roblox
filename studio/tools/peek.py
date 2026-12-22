import sys, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from PIL import Image
s = Studio()
print("cast", s.luau(open("../src/cast.luau", encoding="utf-8").read()))
print(s.luau('''
local out={}
for _,m in workspace:GetChildren() do table.insert(out,m.ClassName.." "..m.Name..(m:IsA("Model") and " size "..tostring(m:GetExtentsSize()).." at "..tostring(m:GetPivot().Position).." n="..#m:GetDescendants() or "")) end
-- simple standing line-up
local names={"Hero","Lily","Host","Loser","Birthday","Rex","Kid1","Kid2","Kid3","Kid4"}
for i,n in names do local m=workspace.Cast[n] local s=m:GetAttribute("Scale") local r=CFrame.new((i-5.5)*-5,3*s,0)
 local L={Torso=r,Head=r*CFrame.new(0,1.5*s,0),RA=r*CFrame.new(1.5*s,0,0),LA=r*CFrame.new(-1.5*s,0,0),RL=r*CFrame.new(.5*s,-2*s,0),LL=r*CFrame.new(-.5*s,-2*s,0)}
 for _,p in m:GetChildren() do p.CFrame=L[p:GetAttribute("Limb")]*p:GetAttribute("Off") end end
return out'''))
for i, (p, l) in enumerate([([0, 5, -34], [0, 3, 0]), ([19, 5, -9], [20, 3.4, 0]), ([14, 5, -11], [14.5, 3.4, 0]), ([-30, 12, -40], [-51, 5, -50])]):
    s.shot(f"../p{i}.jpg", p, l); time.sleep(.3); s.shot(f"../p{i}.jpg", p, l)
o = Image.new("RGB", (1920, 1080))
for i in range(4): o.paste(Image.open(f"../p{i}.jpg").resize((960, 540)), ((i % 2) * 960, (i // 2) * 540))
o.save("../peek.jpg"); s.close()
