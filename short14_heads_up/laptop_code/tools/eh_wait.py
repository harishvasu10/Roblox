"""python eh_wait.py minutes tag frames(comma) columns [check a b step] : waits until 5.5 GB is free (three readings), opens my Studio, takes small previews of the frames and one overlap check, then ends. Studio stays open."""
import sys, os, time, subprocess, guard
mins, tag, fr, col = float(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]; t0 = time.time(); ok = 0
while ok < 3:
    m = guard.memory()[0]; ok = ok + 1 if m > 5.5 else 0
    if time.time() - t0 > mins * 60: print("still too little memory:", round(m, 1)); raise SystemExit
    time.sleep(5)
def run(*a, **e): r = subprocess.run([sys.executable, *a], capture_output=True, text=True, encoding="utf-8", errors="replace", env={**os.environ, **e}); print(" ".join(a[:2]), "|", (r.stdout + r.stderr)[-900:], flush=True); return r.stdout
print(time.strftime("%H:%M:%S"), "free", round(guard.memory()[0], 1))
if "connected" in run("eh_open.py", "open"):
    run("eh_film.py", "0", "1", "1", tag, "4", "again", DENS="320", LIST=fr); run("eh_sheet.py", tag, tag, col, "420", "0-1039-1")
    if len(sys.argv) > 5: run("eh_check.py", *sys.argv[6:9])
print(time.strftime("%H:%M:%S"), "free", round(guard.memory()[0], 1))
