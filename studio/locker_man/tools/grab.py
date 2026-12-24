"""Fast recorder: play the film in slow motion in Studio, record it as video, each picture carrying a small code in a
margin that is cropped away later.   python fast.py a b hold tag   -> ../fast_<tag>.json (then pick.py in Blender)"""
import sys, time, json, os, shutil
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
U, SEL, tag, hold = [float(x) for x in sys.argv[1].split(',')], sys.argv[2], sys.argv[3], .3
s = Studio(); load(s)
if not play(s): stop(s); raise SystemExit('film did not load')
print(s.luau('''
local F=shared.F local pg=game.Players.LocalPlayer.PlayerGui
local g=Instance.new("ScreenGui") g.IgnoreGuiInset=true g.DisplayOrder=999 g.ScreenInsets=Enum.ScreenInsets.None g.Name="Code" g.Parent=pg
shared.cells={} for i=0,15 do local f=Instance.new("Frame") f.BorderSizePixel=0 f.Size=UDim2.fromScale(.03,.0145) f.Position=UDim2.fromScale(.2+i*.03,.9855) f.Parent=g shared.cells[i]=f end
function shared.code(n) local par=bit32.countlz(0)*0 for q=0,12 do par=bit32.bxor(par,bit32.extract(n,q)) end for i=0,15 do local on = i==0 or (i<=13 and i>0 and bit32.extract(n,i-1)==1) or (i==14 and par==1) shared.cells[i].BackgroundColor3=on and Color3.new(1,1,1) or Color3.new(0,0,0) end end
local K=1/.97
game:GetService("RunService"):BindToRenderStep("Film",3000,function() if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf if c.FieldOfView~=shared.last then c.FieldOfView=2*math.deg(math.atan(math.tan(math.rad(c.FieldOfView)/2)*K)) shared.last=c.FieldOfView end end end)
return "ready"''', "Client"))
# Studio stops a video after 30 seconds, so the film is recorded in groups that fit in 26 seconds
Q = [int(x) for x in SEL.split(",")] if "-" not in SEL else list(range(int(SEL.split("-")[0]), int(SEL.split("-")[1]) + 1))
F0 = [round(c * 30) for c in CUT]; G, cur, sec = [], [], 0
for n in Q:
    L = sorted({min(F0[n] - 1, max(F0[n - 1], F0[n - 1] + int(u * (F0[n] - F0[n - 1])))) for u in U}); c = 2.3 + hold * len(L)
    if sec + c > 25: G.append(cur); cur, sec = [], 0
    cur += L; sec += c
G.append(cur); T0 = time.time(); FROM = 0; print(len(G), "parts", flush=True)
for n, g in enumerate(G):
    if n < FROM: continue
    for go in range(6):
        awake(); t1 = time.time()
        s.luau(f"shared.code(8191) shared.F.at({g[0]}/30) shared.last=nil task.wait(4.5)", "Client")
        s.tool("video_capture", {"is_start": True, "datamodel_type": "Client"})
        s.luau(f"""shared.done=nil task.spawn(function() local R=game:GetService("RunService").RenderStepped local cut
    for _,i in {{{','.join(map(str, g))}}} do shared.last=nil local ok,k=pcall(shared.F.at,i/30) if not ok then shared.done=k return end local c=workspace.CurrentCamera c.FieldOfView=2*math.deg(math.atan(math.tan(math.rad(c.FieldOfView)/2)/.97)) shared.last=c.FieldOfView
    if cut and cut~=k then shared.code(8191) local p=shared.F.cf.Position local far=not shared.lp or (p-shared.lp).Magnitude>90 or game.Lighting.Ambient~=shared.la local e=os.clock()+(far and 4.5 or 2) while os.clock()<e do R:Wait() end end cut=k shared.lp,shared.la=shared.F.cf.Position,game.Lighting.Ambient
    shared.code(i) local e=os.clock()+{hold} repeat R:Wait() until os.clock()>=e end shared.code(8191) task.wait(1) shared.done="ok" end) return 1""", "Client")
        while True:
            time.sleep(.5); r = s.luau("return tostring(shared.done)", "Client")
            if r != "nil": break
        v = s.text(s.tool("video_capture", {"is_start": False, "datamodel_type": "Client"})); open(f"../fast_{tag}_{n}.json", "w", encoding="utf-8").write(v)
        mb = os.path.getsize(json.loads(v)["artifacts"]["video"]) / 1e6; bad = awake() or mb / (time.time() - t1) < .12
        print("part", n, g[0], g[-1], r, json.loads(v)["status"], round(mb, 1), "MB", "BLANK, again" if bad else "good", round(time.time() - T0), "s", flush=True)
        if not bad: break
    else: print("STOPPED: part", n, "stays blank"); break
print(s.text(s.tool("start_stop_play", {"is_start": False}))[:80]); s.close()
