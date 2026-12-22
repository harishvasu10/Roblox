from patch_util import edit
t = open("fast.py", encoding="utf-8").read()
i = t.index('s.luau(f"shared.code(1023) shared.F.at({a}/30)'); j = t.index("print(s.text(s.tool(\"start_stop_play\", {\"is_start\": False}))")
t = t[:i] + '''# Studio stops a video after 30 seconds, so the film is recorded in groups that fit in 26 seconds
CUT = [0, 1.27, 2.95, 3.58, 4.78, 6.51, 7.23, 8.45, 9.63, 10.91, 12.05, 13.48, 14.9]
clip = lambda f: max(k for k in range(12) if f / 30 >= CUT[k] - 1e-4)
G, cur, sec = [], [], 0
for f in range(a, b):
    c = hold + (4.5 if cur and clip(f) != clip(f - 1) else 0)
    if sec + c > 25: G.append(cur); cur, sec, c = [], 0, hold
    cur.append(f); sec += c
G.append(cur); T0 = time.time()
for n, g in enumerate(G):
    s.luau(f"shared.code(1023) shared.F.at({g[0]}/30) shared.last=nil task.wait(5)", "Client")
    s.tool("video_capture", {"is_start": True, "datamodel_type": "Client"})
    s.luau(f"""shared.done=nil task.spawn(function() local R=game:GetService("RunService").RenderStepped local cut
for i={g[0]},{g[-1]} do shared.last=nil local ok,k=pcall(shared.F.at,i/30) if not ok then shared.done=k return end local c=workspace.CurrentCamera c.FieldOfView=2*math.deg(math.atan(math.tan(math.rad(c.FieldOfView)/2)/.97)) shared.last=c.FieldOfView
if cut and cut~=k then shared.code(1023) local e=os.clock()+4.5 while os.clock()<e do R:Wait() end end cut=k
shared.code(i) local e=os.clock()+{hold} repeat R:Wait() until os.clock()>=e end shared.code(1023) task.wait(1) shared.done="ok" end) return 1""", "Client")
    while True:
        time.sleep(.5); r = s.luau("return tostring(shared.done)", "Client")
        if r != "nil": break
    v = s.text(s.tool("video_capture", {"is_start": False, "datamodel_type": "Client"})); open(f"../fast_{tag}_{n}.json", "w", encoding="utf-8").write(v)
    print("part", n, g[0], g[-1], r, json.loads(v)["status"], round(time.time() - T0), "s", flush=True)
''' + t[j:]
open("fast.py", "w", encoding="utf-8").write(t)
edit("pick.py", [('"pickcode")', '"pickcode_" + tag)')])
open("allpick.py", "w").write('''"""python allpick.py <tag> <outdir>: pulls pictures out of every part, three at a time"""
import subprocess, glob, sys, time
from concurrent.futures import ThreadPoolExecutor
B = r"C:\\\\Program Files\\\\Blender Foundation\\\\Blender 5.3\\\\blender.exe"; tag, out = sys.argv[1:3]; t = time.time()
def go(k):
    r = subprocess.run([B, "-b", "--factory-startup", "--python-exit-code", "1", "-P", "pick.py", "--", f"{tag}_{k}", out], capture_output=True, text=True, errors="replace")
    return k, r.returncode, [l for l in r.stdout.splitlines() if l.startswith("found")] or r.stderr[-600:]
with ThreadPoolExecutor(3) as P:
    for x in P.map(go, range(len(glob.glob(f"../fast_{tag}_*.json")))): print(*x, flush=True)
print("all parts", round(time.time() - t), "s")
''')
