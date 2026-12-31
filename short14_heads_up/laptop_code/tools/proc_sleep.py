"""python proc_sleep.py sleep|wake : puts MY Studio window (short14.rbxlx) to sleep so that it uses no processor time, and wakes it again. Never touches another window."""
import ctypes, subprocess, sys
q = subprocess.run(["powershell", "-NoProfile", "-Command", "Get-Process RobloxStudioBeta | % { \"$($_.Id)|$($_.MainWindowTitle)\" }"], capture_output=True, text=True).stdout.splitlines()
if sys.argv[1] == "wake" and len(sys.argv) > 2: ids = [int(sys.argv[2])]  # a sleeping window may show no title
else: ids = [int(l.split("|")[0]) for l in q if "short14.rbxlx" in l]
assert len(ids) == 1, q
h = ctypes.windll.kernel32.OpenProcess(0x0800, False, ids[0]); assert h
print(sys.argv[1], ids[0], getattr(ctypes.windll.ntdll, "NtSuspendProcess" if sys.argv[1] == "sleep" else "NtResumeProcess")(ctypes.c_void_p(h)))
