"""python render.py test t1,t2,...      stills -> ../sheet.jpg     python render.py clips a b [u]   one still per clip a..b at u of its length
   python render.py set 13,50,122 [u]  chosen clips     python render.py check   run every picture without photographing, list errors
   python render.py cells              little pictures for the wall of screens     python render.py frames i,j,...   exact pictures -> ../frames_full"""
import sys, time, os
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
from PIL import Image, ImageDraw
M = sys.argv[1]; s = Studio(); load(s)
def frame(t, extra=0):
    r = s.luau(f'local ok,e=xpcall(shared.F.at,debug.traceback,{t:.5f}) local R=game:GetService("RunService").RenderStepped R:Wait() R:Wait() local L=game:GetService("Lighting") local p,a=shared.F.cf.Position,L.Ambient local far=not shared.lp or (p-shared.lp).Magnitude>90 or a~=shared.la shared.lp,shared.la=p,a task.wait(far and {extra and 8 or 0} or {extra}) return ok and "ok" or e', "Client")
    if "ok" not in r[:4]: print("LUAU", t, r[:500], flush=True)
    s.shot("../f.jpg", None, None, "Client"); return Image.open("../f.jpg").convert("RGB").rotate(90, expand=True).resize((1080, 1920), Image.LANCZOS)
try:
    if not play(s): raise SystemExit("film did not load")
    s.luau('game:GetService("RunService"):BindToRenderStep("Film",3000,function() local F=shared.F if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end)', "Client")
    if M == "check":
        t0 = time.time(); print(s.luau(f'local seen,o={{}},{{}} for i=0,{END-1} do local ok,e=xpcall(shared.F.at,debug.traceback,i/30) if not ok then local k=string.sub(e,1,160) if not seen[k] then seen[k]=true o[#o+1]=i.." "..string.sub(e,1,420) end end if i%60==0 then task.wait() end end return #o.." different errors\\n"..table.concat(o,"\\n---\\n")', "Client", 600)[:6000], round(time.time() - t0), "s")
    elif M in ("test", "clips", "set"):
        mid = lambda n, u: CUT[n - 1] + u * (CUT[n] - CUT[n - 1])
        if M == "test": T = [(x, x) for x in map(float, sys.argv[2].split(","))]
        elif M == "set": T = [(n, mid(n, float(sys.argv[3]) if len(sys.argv) > 3 else .6)) for n in map(int, sys.argv[2].split(","))]
        else: T = [(n, mid(n, float(sys.argv[4]) if len(sys.argv) > 4 else .6)) for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1)]
        n = len(T); c = min(6, n); W, HH = 320, 569; sh = Image.new("RGB", (W * c, HH * ((n + c - 1) // c))); t0 = time.time(); os.makedirs("../stills", exist_ok=True)
        for i, (k, t) in enumerate(T):
            im = frame(t, 2.5); im.save(f"../stills/{k}.jpg", quality=90); q = im.resize((W, HH), Image.LANCZOS); d = ImageDraw.Draw(q); d.rectangle((0, 0, 60, 14), fill=(0, 0, 0)); d.text((3, 1), str(k), fill=(255, 255, 0)); [d.line((0, HH * y, W, HH * y), fill=(255, 0, 0)) for y in (.5, .59)]; sh.paste(q, ((i % c) * W, (i // c) * HH))
        sh.save("../sheet.jpg", quality=88); print("stills", n, round(time.time() - t0), "s")
    elif M == "cells":
        C = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy")
        for i in range(14):
            for j, b in enumerate("ab"): im = frame(900 + i + j * .5, 2); im.crop((150, 570, 930, 1350)).resize((160, 160), Image.LANCZOS).save(f"{C}/cell_{i}{b}.png")
        im.save("../cell_full.jpg")
    else:
        os.makedirs("../frames_full", exist_ok=True)
        for f in map(int, sys.argv[2].split(",")): frame(f / 30, 5).save(f"../frames_full/{f:04d}.jpg", quality=96, subsampling=0); print(f)
finally: stop(s); s.close()
