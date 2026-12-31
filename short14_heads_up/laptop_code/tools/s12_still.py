"""python s12_still.py front,face [FILM module, default CrookStill] [more modules, comma]   -> ../pictures_test/<name>.jpg and ../sheet.jpg
Each picture is taken as soon as it is new and steady, no long fixed waits."""
import sys, time, os
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import awake, stop
from PIL import Image, ImageChops, ImageStat
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"; W = sys.argv[1].split(","); film = sys.argv[2] if len(sys.argv) > 2 else "CrookStill"; more = [m for m in (sys.argv[3].split(",") if len(sys.argv) > 3 else []) if m]
rd = lambda n: open(R + "src/" + n + ".luau", encoding="utf-8").read(); T0 = time.time(); s = Studio()
mods = {"S12Manifest": rd("S12Manifest"), "Crook": rd("Crook"), "Base": rd("Base"), "People": rd("People"), "Film": rd(film), **{m: rd(m) for m in more}}
print(s.luau('local RS=game:GetService("ReplicatedStorage")\n' + "\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end local x=Instance.new("ModuleScript") x.Name="{n}" x.Source=[==[{c}]==] x.Parent=RS end' for n, c in mods.items()) + '\ngame.Players.CharacterAutoLoads=false return "in"')[:300])
thumb = lambda im: im.resize((96, 54)); diff = lambda a, b: max(ImageStat.Stat(ImageChops.difference(a, b)).mean)
TS = [0, 0]
def grab(): t0 = time.time(); s.shot(R + "f.jpg", None, None, "Client"); im = Image.open(R + "f.jpg").convert("RGB"); im.load(); TS[0] += 1; TS[1] += time.time() - t0; return im
try:
    awake(); print(s.text(s.tool("start_stop_play", {"is_start": True}))[:80]); r = ""
    for _ in range(20):
        time.sleep(1); r = s.luau('''local lp=game.Players.LocalPlayer if not lp then return "wait" end local pg=lp:WaitForChild("PlayerGui") for _,g in pg:GetChildren() do if g:IsA("ScreenGui") then g.Enabled=false end end
pcall(function() game:GetService("StarterGui"):SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end) local ok,F=xpcall(require,debug.traceback,game.ReplicatedStorage:WaitForChild("Film")) if not ok then return "FILM ERROR "..tostring(F) end shared.F=F
game:GetService("RunService"):BindToRenderStep("Film",3000,function() local F=shared.F if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end) return "ready"''', "Client")
        if "ready" in r or "FILM ERROR" in r: break
    print(r[:900], round(time.time() - T0), "s", flush=True)
    if "ready" not in r: print(s.text(s.tool("get_console_output", {}))[-2000:]); raise SystemExit("did not load")
    sh = Image.new("RGB", (540 * min(4, len(W)), 960 * ((len(W) + 3) // 4))); last = None
    for i, k in enumerate(W):
        r = s.luau(f'local ok,e=xpcall(shared.F.S.{k},debug.traceback) return ok and "ok" or e', "Client"); time.sleep(4 if i == 0 else 1.8)
        for go in range(5):   # one grab is enough when the picture is new and not black; the first one is taken twice, because textures still load
            im = grab(); b = thumb(im)
            if max(ImageStat.Stat(b).mean) > 3 and (diff(b, last) > .4 if last is not None else go > 0): break
            time.sleep(.6)
        last = b; im = im.rotate(90, expand=True) if im.width > im.height else im; print(k, r[:700], im.size, "tries", go + 1, "grabs", TS[0], round(TS[1], 1), "s, at", round(time.time() - T0), "s", flush=True); im = im.resize((1080, 1920), Image.LANCZOS); im.save(R + "pictures_test/" + k + ".jpg", quality=93, subsampling=0); sh.paste(im.resize((540, 960), Image.LANCZOS), (i % 4 * 540, i // 4 * 960))
    sh.save(R + "sheet.jpg", quality=88)
    print("\n".join(l for l in s.text(s.tool("get_console_output", {})).splitlines() if any(w in l.lower() for w in ("error", "fail", "exceed", "unable")) and "403" not in l)[-900:])
finally: stop(s); s.close(); print("total", round(time.time() - T0), "s")
