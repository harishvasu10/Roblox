"""python hu_save.py [copyname] : saves the open Short 14 place (only if our Studio really has OUR file open), waits until the file is written, makes a second copy.
Ctrl+S goes to our own window for a moment, only after 3 s without mouse or keyboard; the window that was in front comes back."""
import ctypes, sys, os, time, shutil, re; from ctypes import wintypes as W
import guard
R = "SHORT14_FOLDER/"; NAME = "heads_up_classroom_0730.rbxlx"; F = R + NAME; PID = int(open(R + "look/studio_pid.txt").read())
u = ctypes.windll.user32; k = ctypes.windll.kernel32; u.GetForegroundWindow.restype = W.HWND
class LI(ctypes.Structure): _fields_ = [("n", W.UINT), ("t", W.DWORD)]
def idle(): l = LI(ctypes.sizeof(LI)); u.GetLastInputInfo(ctypes.byref(l)); return (k.GetTickCount() - l.t) / 1000
def pid(h): p = W.DWORD(); u.GetWindowThreadProcessId(h, ctypes.byref(p)); return p.value
def title(h): b = ctypes.create_unicode_buffer(400); u.GetWindowTextW(h, b, 399); return b.value
L = []; P = ctypes.WINFUNCTYPE(ctypes.c_bool, W.HWND, W.LPARAM); u.EnumWindows(P(lambda h, l: (L.append(h) if u.IsWindowVisible(h) and pid(h) == PID and NAME in title(h) else None, True)[1]), 0)
assert len(L) == 1, "our window with our file not found"
h = L[0]; m0 = os.path.getmtime(F); s0 = os.path.getsize(F); print("before", s0, time.ctime(m0), "| title", title(h))
t = time.time()
while idle() < 3:
    if time.time() - t > 90: raise SystemExit("somebody is typing all the time: not saved, try again")
    time.sleep(.2)
old = u.GetForegroundWindow()
u.keybd_event(0x12, 0, 0, 0); u.SetForegroundWindow(h); u.keybd_event(0x12, 0, 2, 0); time.sleep(.35)
if u.GetForegroundWindow() != h: raise SystemExit("our window did not come to the front: nothing sent")
u.keybd_event(0x1B, 0, 0, 0); u.keybd_event(0x1B, 0, 2, 0); time.sleep(.1)
u.keybd_event(0x11, 0, 0, 0); u.keybd_event(0x53, 0, 0, 0); u.keybd_event(0x53, 0, 2, 0); u.keybd_event(0x11, 0, 2, 0); time.sleep(.5)
if old: u.SetForegroundWindow(old)
t = time.time(); last = -1
while time.time() - t < 90:
    time.sleep(1.5); s = os.path.getsize(F) if os.path.exists(F) else 0
    if os.path.exists(F) and os.path.getmtime(F) != m0 and s == last and s > 1000: break
    last = s
else: raise SystemExit("the file did not change: NOT saved")
x = open(F, "rb").read(); print("saved", len(x), "bytes in %.0f s" % (time.time() - t), "complete file:", x.rstrip().endswith(b"</roblox>"), "| parts", len(re.findall(rb'class="(?:MeshPart|Part|WedgePart)"', x)), "| scripts", len(re.findall(rb'class="ModuleScript"', x)))
if len(sys.argv) > 1: shutil.copy2(F, R + sys.argv[1]); print("copy", sys.argv[1], os.path.getsize(R + sys.argv[1]))
