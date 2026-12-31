"""follows v2_film4: every finished part is measured (v2_flick4, v2_small5) and drawn (contact sheet of every 8th picture + close crops). Blender python v2_follow.py first
results: look/follow.txt, look/f_eyes_NNNN.jpg, look/f_crop_NNNN.jpg. Ends when the film is complete to 5229."""
import json, os, subprocess, sys, time
R = "SHORT14_FOLDER/"; os.environ["N"] = os.environ.get("N", "2"); a = int(sys.argv[1]); LOW = 0x4000
sys.path.insert(0, R + "tools"); import v2_small5 as V
def run(*x): r = subprocess.run([sys.executable, *map(str, x)], capture_output=True, text=True, creationflags=LOW); return r.stdout + r.stderr[-300:]
while a < 5229:
    D = {int(k) for k in json.load(open(R + "look/film4.json"))}; b = max((c for c in V.CUT if c > a and max(D) >= c - 3 and c <= a + 260), default=0)
    if not b: time.sleep(10); continue
    o = open(R + "look/follow.txt", "a"); miss = [n for n in range(a, b) if n not in D]
    f = run("v2_flick4.py", a + 1, b - 1); s = run("v2_small5.py", a, b); S = json.load(open(f"{R}look/small5_{a:04d}.json")); top = [k for k, _ in sorted(S.items(), key=lambda k: -k[1][0])]
    pick = []
    for k in map(int, top):
        if all(abs(k - q) > 4 for q in pick) and k not in miss: pick.append(k)
        if len(pick) == 12: break
    if pick: run("v2_small5crop.py", f"f_crop_{a:04d}.jpg", ",".join(map(str, pick)))
    run("v2_eyes.py", a + 2, b, 6, f"f_eyes_{a:04d}.jpg")
    print(f"=== {a}-{b - 1} missing {miss} {time.strftime('%H:%M')}\n" + "\n".join(f.splitlines()[:7]) + "\n" + s[:900], file=o, flush=True); o.close(); a = b
