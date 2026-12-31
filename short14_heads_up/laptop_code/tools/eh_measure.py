"""python eh_measure.py minutes : opens MY Studio and writes down every second how much memory it takes: look/measure.txt.
Safety: free memory under 1.5 GB -> pages that Studio does not use are given back (only my own process); still under 1.5 GB 4 s later, or under 1.0 GB at any time, or under 4 GB of commit left -> my Studio is closed at once."""
import sys, time, subprocess, ctypes
from ctypes import wintypes as W
import guard
R = guard.LOOK; K = ctypes.WinDLL("kernel32", use_last_error=True); P = ctypes.WinDLL("psapi")
K.OpenProcess.restype = W.HANDLE; K.OpenProcess.argtypes = [W.DWORD, W.BOOL, W.DWORD]; K.CloseHandle.argtypes = [W.HANDLE]
class PMC(ctypes.Structure): _fields_ = [("cb", W.DWORD), ("faults", W.DWORD)] + [(n, ctypes.c_size_t) for n in ("peakws", "ws", "a", "b", "c", "d", "pagefile", "peakpage", "private")]
P.GetProcessMemoryInfo.argtypes = [W.HANDLE, ctypes.POINTER(PMC), W.DWORD]; P.EmptyWorkingSet.argtypes = [W.HANDLE]
def full():
    "free memory, commit left, commit limit in GB"
    m = guard._M(); m.n = ctypes.sizeof(m); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); return m.free / 2**30, m.b / 2**30, m.a / 2**30
def pid():
    try: return int(open(R + "studio_pid.txt").read())
    except Exception: return 0
def proc(p):
    "in memory now, private, highest in memory in GB"
    h = K.OpenProcess(0x1000 | 0x0010, False, p)
    if not h: return 0, 0, 0
    c = PMC(); c.cb = ctypes.sizeof(c); P.GetProcessMemoryInfo(h, ctypes.byref(c), c.cb); K.CloseHandle(h); return c.ws / 2**30, c.private / 2**30, c.peakws / 2**30
def trim(p):
    "gives the pages back that this process (my Studio) does not use at the moment"
    h = K.OpenProcess(0x0100 | 0x0400, False, p); ok = h and P.EmptyWorkingSet(h)
    if h: K.CloseHandle(h)
    return bool(ok)
K.SetProcessWorkingSetSizeEx.argtypes = [W.HANDLE, ctypes.c_size_t, ctypes.c_size_t, W.DWORD]; K.SetProcessAffinityMask.argtypes = [W.HANDLE, ctypes.c_size_t]
def cap(p, gb):
    "upper limit of RAM for this process (my Studio only). gb = 0 takes the limit away"
    h = K.OpenProcess(0x0100 | 0x0400, False, p); ok = h and K.SetProcessWorkingSetSizeEx(h, 50 * 2**20, int((gb or 12) * 2**30), 0x2 | (0x4 if gb else 0x8))
    if h: K.CloseHandle(h)
    return bool(ok)
def hold(p, on):
    "my Studio stands still (on) or goes on"
    h = K.OpenProcess(0x0800, False, p); nt = ctypes.WinDLL("ntdll"); f = nt.NtSuspendProcess if on else nt.NtResumeProcess; f.argtypes = [W.HANDLE]; ok = h and f(h) == 0
    if h: K.CloseHandle(h)
    return bool(ok)
def cores(p, mask):
    h = K.OpenProcess(0x0200 | 0x0400, False, p); ok = h and K.SetProcessAffinityMask(h, mask)
    if h: K.CloseHandle(h)
    return bool(ok)
def kill(p, why): subprocess.run(["taskkill", "/PID", str(p), "/F"], capture_output=True); print("CLOSED my Studio:", why, flush=True)
PAUSE, GOON, HARD, COMMIT = 1.5, 1.8, 1.0, 4.0
LOG = {"trims": 0, "paused": 0.0, "low": 99.0, "priv": 0.0, "ws": 0.0}
def care(maxwait=1500):
    "before every picture: asks the guard beside the job (in_guard.py). False = my Studio was closed or it never got calm"
    import os
    t = time.time(); told = False
    while time.time() - t < maxwait:
        try: s = open(R + "guard_state.txt").read(); age = time.time() - os.path.getmtime(R + "guard_state.txt")
        except OSError: s, age = "pause no guard", 0
        f = full()[0]; LOG["low"] = min(LOG["low"], f)
        if s == "closed": return False
        if s == "go" and age < 5: LOG["paused"] += time.time() - t if told else 0; return True
        if not told: told = True; LOG["trims"] += 1; print("  waits:", s, "age %.0f" % age, "free %.2f" % f, flush=True); trim(pid())
        time.sleep(.5)
    return False
if __name__ == "__main__":
    mins = float(sys.argv[1]); old = pid(); t0 = time.time(); low = None; o = open(R + "measure.txt", "a", encoding="utf-8"); o.write(time.strftime("\n%d.%m. %H:%M:%S  free, commit left, studio in memory, studio private\n"))
    print("before: free %.2f, commit left %.2f of %.2f" % full(), flush=True); q = subprocess.Popen([sys.executable, "eh_open.py", "open"], stdout=subprocess.PIPE, text=True); mn = 99; done = False; p = 0
    while time.time() - t0 < mins * 60:
        time.sleep(1); f, c, _ = full(); mn = min(mn, f); p = pid(); p = p if p != old else 0; ws = proc(p) if p else (0, 0, 0); l = "%4d s  %.2f  %.2f  %.2f  %.2f" % (time.time() - t0, f, c, ws[0], ws[1]); o.write(l + "\n"); o.flush()
        if int(time.time() - t0) % 4 == 0: print(l, flush=True)
        if p and (f < 1.0 or c < 4): kill(p, l); break
        if p and f < 1.5:
            if low is None: low = time.time(); print("under 1.5: unused pages given back", trim(p), l, flush=True)
            elif time.time() - low > 4: kill(p, l); break
        else: low = None
        if q.poll() is not None and not done: done = time.time(); print(q.stdout.read().strip(), flush=True)
        if done and time.time() - done > 12: break
    print("lowest free %.2f, now free %.2f, commit left %.2f, studio in memory %.2f, private %.2f, its highest %.2f" % ((mn,) + full()[:2] + proc(p)))
