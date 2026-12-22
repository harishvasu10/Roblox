import sys, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from PIL import Image
s = Studio()
print("lib", s.luau('local o={} for _,x in workspace:GetDescendants() do if x:IsA("BasePart") then table.insert(o,x:GetFullName()..tostring(x.Position)) end end return o'))
print(s.text(s.tool("start_stop_play", {"is_start": True}))[:100]); time.sleep(5)
print(s.luau('''
local c=workspace.CurrentCamera
local RS=game:GetService("RunService")
_G.cf=CFrame.lookAt(Vector3.new(1,4,-9),Vector3.new(1,3,0))*CFrame.Angles(0,0,math.rad(90))
RS:BindToRenderStep("Film",Enum.RenderPriority.Last.Value+100,function() local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=_G.cf c.Focus=_G.cf end)
local n=0 local t0=os.clock() while os.clock()-t0<3 do RS.RenderStepped:Wait() n+=1 end
return {fps=n/3,parts=#workspace:GetDescendants(),type=tostring(c.CameraType),plr=#game.Players:GetPlayers()}''', "Client"))
t = time.time(); print(s.shot("../cap_a.jpg", None, None, "Client"), time.time() - t)
print("after", s.luau('return tostring(workspace.CurrentCamera.CFrame)', "Client"))
s.luau('settings().Rendering.QualityLevel=Enum.QualityLevel.Level10', "Client")
t = time.time(); print(s.shot("../cap_b.jpg", [1, 4, -9], [1, 3, 0], "Client"), time.time() - t)
print(s.text(s.tool("video_capture", {"is_start": True, "datamodel_type": "Client"}))[:100]); time.sleep(3)
print(s.text(s.tool("video_capture", {"is_start": False, "datamodel_type": "Client"}))[:900])
a = Image.open("../cap_a.jpg").resize((960, 540)); b = Image.open("../cap_b.jpg").resize((960, 540))
o = Image.new("RGB", (960, 1080)); o.paste(a, (0, 0)); o.paste(b, (0, 540)); o.save("../cap_ab.jpg")
print(s.text(s.tool("start_stop_play", {"is_start": False}))[:100]); s.close()
