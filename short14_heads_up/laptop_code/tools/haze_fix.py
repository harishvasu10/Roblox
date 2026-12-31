"""python haze_fix.py list : finds the hazy pictures from look/haze_*.json, writes look/haze_bad.json, prints the ranges.   move : moves them to film/k4_haze (nothing is deleted).   patch : switches the sky light off in the hallway clips."""
import json, os, sys, shutil
R = "SHORT14_FOLDER/"; M = {}
for k in (0, 1701, 3401): M.update({int(a): b for a, b in json.load(open(R + f"look/haze_{k}.json")).items()})
bad = set()
for f in list(range(480, 535)) + list(range(1427, 1743)) + list(range(4656, 4735)):
    x = [M[f][k] - (M[f - 1][k] + M[f + 1][k]) / 2 for k in range(4)]
    if x[3] > 2.2 and x[1] > 1.5 and f not in (1656, 1706, 1741): bad.add(f)
bad |= set(range(1494, 1519)) | set(range(4675, 4731))   # fast camera moves: numbers are not certain there
g = []
for f in sorted(bad):
    if g and f == g[-1][1] + 1: g[-1][1] = f
    else: g.append([f, f])
c = sys.argv[1]
if c == "list": json.dump(sorted(bad), open(R + "look/haze_bad.json", "w")); print(len(bad)); print(",".join("%d-%d" % tuple(x) for x in g))
if c == "move":
    os.makedirs(R + "film/k4_haze", exist_ok=True); n = 0
    for f in json.load(open(R + "look/haze_bad.json")):
        p = R + "film/k4/%05d.jpg" % f
        if os.path.exists(p): os.replace(p, R + "film/k4_haze/%05d.jpg" % f); n += 1
    print("moved", n)
if c == "patch":
    p = R + "src/Film14.luau"; t = open(p, encoding="utf8", newline="").read(); a = "ST.lampsEnd() RM.see(ST.C) F.cf = ST.cf F.fov = workspace.CurrentCamera.FieldOfView end"; assert t.count(a) == 1, t.count(a)
    shutil.copy2(p, R + "backup/Film14_before_haze.luau")
    t = t.replace(a, a[:-4] + ' if f >= 470 and f < 542 or f >= 1426 and f < 1742 or f >= 4656 and f < 4754 then local L = game:GetService("Lighting") L.EnvironmentDiffuseScale = 0 L.EnvironmentSpecularScale = 0 end end')
    open(p, "w", encoding="utf8", newline="").write(t); print("patched")
