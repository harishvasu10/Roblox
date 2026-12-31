"""Waits until the running v2_film3.py is over, sets the pictures of whole shots aside (light not even between the passes) and films everything that is missing in one row."""
import os, sys, time, subprocess, ctypes
R = "SHORT14_FOLDER/"; PID = int(sys.argv[1])
k = ctypes.windll.kernel32; h = k.OpenProcess(0x00100000, False, PID)
if h: k.WaitForSingleObject(h, 0xFFFFFFFF)
time.sleep(3); O = R + "frames_k2_old_" + time.strftime("%H%M") + "/"; os.makedirs(O); n = 0
for a, b in [map(int, l.split()) for l in open(R + "look/refilm.txt", encoding="utf-8-sig") if l.strip()]:
    for f in range(a, b):
        p = f"{R}frames_k2/{f:04d}.jpg"
        if os.path.exists(p): os.rename(p, f"{O}{f:04d}.jpg"); n += 1
print("set aside", n, time.strftime("%H:%M"), flush=True)
c = subprocess.run([sys.executable, "v2_film3.py", "0"]).returncode; print("FILM END", c, time.strftime("%H:%M"), flush=True)
