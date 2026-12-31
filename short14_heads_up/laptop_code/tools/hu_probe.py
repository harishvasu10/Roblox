"""python hu_probe.py f,f,... "luau that fills table o (F, GR, C, f and P(point) -> x %, y %, depth are ready)" : asks the scene without a picture"""
import sys; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test, hu_check
from studio import Studio
guard.start("hu_probe", minutes=int(__import__("os").environ.get("MIN","3")), mingb=1.0, minpc=6); eh_test.calm(60); s = Studio()
try:
    assert eh_test.put(s, [m for m in eh_test.BASE if m not in hu_check.EX] + hu_check.EX, "Film14")
    code = open(sys.argv[2], encoding="utf-8").read() if sys.argv[2].endswith(".luau") else sys.argv[2]
    print(s.luau("""local F=shared.F local GR,C=F.K.GR,F.C local o={} local function P(p) local c=F.cf*CFrame.Angles(0,0,-math.pi/2) local v=c:PointToObjectSpace(p) local h=math.tan(math.rad(F.ST.V)/2)*-v.Z return string.format("x%.0f y%.0f d%.1f",50+50*v.X/(h*9/16),50-50*v.Y/h,-v.Z) end
local function V(v) return string.format("%.1f,%.1f,%.1f",v.X,v.Y,v.Z) end for _,f in {""" + sys.argv[1] + """} do F.at(f/30) local ok,e=xpcall(function() """ + code + """ end,debug.traceback) if not ok then o[#o+1]=e end end return table.concat(o,"\\n")"""))
finally: s.close()
