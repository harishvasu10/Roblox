"""python bf_fit.py : every picture 918..4984 in Studio: where did K.fit change the camera (look/fit_changed.json), and where are hero or Lily still cut"""
import sys, json
sys.stdout.reconfigure(encoding="utf-8"); sys.argv = [sys.argv[0], "x"]
from bf_look import cut, load, R
from studio import Studio
from filmio import play, stop, awake
s = Studio(); load(s); ch = []
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("film did not load")
    awake()
    for n in range(28, 153):
        r = s.luau(f'''local F=shared.F local K=F.K local o={{}} local worst,wf,sm,lv=0,0,0,nil for f={cut[n-1]},{cut[n]-1} do F.at(f/30) local d=K.fitd or 0 if d>1 then o[#o+1]=f end if K.posed.Hero and K.posed.Lily then local lo,hi=K.ends() if lo then local b=math.max(-lo,hi-1080,0) if b>worst then worst=b wf=f end end end local V=K.ST.V if lv then sm=math.max(sm,math.abs(V-lv)) end lv=V end return table.concat(o,",").."|"..math.floor(worst).."|"..wf.."|"..string.format("%.1f",sm).."|"..math.floor(lv)''', "Client")
        try: a, w, wf, sm, lv = r.strip().strip('"').split("|")
        except Exception: print(n, "?", r[:300]); continue
        fr = [int(q) for q in a.split(",") if q]; ch += fr
        if fr or int(w) > 10: print(f"clip {n}: changed {len(fr)} of {cut[n]-cut[n-1]}, still cut by {w} px at {wf}, fov step {sm}, last fov {lv}", flush=True)
finally: stop(s)
json.dump(ch, open(R + "look/fit_changed.json", "w")); print("changed", len(ch))
