"""python shadow.py try          -> ../shadow_try.jpg: side outlines of a few poses on all fours
   python shadow.py make <pose>  -> 12 pictures of one walking step, bubbleboy/lm_shadow_0..11.png"""
import sys, os, glob, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
from PIL import Image, ImageFilter
s = Studio(); load(s)
if not play(s): stop(s); raise SystemExit("film did not load")
print(s.luau('''
local F=shared.F F.at(1) F.ST.H.Parent=nil local V3=Vector3.new local K=F.K local LM=K.LM local MV=K.MV local P=LM.POSES
for _,p in workspace.LockerMan:GetDescendants() do if p:IsA("SurfaceAppearance") or p:IsA("SurfaceGui") then p:Destroy() end end
for _,p in workspace.LockerMan:GetDescendants() do if p:IsA("MeshPart") then p.TextureID="" end if p:IsA("BasePart") then p.Color=Color3.new(0,0,0) p.Material=Enum.Material.Neon end end
for _,n in {"Crowd","Cast","FilmProps","HallThings"} do local o=workspace:FindFirstChild(n) if o then for _,p in o:GetDescendants() do if p:IsA("BasePart") then p.Transparency=1 end end end end
local w=Instance.new("Part") w.Anchored=true w.Size=V3(1,200,200) w.CFrame=CFrame.new(-60,0,0) w.Color=Color3.new(1,1,1) w.Material=Enum.Material.Neon w.CastShadow=false w.Parent=workspace
for _,e in game.Lighting:GetChildren() do if e:IsA("PostEffect") then e.Enabled=false end end
if K.PL.props then for _,p in K.PL.props:GetDescendants() do if p:IsA("BasePart") then p.Transparency=1 end end end for _,p in workspace.LockerMan:GetDescendants() do if p:IsA("BasePart") and (p.Name=="link" or p.Name:sub(1,4)=="lock" or p.Name=="shackle") then p.Transparency=1 end end for _,o in workspace:GetDescendants() do if o:IsA("BasePart") and not o:IsDescendantOf(workspace.LockerMan) and o~=w then o.Transparency=1 end end
local rad=math.rad local ANG,CF=CFrame.Angles,CFrame.new
local function hunch(d) local p=K.gallop(d,d*.05) p.chest=CF(0,5.2+.25*math.sin(d*.8),2.2)*ANG(rad(-48+3*math.sin(d*.4)),0,0) p.neck={{-30,0,0},{-16,0,0},{4,0,0},{14,0,0}} p.head={4+4*math.sin(d*.4),0,0} p.jaw=44 p.leaf=0 p.door=0 p.ghosts=false return p end
shared.pose=function(n,u) local p if n=="low" then p=K.gallop(u*3.7*LM.SCALE/.40,0) elseif n=="hunch" then p=hunch(u*3.7*LM.SCALE/.40) p.footR.at-=V3(0,0,2.2) p.footL.at-=V3(0,0,2.2) else local r,q=MV.crawl[2](u*1.25) p=table.clone(q) p.leaf=0 p.door=0 p.jaw=44 p.head={p.head[1],0,0} end p.ghosts=false p.t=.8 p.swing=.5 LM.pose(CF(0,0,0),p) end
game:GetService("RunService"):BindToRenderStep("Film",3000,function() local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=CFrame.lookAt(V3(260,10.6,-1),V3(0,10.6,-1)) c.FieldOfView=5.4 end) return "ok"''', "Client"))
def pic(n, u):
    print(s.luau(f'shared.pose("{n}",{u}) task.wait(.5) return "ok"', "Client")); s.shot("../f.jpg", None, None, "Client"); return Image.open("../f.jpg").convert("L")
try:
    if sys.argv[1] == "try":
        L = [pic(n, u) for n in ("low", "hunch", "crawl") for u in (.1, .45, .8)]; w, h = L[0].size; k = 480 / w; sh = Image.new("L", (1440, int(h * k) * 3))
        for i, im in enumerate(L): sh.paste(im.resize((480, int(h * k))), (i % 3 * 480, i // 3 * int(h * k)))
        sh.save("../shadow_try.jpg"); print(w, h)
    else:
        D = os.path.dirname(max(glob.glob(os.environ["LOCALAPPDATA"] + "/Roblox/Versions/*/content/bubbleboy/gym_window1.png"), key=os.path.getmtime))
        M = [pic(sys.argv[2], i / 12).point(lambda v: 255 if v < 225 else 0).filter(ImageFilter.MaxFilter(5)) for i in range(12)]; b = [m.getbbox() for m in M]; x0, y0, x1, y1 = min(q[0] for q in b), min(q[1] for q in b), max(q[2] for q in b), max(q[3] for q in b)
        n = max(x1 - x0, y1 - y0) + 8; print("box", x0, y0, x1, y1, n)
        for i, m in enumerate(M):
            c = Image.new("L", (n, n)); c.paste(m.crop((x0, y0, x1, y1)), ((n - (x1 - x0)) // 2, n - (y1 - y0))); c = c.resize((768, 768), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)); im = Image.new("RGBA", (768, 768), (22, 26, 36, 0)); im.putalpha(c); im.save(f"{D}/lm_shadow_{i}.png")
        print("made")
finally: stop(s); s.close()
