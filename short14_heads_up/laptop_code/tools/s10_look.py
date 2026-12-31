"""python s10_look.py 1-10 [a|m|z|amz] [tag]   small pictures of clips (start, middle, end), sheets go to the look folder.  python s10_look.py cuts  writes Cuts10.luau"""
import sys, json, time, os
sys.stdout.reconfigure(encoding="utf-8")
R = "SHORT14_FOLDER/"; J = json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8")); J = J if isinstance(J, list) else J["clips"]
cut = [c["startFrame"] for c in J] + [4993]; tk = [int(str(c["take"]).strip("T")) for c in J]
open(R + "src/Cuts10.luau", "w").write("return {cut = {" + ",".join(map(str, cut)) + "}, take = {" + ",".join(map(str, tk)) + "}}")
if sys.argv[1] == "cuts": raise SystemExit
from studio import Studio
from filmio import play, stop, awake
from PIL import Image, ImageDraw, ImageChops, ImageStat
MODS = {"S10Manifest": "s10_manifest", "Inkjaw": "Slim", "Auto10": os.environ.get("AUTO", "Auto10"), "Base": "Base", "People": "People", "Cast10": "Cast10", "Library": "Library", "Ink": "Ink", "Places": "Places", "Home": "Home", "Cuts10": "Cuts10", "Shots10": os.environ.get("SHOTS", "Shots10"), "T10a": "T10a", "T10b": "T10b", "T10c": "T10c", "T10d": "T10d", "T10e": "T10e", "Test6": "Test6" if os.environ.get("TEST6") else "none", "Look": "Look" if os.environ.get("LOOK") else "none", "LookRows": "LookRows" if os.environ.get("LOOK") else "none", "Film": "Film10"}
def load(s): print(s.luau('local RS=game:GetService("ReplicatedStorage")\n' + "\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end local x=Instance.new("ModuleScript") x.Name="{n}" x.Source=[==[{open(R + "src/" + f + ".luau", encoding="utf-8").read()}]==] x.Parent=RS end' for n, f in MODS.items() if os.path.exists(R + "src/" + f + ".luau")) + "\n" + "\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end end' for n, f in MODS.items() if f == "none") + '\ngame.Players.CharacterAutoLoads=false return "in"')[:300])
if __name__ == "__main__":
    W = []
    for p in sys.argv[1].split(","): a, *b = p.split("-"); W += range(int(a), int(b[0] if b else a) + 1)
    wh = sys.argv[2] if len(sys.argv) > 2 else "m"; tag = sys.argv[3] if len(sys.argv) > 3 else "l"; os.makedirs(R + "look", exist_ok=True); s = Studio(); load(s); F = []
    for n in W:
        a, z = cut[n - 1], cut[n] - 1
        for q in wh: F.append((n, q, {"a": a, "m": (a + z) // 2, "z": z}[q]))
    try:
        if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("did not load")
        s.luau('game:GetService("RunService"):BindToRenderStep("Film",3000,function() local F=shared.F if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end)', "Client"); last = None; P = []; pl = None; T0 = time.time()
        for n, q, f in F:
            place = "h" if 11 <= n <= 13 or 28 <= n <= 33 or n > 152 else "d" if 10 < n < 28 else "n"; w = 4 if place != pl else .7; pl = place
            t1 = time.time(); r = s.luau(f'local ok,e=xpcall(shared.F.at,debug.traceback,{f}/30) task.wait({w}) local m="" for k in shared.F.MISS do m=m..k.."," end return ok and "ok "..m or e', "Client")
            if not r.startswith("ok") or len(r) > 4: print(n, q, r[:500], flush=True)
            t2 = time.time()
            for go in range(4):
                s.shot(R + "f.jpg", None, None, "Client"); im = Image.open(R + "f.jpg").convert("RGB"); im.load(); th = im.resize((96, 54))
                if last is None or max(ImageStat.Stat(ImageChops.difference(th, last)).mean) > .15: break
                awake(); time.sleep(.8)
            print(n, q, "s", round(t2 - t1, 1), round(time.time() - t2, 1), flush=True) if len(P) < 5 else None; last = th; im = im.rotate(90, expand=True).resize((360, 640), Image.LANCZOS); d = ImageDraw.Draw(im); d.rectangle((0, 0, 62, 20), fill=(0, 0, 0)); d.text((4, 4), f"{n} {q} {f}", fill=(255, 255, 255)); d.line((0, 160, 12, 160), fill=(255, 0, 0)); d.line((348, 160, 360, 160), fill=(255, 0, 0)); P.append(im)
        if os.environ.get('FPS'): print(s.luau(open(os.environ['TEMP'] + '/fps.luau').read(), 'Client'))
        for k in range(0, len(P), 12):
            b = P[k:k + 12]; sh = Image.new("RGB", (360 * 6, 640 * ((len(b) + 5) // 6)))
            for i, m in enumerate(b): sh.paste(m, (i % 6 * 360, i // 6 * 640))
            sh.save(R + f"look/{tag}_{k // 12 + 1}.jpg", quality=88); print("sheet", k // 12 + 1)
        print("pictures", len(P), round(time.time() - T0), "s")
    finally: stop(s); s.close()
