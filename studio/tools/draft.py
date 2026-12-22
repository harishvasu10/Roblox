"""python draft.py : quick rough version of the whole film with the voice -> bubble_boy_draft.mp4  (Studio must be free)"""
import subprocess, glob, os, time, sys
R = r"C:\Users\Admin\Downloads\roblox_studio_sample"; B = r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"; t = time.time(); os.makedirs(R + r"\frames_draft", exist_ok=True)
s = open("fast.py", encoding="utf-8").read() # same recorder, shorter wait after a cut
for a, b in (("4.5 if cur", "SETTLE if cur"), ("os.clock()+4.5", "os.clock()+{SETTLE}"), ("G, cur, sec = [], [], 0", "SETTLE = 1.0\nG, cur, sec = [], [], 0")):
    assert a in s, a; s = s.replace(a, b)
open("fast_draft.py", "w", encoding="utf-8").write(s)
if "norec" not in sys.argv:
    for f in glob.glob(R + r"\fast_draft_*.json") + glob.glob(R + r"\frames_draft\*.jpg"): os.remove(f)
    subprocess.run([sys.executable, "fast_draft.py", "0", "4073", "0.066", "draft"], check=True)
def bl(*a):
    r = subprocess.run([B, "-b", "--factory-startup", "--python-exit-code", "1", "-P", "draft_bl.py", "--", *map(str, a)], capture_output=True, text=True, errors="replace", creationflags=subprocess.IDLE_PRIORITY_CLASS)
    print([l for l in r.stdout.splitlines() if l.startswith("OK")] or (r.stdout[-300:] + r.stderr[-900:]), round(time.time() - t), "s", flush=True)
for k in range(len(glob.glob(R + r"\fast_draft_*.json"))): bl("pick", k)
bl("encode")
