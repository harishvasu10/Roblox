"""python eh_open.py open | close    starts Studio with the Short 13 place, or saves and closes the Studio this script started (its process id is in look/studio_pid.txt)"""
import sys, os, subprocess, time, glob
import guard, threading, eh_measure as mem
R = "SHORT14_FOLDER/"; PID = R + "look/studio_pid.txt"
def free(): return guard.memory()[0]
if sys.argv[1] == "open":
    print(f"free {free():.1f} GB")
    NEED = float(os.environ.get("NEED", "2.3"))
    if free() < NEED: raise SystemExit(f"less than {NEED} GB free: not started")
    if os.path.exists(R + "short14.rbxlx.lock"): os.remove(R + "short14.rbxlx.lock")
    e = glob.glob(os.environ["LOCALAPPDATA"] + "/Roblox/Versions/version-*/RobloxStudioBeta.exe")[0]
    p = subprocess.Popen([e, "-task", "EditFile", "-localPlaceFile", (R + "short14.rbxlx").replace("/", "\\")], creationflags=8); open(PID, "w").write(str(p.pid)); CAP = float(os.environ.get("CAP", "0.7")); print("limit of RAM for my Studio", CAP, mem.cap(p.pid, CAP), "two cores", mem.cores(p.pid, 0b11), flush=True)
    # while it loads: unused pages go back as soon as less than 1.8 GB is free; closed at once under 0.8 GB
    def watch():
        st = 0; t0 = time.time(); o = open(R + "look/measure.txt", "a", encoding="utf-8"); o.write(time.strftime("\nLIGHT %d.%m. %H:%M:%S  s, free, studio in memory, private\n"))
        while True:
            f = free(); w = mem.proc(p.pid); o.write("%4d  %.2f  %.2f  %.2f\n" % (time.time() - t0, f, w[0], w[1])); o.flush()
            if f < 1.0: subprocess.run(["taskkill", "/PID", str(p.pid), "/F"]); print("CLOSED while loading, too little memory", flush=True); os._exit(9)
            if not st and f < 1.25: st = time.time(); mem.hold(p.pid, True); o.write("      stands still\n")
            elif st and (f > 1.5 or time.time() - st > 25): st = 0; mem.hold(p.pid, False); o.write("      goes on\n")
            time.sleep(.3)
    threading.Thread(target=watch, daemon=True).start()
    from studio import Studio
    for _ in range(24):
        time.sleep(4)
        try: s = Studio(); s.close(); time.sleep(3); time.sleep(3); mem.cores(p.pid, (1 << os.cpu_count()) - 1); print("connected, pid", p.pid, f"free {free():.1f} GB"); break
        except BaseException: pass
    else: print("not connected yet")
else:
    pid = int(open(PID).read())
    if guard.alive(pid):
        subprocess.run([sys.executable, "studio_view.py", "normal"], timeout=60); subprocess.run(["taskkill", "/PID", str(pid), "/F"]); time.sleep(3)
    print(f"free {free():.1f} GB")
