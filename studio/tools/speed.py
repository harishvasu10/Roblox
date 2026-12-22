"""Where does the time per picture go?"""
import sys, time, json
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
s = Studio()
for t in s.c.req("tools/list", {})["result"]["tools"]:
    if "capture" in t["name"]: print("##", t["name"], t.get("description", "")[:1500], json.dumps(t["inputSchema"])[:1500])
s.tool("start_stop_play", {"is_start": False}); time.sleep(3)
print(s.text(s.tool("start_stop_play", {"is_start": True}))[:80]); time.sleep(6)
print(s.luau('''
local pg=game.Players.LocalPlayer:WaitForChild("PlayerGui") for _,g in pg:GetChildren() do if g:IsA("ScreenGui") then g.Enabled=false end end
local F=require(game.ReplicatedStorage.Film) shared.F=F
game:GetService("RunService"):BindToRenderStep("Film",3000,function() if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end)
return "ready"''', "Client"))
def T(name, fn, n=4):
    a = time.time()
    for _ in range(n): r = fn()
    print(f"{name}: {(time.time() - a) / n:.2f} s", str(r)[:160], flush=True)
def go(t): return s.luau(f"local a=os.clock() shared.F.at({t}) local b=os.clock() local R=game:GetService('RunService').RenderStepped local dt=R:Wait() dt=R:Wait() return string.format('pose %.3f frame %.3f',b-a,dt)", "Client")
shot = lambda: s.shot("../f.jpg", None, None, "Client")
for t in (0.5, 4.0, 7.5, 14.0):
    go(t); time.sleep(4); print("t =", t); T("  empty call", lambda: s.luau("return 1", "Client")); T("  pose", lambda: go(t)); T("  picture", shot)
print("hide sets not in the shot")
print(s.luau('for _,n in {"Street","Bedroom","Party"} do workspace.World[n].Parent=nil end return "hidden"', "Client"))
go(4.0); time.sleep(4); T("  pose", lambda: go(4.0)); T("  picture", shot)
print(s.text(s.tool("start_stop_play", {"is_start": False}))[:80]); s.close()
