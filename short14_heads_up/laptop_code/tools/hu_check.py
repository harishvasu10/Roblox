"""Checks of Short 14 without filming.
python hu_check.py thru first last step     what goes through what, on every picture asked (arms against the own body, too)
python hu_check.py top first last step      highest place of the monster in the picture (must stay under pixel 480) and the reach of his arms"""
import sys, time; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test
from studio import Studio
EX = "EHProps,HURoom,HWRoom,Room14,GrimManifest,Grim,HUHair,SamCast,Cast14,Data14,Cam13".split(",") + [n for n in ("ClipsA", "ClipsB", "ClipsC", "ClipsD", "ClipsE", "ClipsF", "Hall14", "HUCoat", "SamProps", "Sam14", "Coat14", "SamClips", "RoomProps", "RoomProps_frames", "Rooms14", "RoomClips", "Frame14", "StreetProps", "Street14", "StreetClips") if __import__("os").path.exists(eh_test.R + f"src/{n}.luau")]
if __name__ == "__main__":
    a, b, st = (int(x) for x in sys.argv[2:5]); L = [i for p in __import__("os").environ["LIST"].split(",") for i in range(*map(int, p.split("-")))] if __import__("os").environ.get("LIST") else list(range(a, b, st)); guard.start("hu_check", minutes=12, mingb=1.0, minpc=6); s = Studio(); t = time.time()
    try:
        eh_test.calm(400)   # brief section 0: nothing starts under 1.5 GB free, go on from 1.8
        assert eh_test.put(s, [m for m in eh_test.BASE if m not in EX] + EX, "Film14")
        for k in range(0, len(L), 60):
            q = "{" + ",".join(map(str, L[k:k + 60])) + "}"
            if sys.argv[1] == "cam":   # exact camera of every picture -> look/hu_cams.json (upright: the film camera is rolled by 90 degrees)
                import json; f = eh_test.R + "look/hu_cams.json"; r = s.luau(f'local F=shared.F local o={{}} for _,f in {q} do F.at(f/30) local c=F.cf*CFrame.Angles(0,0,-math.pi/2) local v=function(a) return string.format("%.5f,%.5f,%.5f",a.X,a.Y,a.Z) end o[#o+1]=string.format("\\"%d\\":[%s,%s,%s,%s,%.3f,%.2f]",f,v(c.Position),v(c.RightVector),v(c.UpVector),v(-c.LookVector),F.ST.V,F.depth or 30) end return "{{"..table.concat(o,",").."}}"', timeout=60)
                C = {} if k == 0 else json.load(open(f)); C.update(json.loads(r)); json.dump(C, open(f, "w")); print(len(C), "cameras")
            elif sys.argv[1] == "thru": print(s.luau(f"local ok,e=xpcall(shared.F.thru,debug.traceback,{q}) return tostring(e)"))
            else: print(s.luau(f'local o={{}} for _,f in {q} do local ok,e=xpcall(shared.F.test,debug.traceback,tostring(f)) o[#o+1]=f.." "..tostring(e) end return table.concat(o,"\\n")'))
        print(round(time.time() - t), "s")
    finally: s.close()
    guard.report()
