"""Waits until the charger is on (looks once a minute, uses almost no power), then ends. python v2_wait.py [hours=8]"""
import sys, time
from s12_power import state
t0 = time.time(); H = float(sys.argv[1]) if len(sys.argv) > 1 else 8
while time.time() - t0 < H * 3600:
    p, ac = state()
    if ac: print(f"charger is ON, battery {p} %, after {(time.time() - t0) / 60:.0f} min"); sys.exit()
    time.sleep(60)
print("still no charger, battery", state()[0], "%")
