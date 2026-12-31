"""Egg Hunt as running video in PLAY mode. Every picture stands still for HOLD seconds and carries its own number as a black/white code in a margin that is cut away.
python in_recp.py first last folder width(3840|3200|2560) [hold .3] [minutes 20]    -> film/<folder>/00000.jpg (upright)
Pictures that exist are kept. One part = one place and at most 17 s of video. LIST=1,2,3 instead of first last."""
import sys, os, json, time, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test, eh_film, eh_measure as mem
from studio import Studio
from filmio import awake, play, stop
import hu_check, in_pick
from PIL import Image
R = eh_test.R; FD = "HOME_FOLDER/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc"
a, b, fo, W0 = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]); HOLD = float(sys.argv[5]) if len(sys.argv) > 5 else .2; MIN = float(sys.argv[6]) if len(sys.argv) > 6 else 20
O = R + f"film/{fo}/"; H0 = W0 * 9 // 16; DENS = round(1920 * 165 * .97 / W0, 3); FREE = float(os.environ.get("FREE", "1.15"))
CUTS = {int(x) for x in __import__("re").findall(r"^\{(\d+),\d+,move=", open(R + "src/Data14.luau", encoding="utf-8").read(), __import__("re").M)} | {1770, 1834, 5092}   # with the cuts inside a shot
MODS = [m for m in eh_test.BASE if m not in hu_check.EX] + hu_check.EX
def load(s):
    "empties the scene built in edit mode (Play would copy it), leaves the saved cast, puts the sources of Film14 in"
    src = {n: open(R + f"src/{n}.luau", encoding="utf-8").read() for n in MODS}; src["Film"] = open(R + "src/Film14.luau", encoding="utf-8").read()
    if os.environ.get("SMALL"):
        q = "p.TextureID = wfile(set .. \"_c\") local s = app[set]"; assert src["Room14"].count(q) == 1; src["Room14"] = src["Room14"].replace(q, "p.TextureID = wfile(set .. \"_c\") if set then return p end local s = app[set]")
        for x in ("_c", "_n2", "_r"):
            q = f'img(RM.WP .. set .. "{x}.png")'; assert src["Room14"].count(q) == 1; src["Room14"] = src["Room14"].replace(q, f'img(RM.WP .. set .. "{x}h.png")')
    for n, x in src.items(): assert "]==]" not in x, n
    r = s.luau("""local RS=game:GetService("ReplicatedStorage") local SS=game:GetService("ServerStorage") if shared.hold then shared.hold:Disconnect() shared.hold=nil end shared.F=nil shared.Fkey=nil shared.chk=nil shared.Fplace=nil
if not SS:FindFirstChild("CastSaved") then return "NO SAVED CAST" end
for _,o in workspace:GetChildren() do if not o:IsA("Terrain") and not o:IsA("Camera") then o:Destroy() end end
local c=SS.CastSaved:Clone() c.Name="Cast" c.Parent=workspace for _,m in c:GetChildren() do if m.Name~="Hero" then m:Destroy() end end
local E=RS:FindFirstChild("EH") if E then E:Destroy() end
""" + "\n".join(f'do local o=RS:FindFirstChild("{n}") if o then o:Destroy() end local x=Instance.new("ModuleScript") x.Name="{n}" x.Source=[==[{x}]==] x.Parent=RS end' for n, x in src.items()) + '\nlocal H=game:GetService("ChangeHistoryService") H:ResetWaypoints() H:SetEnabled(false) game.Players.CharacterAutoLoads=false return "in"'); print(r[:300]); assert "in" == r.strip().strip('"'), r[:500]
CODE = '''settings().Rendering.QualityLevel=Enum.QualityLevel.Level21 task.wait(1) local F=shared.F local c=workspace.CurrentCamera local RSv=game:GetService("RunService")
if shared.hold then shared.hold:Disconnect() shared.hold=nil end local SG=game.Players.LocalPlayer.PlayerGui local o=SG:FindFirstChild("Code") if o then o:Destroy() end
local g=Instance.new("ScreenGui") g.IgnoreGuiInset=true g.DisplayOrder=999 g.ScreenInsets=Enum.ScreenInsets.None g.Name="Code" g.Parent=SG
shared.cells={} for i=0,17 do local f=Instance.new("Frame") f.BorderSizePixel=0 f.Size=UDim2.fromScale(.03,.0145) f.Position=UDim2.fromScale(.2+i*.03,.9855) f.Parent=g shared.cells[i]=f end
function shared.code(n) local par=0 for q=0,14 do par=bit32.bxor(par,bit32.extract(n,q)) end for i=0,17 do local on=i==0 or (i>0 and i<=15 and bit32.extract(n,i-1)==1) or (i==16 and par==1) shared.cells[i].BackgroundColor3=on and Color3.new(1,1,1) or Color3.new(0,0,0) end end
pcall(function() RSv:UnbindFromRenderStep("Film") end) RSv:BindToRenderStep("Film",3000,function() if F.cf and shared.fv then c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf c.FieldOfView=shared.fv end end)
function shared.pose(i) shared.code(32767) local ok,e=xpcall(F.at,debug.traceback,i/30) if not ok then return tostring(e) end shared.fv=2*math.deg(math.atan(math.tan(math.rad(c.FieldOfView)/2)/.97)) c.CFrame=F.cf c.FieldOfView=shared.fv return nil end
function shared.go(L,w,hold) shared.done=nil task.spawn(function() local S=RSv.RenderStepped for k,i in ipairs(L) do local e=shared.pose(i) if e then shared.done=i.." "..e return end
 S:Wait() if w[k]>0 then local z=os.clock()+w[k] while os.clock()<z do S:Wait() end end S:Wait() shared.code(i) local z=os.clock()+hold local n=0 repeat S:Wait() n+=1 until os.clock()>=z and n>=3 end shared.code(32767) task.wait(1.2) shared.done="ok" end) end
return "ready "..tostring(settings().Rendering.QualityLevel)'''
if W0 > 2000:   # 4K recordings are 2144 high: thinner marks closer to the edge, else they reach 5 points into the used part
    assert CODE.count('(.03,.0145)') == 1 and CODE.count('.9855') == 1; CODE = CODE.replace('(.03,.0145)', '(.03,.009)').replace('.9855', '.991')
def pick(V):
    p = subprocess.run([FD + "/ffprobe.exe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,avg_frame_rate,bit_rate", "-of", "csv=p=0", V], capture_output=True, text=True, cwd=FD); W, H = map(int, p.stdout.strip().split(",")[:2])
    P = guard.popen([FD + "/ffmpeg.exe", "-v", "error", "-threads", "2", "-i", V, "-f", "image2pipe", "-c:v", "rawvideo", "-pix_fmt", "rgb24", "-vsync", "0", "-"], stdout=subprocess.PIPE, cwd=FD); n = W * H * 3; w2 = W * .97; h2 = w2 * 9 / 16; got, cur, held, y = [], None, [], int(H * (1 - (.0045 if W0 > 2000 else .0072)))
    def flush(c, d):
        im = Image.frombuffer("RGB", (W, H), d, "raw", "RGB", 0, 1).resize((W0, H0), Image.LANCZOS, box=((W - w2) / 2, max(0, (H - h2) / 2), (W + w2) / 2, min(H, (H + h2) / 2))); im.transpose(Image.ROTATE_90).save(O + f"{c:05d}.jpg", quality=93, subsampling=0); got.append(c)
    k = 0
    while True:
        d = P.stdout.read(n)
        if len(d) < n: break
        k += 1; c = []
        for j in range(18): x0, x1 = int(W * (.2 + j * .03 + .010)), int(W * (.2 + j * .03 + .020)); q = d[(y * W + x0) * 3:(y * W + x1) * 3]; c.append(sum(q) / len(q) / 255)
        code = None
        if c[0] > .6 and c[17] < .4:
            v = sum(1 << (j - 1) for j in range(1, 16) if c[j] > .5)
            if (bin(v).count("1") % 2 == 1) == (c[16] > .5) and v != 32767: code = v
        if code != cur:
            if cur is not None and held: flush(cur, held[-2] if len(held) > 1 else held[-1])
            cur, held = code, []
        if code is not None: held = (held + [d])[-2:]
    if cur is not None and held: flush(cur, held[-1])
    P.wait(); return got, W, H, k, p.stdout.strip()
def main():
    os.makedirs(O, exist_ok=True); L = [int(x) for x in os.environ["LIST"].split(",")] if os.environ.get("LIST") and "-" not in os.environ["LIST"] else [i for p in os.environ["LIST"].split(",") for i in range(int(p.split("-")[0]), int(p.split("-")[-1]) + 1)] if os.environ.get("LIST") else list(range(a, b)); L = [i for i in L if not os.path.exists(O + f"{i:05d}.jpg")]; print(len(L), "pictures, density", DENS)
    if not L: return
    guard.start("eh_film", minutes=MIN + 5, mingb=.8, minpc=5); s = Studio(); G = subprocess.Popen([sys.executable, "-u", "in_guard.py", str(os.getpid())]); mem.cap(mem.pid(), float(os.environ.get("CAP", "2.8"))); t0 = time.time(); tot = 0; tr = tp = 0; low = 99
    try:
        load(s)
        print("free %.2f before Play" % guard.memory()[0], s.luau(f'local r=settings().Rendering r.EditQualityLevel=Enum.QualityLevel.Level21 r.QualityLevel=Enum.QualityLevel.Level21 local v=game:GetService("StudioDeviceSimulatorService") v:SetDeviceAsync("Shorts_1080x1920") task.wait(.4) v:SetOrientationAsync(Enum.ScreenOrientation.LandscapeLeft) v:SetPixelDensityAsync({DENS}) task.wait(1) return tostring(workspace.CurrentCamera.ViewportSize)')); q = time.time(); assert play(s), s.text(s.tool("get_console_output", {}))[-2000:]; print("Play after %.0f s, free %.2f" % (time.time() - q, guard.memory()[0]), flush=True); mem.trim(mem.pid()); r = s.luau(CODE, "Client"); print(r[:300]); assert r == "ready Enum.QualityLevel.Level21", r
        k = 0; place = None; pool = ThreadPoolExecutor(1); jobs = []; PAR = os.environ.get("PAR") == "1"
        base0 = len(L)
        while True:
            if k >= len(L):
                while jobs: n, z = jobs.pop(0).result(); tot += n; tp += z
                M = [i for i in L[:base0] if not os.path.exists(O + f"{i:05d}.jpg")]
                if not M or len(L) > base0 + 200: break
                print("again:", M[:20], flush=True); L += M
            if os.path.exists(eh_test.R + "look/stop_rec"): print("stop asked", flush=True); break
            if time.time() - t0 > MIN * 60: print("time over at", L[k]); break
            f = guard.memory()[0]; low = min(low, f)
            if not mem.care(240): print("MEMORY: my Studio was closed or it never got calm at", L[k]); break
            awake(); r = s.luau(f'local e=shared.pose({L[k]}) task.wait(.3) return e or tostring(shared.F.K.placed).."|"..tostring(shared.F.K.n)', "Client")
            if "|" not in r: print("ERROR", L[k], r[:700]); break
            if r.split("|")[0] != place: s.luau("task.wait(5) return 1", "Client"); place = r.split("|")[0]
            g = L[k:k + (20 if os.environ.get('STILL') else min(int(os.environ.get('CHUNK', '999')), max(1, int(17 / (HOLD + .12)))))]; q0 = time.time(); m = s.text(s.tool("video_capture", {"is_start": True, "datamodel_type": "Client"}))
            w = [.45 if j and 1 < g[j] - g[j - 1] <= 12 and not any(c in CUTS for c in range(g[j - 1] + 1, g[j] + 1)) else (.9 if os.environ.get('STILL') else 3.2 if os.environ.get('SMALL') else 1.6) if j and (g[j] != g[j - 1] + 1 or g[j] in CUTS) else 0 for j in range(len(g))]; w[0] = .6; s.luau("shared.go({%s},{%s},%s) return 1" % (",".join(map(str, g)), ",".join(map(str, w)), HOLD), "Client")
            while True:
                time.sleep(.4); low = min(low, guard.memory()[0]); r = s.luau("return tostring(shared.done)", "Client")
                if r != "nil": break
                if time.time() - q0 > 90: r = "silent"; break
            tx = s.text(s.tool("video_capture", {"is_start": False, "datamodel_type": "Client"}))
            if r != "ok" or not tx.strip().startswith("{"): print("STUDIO SAYS start:", m[:200], "| run:", r[:500], "| end:", tx[:400]); break
            v = json.loads(tx)["artifacts"]["video"]; q1 = time.time(); tr += q1 - q0; k += len(g)
            def unpack(v, g, q0, q1):
                q = time.time(); got, nf = in_pick.pick(v, O, W0, "2"); miss = sorted(set(g) - set(got)); print(f"{time.strftime('%H:%M:%S')} {g[0]}-{g[-1]}: {len(got)} of {len(g)}, {os.path.getsize(v) / 1e6:.0f} MB {nf} frames, recording {q1 - q0:.0f} s, unpacking {time.time() - q:.0f} s, free {guard.memory()[0]:.2f}", "missing " + str(miss[:12]) if miss else "", flush=True); return len(got), time.time() - q
            jobs.append(pool.submit(unpack, v, g, q0, q1))
            while jobs and (not PAR or len(jobs) > 1 or guard.memory()[0] < 1.7): n, z = jobs.pop(0).result(); tot += n; tp += z
        while jobs: n, z = jobs.pop(0).result(); tot += n; tp += z
        again = [i for i in L if not os.path.exists(O + f"{i:05d}.jpg")]
        if k >= len(L) and again: print("AGAIN", again)
        print(f"{tot} pictures in {time.time() - t0:.0f} s, recording {tr / max(1, tot):.2f} + unpacking {tp / max(1, tot):.2f} s a picture, lowest free {low:.2f}, private {mem.proc(mem.pid())[1]:.2f}")
    finally:
        try: stop(s)
        except Exception: pass
        s.close()
if __name__ == "__main__": main()
