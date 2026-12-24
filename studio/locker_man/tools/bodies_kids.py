"""python bodies.py [a b step]: which bodies cut into each other? Tests boxes of Lag, Lily, Max, teacher, principal, the kids near the lens and the monster's parts.
Prints per clip: pair, limbs, number of pictures, worst depth in studs.   python bodies.py names: the monster's part names"""
import sys, time, json, os
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
SRC = r'''
local F = shared.F local K, ST = F.K, F.ST local PE = K.PE local V3 = Vector3.new local out = {}
local SZ = {Torso = V3(2, 2, 1), Head = V3(1.2, 1.15, 1.2), RA = V3(1, 2, 1), LA = V3(1, 2, 1), RL = V3(1, 2, 1), LL = V3(1, 2, 1)} local LIMB = {"Torso", "Head", "RA", "LA", "RL", "LL"}
if not shared.mp then shared.mp = {} for _, p in workspace.LockerMan:GetDescendants() do if p:IsA("BasePart") and p.Transparency < 1 and p.Name ~= "link" and p.Name:sub(1, 4) ~= "lock" and p.Name ~= "shackle" and p.Name:sub(1, 5) ~= "ghost" then shared.mp[#shared.mp + 1] = p end end
	shared.cp = {} for _, n in {"Hero", "HeroShow", "HeroSun", "Lily", "Max", "Teacher", "Principal"} do local l = ST.parts[n] if l then local b = {} for _, q in l do local w = type(q[2]) == "string" and q[2] or q[1].Name if SZ[w] and not b[w] then b[w] = q[1] end end shared.cp[n] = b end end end
local function sat(a, as, b, bs) -- depth of the overlap of two boxes, 0 = apart
	local d = b.Position - a.Position local A = {a.RightVector, a.UpVector, a.LookVector} local B = {b.RightVector, b.UpVector, b.LookVector} local ha, hb = {as.X, as.Y, as.Z}, {bs.X, bs.Y, bs.Z} local best = 9
	local function ax(n) local m = n.Magnitude if m < 1e-3 then return true end n = n / m local r = 0 for i = 1, 3 do r += (ha[i] * math.abs(A[i]:Dot(n)) + hb[i] * math.abs(B[i]:Dot(n))) / 2 end local g = r - math.abs(d:Dot(n)) if g <= 0 then return false end if g < best then best = g end return true end
	for i = 1, 3 do if not ax(A[i]) or not ax(B[i]) then return 0 end end for i = 1, 3 do for j = 1, 3 do if not ax(A[i]:Cross(B[j])) then return 0 end end end return best end
local C = {} local t0 = os.clock()
for i = FROM, LAST, STEP do local ok, e = pcall(F.at, i / 30) if not ok then out[#out + 1] = "ERR " .. i .. " " .. tostring(e) continue end local n = e local cam = F.cf local L = {}
	local function see(p) local q = cam:PointToObjectSpace(p) return q.Z < 0 and math.abs(q.X) < -q.Z * .72 + 1 and math.abs(q.Y) < -q.Z * .42 + 1 end
	for w, b in shared.cp do if b.Torso and b.Torso.Position.Y > -50 and b.Torso.Transparency < 1 then local z = ST.sc[w] or ST.Cast[w]:GetAttribute("Scale") or 1 local l = {w, b.Torso.Position, true, {}} for _, k in LIMB do if b[k] then l[4][#l[4] + 1] = {k, b[k].CFrame, SZ[k] * z - V3(.07, .07, .07)} end end L[#L + 1] = l end end
	for j = 1, PE.N do local k = shared.F.K.PE.kid and shared.F.K.PE.kid(j) if k and not k.hid and k.F then local p = k.F.Torso.Position if (p - cam.Position).Magnitude < 60 and see(p) then local l = {string.format("kid%d@%.1f,%.1f", j, p.X, p.Z), p, true, {}} for _, m in LIMB do l[4][#l[4] + 1] = {m, k.F[m], SZ[m] * (k.z or 1) - V3(.07, .07, .07)} end L[#L + 1] = l end end end
	local function hit(a, b, x, y, g) local key = n .. "|" .. a .. "|" .. b local c = C[key] if not c then c = {0, 0, "", {}} C[key] = c end if c.last ~= i then c[1] += 1 c.last = i end if g > c[2] then c[2] = g c[3] = x .. "-" .. y .. " f" .. i end end
	for _, l in L do local m = {} for _, x in l[4] do m[x[1]] = x end for _, q in {{"RA", "Torso"}, {"LA", "Torso"}, {"RA", "Head"}, {"LA", "Head"}, {"RA", "LA"}, {"RA", "RL"}, {"RA", "LL"}, {"LA", "RL"}, {"LA", "LL"}} do local x, y = m[q[1]], m[q[2]] if x and y then local g = sat(x[2], x[3], y[2], y[3]) if g > .26 then hit("OWN " .. l[1], "self", q[1], q[2], g) end end end end
	for a = 1, #L do for b = a + 1, #L do local p, q = L[a], L[b] if (p[2] - q[2]).Magnitude < 6 then for _, x in p[4] do for _, y in q[4] do if (x[2].Position - y[2].Position).Magnitude < 2.9 then local g = sat(x[2], x[3], y[2], y[3]) if g > .04 then hit(p[1], q[1], x[1], y[1], g) end end end end end end end
	for _, m in shared.mp do local mp, mr = m.Position, m.Size.Magnitude / 2 if mp.Y > -50 and m.Transparency < 1 then for _, l in L do if l[3] and (mp - l[2]).Magnitude < mr + 3 then for _, x in l[4] do if (mp - x[2].Position).Magnitude < mr + 1.3 then local g = sat(m.CFrame, m.Size * .8, x[2], x[3]) if g > .06 then hit("MONSTER", l[1], m.Name, x[1], g) end end end end end end end
	if os.clock() - t0 > .4 then task.wait() t0 = os.clock() end end
for k, c in C do out[#out + 1] = string.format("%s|%d|%.2f|%s", k, c[1], c[2], c[3]) end for w, b in shared.cp do if b.Torso and b.Torso.Position.Y > -50 then out[#out+1] = "?? " .. w .. " " .. tostring(b.Torso.Position) end end out[#out+1] = "?? cam " .. tostring(F.cf.Position) return table.concat(out, "\n")'''
ONLY = set(map(int, os.environ.get("only", "0").split(",")))
if __name__ == "__main__":
    s = Studio(); load(s)
    try:
        if not play(s): raise SystemExit("film did not load")
        if "names" in sys.argv:
            print(s.luau('local r={} for _,p in workspace.LockerMan:GetDescendants() do if p:IsA("BasePart") and p.Transparency<1 then r[p.Name]=(r[p.Name] or 0)+1 end end local o={} for k,v in r do o[#o+1]=k.."x"..v end table.sort(o) return table.concat(o," ")', "Client")); raise SystemExit
        A = list(map(int, sys.argv[1:])); a, b, st = (A + [0, END, 3][len(A):]) if A else (0, END, 3); t0 = time.time(); D = {}
        for x in range(a, b, 600):
            r = s.luau(f"local FROM,LAST,STEP={x},{min(b, x + 600) - 1},{st} " + SRC, "Client", 300)
            for l in r.split("\n"):
                q = l.split("|")
                if len(q) < 6:
                    if l.strip(): print("??", l[:300])
                    continue
                k = (int(q[0]), q[1], q[2]); o = D.get(k, [0, 0, ""]); D[k] = [o[0] + int(q[3]), max(o[1], float(q[4])), q[5] if float(q[4]) > o[1] else o[2]]
        for k, v in sorted(D.items()):
            if ("only" not in os.environ or k[0] in ONLY) and k[1] == "MONSTER": print(*k, v)
        print(len(D), "pairs", round(time.time() - t0), "s")
    finally: stop(s); s.close()
