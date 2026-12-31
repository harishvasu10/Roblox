"""python film7.py HH:MM group group ... : films groups of clips one after the other into frames_k, starts no new group after HH:MM.
group = 165-172,175 (only missing pictures) or r84-86,102 (r = again: the old pictures go to frames_k_old/NNNN_p2.jpg just before). Old versions come back with scratchpad redo.py back do."""
import sys, os, json, time, subprocess, shutil
R = "SHORT14_FOLDER/"; S = [c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))] + [4993]
env = dict(os.environ, LOOK="1", Q="92", HOLD=".2", VIEW="", V2="1", PYTHONIOENCODING="utf-8"); P = lambda f: f"{R}frames_k/{f:04d}.jpg"
def rng(L):
    o = []
    for f in L:
        if o and f == o[-1][1] + 1: o[-1][1] = f
        else: o.append([f, f])
    return ",".join(f"{a}-{b}" for a, b in o)
for g in sys.argv[2:]:
    if time.strftime("%H:%M") >= sys.argv[1]: print("TIME, not started:", g, flush=True); continue
    F = [f for q in g.lstrip("r").split(",") for a, *b in [q.split("-")] for f in range(S[int(a) - 1], S[int(b[0] if b else a)])]
    if g[0] == "r":
        for f in F:
            if os.path.exists(P(f)): o = next(x for x in (f"{R}frames_k_old/{f:04d}_p{i}.jpg" for i in range(2, 99)) if not os.path.exists(x)); shutil.move(P(f), o)
    for go in range(4):
        L = [f for f in F if not os.path.exists(P(f))]
        if not L: break
        if shutil.disk_usage("C:/").free < 4.03 * 2**30: print("STOP: under 4.03 GB free", flush=True); sys.exit(2)
        r = subprocess.run([sys.executable, "-u", "s10_rec.py", "list", rng(L), "frames_k"], env=env, cwd=R + "tools", capture_output=True, text=True, encoding="utf-8", errors="replace"); print("\n".join(l[:200] for l in r.stdout.splitlines() if any(w in l for w in ("found", "ERROR", "SILENT", "BLANK", "SAYS"))), flush=True)
    print(time.strftime("%H:%M:%S"), "GROUP", g, len(F), "pictures, missing", len([f for f in F if not os.path.exists(P(f))]), round(shutil.disk_usage("C:/").free / 2**30, 1), "GB free", flush=True)
print("DONE", flush=True)
