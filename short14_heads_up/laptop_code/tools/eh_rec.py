"""Recorder of Short 13 (made from eh_rec.py by eh_mkrec.py): Studio films the wanted pictures, each carries its number as a code in a margin that is cut away.
python eh_rec.py look 1-36 amz tag     start, middle, end of SHOTS -> look folder and sheets tag_1.jpg ...
python eh_rec.py film 0 754 frames_v1  every picture from 0 to 753 that is not there yet (HOLD = seconds per picture, .3)
python eh_rec.py list 5,9,77 frames_v1 these pictures again"""
import sys, json, time, os, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding="utf-8")
ARGV = sys.argv[:]; sys.argv = [sys.argv[0], "x"]
import guard
from eh_look import cut, shots, C, load, R
must_pause = lambda: False
sys.argv = ARGV
from studio import Studio
from filmio import play, stop, awake
from PIL import Image, ImageDraw
FD = "HOME_FOLDER/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc"; FF = FD + "/ffmpeg.exe"; FP = FD + "/ffprobe.exe"; LOW = subprocess.BELOW_NORMAL_PRIORITY_CLASS
clip = lambda f: next(k for k in range(len(cut) - 1) if cut[k] <= f < cut[k + 1]) + 1
_pl = [c["place"] for c in C]
def place(n): return _pl[n - 1]
BIG = bool(os.environ.get("V2")) # version 2 is kept at 1800 x 3200 for the 4K
def pick(V, out, small=False):
    guard.check(); p = subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", V], capture_output=True, text=True, cwd=FD); W, H = map(int, p.stdout.strip().split(",")[:2]); hv = small and W > 2400; assert W * 9 <= H * 16 + 40, f"RECORD VIEW IS OFF ({W}x{H})"
    P = guard.popen([FF, "-v", "error", "-threads", "2", "-i", V] + (["-vf", "scale=iw/2:ih/2:flags=area"] if hv else []) + ["-f", "image2pipe", "-c:v", "rawvideo", "-pix_fmt", "rgb24", "-vsync", "0", "-"], stdout=subprocess.PIPE, cwd=FD); W, H = (W // 2, H // 2) if hv else (W, H); n = W * H * 3; w2, h2 = W * .97, W * .97 * 9 / 16; found = []; cur, held = None, []; y = int(H * (1 - .0072))
    def flush(c, b):
        im = Image.frombuffer("RGB", (W, H), b, "raw", "RGB", 0, 1).resize((960, 540) if small else (3200, 1800) if BIG else (1920, 1080), Image.LANCZOS, box=((W - w2) / 2, max(0, (H - h2) / 2), (W + w2) / 2, min(H, (H + h2) / 2))); im.transpose(Image.ROTATE_90).save(f"{out}/{c:04d}.jpg", quality=90 if small else 85 if BIG else int(os.environ.get("Q", 97)), subsampling=2 if os.environ.get("Q") else 0); found.append(c)
    while True:
        b = P.stdout.read(n)
        if len(b) < n: break
        c = []
        for j in range(16): x0, x1 = int(W * (.2 + j * .03 + .010)), int(W * (.2 + j * .03 + .020)); q = b[(y * W + x0) * 3:(y * W + x1) * 3]; c.append(sum(q) / len(q) / 255)
        code = None
        if c[0] > .6 and c[15] < .4:
            v = sum(1 << (j - 1) for j in range(1, 14) if c[j] > .5)
            if (bin(v).count("1") % 2 == 1) == (c[14] > .5) and v != 8191: code = v
        if code != cur:
            if cur is not None and held: flush(cur, held[-2] if len(held) > 1 else held[-1])
            cur, held = code, []
        if code is not None: held = (held + [b])[-2:]
    if cur is not None and held: flush(cur, held[-1])
    P.wait(); return found, W, H
TICK = [0]
def watch(): # Studio can lose an answer: end a run that is silent for 2 minutes
    import threading
    def w():
        TICK[0] = time.time()
        while time.time() - TICK[0] < 120: time.sleep(3)
        print("SILENT for 2 minutes, run ended: start again with the missing pictures", flush=True); os._exit(4)
    threading.Thread(target=w, daemon=True).start()
def record(frames, out, small=False, hold=.3, soft=2.0, far=16.0):
    """soft / far = seconds of rest after a cut in the same place / after a change of place"""
    os.makedirs(out, exist_ok=True); watch(); s = Studio(); load(s); T0 = time.time(); got = set()
    try:
        time.sleep(3); print("free", round(guard.memory()[0], 2), "GB before Play", flush=True)
        vs = s.luau('local v=workspace.CurrentCamera.ViewportSize return tostring(v.X/v.Y)'); assert float(vs) < 1.83, 'RECORD VIEW IS OFF ' + vs + ': python studio_view.py record'
        if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("film did not load")
        print("free", round(guard.memory()[0], 2), "GB film loaded", flush=True)
        s.luau('''local F=shared.F local pg=game.Players.LocalPlayer.PlayerGui
local g=Instance.new("ScreenGui") g.IgnoreGuiInset=true g.DisplayOrder=999 g.ScreenInsets=Enum.ScreenInsets.None g.Name="Code" g.Parent=pg
shared.cells={} for i=0,15 do local f=Instance.new("Frame") f.BorderSizePixel=0 f.Size=UDim2.fromScale(.03,.0145) f.Position=UDim2.fromScale(.2+i*.03,.9855) f.Parent=g shared.cells[i]=f end
function shared.code(n) local par=0 for q=0,12 do par=bit32.bxor(par,bit32.extract(n,q)) end for i=0,15 do local on = i==0 or (i<=13 and i>0 and bit32.extract(n,i-1)==1) or (i==14 and par==1) shared.cells[i].BackgroundColor3=on and Color3.new(1,1,1) or Color3.new(0,0,0) end end
local function fov() local c=workspace.CurrentCamera if c.FieldOfView~=shared.last then c.FieldOfView=2*math.deg(math.atan(math.tan(math.rad(c.FieldOfView)/2)/.97)) shared.last=c.FieldOfView end end shared.fov=fov
game:GetService("RunService"):BindToRenderStep("Film",3000,function() if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf fov() end end)
function shared.go(L,w,hold) shared.done=nil task.spawn(function() local R=game:GetService("RunService").RenderStepped for k,i in ipairs(L) do if w[k]>0 then shared.code(8191) for _=1,4 do R:Wait() end end shared.code(8191) shared.last=nil local ok,e=xpcall(F.at,debug.traceback,i/30) if not ok then shared.done=i.." "..e return end shared.fov()
 if w[k]>0 then shared.code(8191) local e=os.clock()+w[k] while os.clock()<e do R:Wait() end end shared.code(i) local e=os.clock()+hold repeat R:Wait() until os.clock()>=e end shared.code(8191) task.wait(.5) shared.done="ok" end) end
return "ready"''', "Client")
        rest = []
        for k, f in enumerate(frames):
            n = clip(f); p = clip(frames[k - 1]) if k else n; rest.append(0 if k and 0 < f - frames[k - 1] <= 4 and n == p else far if not k or _pl[n - 1] != _pl[p - 1] else soft)
        G, cur, sec = [], [], 0
        for k, f in enumerate(frames):
            c = hold + (0 if rest[k] == far else rest[k])
            if cur and (sec + c > 17.5 or rest[k] == far): G.append(cur); cur, sec = [], 0; c = hold # a new place starts a new part: its light rests before the recording
            cur.append(k); sec += c
        G.append(cur); print(len(frames), "pictures in", len(G), "parts", flush=True); TICK[0] = time.time()
        with ThreadPoolExecutor(1) as ex:
            J = []
            for gi, g in enumerate(G):
                if must_pause(): print("BATTERY LOW: paused before picture", frames[g[0]], flush=True); break
                for go in range(4):
                    awake(); t1 = time.time(); r0 = s.luau(f"shared.code(8191) shared.last=nil local ok,e=xpcall(shared.F.at,debug.traceback,{frames[g[0]]}/30) task.wait({far if gi == 0 or go or rest[g[0]] == far else soft + 1}) return ok and 'ok' or e", "Client")
                    if r0 != "ok": print("ERROR", frames[g[0]], r0[:600]); raise SystemExit(1)
                    t1 = time.time(); s.tool("video_capture", {"is_start": True, "datamodel_type": "Client"}); w = [0 if j == 0 else rest[k] for j, k in enumerate(g)]; s.luau("shared.go({%s},{%s},%s)" % (",".join(str(frames[k]) for k in g), ",".join(map(str, w)), hold), "Client")
                    while True:
                        time.sleep(.4); r = s.luau("return tostring(shared.done)", "Client"); TICK[0] = time.time()
                        if r != "nil": break
                    tx = s.text(s.tool("video_capture", {"is_start": False, "datamodel_type": "Client"})); v = json.loads(tx)["artifacts"]["video"] if tx.strip().startswith("{") else None; mb = os.path.getsize(v) / 1e6 if v else 0; bad = awake() or mb / (time.time() - t1) < (.02 if small else .08); print("STUDIO SAYS", tx[:300], flush=True) if not v else None
                    if r != "ok": print("ERROR", r[:700], flush=True)
                    if gi % 5 == 0 or bad: print("part", gi, frames[g[0]], frames[g[-1]], round(mb, 1), "MB", "BLANK, again" if bad else "good", round(time.time() - T0), "s", flush=True)
                    if not bad: break
                J.append(ex.submit(pick, v, out, small))
            m = s.luau('local m="" for k in shared.F.MISS do m=m..k.."," end return m', "Client"); print("missing faces:", m) if m.strip() else None
            t9 = time.time()
            while not all(j.done() for j in J) and time.time() - t9 < 600: TICK[0] = time.time(); time.sleep(.5) # converting is no silence
            for j in J: f, W, H = j.result(); got |= set(f)
    finally: stop(s); s.close()
    print("found", len(got), "of", len(frames), f"{W}x{H}", "missing", sorted(set(frames) - got)[:40], round(time.time() - T0), "s"); return got
def rng(a):
    L = []
    for p in a.split(","): x, *y = p.split("-"); L += range(int(x), int(y[0] if y else x) + 1)
    return L
def sheets(tag, items, folder, cols=8, w=270, per=16):
    h = w * 16 // 9
    for k in range(0, len(items), per):
        b = items[k:k + per]; sh = Image.new("RGB", (w * min(cols, len(b)), h * ((len(b) + cols - 1) // cols)))
        for i, (f, t) in enumerate(b):
            if not os.path.exists(f"{folder}/{f:04d}.jpg"): continue
            im = Image.open(f"{folder}/{f:04d}.jpg").convert("RGB").resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im); d.rectangle((0, 0, 70, 14), fill=(0, 0, 0)); d.text((3, 1), t, fill=(255, 255, 255)); d.line((0, h // 4, 9, h // 4), fill=(255, 0, 0)); d.line((w - 9, h // 4, w, h // 4), fill=(255, 0, 0)); sh.paste(im, (i % cols * w, i // cols * h))
        sh.save(R + f"look/{tag}_{k // per + 1}.jpg", quality=88); print("sheet", f"{tag}_{k // per + 1}", b[0][1], "-", b[-1][1])
if __name__ == "__main__":
    m = ARGV[1]; guard.start("eh_rec", minutes=45)
    if m == "look":
        tag = ARGV[4] if len(ARGV) > 4 else "l"; it = []
        for n in rng(ARGV[2]):
            a, z = shots[n - 1][0], shots[n - 1][1] - 1; it += [({"a": a, "m": (a + z) // 2, "z": z, "q": a + (z - a) // 4, "r": a + 3 * (z - a) // 4}[q], f"{n} {q}") for q in ARGV[3]]
        it = [(f, f"{t} {f}") for f, t in it]; record([f for f, _ in it], R + "look/f2", True, .4, .7, 3.5); sheets(tag, it, R + "look/f2", cols=9 if len(ARGV[3]) == 3 else 8, per=18 if len(ARGV[3]) == 3 else 16, w=216)
    elif m == "pics":
        L = rng(ARGV[2]); it = [(f, f"c{clip(f)} {f}") for f in L]; [os.remove(R + f"look/f2/{f:04d}.jpg") for f in L if os.path.exists(R + f"look/f2/{f:04d}.jpg")]; record(L, R + "look/f2", True, .8, .9, 4.5); sheets(ARGV[3], it, R + "look/f2", cols=int(ARGV[4]) if len(ARGV) > 4 else 6, per=12, w=320)
    elif m == "film": o = R + ARGV[4]; F = [f for f in range(int(ARGV[2]), int(ARGV[3])) if not os.path.exists(f"{o}/{f:04d}.jpg")]; record(F, o, hold=max(float(os.environ.get("HOLD", ".3")), .4 if len(F) < 500 else 0))
    elif m == "list": record(rng(ARGV[2]), R + ARGV[3], hold=float(os.environ.get("HOLD", ".3")))
    guard.report()
