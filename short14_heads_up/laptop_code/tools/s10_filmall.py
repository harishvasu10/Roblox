"""python -u s10_filmall.py [first batch] : films source/film/batches_v3.txt one after the other into frames_v4 (missing pictures only). Stops when less than 4.3 GB are free."""
import sys, os, subprocess, time, shutil
R = "SHORT14_FOLDER/"; B = open(R + "source/film/" + os.environ.get("BATCH", "batches_v3.txt")).read().split("\n"); a = int(sys.argv[1]) if len(sys.argv) > 1 else 0
OUT = os.environ.get("OUT", "frames_v4")
def rng(q): return [f for p in q.split(",") for f in range(int(p.split("-")[0]), int(p.split("-")[1]) + 1)]
os.makedirs(R + OUT, exist_ok=True); env = dict(os.environ, HOLD=os.environ.get("HOLD", ".2"), Q="92")
for i, b in enumerate(B[a:], a):
    for go in range(3):
        L = [f for f in rng(b) if not os.path.exists(R + OUT + f"/{f:04d}.jpg")]
        if not L: break
        if shutil.disk_usage("C:/").free < float(os.environ.get("LIMIT", "4.3")) * 2 ** 30: print("STOP: disk limit reached", flush=True); sys.exit(2)
        t = time.time(); r = subprocess.run([sys.executable, "-u", "s10_rec.py", "list", ",".join(map(str, L)), OUT], env=env, cwd=R + "tools", capture_output=True, text=True, encoding="utf-8", errors="replace"); out = [l for l in (r.stdout + r.stderr).splitlines() if "403" not in l]
        print(time.strftime("%H:%M"), "batch", i, "wanted", len(L), round(time.time() - t), "s", out[-1][:300] if out else "", "free", round(shutil.disk_usage("C:/").free / 2 ** 30, 1), flush=True)
