"""python eh_film.py first last step folder [minutes] [again] : films pictures first..last-1 of the film in EDIT mode, one exact picture at a time, into film/<folder>/00000.jpg (1080x1920).
Pictures that exist are kept unless "again". Ends by itself after [minutes] (default 9); start again to go on."""
import sys, os, time, io, hashlib
sys.stdout.reconfigure(encoding="utf-8")
import guard
from studio import Studio
from filmio import awake
from PIL import Image, ImageStat
from concurrent.futures import ThreadPoolExecutor
import eh_test, eh_measure as mem
R = eh_test.R; EX = "EHProps,EHManifest,Cast13,Cast13b,Clutch,Places13,Places13b,Places13c,Data13,Cam13,Act13,S13a,S13b,S13c,S13d,S13e,S13f,S14a,S14b,S14c".split(",")
EX = [m for m in EX if os.path.exists(R + f"src/{m}.luau")]
def store(im, p, dens):
    if im.width > im.height: im = im.transpose(Image.ROTATE_90)
    if dens == 165 and im.size != (1080, 1920): im = im.resize((1080, 1920), Image.LANCZOS)
    im.save(p + ".tmp", "JPEG", quality=95, subsampling=0); im.close(); os.remove(p + ".raw"); os.replace(p + ".tmp", p + ".jpg")
def main():
    a, b, st, fo = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; mins = float(sys.argv[5]) if len(sys.argv) > 5 else 9; again = "again" in sys.argv
    D = R + f"film/{fo}/"; os.makedirs(D, exist_ok=True); L = [i for i in range(a, b, st) if again or not os.path.exists(D + f"{i:05d}.jpg")]; L = [int(x) for x in os.environ["LIST"].split(",")] if os.environ.get("LIST") else L; print(len(L), "pictures to film")
    if not L: return
    BL = {int(k): v for k, v in __import__('json').load(open(os.environ['BLUR'])).items()} if os.environ.get('BLUR') else {}
    guard.start("eh_film", minutes=mins + 2, mingb=.8, minpc=5); s = Studio(); t0 = time.time(); n = 0; last = None; hits = 0; tm = [0, 0, 0]; pool = ThreadPoolExecutor(1); job = None
    try:
        if not eh_test.put(s, [m for m in eh_test.BASE if m not in EX] + EX, "Film13"): return
        dens = int(os.environ.get("DENS", "165")); print(s.luau(f'local r=settings().Rendering r.EditQualityLevel=Enum.QualityLevel.Level21 r.QualityLevel=Enum.QualityLevel.Level21 local v=game:GetService("StudioDeviceSimulatorService") v:SetDeviceAsync("Shorts_1080x1920") task.wait(.4) v:SetOrientationAsync(Enum.ScreenOrientation.LandscapeLeft) v:SetPixelDensityAsync({dens}) task.wait(1) return "density {dens} "..tostring(workspace.CurrentCamera.ViewportSize)')); t1 = time.time(); s.luau('if shared.hold then shared.hold:Disconnect() shared.hold=nil end shared.Fplace=nil shared.Fshot=nil return 1')
        for i in L:
            if time.time() - t0 > mins * 60: print("time over, next picture", i); break
            if not mem.care(): print("MEMORY too low, my Studio has to be closed, next picture", i, flush=True); break
            if awake(): hits += 1
            NB = BL.get(i, 1); acc = None
            for sb in range(NB):
                q0 = time.time(); r = s.luau(f'''local F=shared.F local t={i + .95 * sb / NB}/30 local P0=shared.Fplace local ok,e=xpcall(F.at,debug.traceback,t) if not ok then return "ERROR "..tostring(e) end F.fov=workspace.CurrentCamera.FieldOfView
local n=F.K.n local P=F.K.placed local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=F.fov c.CFrame=F.cf
if not shared.hold then local U=game:GetService("CoreGui"):FindFirstChild("DraggerUI") shared.hold=game:GetService("RunService").RenderStepped:Connect(function() if U then for _,d in U:GetDescendants() do if d:IsA("GuiBase3d") then d.Visible=false elseif d:IsA("Highlight") then d.Enabled=false end end end c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end) end
local w=P~=P0 and {5 if os.environ.get("DENS") is None else 2.5} or n~=shared.Fshot and {1.5 if os.environ.get("DENS") is None else .4} or 0 shared.Fplace=P shared.Fshot=n if w>0 then task.wait(w) end if w>=1 or {n % 50}==0 then {eh_test.VIEW} c.CFrame=F.cf end
for k=1,2 do game:GetService("RunService").RenderStepped:Wait() end return "ok "..n''')
                if not r.startswith("ok"): print(i, r[:900]); break
                p = D + f"{i:05d}"; q1 = time.time(); m = s.shot(p + ".raw", dm="Edit"); q2 = time.time(); im = Image.open(p + ".raw").convert("RGB")
                # black, one-coloured or the same as the last picture: take it again, at most 4 times, then stop
                for k in range(5):
                    st_ = ImageStat.Stat(im.resize((108, 192), Image.BILINEAR, reducing_gap=1)); key = hashlib.md5(im.tobytes()).hexdigest(); bad = sum(st_.mean) < 24 or max(st_.stddev) < 5 or key == last
                    if not bad: break
                    if k == 4: print("STOP: picture", i, "is black or repeated", flush=True); im.close(); os.remove(p + ".raw"); raise SystemExit
                    hits += 1; print("again", i, flush=True); awake(); time.sleep(1.5); s.luau('workspace.CurrentCamera.CFrame=shared.F.cf for k=1,4 do game:GetService("RunService").RenderStepped:Wait() end return 1'); s.shot(p + ".raw", dm="Edit"); im = Image.open(p + ".raw").convert("RGB")
                last = key; acc = im if acc is None else Image.blend(acc, im, 1 / (sb + 1))
            if not r.startswith('ok'): break
            im = acc
            if job: job.result()
            job = pool.submit(store, im, p, dens); q3 = time.time(); tm = [tm[0] + q1 - q0, tm[1] + q2 - q1, tm[2] + q3 - q2]; n += 1
            if n % 50 == 0: print(i, n, "pictures", round((time.time() - t1) / n, 2), "s each, free", round(guard.memory()[0], 1), "GB", flush=True)
        if job: job.result()
        print("scene, picture, check:", [round(x / max(1, n), 2) for x in tm]); print("filmed", n, "in", round(time.time() - t1), "s,", round((time.time() - t1) / max(1, n), 2), "s each, window or picture trouble:", hits, "| memory:", {k: round(v, 2) for k, v in mem.LOG.items()})
    finally:
        pool.shutdown()
        try: s.luau('if shared.hold then shared.hold:Disconnect() shared.hold=nil end shared.Fplace=nil shared.Fshot=nil game:GetService("StudioDeviceSimulatorService"):SetPixelDensityAsync(165) return "free"')
        except Exception: pass
        s.close()
    guard.report()
if __name__ == "__main__": main()
