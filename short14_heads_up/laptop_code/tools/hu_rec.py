"""Fast filming of Short 14 in EDIT mode (no Play, so no second scene in memory): Studio's own video recorder runs while every picture stands still for a moment.
Each picture carries its number as black and white plates in a 3 % margin that is cut away; pictures without a clean number are never kept.
python hu_rec.py first last+1 folder [hold] [again]      LIST=5,9,77 films only these.  -> film/<folder>/00000.jpg, 1080x1920"""
import sys, os, json, time, subprocess; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test, hu_check
from studio import Studio
from filmio import awake
from PIL import Image
R = eh_test.R; FD = "HOME_FOLDER/Downloads/roblox_studio_always_wrong/captions_kit/node_modules/@remotion/compositor-win32-x64-msvc"; FF, FP = FD + "/ffmpeg.exe", FD + "/ffprobe.exe"
CUTS = [0, 91, 119, 155, 219, 260, 313, 353, 422, 460, 542, 598, 668, 749, 825, 896, 963, 1027]; shot = lambda f: sum(c <= f for c in CUTS)
SETUP = r'''local F=shared.F local o=workspace:FindFirstChild("HUcode") if o then o:Destroy() end local g=Instance.new("Folder") g.Name="HUcode" g.Parent=workspace shared.cells={}
for i=0,15 do local p=Instance.new("Part") p.Anchored=true p.CanCollide=false p.CanQuery=false p.CanTouch=false p.CastShadow=false p.Material=Enum.Material.Neon p.Parent=g shared.cells[i]=p end
if shared.hold then shared.hold:Disconnect() shared.hold=nil end
local function show(n) local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=2*math.deg(math.atan(math.tan(math.rad(F.fov)/2)/.97)) c.CFrame=F.cf
 local th=math.tan(math.rad(c.FieldOfView)/2) local a=16/9 local par=0 for q=0,12 do par=bit32.bxor(par,bit32.extract(n,q)) end
 for i=0,15 do local on=i==0 or (i<=13 and i>0 and bit32.extract(n,i-1)==1) or (i==14 and par==1) local p=shared.cells[i] p.Color=on and Color3.new(1,1,1) or Color3.new(0,0,0) p.Material=on and Enum.Material.Neon or Enum.Material.SmoothPlastic p.Size=Vector3.new(.0303*2*th*a,.016*2*th,.002) p.CFrame=F.cf*CFrame.new((2*(.215+i*.03)-1)*th*a,(1-2*.993)*th,-1) end end shared.show=show
shared.hold=game:GetService("RunService").RenderStepped:Connect(function() if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end)
function shared.go(L,w,n) shared.done=nil task.spawn(function() local S=game:GetService("RunService").RenderStepped for k,i in ipairs(L) do local ok,e=xpcall(F.at,debug.traceback,i/30) if not ok then shared.done=i.." "..tostring(e) return end
 if w[k]>0 then show(8191) local t=os.clock()+w[k] while os.clock()<t do S:Wait() end end show(i) for q=1,n do S:Wait() end end show(8191) task.wait(.4) shared.done="ok" end) end
return "recorder in"'''
def pick(V, out):
    p = subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,avg_frame_rate,nb_frames,bit_rate", "-of", "csv=p=0", V], capture_output=True, text=True, cwd=FD).stdout.strip(); W, H = map(int, p.split(",")[:2])
    P = guard.popen([FF, "-v", "error", "-i", V, "-f", "image2pipe", "-c:v", "rawvideo", "-pix_fmt", "rgb24", "-vsync", "0", "-"], stdout=subprocess.PIPE, cwd=FD); n = W * H * 3; w2, h2 = W * .97, W * .97 * 9 / 16; found = {}; cur, held, cnt = None, [], 0; y = int(H * .993)
    def flush(c, b, k):
        im = Image.frombuffer("RGB", (W, H), b, "raw", "RGB", 0, 1).resize((1920, 1080), Image.LANCZOS, box=((W - w2) / 2, max(0, (H - h2) / 2), (W + w2) / 2, min(H, (H + h2) / 2))); im.transpose(Image.ROTATE_90).save(f"{out}/{c:05d}.jpg", quality=95, subsampling=0); found[c] = k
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
            if cur is not None and held: flush(cur, held[-1] if cnt < 3 else held[-2], cnt)
            cur, held, cnt = code, [], 0
        if code is not None: held = (held + [b])[-2:]; cnt += 1
    if cur is not None and held: flush(cur, held[-1], cnt)
    P.wait(); return found, p
def main():
    a, b, fo = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; N = int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4].isdigit() else 5; D = R + "film/" + fo; os.makedirs(D, exist_ok=True)
    L = [int(x) for x in os.environ["LIST"].split(",")] if os.environ.get("LIST") else [i for i in range(a, b) if "again" in sys.argv or not os.path.exists(f"{D}/{i:05d}.jpg")]; print(len(L), "pictures to film")
    if not L: return
    guard.start("eh_film", minutes=9, mingb=1.0, minpc=6); eh_test.calm(60); s = Studio(); T = time.time(); got = {}
    try:
        assert eh_test.put(s, [m for m in eh_test.BASE if m not in hu_check.EX] + hu_check.EX, "Film14"); awake()
        print(s.luau(f'shared.F.at({L[0]}/30) {eh_test.VIEW} return "view "..tostring(workspace.CurrentCamera.ViewportSize)'), s.luau(SETUP))
        parts = [L[k:k + 60] for k in range(0, len(L), 60)]; last = None
        for g in parts:
            eh_test.calm(120); awake(); t1 = time.time(); w = [(2.5 if last is None or shot(f) != shot(last) else 0) for last, f in zip([last] + g[:-1], g)]; w[0] = 1.2 if w[0] == 0 else w[0]; last = g[-1]
            r = s.text(s.tool("video_capture", {"is_start": True, "datamodel_type": "Edit"})); s.luau("shared.go({%s},{%s},%d)" % (",".join(map(str, g)), ",".join(map(str, w)), N))
            while time.time() - t1 < 80:
                time.sleep(.3); q = s.luau("return tostring(shared.done)").strip().strip('"')
                if q != "nil": break
            v = s.text(s.tool("video_capture", {"is_start": False, "datamodel_type": "Edit"})); t2 = time.time()
            if q != "ok": print("ERROR", q[:700], r[:300]); break
            try: V = json.loads(v)["artifacts"]["video"]
            except Exception: print("NO VIDEO", r[:400], v[:600]); break
            f, info = pick(V, D); got.update(f); print(f"{g[0]}-{g[-1]}: recorded in {t2 - t1:.0f} s, sorted in {time.time() - t2:.0f} s, found {len(f)} of {len(g)}, times each was seen {min(f.values(), default=0)}-{max(f.values(), default=0)}, video {info}, {os.path.getsize(V) / 1e6:.0f} MB, free {guard.memory()[0]:.1f} GB", flush=True)
    finally:
        try: print(s.luau('if shared.hold then shared.hold:Disconnect() shared.hold=nil end local o=workspace:FindFirstChild("HUcode") if o then o:Destroy() end return "recorder out"'))
        except Exception: pass
        s.close()
    print("found", len(got), "of", len(L), "missing", sorted(set(L) - set(got))[:40], "|", round((time.time() - T) / max(1, len(got)), 2), "s a picture, all in"); guard.report()
if __name__ == "__main__": main()
