"""speed test: 20 pictures of a beach take and 20 of a room at hold .20, saved at 1800x3200 (the largest real size Studio records). Prints seconds and MB per picture and what drawing one picture costs."""
import os, sys, time, glob
os.environ["V2"] = "1"; HOLD = float(sys.argv[1]) if len(sys.argv) > 1 else .2; sys.argv = ["s12_rec.py"]
import s12_rec as r
O = r.R + "look/speed"; os.makedirs(O, exist_ok=True)
for f in glob.glob(O + "/*.jpg"): os.remove(f)
rl = r.Studio.close
def close(s):
    return rl(s)
F = list(range(1990, 2010)) + list(range(1100, 1120)); t = time.time()
old_stop = r.stop
def stop(s):
    try: print("cost:", s.luau('''local F=shared.F local o={} for _,a in {{1990,"beach"},{1100,"kitchen"}} do F.at(a[1]/30) local t=os.clock() for i=1,10 do F.at((a[1]+i)/30) end o[#o+1]=a[2].." "..math.floor((os.clock()-t)*100).." ms per picture" end local n,t=0,os.clock() while os.clock()-t<2 do game:GetService("RunService").RenderStepped:Wait() n+=1 end o[#o+1]="fps "..n/2 return table.concat(o,", ")''', "Client"), flush=True)
    except Exception as e: print("cost failed", e)
    old_stop(s)
r.stop = stop
r.record(F, O, hold=HOLD); g = glob.glob(O + "/*.jpg"); print("hold", HOLD, "total", round(time.time() - t), "s, MB per picture", round(sum(map(os.path.getsize, g)) / 1e6 / max(1, len(g)), 2))
