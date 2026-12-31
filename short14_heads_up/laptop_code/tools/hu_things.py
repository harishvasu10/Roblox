"""python hu_things.py first-last-step ... : Grimthumb's hands and arms against bags, bottles, books (look/grimthings.luau)"""
import sys, subprocess
R = "SHORT14_FOLDER/"
F = [f for a in sys.argv[1:] for x, y, s in [map(int, a.split("-"))] for f in range(x, y + 1, s)]
t = open(R + "look/grimthings.luau", encoding="utf-8").read().replace("LAST", str(F[-1])); open(R + "look/grimthings2.luau", "w").write(t)
subprocess.run([sys.executable, "hu_probe.py", ",".join(map(str, F)), R + "look/grimthings2.luau"], cwd=R + "tools")
