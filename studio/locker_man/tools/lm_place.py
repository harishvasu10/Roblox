"""python lm_place.py   stands the Locker Man and the hall in the open place (Edit mode, plain surfaces), so they are there when it is opened. The film code builds fresh ones in Play."""
from studio import Studio
s = Studio()
print(s.luau('''local MS=game:GetService("MaterialService") local t=MS:FindFirstChild("lmt") if t then t:Destroy() end
local RS=game:GetService("ReplicatedStorage") local LM=require(RS.LockerMan) LM.skin=function() end
for _,n in {"LockerMan","Hall"} do local o=workspace:FindFirstChild(n) if o then o:Destroy() end end
LM.build(workspace,false) LM.pose(CFrame.new(),LM.POSES.crawl)
local ok,e=pcall(function() local ST=require(RS.Stage) ST.hall(workspace) ST.night() end)
local n=0 for _ in workspace.LockerMan:GetDescendants() do n+=1 end
return game.Name.." | monster parts "..n.." | hall "..tostring(ok).." "..tostring(e).." "..(workspace:FindFirstChild("Hall") and #workspace.Hall:GetChildren() or 0).." | lmt "..tostring(MS:FindFirstChild("lmt"))'''))
s.close()
