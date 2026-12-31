"""Test pictures of Egg Hunt (characters, creature, places) without the film.
python eh_test.py <module> name1,name2,... tag [extra,modules]
<module> (src/<module>.luau) is loaded as "Film" and has F.test(name) -> sets the picture and F.cf. Each name gives look/<tag>_<name>.jpg, upright 1080x1920."""
import sys, os, time, json, io, hashlib
sys.stdout.reconfigure(encoding="utf-8")
import guard
from studio import Studio
from filmio import awake
from PIL import Image
R = "SHORT14_FOLDER/"
BASE = ["S12Manifest", "S12Props", "S5Props", "S5Props2", "Base", "People", "Cast10", "Cast12", "Kit12"]
OLD = ["S10Manifest", "Inkjaw", "Auto10", "Library", "Ink", "Places", "Home", "Cuts10", "Shots10", "T10a", "T10b", "T10c", "T10d", "T10e", "Test6", "Look", "LookRows", "Crook", "Places12", "Cam12", "Data12", "S12a", "S12b", "S12c", "S12d", "Act12", "World12", "T12a", "T12b", "Fix5"]
def put(s, mods, film):
    """edit mode: modules live in a folder of their own, people are a copy of the saved cast, everything built goes away at the next start"""
    src = {n: open(R + f"src/{n}.luau", encoding="utf-8").read() for n in mods}; src["Film"] = open(R + f"src/{film}.luau", encoding="utf-8").read()
    for n, t in src.items(): assert "]==]" not in t, n
    key = hashlib.md5(repr(sorted(src.items())).encode()).hexdigest()
    if s.luau(f'return (shared.F and shared.Fkey=="{key}") and "same" or "new"').strip().strip('"') == "same": print("modules already loaded", flush=True); return True
    s.luau('local h=game:GetService("ChangeHistoryService") h:SetEnabled(false) h:ResetWaypoints() shared.F=nil shared.chk=nil shared.away=nil shared.pic=nil shared.Fkey=nil pcall(function() game:GetService("StudioDeviceSimulatorService"):SetPixelDensityAsync(165) end) for _,o in workspace:GetChildren() do if not o:IsA("Terrain") and not o:IsA("Camera") then o:Destroy() end end task.wait(3) return 1') # old scene goes first, so two never lie in memory
    r = s.luau('''shared.Fkey=nil local RS=game:GetService("ReplicatedStorage") local SS=game:GetService("ServerStorage") shared.F=nil
if not SS:FindFirstChild("CastSaved") then local c=workspace.Cast:Clone() c.Name="CastSaved" c.Parent=SS end
for _,o in workspace:GetChildren() do if not o:IsA("Terrain") and not o:IsA("Camera") then o:Destroy() end end
local c=SS.CastSaved:Clone() c.Name="Cast" c.Parent=workspace for _,m in c:GetChildren() do if m.Name~="Hero" then m:Destroy() end end
do local o=RS:FindFirstChild("EH") if o then o:Destroy() end end local E=Instance.new("Folder") E.Name="EH" E.Parent=RS
''' + "\n".join(f'do local x=Instance.new("ModuleScript") x.Name="{n}" x.Source=[==[{t}]==] x.Parent=E end' for n, t in src.items()) + '''
local ok,F=xpcall(require,function(e) return debug.traceback(tostring(e)) end,E.Film) if not ok then return "FILM ERROR "..tostring(F) end shared.F=F shared.Fkey="''' + key + '''" return "ready"'''); print("modules", r[:1500], flush=True); return "ready" in r
VIEW = 'local v=game:GetService("StudioDeviceSimulatorService") for i=1,3 do local z=workspace.CurrentCamera.ViewportSize if z.X>z.Y then break end pcall(function() v:SetOrientationAsync(Enum.ScreenOrientation.LandscapeLeft) end) task.wait(.7) end '
CAM = 'local F=shared.F local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable if F.fov then c.FieldOfView=F.fov end c.CFrame=F.cf if shared.hold then shared.hold:Disconnect() end shared.hold=game:GetService("RunService").RenderStepped:Connect(function() c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end) '
def trim(pid=None):
    "only our own Studio: Windows puts its unused memory away, nothing is closed or changed"
    pid = pid or int(open(R + 'look/studio_pid.txt').read()); import ctypes; k = ctypes.windll.kernel32; k.OpenProcess.restype = ctypes.c_void_p; h = k.OpenProcess(0x1000 | 0x0400 | 0x0100, False, pid)
    if not h: print("  our Studio was not found", flush=True); return
    h = ctypes.c_void_p(h); b = ctypes.create_unicode_buffer(600); n = ctypes.c_ulong(600); k.QueryFullProcessImageNameW(h, 0, b, ctypes.byref(n)); ok = "RobloxStudioBeta" in b.value and ctypes.windll.psapi.EmptyWorkingSet(h); k.CloseHandle(h); print("  our Studio made smaller" if ok else "  not made smaller", flush=True)
def calm(maxwait=600):
    "brief section 0: no picture under 1.5 GB free, go on from 1.8 GB"
    t = time.time(); low = guard.memory()[0] < 1.5
    if low: print("  waits for memory", flush=True); trim()
    while low and time.time() - t < maxwait: time.sleep(2); low = guard.memory()[0] < 1.8
    assert not low, "memory stayed under 1.8 GB for %d s" % maxwait
def main(film, names, tag, extra=()):
    guard.start("eh_test", minutes=15, mingb=1.0, minpc=6); s = Studio(); out = []   # brief section 0: pause under 1.5 GB, end under 1.0 GB
    try:
        if not put(s, [m for m in BASE if m not in extra] + list(extra), film): print(s.text(s.tool("get_console_output", {}))[-2500:]); return
        for k, n in enumerate(names):
            calm(); awake(); r = s.luau(f'local ok,e=xpcall(shared.F.test,debug.traceback,"{n}") if ok then {CAM} end local P=shared.F.K and shared.F.K.placed local w=(P and P==shared.Fplace) and .8 or {5 if k == 0 else 3} shared.Fplace=P task.wait(w) if ok then {VIEW} {CAM} task.wait(.4) end return ok and "ok "..tostring(e or "") or "ERROR "..tostring(e)'); print(n, r[:900], flush=True)
            if r.startswith("ERROR"): continue
            p = R + f"look/{tag}_{n}"; m = s.shot(p + ".raw", dm="Edit"); im = Image.open(p + ".raw").convert("RGB"); W, H = im.size
            if W > H: im = im.transpose(Image.ROTATE_90)
            im.save(p + ".jpg", quality=92); im.close(); os.remove(p + ".raw"); out.append(p + ".jpg"); print("  ", im.size, "PORTRAIT VIEW" if W < H else "", flush=True)
    finally:
        try: s.luau('if shared.hold then shared.hold:Disconnect() shared.hold=nil end return "free"')
        except Exception: pass
        s.close()
    if out:
        ims = [Image.open(p) for p in out]; h = 960; w = [i.width * h // i.height for i in ims]; sh = Image.new("RGB", (sum(w), h)); x = 0
        for i, q in zip(ims, w): sh.paste(i.resize((q, h), Image.LANCZOS), (x, 0)); x += q
        sh.save(R + f"look/{tag}_sheet.jpg", quality=90); print("sheet", f"look/{tag}_sheet.jpg", sh.size)
    guard.report()
if __name__ == "__main__": main(sys.argv[1], sys.argv[2].split(","), sys.argv[3], sys.argv[4].split(",") if len(sys.argv) > 4 else ())
