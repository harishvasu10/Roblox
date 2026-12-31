"""python eh_build.py <script.py> <version letter> tex,body     runs a mesh / picture script in Blender's Python, at most two at once, under the guard"""
import sys, time, os
import guard
B = "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe"; HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == "__main__":
    guard.start("eh_build", minutes=8, mingb=1.5, minpc=9.5); t0 = time.time(); P = []   # limits of STUDIO_BRIEF section 0: stop under 1.5 GB, start from 1.8 GB
    if guard.memory()[0] < 1.8: guard.stop("under 1.8 GB free, not started")
    for w in sys.argv[3].split(","):
        f = open(os.path.join(guard.LOOK, f"build_{w}.txt"), "w", encoding="utf-8"); P.append((w, guard.popen([B, "-b", "--factory-startup", "-P", os.path.join(HERE, sys.argv[1]), "--", sys.argv[2], w], stdout=f, stderr=f))); P[-1][1].wait()   # one after the other
    for w, p in P:
        p.wait(); t = open(os.path.join(guard.LOOK, f"build_{w}.txt"), encoding="utf-8", errors="replace").read(); print("==", w, "ok" if "done " + w in t else "FAILED"); print("\n".join(l for l in t.splitlines() if "Blender 5" not in l and "quit" not in l)[-1800:])
    print(round(time.time() - t0), "s"); guard.report()
