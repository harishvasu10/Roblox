"""python feet.py a b [out.json]: for every picture a..b-1 (framing table on): clip, lowest point of his left and right foot above the floor, head middle, chest middle, brightness of the lamps on the floor."""
import sys, json, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
a0, b0 = int(sys.argv[1]), int(sys.argv[2]); out = sys.argv[3] if len(sys.argv) > 3 else "../feet.json"
s = Studio(); load(s)
if not play(s): stop(s); raise SystemExit("film did not load")
SRC = '''
local F, o = shared.F, {} local K, ST = F.K, F.ST local LM = K.LM local m = workspace.LockerMan K.noaim = false
if not shared.ft then shared.ft = {{}, {}} for _, p in m:GetDescendants() do if p:IsA("BasePart") and (p.Name == "foot" or p.Name == "toes") then table.insert(shared.ft[1], p) end end end
local h = m:FindFirstChild("skull", true) local t0 = os.clock()
local function low(p) local c, s = p.CFrame, p.Size return c.Position.Y - (math.abs(c.RightVector.Y) * s.X + math.abs(c.UpVector.Y) * s.Y + math.abs(c.LookVector.Y) * s.Z) / 2 end
for i = %d, %d do local ok, e = pcall(F.at, i / 30) if not ok then o[#o + 1] = "[" .. i .. ",0]" continue end
	local O = K.PL.nowO local l, r = 99, 99 local ch = LM.F.chest.Position for _, p in shared.ft[1] do local y = low(p) - O.Position.Y local x = LM.F.chest:PointToObjectSpace(p.Position).X if x > 0 then r = math.min(r, y) else l = math.min(l, y) end end
	local q = O:PointToObjectSpace(h.Position) local c = O:PointToObjectSpace(ch) o[#o + 1] = string.format("[%%d,%%d,%%.2f,%%.2f,%%.2f,%%.2f,%%.2f,%%.2f,%%.2f,%%.2f,%%.2f]", i, e, math.min(l, 999), math.min(r, 999), q.X, q.Y, q.Z, c.X, c.Y, c.Z, ST.lamp.Brightness)
	if os.clock() - t0 > .4 then task.wait() t0 = os.clock() end end
return "[" .. table.concat(o, ",") .. "]"'''
try:
    R = []; t0 = time.time()
    for x in range(a0, b0, 300):
        r = s.luau(SRC % (x, min(b0, x + 300) - 1), "Client", 300)
        try: R += json.loads(r)
        except Exception: print("BAD", x, r[:400]); break
        print(x, round(time.time() - t0), end="  ", flush=True)
    json.dump(R, open(out, "w")); print("\nsaved", len(R), "bad", [f[0] for f in R if f[1] == 0][:20])
finally: stop(s); s.close()
