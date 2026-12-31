"""python bf_moon.py [fix]: is the moon cut by an edge anywhere? fix = finds the smallest change per take"""
import sys, re
sys.stdout.reconfigure(encoding="utf-8"); FIX = "fix" in sys.argv; sys.argv = [sys.argv[0], "x"]
from bf_look import cut, tk, load, R
from studio import Studio
from filmio import play, stop, awake
N = [n for n in range(1, 156) if (n <= 10 or 34 <= n <= 135 or 146 <= n <= 150)]
s = Studio(); load(s)
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("film did not load")
    awake(); s.luau('''local F=shared.F local K=F.K local V3=Vector3.new local MD=V3(-.52,.60,1).Unit
local function pt(p) local q=F.cf:PointToObjectSpace(p) local v=math.tan(math.rad(K.ST.V or 60)/2) if q.Z>-.2 then return -9999,-9999 end return 540-960*(q.Y/-q.Z)/v,960-960*(q.X/-q.Z)/v end shared.pt=pt
function shared.moon(f) F.at(f/30) local mm=K.MOON[K.tk] local x,y=pt(F.cf.Position+CFrame.Angles(0,math.rad(mm and mm[1] or 0),0)*MD*5000) local r=3.3*960/math.tan(math.rad(K.ST.V)/2)/60 local cut=0 if x>-r and x<1080+r and y>-r and y<1500 then local d=math.max(r-x,x-(1080-r),r-y,0) if d>0 then cut=d end end
 local bad=0 if K.posed.Hero and K.posed.Lily and not K.NOFIT[F.clip] then for n,w in {Hero=2.0,Lily=1.8} do for _,q in {-w,w} do local a=pt((K.posed[n].Torso*V3(q,0,0))) if a<-10 then bad+=-a elseif a>1090 then bad+=a-1090 end end end end
 if K.manOn then local a=pt(K.ML.F.head.Position) if a<150 then bad+=150-a elseif a>930 then bad+=a-930 end end return cut,bad,x,y,r end return "ok"''', "Client")
    print(s.luau("local a,b,x,y,r=shared.moon(3755) return x..' '..y..' '..r", "Client"))
    takes = {}
    for n in N: takes.setdefault(tk[n - 1], []).append(n)
    out = {}
    for T, cs in takes.items():
        fr = sorted({f for n in cs for f in list(range(cut[n - 1], cut[n], 6)) + [cut[n] - 1]})
        r = s.luau("local T,L=%d,{%s} local K=shared.F.K local old=K.MOON[T] local best local function try(m) K.MOON[T]=m local c,b,k=0,0,0 for _,f in L do local x,y=shared.moon(f) if x>4 then c+=1 end b=math.max(b,y) end return c,b end local c0,b0=try(old) local s=c0..' cut of '..#L if c0>0 and %s then for _,m in {{-2,1},{2,1},{-4,1},{4,1},{-6,1},{6,1},{-8,1},{8,1},{-10,1},{10,1},{-12,1},{12,1},{-14,1},{14,1},{-16,1},{16,1},{0,0.93},{0,1.07},{-18,1},{18,1},{-2,0.93},{2,0.93},{-2,1.07},{2,1.07},{-20,1},{20,1},{-4,0.93},{4,0.93},{-4,1.07},{4,1.07},{-22,1},{22,1},{-6,0.93},{6,0.93},{-6,1.07},{6,1.07},{-24,1},{24,1},{-8,0.93},{8,0.93},{-8,1.07},{8,1.07},{-26,1},{26,1},{-10,0.93},{10,0.93},{-10,1.07},{10,1.07},{-28,1},{28,1},{-12,0.93},{12,0.93},{-12,1.07},{12,1.07},{-30,1},{30,1},{-14,0.93},{14,0.93},{-14,1.07},{14,1.07},{-32,1},{32,1},{-16,0.93},{16,0.93},{-16,1.07},{16,1.07},{-18,0.93},{18,0.93},{-18,1.07},{18,1.07},{0,1.15},{-20,0.93},{20,0.93},{-20,1.07},{20,1.07},{-2,1.15},{2,1.15},{-22,0.93},{22,0.93},{-22,1.07},{22,1.07},{-4,1.15},{4,1.15},{-24,0.93},{24,0.93},{-24,1.07},{24,1.07},{-6,1.15},{6,1.15},{-26,0.93},{26,0.93},{-26,1.07},{26,1.07},{-8,1.15},{8,1.15},{-28,0.93},{28,0.93},{-28,1.07},{28,1.07},{-10,1.15},{10,1.15},{-30,0.93},{30,0.93},{-30,1.07},{30,1.07},{-12,1.15},{12,1.15},{-32,0.93},{32,0.93},{-32,1.07},{32,1.07},{-14,1.15},{14,1.15},{-16,1.15},{16,1.15},{-18,1.15},{18,1.15},{-20,1.15},{20,1.15},{-22,1.15},{22,1.15},{-24,1.15},{24,1.15},{-26,1.15},{26,1.15},{-28,1.15},{28,1.15},{-30,1.15},{30,1.15},{-32,1.15},{32,1.15}} do if not best then local c,b=try(m) if c==0 and b<=b0+15 then best=m end end end end K.MOON[T]=best or old return s..'|'..(best and best[1]..','..best[2] or '-')" % (T, ",".join(map(str, fr)), "true" if FIX else "false"), "Client")
        if not r.startswith("0 cut"): print("take", T, "clips", cs[0], "-", cs[-1], r, flush=True)
        if "|" in r and "," in r.split("|")[1]: out[T] = r.split("|")[1]
    if FIX and out:
        p = R + "src/BFilm.luau"; x = open(p, encoding="utf-8").read(); m = re.search(r"K\.MOON = \{(.*?)\} -- take", x); x = x[:m.start(1)] + ", ".join(f"[{a}] = {{{b}}}" for a, b in sorted(out.items())) + x[m.end(1):]; open(p, "w", encoding="utf-8", newline="").write(x); print("written", len(out))
finally: stop(s); s.close()
