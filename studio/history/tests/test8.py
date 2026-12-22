import sys, time, json, base64, os
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from PIL import Image
s = Studio()
tools = {t["name"]: t for t in s.c.req("tools/list", {})["result"]["tools"]}
print(tools["generate_mesh"]["description"][:3000]); print(json.dumps(tools["generate_mesh"]["inputSchema"])[:2000])
print(json.dumps(tools["wait_job_finished"]["inputSchema"])[:500])
# local content folder + roll test in a playtest
vd = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy"); os.makedirs(vd, exist_ok=True)
im = Image.new("RGB", (256, 256), (240, 40, 40)); im.paste((255, 220, 0), (0, 0, 128, 128)); im.save(os.path.join(vd, "test.png"))
print(s.luau('''
local lib=workspace.Lib
local p=lib:FindFirstChild("T") or Instance.new("Part",lib) p.Name="T" p.Anchored=true p.Size=Vector3.new(3,3,.2) p.Position=Vector3.new(6,3,0)
p:ClearAllChildren() local d=Instance.new("Decal",p) d.Face=Enum.NormalId.Front d.Texture="rbxasset://bubbleboy/test.png" return "ok"'''))
print(s.text(s.tool("start_stop_play", {"is_start": True}))[:100]); time.sleep(5)
print(s.luau('''
local sg=game:GetService("StarterGui") pcall(function() sg:SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end)
local pg=game.Players.LocalPlayer and game.Players.LocalPlayer:FindFirstChild("PlayerGui") if pg then for _,g in pg:GetChildren() do if g:IsA("ScreenGui") then g.Enabled=false end end end
local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable
c.CFrame=CFrame.lookAt(Vector3.new(1,4,-9),Vector3.new(1,3,0))*CFrame.Angles(0,0,math.rad(90)) task.wait(1)
return tostring(c.CFrame)..tostring(c.ViewportSize)''', "Client"))
for i in range(4):
    t = time.time(); r = s.luau('workspace.CurrentCamera.FieldOfView=70 game:GetService("RunService").RenderStepped:Wait() return 1', "Client"); t2 = time.time()
    print(r, s.shot("../cap_land.jpg", None, None, "Client"), round(t2 - t, 2), round(time.time() - t2, 2))
im = Image.open("../cap_land.jpg"); print(im.size); im.rotate(90, expand=True).resize((540, 960)).save("../cap_rot.jpg")
print(s.text(s.tool("start_stop_play", {"is_start": False}))[:100])
s.close()
