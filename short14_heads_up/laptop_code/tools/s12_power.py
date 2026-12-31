"""the owner's rule of 27 Dec 2026: below 20 % battery and not charging = save and pause. Read only.
python s12_power.py   prints level and charger, exit code 3 when we must pause.   In tools: from s12_power import must_pause"""
import ctypes, shutil, sys
class S(ctypes.Structure): _fields_ = [("ac", ctypes.c_ubyte), ("flag", ctypes.c_ubyte), ("pct", ctypes.c_ubyte), ("res", ctypes.c_ubyte), ("life", ctypes.c_ulong), ("full", ctypes.c_ulong)]
def state():
    s = S()
    if not ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(s)): raise OSError("power state cannot be read")
    return s.pct, s.ac == 1   # 255 = level unknown
def must_pause():
    return False   # the owner, 28 Dec 2026 00:35: "Please don't pause hereafter without me saying." (before: p < 20 and not ac)
if __name__ == "__main__": p, ac = state(); print(f"battery {p} %, charger {'on' if ac else 'OFF'}, C: {shutil.disk_usage('C:/').free / 2**30:.2f} GB free", "PAUSE NOW" if must_pause() else "go on"); sys.exit(3 if must_pause() else 0)
