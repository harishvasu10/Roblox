"""python lm_run.py jobs.txt [out sheet name] [wait]   one line = label | Luau run in Play (ST, S, LM, MV, PL, PE are ready). A label that starts with = only prints the answer, others are photographed.
Pictures: ../pictures_test/<label>.jpg and one sheet ../<sheet>.jpg"""
import sys, os, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import play, stop, awake
from PIL import Image, ImageChops, ImageStat, ImageDraw
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; J = [l.rstrip("\n").split("|", 1) for l in open(sys.argv[1], encoding="utf-8-sig") if "|" in l]; NAME = sys.argv[2] if len(sys.argv) > 2 else "sheet"; WAIT = float(sys.argv[3]) if len(sys.argv) > 3 else 1.6
src = open("lm_still.py", encoding="utf-8").read(); rd = lambda n: open(R + "src/" + n + ".luau", encoding="utf-8").read()
a = src.index('mods = {"LMManifest"'); mods = {}; ns = dict(rd=rd, os=os, R=R); exec(src[a:src.index("\n", a)], ns); mods = ns["mods"]
s = Studio()
s.luau('local RS=game:GetService("ReplicatedStorage")\n' + "\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end local x=Instance.new("ModuleScript") x.Name="{n}" x.Source=[==[{c}]==] x.Parent=RS end' for n, c in mods.items()) + '\ngame.Players.CharacterAutoLoads=false return "in"')
PRE = 'local ST=shared.F local S,LM,MV,PL,PE,AR=ST.S,ST.LM,ST.Moves,ST.Places,ST.People,ST.Arms local V3,CF,ANG=Vector3.new,CFrame.new,CFrame.Angles '
try:
    t0 = time.time()
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("did not load")
    s.luau('game:GetService("RunService"):BindToRenderStep("Film",3000,function() local F=shared.F if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end)', "Client")
    pics, last, first = [], None, True
    for lab, code in J:
        lab = lab.strip(); q = lab.startswith("="); awake()
        r = s.luau(PRE + f'local ok,e=xpcall(function() {code} end,debug.traceback) task.wait({.05 if q else (5 if first else WAIT)}) return (ok and "ok " or "BAD ")..tostring(e)', "Client")
        if q or not r.startswith("ok nil"): print(lab, r[:3000], flush=True)
        if q: continue
        first = False
        for go in range(5):
            t1 = time.time(); s.shot(R + "f.jpg", None, None, "Client"); print("  shot", lab, round(time.time() - t1, 1), "s", flush=True); im = Image.open(R + "f.jpg").convert("RGB"); im.load(); th = im.resize((96, 54)); old = last is not None and max(ImageStat.Stat(ImageChops.difference(th, last)).mean) < .12
            if not old and max(ImageStat.Stat(th).mean) > 2: break
            print("  same or black picture", lab, go, flush=True); time.sleep(1.5)
        last = th; im = im.rotate(90, expand=True).resize((1080, 1920), Image.LANCZOS); im.save(R + f"pictures_test/{lab}.jpg", quality=93); pics.append((lab, im.resize((360, 640), Image.LANCZOS)))
    if pics:
        C = min(8, len(pics)); W = Image.new("RGB", (360 * C, 640 * ((len(pics) + C - 1) // C)))
        for i, (l, p) in enumerate(pics): ImageDraw.Draw(p).text((8, 6), l, fill=(255, 255, 0)); W.paste(p, (i % C * 360, i // C * 640))
        W.save(R + NAME + ".jpg", quality=88)
    print("seconds", round(time.time() - t0))
finally: stop(s); s.close()
