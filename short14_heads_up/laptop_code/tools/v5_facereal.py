"""checks the 25 % measure against the REAL camera (place, turn and lens that Studio films with). python v5_facereal.py -> table of clips where both differ, look/facereal.json"""
import sys, json, time; sys.stdout.reconfigure(encoding="utf-8")
_a = sys.argv; sys.argv = ["x", "x"]
from s12_look import cut, load, R
sys.argv = _a
from studio import Studio
from filmio import play, stop
T0 = time.time(); D = {}
L = sorted({int(cut[c] + (cut[c + 1] - cut[c]) * q) for c in range(len(cut) - 1) for q in (0, .33, .66, .97)})
s = Studio(); load(s)
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2000:]); raise SystemExit("film did not load")
    print(s.luau("local c=workspace.CurrentCamera return tostring(c.ViewportSize)..' '..tostring(c.FieldOfViewMode)", "Client"))
    for k in range(0, len(L), 60):
        q = s.luau("""local o={} local F=shared.F local cam=workspace.CurrentCamera
for _,i in {%s} do local ok,y,x,g=pcall(F.eyes,i) if ok and y then local CK=require(game.ReplicatedStorage:FindFirstChild("Crook",true) or game:FindFirstChild("Crook",true)) local f=CK.F
 local e=(f.eyeR-f.eyeL).Magnitude/1.16 local cf=F.cf local vf=math.tan(math.rad(cam.FieldOfView)/2)
 local function pr(p) local v=cf:PointToObjectSpace(p) return v.X/-v.Z/vf, v.Y/-v.Z/vf, -v.Z end
 local ax,ay,az=pr(f.head*Vector3.new(0,1.55*e,-.1*e)) local bx,by,bz=pr(f.head*Vector3.new(0,-1.75*e,-.4*e))
 o[#o+1]=string.format('%%d %%.3f %%.3f %%.4f %%.4f %%.4f %%.4f %%.2f',i,y,x,ax,ay,bx,by,cam.FieldOfView) elseif not ok then o[#o+1]=i..' ERR '..tostring(y) end end return table.concat(o,'\\n')""" % ",".join(map(str, L[k:k + 60])), "Client")
        for l in q.splitlines():
            p = l.split()
            if len(p) == 8: D[int(p[0])] = [float(v) for v in p[1:]]
            else: print(l[:300])
finally: stop(s); s.close()
json.dump(D, open(R + "look/facereal.json", "w")); clip = lambda f: next(k for k in range(len(cut) - 1) if cut[k] <= f < cut[k + 1]) + 1
A = 16 / 9
for f, (y, x, ax, ay, bx, by, fv) in sorted(D.items()):
    # the picture is filmed lying: its long side is the width of the window (half width = 16/9), top = one side
    r = (ax + bx) / 2 / A / 2; c1, c2 = .5 + r, .5 - r; best = min((c1, c2), key=lambda v: abs(v - y))
    if abs(best - y) > .015 and abs(x) < .6 and -.1 < y < 1.1: print(f"clip {clip(f)} picture {f}: measured {y:.3f} real {best:.3f} lens {fv}")
print(len(D), "pictures", round(time.time() - T0), "s")
