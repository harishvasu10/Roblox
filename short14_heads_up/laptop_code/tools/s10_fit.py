"""python s10_fit.py 18,19,91-94 [amz]   no recording: where people stand in the picture, as numbers.
turn = degrees between his face and the camera (0 = looks at us, 90 = profile, 180 = back of the head); up = camera above (+) or below (-) the face, seen from the face.
head / feet = pixel x,y of 1080x1920 (captions at y 1335); ink = Inkjaw's head; card = middle and lower edge of the card; cam = place of the camera"""
import sys
sys.stdout.reconfigure(encoding="utf-8"); ARGV = sys.argv[:]; sys.argv = [sys.argv[0], "1"]
from s10_look import cut, load
from studio import Studio
from filmio import play, stop
def rng(a):
    L = []
    for p in a.split(","): x, *y = p.split("-"); L += range(int(x), int(y[0] if y else x) + 1)
    return L
wh = ARGV[2] if len(ARGV) > 2 else "amz"; F = []
for n in rng(ARGV[1]):
    a, z = cut[n - 1], cut[n] - 1; F += [(n, q, {"a": a, "q": a + (z - a) // 4, "m": (a + z) // 2, "r": a + 3 * (z - a) // 4, "z": z}[q]) for q in wh]
CODE = '''local F=shared.F local K=F.K local ST=F.ST local out={}
local function px(p) local x,y,z=ST.px(p) return string.format("%d,%d%s",x,y,z<0 and "(behind)" or "") end
for _,q in {LIST} do local ok,e=xpcall(F.at,debug.traceback,q[3]/30) if not ok then out[#out+1]=q[1].." "..q[2].." ERROR "..tostring(e):sub(1,500) else
local s=string.format("%3d %s cam %.1f,%.1f,%.1f",q[1],q[2],ST.C.X,ST.C.Y,ST.C.Z)
for _,n in {"Hero","Dad"} do local f=K.posed[n] if f and f.Head.Position.Y>-50 then local h=f.Head local l=h:PointToObjectSpace(ST.C) local z=ST.sc[n] or 1 local t=math.deg(math.atan2(l.X,-l.Z)) local u=math.deg(math.atan2(l.Y,math.sqrt(l.X^2+l.Z^2)))
s=s..string.format(" | %s turn %d up %d head %s feet %s",n,t,u,px(h.Position),px(f.Torso*Vector3.new(0,-3*z,0))) end end
if K.headAt then s=s.." | ink "..px(K.headAt) end if K.cardAt then s=s.." | card "..px(K.cardAt.Position).." low "..px(K.cardAt*Vector3.new(0,-1.0,0)) end out[#out+1]=s end end return table.concat(out,"\\n")'''
if __name__ == "__main__":
    s = Studio(); load(s)
    try:
        if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("did not load")
        for k in range(0, len(F), 24): print(s.luau(CODE.replace("LIST", ",".join(f'{{{n},"{q}",{f}}}' for n, q, f in F[k:k + 24])), "Client"), flush=True)
    finally: stop(s); s.close()
