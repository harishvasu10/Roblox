"""Protection against a runaway script (28 Dec 2026: a small-copy script started itself again and again until the memory was full).
Use in every script that starts processes, inside  if __name__ == "__main__":
    import guard; guard.start("name", minutes=20)
    p = guard.popen([...]) instead of subprocess.Popen, guard.done(p) when it has ended
- one run at a time (look/lock_<name>.json holds the process id; a lock of a dead process is ignored)
- a script started by a guarded script of the same name ends at once
- never more than MAXKIDS child processes
- every 2 s: free memory under 2 GB or under 15 %, or time over -> stops ONLY its own children, writes the reason to look/guard.log, exit code 9"""
import os, sys, json, time, threading, subprocess, ctypes, atexit
LOOK = "SHORT14_FOLDER/look/"; MAXKIDS = 2; MINGB, MINPC = 2.0, 15.0
KIDS, S = [], {"peak": 0.0, "kids": 0, "low": 999.0, "name": "", "on": False}
class _M(ctypes.Structure): _fields_ = [("n", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [(k, ctypes.c_ulonglong) for k in ("total", "free", "a", "b", "c", "d", "e")]
def memory():
    m = _M(); m.n = ctypes.sizeof(m); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); return m.free / 2**30, 100 * m.free / m.total
def alive(pid):
    k = ctypes.windll.kernel32; k.OpenProcess.restype = ctypes.c_void_p; h = k.OpenProcess(0x1000, False, int(pid))
    if not h: return False
    c = ctypes.c_ulong(); k.GetExitCodeProcess(ctypes.c_void_p(h), ctypes.byref(c)); k.CloseHandle(ctypes.c_void_p(h)); return c.value == 259
def log(t):
    with open(LOOK + "guard.log", "a", encoding="utf-8") as f: f.write(time.strftime("%d.%m. %H:%M:%S ") + f"{S['name']} ({os.getpid()}): {t}\n")
    print("guard:", t, flush=True)
def stop(why):
    for p in KIDS:
        try: p.kill()
        except Exception: pass
    log("STOPPED: " + why); _unlock(); os._exit(9)
def _unlock():
    f = LOOK + f"lock_{S['name']}.json"
    try:
        if json.load(open(f))["pid"] == os.getpid(): os.remove(f)
    except Exception: pass
def check():
    g, pc = memory(); S["low"] = min(S["low"], g)
    if g < MINGB or pc < MINPC: stop(f"only {g:.1f} GB ({pc:.0f} %) memory free, limit {MINGB} GB / {MINPC:.0f} %")
def _watch(end):
    while True:
        check(); S["kids"] = max(S["kids"], sum(p.poll() is None for p in KIDS))
        if time.time() > end: stop("time limit reached")
        time.sleep(2)
def start(name, minutes=20, mingb=None, minpc=None):
    global MINGB, MINPC
    S["name"] = name; MINGB = mingb or MINGB; MINPC = minpc or MINPC
    if name in os.environ.get("GUARD_INSIDE", "").split(";"): log("started by itself, ended at once"); os._exit(7)
    f = LOOK + f"lock_{name}.json"
    for _ in range(2):
        try:
            h = os.open(f, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(h, json.dumps({"pid": os.getpid()}).encode()); os.close(h); break
        except FileExistsError:
            try: o = json.load(open(f))["pid"]
            except Exception: o = 0
            if o and alive(o): log(f"already running as process {o}, this second start ends"); os._exit(8)
            try: os.remove(f)
            except OSError: pass
    else: log("lock not possible"); os._exit(8)
    os.environ["GUARD_INSIDE"] = os.environ.get("GUARD_INSIDE", "") + ";" + name; atexit.register(_unlock); S["on"] = True; check()
    threading.Thread(target=_watch, args=(time.time() + minutes * 60,), daemon=True).start(); log(f"start, {memory()[0]:.1f} GB free")
def popen(a, **k):
    check()
    if sum(p.poll() is None for p in KIDS) >= MAXKIDS: stop(f"more than {MAXKIDS} child processes wanted")
    p = subprocess.Popen(a, creationflags=0x4000, **k); KIDS.append(p); S["kids"] = max(S["kids"], sum(q.poll() is None for q in KIDS)); return p
def report(): log(f"done, lowest free memory {S['low']:.1f} GB, most child processes at once {S['kids']}")
