"""makes hu_recp.py (Play recorder of Short 14) out of in_recp.py (Egg Hunt); in_recp.py stays as it is"""
T = "SHORT14_FOLDER/tools/"; t = open(T + "in_recp.py", encoding="utf-8").read()
def R(a, b):
    global t
    assert t.count(a) >= 1, a[:80]; t = t.replace(a, b)
R("import eh_look, in_pick", "import hu_check, in_pick")
i = t.index("CUTS = (lambda"); j = t.index("\n", i)
t = t[:i] + '''CUTS = {0, 91, 119, 155, 219, 260, 313, 353, 422, 460, 542, 598, 668, 749, 825, 896, 963, 1027}
MODS = [m for m in eh_test.BASE if m not in hu_check.EX] + hu_check.EX
def load(s):
    "empties the scene built in edit mode (Play would copy it), leaves the saved cast, puts the sources of Film14 in"
    src = {n: open(R + f"src/{n}.luau", encoding="utf-8").read() for n in MODS}; src["Film"] = open(R + "src/Film14.luau", encoding="utf-8").read()
    for n, x in src.items(): assert "]==]" not in x, n
    r = s.luau("""local RS=game:GetService("ReplicatedStorage") local SS=game:GetService("ServerStorage") if shared.hold then shared.hold:Disconnect() shared.hold=nil end shared.F=nil shared.Fkey=nil shared.chk=nil shared.Fplace=nil
if not SS:FindFirstChild("CastSaved") then return "NO SAVED CAST" end
for _,o in workspace:GetChildren() do if not o:IsA("Terrain") and not o:IsA("Camera") then o:Destroy() end end
local c=SS.CastSaved:Clone() c.Name="Cast" c.Parent=workspace for _,m in c:GetChildren() do if m.Name~="Hero" then m:Destroy() end end
local E=RS:FindFirstChild("EH") if E then E:Destroy() end
""" + "\\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end local x=Instance.new("ModuleScript") x.Name="{n}" x.Source=[==[{x}]==] x.Parent=RS end' for n, x in src.items()) + '\\nlocal H=game:GetService("ChangeHistoryService") H:ResetWaypoints() H:SetEnabled(false) game.Players.CharacterAutoLoads=false return "in"'); print(r[:300]); assert "in" == r.strip().strip('"'), r[:500]''' + t[j:]
R("eh_look.load(s)", "load(s)"); R('os.environ.get("CAP", "0.9")', 'os.environ.get("CAP", "2.8")')
open(T + "hu_recp.py", "w", encoding="utf-8").write(t); print("hu_recp.py written")
