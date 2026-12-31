"""python hu_calm.py : after a job that was cut off: ends Play, empties the built scene and the undo history, gives unused memory back"""
import sys, time; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test, eh_measure as mem
from studio import Studio
from filmio import stop
guard.start("hu_calm", minutes=3, mingb=.5, minpc=3)
# a guard stop may have left our Studio standing still (all threads suspended): wake it first, then connect
for _ in range(6):
    try: mem.hold(mem.pid(), False)
    except Exception as e: print("hold", e); break
time.sleep(4); s = None
for _ in range(12):
    try: s = Studio(); break
    except BaseException as e: time.sleep(4)
if not s: raise SystemExit("Studio does not answer")
try:
    try: mem.hold(mem.pid(), False)
    except Exception as e: print("hold", e)
    try: stop(s); print("Play ended")
    except Exception as e: print("stop:", str(e)[:200])
    print(s.luau('shared.F=nil shared.Fkey=nil shared.chk=nil local h=game:GetService("ChangeHistoryService") h:ResetWaypoints() h:SetEnabled(false) for _,o in workspace:GetChildren() do if not o:IsA("Terrain") and not o:IsA("Camera") then o:Destroy() end end task.wait(2) return "saved cast "..tostring(game.ServerStorage:FindFirstChild("CastSaved")~=nil)..", memory "..math.floor(game:GetService("Stats"):GetTotalMemoryUsageMb())'))
finally: s.close()
eh_test.trim(); time.sleep(2); print("free %.2f, private %.2f" % (guard.memory()[0], mem.proc(mem.pid())[1]))