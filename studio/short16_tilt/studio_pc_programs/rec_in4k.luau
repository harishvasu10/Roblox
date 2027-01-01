-- Client in Play: the whole film. shared.recfilm(from, sec, step) shows film pictures one after the other, each for 3 drawn pictures, with its number as a strip of bits outside the picture
game:GetService("UserInputService").MouseIconEnabled = false pcall(function() game:GetService("StarterGui"):SetCoreGuiEnabled(Enum.CoreGuiType.All, false) end)
local t0 = os.clock() local R = game.ReplicatedStorage local M = R:WaitForChild("Tilt16Run", 10) local K = require(M.Kit16) shared.K = K shared.tilt16away = {} local T = require(M.Stage16) shared.T = T T.init() if shared.recMode == "street" then K.skin(workspace, true) end local t1 = os.clock()
for _, n in {"TiltOwn", "TiltRooms", "Cast", "TiltTown", "Lights", "TiltThings", "Street14", "Thumbs14"} do for _, m in workspace:GetChildren() do if m.Name == n then m:Destroy() end end end
local h = R:WaitForChild("CastSaved", 10).Hero:Clone() if not h:GetAttribute("Scale") then h:SetAttribute("Scale", 1) end local c = Instance.new("Folder") c.Name = "Cast" h.Parent = c c.Parent = workspace
workspace.CurrentCamera.CameraType = Enum.CameraType.Scriptable workspace.CurrentCamera.FieldOfViewMode = Enum.FieldOfViewMode.Vertical
shared.FS, shared.FE = unpack(require(R.Film16Run.TiltFilm)(T)) local S, E = shared.FS, shared.FE
local g = Instance.new("ScreenGui") g.IgnoreGuiInset = true g.DisplayOrder = 999 g.ResetOnSpawn = false local bits = {} for i = 0, 15 do local f = Instance.new("Frame") f.BorderSizePixel = 0 f.Position = UDim2.new(i / 16, 0, 1, -10) f.Size = UDim2.new(1 / 16, 0, 0, 40) f.Parent = g bits[i] = f end g.Parent = game.Players.LocalPlayer:WaitForChild("PlayerGui")
local function fits(n) if n >= 5000 then return shared.recMode == "street" end local p = E.place[E.clip(n)] return (p == "street") == (shared.recMode == "street") end
local function mark(n) for i = 0, 13 do bits[i].BackgroundColor3 = (i == 13 or i < 13 and bit32.extract(n, i) == 1) and Color3.new(1, 1, 1) or Color3.new() end bits[14].BackgroundColor3 = Color3.new() bits[15].BackgroundColor3 = Color3.new(1, 1, 1) g.Enabled = true end mark(8191)
local RS = game:GetService("RunService").RenderStepped local drawn = 0 RS:Connect(function() drawn += 1 end)
-- key 0..4679 = film, 5000 + f, 5200 + f, 5400 + f = hooks A, B, C
-- a picture counts only when nothing had to load while it was set; otherwise it is set again
local plain, again = nil, 0 function shared.key(n) for k = 1, 6 do local d = drawn plain(n) if drawn == d then if k > 1 then for _ = 1, 12 do RS:Wait() end plain(n) end return end again += 1 for _ = 1, 6 do RS:Wait() end end end
function plain(n) if n >= 5000 then local k = (n - 5000) // 200 S[({[0] = "hA", "hB", "hC"})[k]]((n - 5000) % 200) else E.show(n) end end
-- light and flower need a few moving pictures before the first one that counts: the next pictures backwards, then the picture itself
local function last(i) if i >= 5000 then return i - (i - 5000) % 200 + 104 end return E.F[E.clip(i) + 1] - 1 end
function shared.roll(i, k) mark(8191) for d = k, 1, -1 do if i + d <= last(i) then pcall(shared.key, i + d) for _ = 1, 4 do RS:Wait() end end end end
function shared.recfilm(from, to, sec) while from <= to and not fits(from) do from += 1 end if from > to then return "next " .. from .. "|0 pictures|none" end local a0 = os.clock() mark(8191) shared.key(from) while os.clock() - a0 < 1.6 do RS:Wait() end shared.roll(from, 3) local a1, n, own, err = os.clock(), 0, 0, "" local i = from
	while i <= to and os.clock() - a0 < sec + 4 do if not fits(i) then i += 1 continue end
		if i > from and (i >= 5000 and (i - 5000) % 200 == 0 or i < 5000 and i == E.F[E.clip(i)]) then shared.roll(i, 3) end local a = os.clock() local ok, e = pcall(shared.key, i) if not ok then err = i .. " " .. tostring(e) end mark(i) own += os.clock() - a for _ = 1, 3 do RS:Wait() end g.Enabled = false RS:Wait() n += 1 i += 1 end for _ = 1, 8 do RS:Wait() end mark(8191) for _ = 1, 3 do RS:Wait() end
	local w = again again = 0 return string.format("next %d|%d pictures|%.3f s each|own code %.0f ms, set again %d|%s", i, n, (os.clock() - a1) / n, own / n * 1000, w, err) end
-- warm-up: the bark is dressed again while it is on the screen, and every place is shown once
do local function look(k, s) mark(8191) shared.key(k) task.wait(s) end local function mid(c) return (E.F[c] + E.F[c + 1]) // 2 end
	if shared.recMode == "street" then K.note[#K.note + 1] = K.preload("^pet[AB]%d%d__") look(0, 5) look(mid(110), 1.5) K.fresh("root", "claw") task.wait(2) for _, c in {74, 87, 116, 2, 130, 28} do look(mid(c), .8) end else local seen = {} for c = 1, 134 do local p = E.place[c] if p ~= "street" and not seen[p] then seen[p] = true look(mid(c), .8) end end end end
return string.format("street %.1f s, film %.1f s, %s", t1 - t0, os.clock() - t1, table.concat(K.note, " | "))
