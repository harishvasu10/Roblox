"""python find_air.py f,f,...: root height, air, chest and feet of his pose in these pictures (where does the extra height come from?)"""
import sys, re, json
sys.stdout.reconfigure(encoding="utf-8")
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/src/"
for n in ("Film", "Takes", "Clips1", "Clips2", "Clips3", "Flights", "LockerMan"):
    t = open(R + n + ".luau", encoding="utf-8").read()
    for m in re.finditer(r"LM\.pose|LM\.SCALE\s*=|DOWN|legs|K\.lift|LM\.LIFT|FLOOR", t):
        print(n, t.count("\n", 0, m.start()) + 1, "...", t[max(0, m.start() - 70):m.end() + 110].replace("\n", " | "))
if len(sys.argv) > 1:
    from studio import Studio
    from filmio import *
    s = Studio(); load(s)
    try:
        if play(s): print(s.luau('''local F, o = shared.F, {} local K = F.K local LM = K.LM for _, i in {%s} do F.at(i / 30) local p, r = K.lastP, K.lastR local c = LM.F.chest.Position o[#o + 1] = string.format("%%d root %%.2f air %%s chest want %%.2f is %%.2f footR %%.2f swing %%s fold %%s scale %%.2f | %%s", i, r.Position.Y, tostring(p.air), p.chest.Position.Y, c.Y, p.footR.at.Y, tostring(p.swing), tostring(p.fold), LM.SCALE, table.concat(LM.INFO, " ")) end return table.concat(o, "\\n")''' % sys.argv[1], "Client", 60))
    finally: stop(s); s.close()
