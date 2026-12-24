"""Keeps the PC awake while the film is made. Changes no power setting: Windows forgets it the moment this program ends.
Ends by itself after 7 hours, or when ../keep_awake.stop exists."""
import ctypes, os, time
S = "C:/Users/Admin/Downloads/roblox_studio_locker_man/keep_awake.stop"
if os.path.exists(S): os.remove(S)
t = time.time()
while time.time() - t < 7 * 3600 and not os.path.exists(S):
    ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x1 | 0x2); time.sleep(20)
ctypes.windll.kernel32.SetThreadExecutionState(0x80000000); print("ended")
