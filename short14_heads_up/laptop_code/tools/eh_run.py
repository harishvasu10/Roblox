"""python eh_run.py folder firstshot lastshot minutes : films whole shots one after the other with eh_film.py (one child at a time), 1080x1920.
Memory (measured 29 Dec 2026): Studio needs about 1.3 GB while filming when its unused pages are given back. eh_film pauses under 1.5 GB free and goes on from 1.8 GB; only when memory keeps falling, or Studio has grown over 6.5 GB, MY Studio is closed, and opened again from 3.9 GB free. A shot in the schoolyard that was interrupted is filmed again from its start (the grain of the ground is new after every rebuild).
Ends by itself; never starts itself. Progress in look/run.txt"""
import sys, os, subprocess, time, json, glob
import guard, eh_test, eh_measure as mem
R = eh_test.R; fo, a, b, mins = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); D = R + f"film/{fo}/"; os.makedirs(D, exist_ok=True); t0 = time.time()
d = json.load(open(R + "kit/egg_hunt_camera_frames.json", encoding="utf-8")); SH = d["shots"] if isinstance(d, dict) else d
def say(*x): m = time.strftime("%H:%M:%S ") + " ".join(map(str, x)); print(m, flush=True); open(R + "look/run.txt", "a", encoding="utf-8").write(m + "\n")
def restart():
    say("Studio new, free", round(guard.memory()[0], 1)); subprocess.run([sys.executable, "eh_open.py", "close"], capture_output=True, timeout=120); w = time.time(); ok = 0; told = 0
    # enough to open Studio safely, three readings in a row
    while ok < 3:
        time.sleep(5); m = guard.memory()[0]; ok = ok + 1 if m > NEED else 0
        if not ok and time.time() - told > 300: told = time.time(); say("waiting for memory, free", round(m, 1))
        if time.time() - t0 > mins * 60: say("time over while waiting for memory"); raise SystemExit
    r = subprocess.run([sys.executable, "eh_open.py", "open"], capture_output=True, text=True, timeout=180).stdout; say(r.strip().replace("\n", " | "))
    if "connected" not in r: raise SystemExit("Studio does not answer: stopped")
    # give back the memory that Studio only needed for opening, and wait until it is really free (at most 2 minutes)
    for i in range(12):
        mem.trim(mem.pid()); time.sleep(10); m = guard.memory()[0]
        if m > 1.9: break
    say("after giving memory back: free", round(m, 1))
tries = 0; NEED = 3.05
if guard.alive(mem.pid()) and mem.proc(mem.pid())[1] > .5: say("my Studio is open, free", round(guard.memory()[0], 1))
else: restart()
for n in ([int(x) for x in os.environ["SHOTS"].split(",")] if os.environ.get("SHOTS") else range(a, b + 1)): # SHOTS="7,9,12" = only these
    s = SH[n - 1]; f0, f1 = s["startFrame"], s["endFrame"]; school = "SCHOOLYARD" in json.dumps(s).upper()
    while True:
        left = [f for f in range(f0, f1) if not os.path.exists(D + f"{f:05d}.jpg")]
        if not left: break
        if time.time() - t0 > mins * 60: say("time over at shot", n); raise SystemExit
        if tries > 40: say("too many restarts, stopped at shot", n); raise SystemExit
        if mem.proc(mem.pid())[1] > 6.5: say('Studio has grown'); tries += 1; restart()
        if school and len(left) < f1 - f0:
            for f in range(f0, f1):
                if os.path.exists(D + f"{f:05d}.jpg"): os.remove(D + f"{f:05d}.jpg")
        r = subprocess.run([sys.executable, "eh_film.py", str(f0), str(f1), "1", fo, "30"], capture_output=True, text=True, encoding="utf-8", errors="replace"); left = [f for f in range(f0, f1) if not os.path.exists(D + f"{f:05d}.jpg")]
        say("shot", n, f"{f0}-{f1}", "left", len(left), "|", " ".join(r.stdout.split("\n")[-6:])[-330:], r.stderr[-200:])
        if left:
            tries += 1
            if "time over" in r.stdout: continue
            if "STOPPED" not in r.stdout: time.sleep(5)
            restart()
say("ALL DONE", a, "to", b, round((time.time() - t0) / 60, 1), "min")
