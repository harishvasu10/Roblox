"""python lm_still.py lm_crawl_front,lm_stand [big]   test pictures -> ../pictures_test/<name>.jpg and one sheet ../sheet.jpg
big = full size (short video of the still picture, one frame out of it). Puts src/LockerMan, lm_manifest, Stage into the open place and plays it."""
import sys, time, os, json, subprocess
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import play, stop, awake
from PIL import Image, ImageChops, ImageStat
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; W = sys.argv[1].split(","); BIG = "big" in sys.argv[2:]; s = Studio(); os.makedirs(R + "pictures_test", exist_ok=True)
rd = lambda n: open(R + "src/" + n + ".luau", encoding="utf-8").read(); mods = {"LMManifest": rd("lm_manifest"), "LockerMan": rd("LockerMan"), "Stage": rd("Stage"), **{n: rd(n) for n in ("Places", "People", "Moves", "Arms") if os.path.exists(R + "src/" + n + ".luau")}, "Film": 'local ST = require(script.Parent:WaitForChild("Stage")) local LM = require(script.Parent.LockerMan) for _, n in {"LockerMan", "Hall"} do local o = workspace:FindFirstChild(n) if o then o:Destroy() end end LM.build(workspace, true) ST.hall(workspace) local RS = script.Parent for _, n in {"People", "Places", "Arms", "Moves"} do local m = RS:FindFirstChild(n) if m then ST[n] = require(m) ST[n].init(ST) end end ST.ready() return ST'}
print(s.luau('local RS=game:GetService("ReplicatedStorage") local pr=workspace:FindFirstChild("Probe") if pr then pr:Destroy() end\n' + "\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end local x=Instance.new("ModuleScript") x.Name="{n}" x.Source=[==[{c}]==] x.Parent=RS end' for n, c in mods.items()) + '\ngame.Players.CharacterAutoLoads=false return "in"')[:300])
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("did not load")
    print(s.luau('game:GetService("RunService"):BindToRenderStep("Film",3000,function() local F=shared.F if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end) return "hair "..tostring(shared.F.hairnote).." view "..tostring(workspace.CurrentCamera.ViewportSize)', "Client"))
    sh = Image.new("RGB", (540 * len(W), 960))
    last = None
    for i, k in enumerate(W):
        awake()
        r = s.luau(f'local ok,e=xpcall(shared.F.S.{k},debug.traceback) task.wait({6 if i == 0 else 3}) return ok and "ok "..table.concat(shared.F.LM.INFO,"  ") or e', "Client"); print(k, r[:900], flush=True)
        if BIG:
            s.tool("video_capture", {"is_start": True, "datamodel_type": "Client"}); time.sleep(3); v = json.loads(s.text(s.tool("video_capture", {"is_start": False, "datamodel_type": "Client"})))["artifacts"]["video"]
            D = "C:/Users/Admin/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/"; subprocess.run([D + "ffmpeg.exe", "-y", "-v", "error", "-ss", "1.8", "-i", v, "-frames:v", "1", R + "f.png"], cwd=D); im = Image.open(R + "f.png")
        else:
            for go in range(6):   # Studio sometimes hands back an old or black picture while its window is covered: wait and take it again
                s.shot(R + "f.jpg", None, None, "Client"); im = Image.open(R + "f.jpg").convert("RGB"); im.load(); th = im.resize((96, 54)); old = last is not None and max(ImageStat.Stat(ImageChops.difference(th, last)).mean) < 1.5
                if not old and max(ImageStat.Stat(th).mean) > 3: break
                print("  old or black picture, again", go, flush=True); awake(); time.sleep(3)
            else: print("  STILL OLD:", k)
            last = th
        im = im.convert("RGB").rotate(90, expand=True); print(im.size); im = im.resize((1080, 1920), Image.LANCZOS); im.save(R + f"pictures_test/{k}.jpg", quality=95, subsampling=0); sh.paste(im.resize((540, 960), Image.LANCZOS), (i * 540, 0))
    sh.save(R + "sheet.jpg", quality=90)
finally: stop(s); s.close()

