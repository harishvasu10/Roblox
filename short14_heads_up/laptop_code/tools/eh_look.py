"""Load the film of Short 13 into Studio for PLAY mode. Cuts and shots come from the kit. Used by eh_rec.py."""
import sys, json, os
sys.stdout.reconfigure(encoding="utf-8")
import eh_test, eh_film
R = eh_test.R; C = json.load(open(R + "kit/egg_hunt_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; SH = json.load(open(R + "kit/egg_hunt_camera_frames.json", encoding="utf-8"))
cut = [c["startFrame"] for c in C] + [max(c["endFrame"] for c in C)]; END = cut[-1]; shots = [(s["startFrame"], s["endFrame"]) for s in SH]
MODS = [m for m in eh_test.BASE if m not in eh_film.EX] + eh_film.EX
def load(s):
    """empties the scene that was built in edit mode (Play would copy it), leaves the saved cast, puts the sources in"""
    src = {n: open(R + f"src/{n}.luau", encoding="utf-8").read() for n in MODS}; src["Film"] = open(R + "src/Film13.luau", encoding="utf-8").read()
    for n, t in src.items(): assert "]==]" not in t, n
    print(s.luau('''local RS=game:GetService("ReplicatedStorage") local SS=game:GetService("ServerStorage") if shared.hold then shared.hold:Disconnect() shared.hold=nil end shared.F=nil shared.Fkey=nil shared.chk=nil shared.Fplace=nil
if not SS:FindFirstChild("CastSaved") then return "NO SAVED CAST" end
for _,o in workspace:GetChildren() do if not o:IsA("Terrain") and not o:IsA("Camera") then o:Destroy() end end
local c=SS.CastSaved:Clone() c.Name="Cast" c.Parent=workspace for _,m in c:GetChildren() do if m.Name~="Hero" then m:Destroy() end end
local E=RS:FindFirstChild("EH") if E then E:Destroy() end
''' + "\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end local x=Instance.new("ModuleScript") x.Name="{n}" x.Source=[==[{t}]==] x.Parent=RS end' for n, t in src.items()) + '\nlocal H=game:GetService("ChangeHistoryService") H:ResetWaypoints() H:SetEnabled(false) game.Players.CharacterAutoLoads=false return "in"')[:300])
    for j in range(1, 5): # the smooth cameras (tools/in_smooth.py)
        f = R + f"src/Smooth{j}.luau"
        if os.path.exists(f): x = s.luau(f'local RS=game:GetService("ReplicatedStorage") local o=RS:FindFirstChild("Smooth{j}") if o then o:Destroy() end local x=Instance.new("ModuleScript") x.Name="Smooth{j}" x.Source=[==[' + open(f, encoding="utf-8").read() + ']==] x.Parent=RS return "smooth"'); assert x.startswith("smooth"), x[:300]
