"""python hu_start.py : opens MY Studio with the light place and stays beside it until it has REALLY finished loading.
Studio 0.45 GB of RAM and two cores, its own helper processes 0.05 GB each from their first second; stands still under 1.25 GB free, goes on over 1.5; closed under 1.0 GB or over 93 % commit. Done = connected and 60 s running without a pause. Log look/measure.txt"""
import sys, os, subprocess, time, glob, ctypes, threading
from ctypes import wintypes as W
import guard, eh_measure as m
R = guard.LOOK[:-5]; K = m.K; NEED = float(os.environ.get("NEED", "2.6")); CAP = float(os.environ.get("CAP", "0.45"))
class PE(ctypes.Structure): _fields_ = [("n", W.DWORD), ("u", W.DWORD), ("pid", W.DWORD), ("heap", ctypes.c_size_t), ("mod", W.DWORD), ("thr", W.DWORD), ("ppid", W.DWORD), ("pri", W.LONG), ("fl", W.DWORD), ("exe", ctypes.c_wchar * 260)]
K.CreateToolhelp32Snapshot.restype = W.HANDLE; K.Process32FirstW.argtypes = K.Process32NextW.argtypes = [W.HANDLE, ctypes.POINTER(PE)]
def kids(p):
    "helper processes whose parents lead to my Studio"
    h = K.CreateToolhelp32Snapshot(2, 0); e = PE(); e.n = ctypes.sizeof(e); L = []; ok = K.Process32FirstW(h, ctypes.byref(e))
    while ok: L.append((e.pid, e.ppid, e.exe)); ok = K.Process32NextW(h, ctypes.byref(e))
    K.CloseHandle(h); own = {p}
    for _ in range(5): own |= {a for a, b, x in L if b in own}
    return [a for a, b, x in L if a in own and a != p and x in ("msedgewebview2.exe", "RobloxCrashHandler.exe")]
if __name__ == "__main__":
    f0 = m.full()[0]; print("free %.2f GB" % f0, flush=True)
    if f0 < NEED: raise SystemExit("less than %.1f GB free: not started" % NEED)
    old = m.pid(); assert not (old and guard.alive(old) and m.proc(old)[1] > .5), "my Studio is still open"
    if os.path.exists(R + "heads_up_classroom_0730.rbxlx.lock"): os.remove(R + "heads_up_classroom_0730.rbxlx.lock")
    e = glob.glob(os.environ["LOCALAPPDATA"] + "/Roblox/Versions/version-*/RobloxStudioBeta.exe")[0]
    p = subprocess.Popen([e, "-task", "EditFile", "-localPlaceFile", (R + "heads_up_classroom_0730.rbxlx").replace("/", "\\")], creationflags=8).pid; open(R + "look/studio_pid.txt", "w").write(str(p)); m.cap(p, CAP); m.cores(p, 0b111111)
    con = [0]
    def ask():
        from studio import Studio
        while not con[0]:
            try: s = Studio(); s.close(); con[0] = time.time()
            except BaseException: time.sleep(3)
    threading.Thread(target=ask, daemon=True).start()
    o = open(R + "look/measure.txt", "a", encoding="utf-8"); o.write(time.strftime("\nSTART %d.%m. %H:%M:%S  s, free, commit %, studio RAM, private, helpers RAM\n".replace("commit %", "commit %%"))); t0 = time.time(); st = 0; run = 0; seen = {}; low = 99; last = t0; stands = 0; why = ""
    while time.time() - t0 < 420:
        time.sleep(.3); now = time.time(); f, left, lim = m.full(); c = 100 * (1 - left / lim); low = min(low, f); w = m.proc(p); L = kids(p)
        if not w[1]: why = "Studio went away"; break
        for k in L:
            if k not in seen: h = K.OpenProcess(0x0100 | 0x0400, False, k); seen[k] = bool(h and K.SetProcessWorkingSetSizeEx(h, 2**20, 50 * 2**20, 0x2 | 0x4)); h and K.CloseHandle(h)
        if f < 1.0 or c > 93: m.kill(p, "free %.2f, commit %.0f %%" % (f, c)); why = "closed"; o.write("CLOSED %.2f\n" % f); break
        if not st and f < 1.25: st = now; m.hold(p, True); stands += 1; run = 0; o.write("  stands still\n")
        elif st and (f > 1.5 or now - st > 25): st = 0; m.hold(p, False); o.write("  goes on\n")
        run = run + now - last if con[0] and not st else 0; last = now
        o.write("%4d %.2f %.0f %.2f %.2f %.2f\n" % (now - t0, f, c, w[0], w[1], sum(m.proc(k)[0] for k in L))); o.flush()
        if run > 60: why = "ready"; break
    if st: m.hold(p, False)
    if why == "ready": m.cores(p, (1 << os.cpu_count()) - 1)
    print(why or "not ready in time", "after %d s, lowest free %.2f, now free %.2f, studio private %.2f, helpers %d, stood still %d times" % (time.time() - t0, low, m.full()[0], m.proc(p)[1], len(seen), stands), flush=True); sys.exit(0 if why == "ready" else 9)
