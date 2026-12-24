"""python dump.py [aim] [a b]  -> ../dump_v3.json (or ../dump_aim.json with the framing table on)
For every picture: clip, camera (place coordinates), view angle, and in camera space the monster's head and jaw, how many of his parts are in the picture, the faces of Lag, Lily, Max."""
import sys, json, time
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
A = [x for x in sys.argv[1:] if x != "aim"]; aim = "aim" in sys.argv; a0, b0 = (int(A[0]), int(A[1])) if len(A) > 1 else (0, END)
s = Studio(); load(s)
if not play(s): stop(s); raise SystemExit("film did not load")
SRC = '''
local F, o = shared.F, {} local K, ST = F.K, F.ST local LM = K.LM local LMf = workspace.LockerMan K.noaim = %s
local function box(names, base) local lo, hi = Vector3.new(1e9, 1e9, 1e9), Vector3.new(-1e9, -1e9, -1e9) for _, p in LMf:GetDescendants() do if p:IsA("BasePart") and table.find(names, p.Name) then for x = -1, 1, 2 do for y = -1, 1, 2 do for z = -1, 1, 2 do local w = base:PointToObjectSpace(p.CFrame * (Vector3.new(x, y, z) * p.Size / 2)) lo = lo:Min(w) hi = hi:Max(w) end end end end end return lo, hi end
local function n2(...) local l = {...} for i, x in l do l[i] = string.format("%%.3f", x) end return table.concat(l, ",") end
if not shared.hb then F.at(43) local h, j = LMf:FindFirstChild("skull", true), LMf:FindFirstChild("jaw", true) local a, b = box({"skull", "skulledge", "teethU", "skullin"}, h.CFrame) local c, d = box({"jaw", "jawedge", "teethL", "jawin"}, j.CFrame) shared.hb = {h, j, n2(a.X, a.Y, a.Z, b.X, b.Y, b.Z), n2(c.X, c.Y, c.Z, d.X, d.Y, d.Z)} shared.bp = {} for _, p in LMf:GetDescendants() do if p:IsA("BasePart") then shared.bp[#shared.bp + 1] = p end end end
local h, j = shared.hb[1], shared.hb[2] local t0 = os.clock()
for i = %d, %d do local ok, e = pcall(F.at, i / 30) if not ok then o[#o + 1] = "[" .. i .. ",0]" continue end
	local O = K.PL.nowO local fv = 2 * math.atan(math.tan(math.rad(workspace.CurrentCamera.FieldOfView) / 2) * 16 / 9) local C = F.cf * CFrame.Angles(0, 0, math.rad(-90)) local p = O:PointToObjectSpace(C.Position) local d = O:VectorToObjectSpace(C.LookVector) local rv = O:VectorToObjectSpace(C.RightVector) local di = LM.F and LM.F.dial and O:PointToObjectSpace(LM.F.dial.Position)
	local function cs(cf) local q = O:ToObjectSpace(cf) return "[" .. n2(q.X, q.Y, q.Z, q.RightVector.X, q.RightVector.Y, q.RightVector.Z, q.UpVector.X, q.UpVector.Y, q.UpVector.Z) .. "]" end
	local on = h.Position.Y > -60 and h.Transparency < 1 local cnt = 0 local ty = math.tan(fv / 2) if on or true then for _, q in shared.bp do if q.Transparency < 1 and q.Position.Y > -60 then local w = C:PointToObjectSpace(q.Position) if w.Z < -.3 and math.abs(w.Y) < -w.Z * ty and math.abs(w.X) < -w.Z * ty * 9 / 16 then cnt += 1 end end end end
	local face function face(n, a, b) if a then local r = face(n) if r == "0" then r = face(a) end if r == "0" then r = face(b) end return r end local l = ST.parts[n] if not l then return "0" end for _, q in l do if q[1].Name == "Head" or q[2] == "Head" then if q[1].Position.Y < -60 or q[1].Transparency >= 1 then return "0" end local w = O:PointToObjectSpace(q[1].Position) return "[" .. n2(w.X, w.Y, w.Z) .. "]" end end return "0" end
	o[#o + 1] = "[" .. i .. "," .. e .. ",[" .. n2(p.X, p.Y, p.Z, d.X, d.Y, d.Z, rv.X, rv.Y, rv.Z) .. "]," .. n2(math.deg(fv)) .. "," .. (on and cs(h.CFrame) or "0") .. "," .. (on and cs(j.CFrame) or "0") .. "," .. cnt .. "," .. face("Hero", "HeroShow", "HeroSun") .. "," .. face("Lily") .. "," .. face("Max") .. "," .. (on and di and "[" .. n2(di.X, di.Y, di.Z) .. "]" or "0") .. "]"
	if os.clock() - t0 > .4 then task.wait() t0 = os.clock() end end
return "[[" .. shared.hb[3] .. "],[" .. shared.hb[4] .. "],[" .. table.concat(o, ",") .. "]]"'''
try:
    if len(A) == 1: print(s.luau('local F=shared.F local r={} for n,l in F.ST.parts do r[#r+1]=n.." "..#l.." "..l[1][1].Name.." "..tostring(l[1][2]) end return table.concat(r,"\\n")', "Client")); raise SystemExit
    R = []; t0 = time.time()
    for x in range(a0, b0, 300):
        r = s.luau(SRC % ("false" if aim else "true", x, min(b0, x + 300) - 1), "Client", 300)
        try: q = json.loads(r)
        except Exception: print("BAD", x, len(r), r[:300], r[-200:]); break
        R += q[2]; print(x, round(time.time() - t0), end="  ", flush=True)
    else: json.dump([q[0], q[1], R], open("../dump_aim.json" if aim else "../dump_v3.json", "w")); print("\nsaved", len(R), "bad", [f[0] for f in R if f[1] == 0][:20])
finally: stop(s); s.close()
