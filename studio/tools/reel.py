"""python reel.py     records about 25 pictures from the middle of a few clips -> ../light_sample.mp4"""
import json, os, subprocess, glob, sys
CL = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [21, 1, 19, 24, 43, 122]
t = open("fast.py", encoding="utf-8").read()
if "REEL" not in t: open("fast.py", "w", encoding="utf-8").write(t.replace("G.append(cur); T0 = time.time()", "G.append(cur); T0 = time.time()\nif os.environ.get('REEL'): G = [list(range(x, y)) for x, y in json.load(open('../reel.json'))]   # short pieces of chosen clips"))
p = "../src/senslight.luau"; s = open(p, encoding="utf-8").read(); s = s.replace("day = {exp = -0.900", "day = {exp = -0.500").replace("dusk = {exp = -0.872", "dusk = {exp = -0.620"); open(p, "w", encoding="utf-8", newline="").write(s)
c = json.load(open("../source/cuts.json")); L = []
for n in CL:
    a, b = round(c[n - 1] * 30) + 1, round(c[n] * 30) - 1; x = max(a, min(b - 25, (a + b) // 2 - 10)); L.append([x, min(b, x + 25)])
json.dump(L, open("../reel.json", "w")); print(L, sum(b - a for a, b in L), flush=True)
os.makedirs("../frames_reel", exist_ok=True); [os.remove(f) for f in glob.glob("../fast_reel_*.json")]
e = dict(os.environ, SENS="1", REEL="1"); subprocess.run([sys.executable, "-u", "fast.py", "0", "10", "0.3", "reel"], env=e, check=True); subprocess.run([sys.executable, "-u", "allpick.py", "reel", "frames_reel"], check=True)
r = subprocess.run([r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe", "-b", "--factory-startup", "--python-exit-code", "1", "-P", "reel_bl.py"], capture_output=True, text=True, errors="replace"); print(r.stdout[-300:], r.stderr[-600:])
