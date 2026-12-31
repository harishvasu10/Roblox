"""python ml_still.py front,face,side [out folder]   test pictures of Mr. Lullaby -> ../pictures_test/<name>.jpg and ../sheet.jpg (Studio must have short14.rbxlx open)"""
import sys, time, os
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import play, stop, awake
from PIL import Image, ImageChops, ImageStat
R = "SHORT14_FOLDER/"; W = sys.argv[1].split(","); OUT = R + (sys.argv[2] if len(sys.argv) > 2 else "pictures_test") + "/"; os.makedirs(OUT, exist_ok=True); s = Studio()
rd = lambda n: open(R + "src/" + n + ".luau", encoding="utf-8").read()
mods = {"MLManifest": rd("ml_manifest"), "MLGown": rd("ml_gown"), "Lullaby": rd("Lullaby"), "Base": rd("Base"), "People": rd("People"), "Film": rd("MLStill")}
if os.environ.get("SET") == "town": mods.update({"Town": rd("Town"), "Film": rd("TownStill")}); mods.update({"Home": rd("Home")} if os.path.exists(R + "src/Home.luau") else {})
print(s.luau('local RS=game:GetService("ReplicatedStorage")\n' + "\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end local x=Instance.new("ModuleScript") x.Name="{n}" x.Source=[==[{c}]==] x.Parent=RS end' for n, c in mods.items()) + '\ngame.Players.CharacterAutoLoads=false return "in"')[:300])
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("did not load")
    s.luau('game:GetService("RunService"):BindToRenderStep("Film",3000,function() local F=shared.F if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end)', "Client")
    sh = Image.new("RGB", (540 * min(4, len(W)), 960 * ((len(W) + 3) // 4))); last = None
    for i, k in enumerate(W):
        awake(); r = s.luau(f'local ok,e=xpcall(shared.F.S.{k},debug.traceback) task.wait({7 if i == 0 else 2.5}) return ok and "ok neck "..tostring(shared.F.ML.neckLen).." head "..tostring(shared.F.ML.F.head.Position) or e', "Client"); print(k, r[:700], flush=True)
        for go in range(6):
            s.shot(R + "f.jpg", None, None, "Client"); im = Image.open(R + "f.jpg").convert("RGB"); im.load(); th = im.resize((96, 54)); old = last is not None and max(ImageStat.Stat(ImageChops.difference(th, last)).mean) < .6
            if not old and max(ImageStat.Stat(th).mean) > 3: break
            print("  old or black picture, again", go, flush=True); awake(); time.sleep(3)
        last = th; im = im.rotate(90, expand=True); im = im.resize((1080, 1920), Image.LANCZOS); im.save(OUT + k + ".jpg", quality=93, subsampling=0); sh.paste(im.resize((540, 960), Image.LANCZOS), (i % 4 * 540, i // 4 * 960))
    sh.save(R + "sheet.jpg", quality=88)
finally: stop(s); s.close()
