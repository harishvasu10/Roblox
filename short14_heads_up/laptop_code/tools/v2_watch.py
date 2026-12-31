"""python v2_watch.py <output file of the job> [minutes=20] : ends (and so tells me) when the charger is pulled out, when the job writes a new line with 'found' or 'END', or when no new picture came for 5 minutes."""
import sys, os, time
from s12_power import state
D = "SHORT14_FOLDER/frames_k2/"; O = sys.argv[1]; T = time.time() + 60 * float(sys.argv[2] if len(sys.argv) > 2 else 20)
rd = lambda: open(O, "rb").read().decode("utf-8", "replace"); key = lambda s: s.count("found") // 3 + s.count(" END ") + s.count("STOP")
k0 = key(rd()); ac0 = state()[1]; n0 = len(os.listdir(D)); last = (n0, time.time()); why = "time"
while time.time() < T:
    time.sleep(5); n = len(os.listdir(D)); p, ac = state()
    if n != last[0]: last = (n, time.time())
    if ac != ac0: why = "CHARGER " + ("ON" if ac else "OFF"); break
    if key(rd()) != k0: why = "part finished"; break
    if time.time() - last[1] > 300: why = "NO NEW PICTURE FOR 5 MINUTES"; break
p, ac = state(); print(why, "| pictures", n0, "->", last[0], "of 5229 | battery", p, "%", "on" if ac else "OFF", time.strftime("%H:%M")); print(rd()[-500:])
