"""Load the film of Short 12 into Studio. Cuts and shots come from the kit. Used by s12_rec.py."""
import sys, json, os
sys.stdout.reconfigure(encoding="utf-8")
R = "SHORT14_FOLDER/"; C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; SH = json.load(open(R + "kit_v2/winner_pays_camera_v2_frames.json", encoding="utf-8")); SH = SH if isinstance(SH, list) else SH["shots"]
cut = [c["startFrame"] for c in C] + [max(c["endFrame"] for c in C)]; END = cut[-1]; shots = [(s["startFrame"], s["endFrame"]) for s in SH]
MODS = ["S12Manifest", "S12Props", "S5Props", "S5Props2", "Data12", "Base", "People", "Cast10", "Cast12", "Kit12", "Crook", "Places12", "Cam12", "S12a", "S12b", "S12c", "S12d", "Act12", "World12", "T12a", "T12b", "Fix5"]
def load(s):
    src = {n: open(R + f"src/{n}.luau", encoding="utf-8").read() for n in MODS if os.path.exists(R + f"src/{n}.luau")}; src["Film"] = open(R + "src/Film12.luau", encoding="utf-8").read()
    old = ["S10Manifest", "Inkjaw", "Auto10", "Library", "Ink", "Places", "Home", "Cuts10", "Shots10", "T10a", "T10b", "T10c", "T10d", "T10e", "Test6", "Look", "LookRows"]
    print(s.luau('local RS=game:GetService("ReplicatedStorage")\n' + "\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end end' for n in old) + "\n" + "\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end local x=Instance.new("ModuleScript") x.Name="{n}" x.Source=[==[{t}]==] x.Parent=RS end' for n, t in src.items()) + '\ngame.Players.CharacterAutoLoads=false return "in"')[:300])
