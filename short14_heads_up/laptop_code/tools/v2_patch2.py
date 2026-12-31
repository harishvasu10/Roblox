import re
p="s12_rec.py"; t=open(p,encoding="utf-8").read()
def e(a,b,n=1):
    global t
    assert t.count(a)==n,(a,t.count(a)); t=t.replace(a,b)
e('W, H = map(int, p.stdout.strip().split(",")[:2]); assert','W, H = map(int, p.stdout.strip().split(",")[:2]); hv = small and W > 2400; assert')
e('"-i", V, "-f", "image2pipe"','"-i", V] + (["-vf", "scale=iw/2:ih/2:flags=area"] if hv else []) + ["-f", "image2pipe"')
e('cwd=FD); n = W * H * 3;','cwd=FD); W, H = (W // 2, H // 2) if hv else (W, H); n = W * H * 3;')
e('R + "look/f", True, .3, .7, 3.5','R + "look/f2", True, .4, .7, 3.5')
e('sheets(tag, it, R + "look/f",','sheets(tag, it, R + "look/f2",')
# camera sheet with any frames: python s12_rec.py pics 5,20,40 tag
e('    elif m == "film":','    elif m == "pics":\n        L = rng(ARGV[2]); it = [(f, f"c{clip(f)} {f}") for f in L]; [os.remove(R + f"look/f2/{f:04d}.jpg") for f in L if os.path.exists(R + f"look/f2/{f:04d}.jpg")]; record(L, R + "look/f2", True, .4, .7, 3.5); sheets(ARGV[3], it, R + "look/f2", cols=int(ARGV[4]) if len(ARGV) > 4 else 6, per=12, w=320)\n    elif m == "film":')
open(p,"w",encoding="utf-8",newline="\n").write(t)
p="../src/Act12.luau"; t=open(p,encoding="utf-8").read()
e('local want = TOP + (o.el or .82) * s','local want = TOP + (o.el or .95) * s')
e('local cx, hip, le, pole = lean(o, W, s)\n\t\tK.cr{s = s, x = cx, z = o.cz or .3, yaw = o.cyaw or -74, hip = hip, lean = le, turn = o.turn or {-le + 8','o.el = 2.1 o.hip = 4 o.lean = 22 local cx, hip, le, pole = lean(o, W, s)\n\t\tK.cr{s = s, x = cx, z = o.cz or .3, yaw = o.cyaw or -74, hip = hip, lean = le, turn = o.turn or {-le + 8')
open(p,"w",encoding="utf-8",newline="\n").write(t)
p="../src/T12a.luau"; t=open(p,encoding="utf-8").read()
t=t.replace("sizeMul = .86, at = .52}","sizeMul = 1.0, at = .52, py = .06}").replace("sizeMul = .78, el = 6 + 5 * u, azm = 3}","sizeMul = .92, el = 4 + 5 * u, azm = 3, py = .06}").replace("sizeMul = .84, el = 3})","sizeMul = .92, el = 2, py = .06})").replace("azm = .5, sizeMul = .86, el = 1}","azm = .5, sizeMul = .98, el = 1, py = .06}").replace("lerp(.92, 1.0, g), el = 4,","lerp(1.06, 1.1, g), el = 2, py = .06,").replace("{sizeMul = .72, el = 4})","{sizeMul = .82, el = 3, py = .06})")
open(p,"w",encoding="utf-8",newline="\n").write(t)
