"""The 4K film of Short 14. NOT TO BE STARTED before the owner said yes. One command:  python -u hu_4k.py go
Pictures go to film/k4 (upright, 2160x3840). Every picture that exists is kept, so the same command goes on after a stop.
Short recordings of CHUNK pictures (one recording may last 30 s), parts of at most PART pictures, one Studio, one job at a time.
python hu_4k.py          : only says what is missing, films nothing
Stop gently: make the file look/stop_4k (and look/stop_rec for the recorder inside)."""
import sys, os, subprocess, time, shutil
sys.stdout.reconfigure(encoding="utf-8")
R = "SHORT14_FOLDER/"; O = R + "film/k4/"; CHUNK, PART = 22, 500
# (first, last picture included, small textures) - one place after the other; 10000+f = the chosen opening A for the pictures 0-90
JOBS = [(10000, 10090, 0), (91, 1026, 0), (1098, 1203, 0), (1287, 2336, 0), (3438, 3481, 0), (3542, 3710, 0), (4604, 5123, 0),
        (1027, 1097, 1), (2337, 2426, 1), (2872, 2932, 1), (4362, 4435, 1), (1204, 1286, 1), (2427, 2564, 1),
        (2565, 2871, 1), (2933, 3437, 1), (3482, 3541, 1), (3711, 4361, 1), (4436, 4603, 1)]
ALL = [f for a, b, _ in JOBS for f in range(a, b + 1)]
assert sorted(f - 10000 if f >= 10000 else f for f in ALL) == list(range(5124)), "holes or doubles in JOBS"
if len(sys.argv) > 2: JOBS = [(max(a, x), min(b, y), k) for x, y in [tuple(map(int, q.split('-'))) for q in sys.argv[2].split(',')] for a, b, k in JOBS if max(a, x) <= min(b, y)]   # python hu_4k.py go 100-200,300-400 : only these pictures
def miss(a, b): return [f for f in range(a, b + 1) if not os.path.exists(O + f"{f:05d}.jpg")]
def ranges(L):
    o = []
    for f in L:
        if o and o[-1][1] == f - 1: o[-1][1] = f
        else: o.append([f, f])
    return ",".join(f"{a}-{b}" for a, b in o)
def left(): return sum(len(miss(a, b)) for a, b, _ in JOBS)
print("missing", left(), "of 5124, disk free %.1f GB" % (shutil.disk_usage(R).free / 1e9))
if sys.argv[1:2] != ["go"]: sys.exit()
os.makedirs(O, exist_ok=True); LOCK = R + "look/k4.lock"
try: os.close(os.open(LOCK, os.O_CREAT | os.O_EXCL))
except FileExistsError: sys.exit("another 4K run is on, or it broke off: then delete look/k4.lock and start again")
t0 = time.time(); n0 = left(); bad = 0
try:
    for a, b, small in JOBS:
        while (L := miss(a, b)):
            if os.path.exists(R + "look/stop_4k"): sys.exit("stop asked")
            if shutil.disk_usage(R).free < 12e9: sys.exit("less than 12 GB free on the disk: stopped")
            P = L[:PART]; e = dict(os.environ, PAR="1", LIST=ranges(P), CHUNK=str(CHUNK)); e.pop("STILL", None); e.pop("SMALL", None)
            if small: e["SMALL"] = "1"
            with open(R + "look/k4_rec.txt", "a", encoding="utf-8") as g: subprocess.run([sys.executable, "-u", "hu_recp.py", "0", "0", "k4", "3840", ".2", "25"], cwd=R + "tools", env=e, stdout=g, stderr=subprocess.STDOUT)
            done = len(P) - sum(not os.path.exists(O + f"{f:05d}.jpg") for f in P); k = left(); v = (time.time() - t0) / max(1, n0 - k)
            print(time.strftime("%H:%M:%S"), P[0], "-", P[-1], ":", done, "of", len(P), "| missing", k, "| %.2f s a picture, about %.0f min left" % (v, v * k / 60), flush=True)
            bad = 0 if done else bad + 1
            if bad >= 3: sys.exit("three times nothing new: stopped, look at look/k4_rec.txt")
            if done < len(P): subprocess.run([sys.executable, "hu_calm.py"], cwd=R + "tools"); time.sleep(5)
    print("ALL THERE" if not left() else f"missing {left()}")
finally: os.remove(LOCK)
