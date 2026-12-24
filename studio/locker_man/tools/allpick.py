"""python allpick.py <tag> <outdir>: pulls pictures out of every part, one at a time, lowest priority"""
import subprocess, glob, sys, time
from concurrent.futures import ThreadPoolExecutor
B = r"C:\\Program Files\\Blender Foundation\\Blender 5.3\\blender.exe"; tag, out = sys.argv[1:3]; t = time.time()
def go(k):
    r = subprocess.run([B, "-b", "--factory-startup", "--python-exit-code", "1", "-P", "pick.py", "--", f"{tag}_{k}", out], capture_output=True, text=True, errors="replace", creationflags=subprocess.IDLE_PRIORITY_CLASS)
    return k, r.returncode, [l for l in r.stdout.splitlines() if l.startswith("found")] or r.stderr[-600:]
with ThreadPoolExecutor(1) as P:
    for x in P.map(go, (range(int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else range(len(glob.glob(f"../fast_{tag}_*.json"))))): print(*x, flush=True)
print("all parts", round(time.time() - t), "s")

