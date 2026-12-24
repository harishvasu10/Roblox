"""python chain_check.py [a b]: no chain part may be under the floor, tested in every picture of the film."""
import sys, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, END); s = Studio(); stop(s); time.sleep(4); load(s); time.sleep(2)
try:
    if not play(s): raise SystemExit("film did not load")
    src = open("chain_check.luau", encoding="utf-8").read()
    for x in range(a, b, 640): t0 = time.time(); print(x, s.luau(f"local FROM,LAST={x},{min(b, x + 640) - 1} " + src, "Client", 300)[:3000], round(time.time() - t0), "s", flush=True)
finally: stop(s); s.close()
