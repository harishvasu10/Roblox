-- lowest point of every link and padlock in every picture FROM..LAST, floor = 0
local F, worst, t0, n, tot = shared.F, {}, os.clock(), 0, 0
local NAMES = {link = true, lock = true, lockhole = true, shackle = true}
local L = {} for _, d in workspace:GetDescendants() do if d:IsA("BasePart") and NAMES[d.Name] then L[#L + 1] = d end end
local known = #L
for i = FROM, LAST do local ok, e = xpcall(F.at, debug.traceback, i / 30) if not ok then return "ERROR " .. i .. " " .. e end
	if i == FROM or i % 15 == 0 then table.clear(L) for _, d in workspace:GetDescendants() do if d:IsA("BasePart") and NAMES[d.Name] then L[#L + 1] = d end end end
	local low = 99 for _, p in L do local y = p.Position.Y if y < 4 and y > -20 and p.Transparency < 1 then n += 1 local c, s = p.CFrame, p.Size local h = (math.abs(c.RightVector.Y) * s.X + math.abs(c.UpVector.Y) * s.Y + math.abs(c.LookVector.Y) * s.Z) / 2 low = math.min(low, y - h) end end
	if low < 90 then tot += 1 if not worst[e] or low < worst[e][1] then worst[e] = {low, i} end end
	if os.clock() - t0 > .5 then task.wait() t0 = os.clock() end end
local bad, all = {}, 99 for k, w in worst do all = math.min(all, w[1]) if w[1] < -.001 then bad[#bad + 1] = {k, w[1], w[2]} end end table.sort(bad, function(a, b) return a[1] < b[1] end) local o = {} for _, b in bad do o[#o + 1] = string.format("clip %d %.2f (frame %d)", b[1], b[2], b[3]) end
return string.format("frames with chains near the floor %d, parts measured %d, lowest point %.3f, clips that fail %d: %s", tot, n, all, #bad, table.concat(o, ", "))
