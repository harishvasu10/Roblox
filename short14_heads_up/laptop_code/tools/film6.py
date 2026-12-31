"""Films the hall shots of LookRows (new look) at 1800x3200 into frames_k in blocks, refilms what is missing, stops under 4.2 GB free.
python film6.py 1-10        rows 1 to 10 (row numbers of LookRows)"""
import re, sys, os, subprocess, shutil, time
R = "SHORT14_FOLDER/"; OUT = "frames_k"; os.makedirs(R + OUT, exist_ok=True)
sys.argv, _A = [sys.argv[0], 'x'], sys.argv; from s10_look import cut; sys.argv = _A
rows = []
for l in open(R + "src/LookRows.luau", encoding="utf-8"):
    m = re.match(r'^\t\{(\d+), (\d+), "', l)
    if m: q = re.search(r'\bf = \{(\d+), (\d+)\}', l); rows.append((int(q[1]), int(q[2]) - 1) if q else (cut[int(m[1]) - 1], cut[int(m[2])] - 1))
if sys.argv[1] == 'rest': H = {f for x, y in rows for f in range(x, y + 1)}; rows = [(a, b) for a, b in ((cut[k], cut[k + 1] - 1) for k in range(184)) if a not in H]; sys.argv[1] = '1-999'
a, b = map(int, sys.argv[1].split("-")); rows = rows[a - 1:b]
env = dict(os.environ, LOOK="1", Q="92", HOLD=".2", VIEW="", V2="1", PYTHONIOENCODING="utf-8")
for k in ("NUM", "SAVE", "AUTO", "SHOTS", "TEST6"): env.pop(k, None)
need = lambda rs: [f for x, y in rs for f in range(x, y + 1) if not os.path.exists(f"{R}{OUT}/{f:04d}.jpg")]
def ranges(L):
    o = []
    for f in L:
        if o and f == o[-1][1] + 1: o[-1][1] = f
        else: o.append([f, f])
    return ",".join(f"{x}-{y}" for x, y in o)
T = time.time(); blocks = []; cur = []
for r in rows:
    cur.append(r)
    if sum(y - x + 1 for x, y in cur) > 420: blocks.append(cur); cur = []
if cur: blocks.append(cur)
for i, bl in enumerate(blocks):
    for go in range(4):
        L = need(bl)
        if not L: break
        if shutil.disk_usage("C:/").free < 4.2 * 2**30: print("STOP: under 4.2 GB free", flush=True); sys.exit(2)
        subprocess.run([sys.executable, "-u", "s10_rec.py", "list", ranges(L), OUT], env=env, cwd=R + "tools")
    print(f"BLOCK {i + 1}/{len(blocks)} pictures {bl[0][0]}-{bl[-1][1]} still missing {len(need(bl))}, {round((time.time() - T) / 60, 1)} min, {shutil.disk_usage('C:/').free / 2**30:.1f} GB free", flush=True)
print("DONE missing", need(rows), flush=True)
