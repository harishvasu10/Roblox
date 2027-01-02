-- (*18*) sample player, Edit mode. Needs shared.S18 (meshes sent by send18.py), ReplicatedStorage.Char2, film.json text in shared.S18.film
-- shared.P18.prep() once; shared.P18.at(f, roll) shows picture f (1026..1334). roll = true: camera lies on its side (turn the saved picture by 90 degrees)
local S = shared.S18 local P2 = require(game.ReplicatedStorage.Char2.People2) local L = game:GetService("Lighting") local V3, CF = Vector3.new, CFrame.new
local D = game:GetService("HttpService"):JSONDecode(S.film) local P = {place = nil, D = D} local HID = CF(0, -600, 0)
local root = workspace:FindFirstChild("Film18") or Instance.new("Folder") root.Name = "Film18" root.Parent = workspace
local function mat(m) return CF(m[1], m[2], m[3], m[4], m[5], m[6], m[7], m[8], m[9], m[10], m[11], m[12]) end
local who, pool = {}, {}
local function copies(n) if not pool[n] then pool[n] = {} end return pool[n] end
local function prop(n, i) local c = copies(n) if not c[i] then local o = {} for _, q in S.parts[n] do local p = q.part:Clone() p.Name = n p.Parent = root p.CFrame = HID o[#o + 1] = {p, q.c, q.part.Size} end c[i] = o end return c[i] end
-- the sun of the plan: looks for the clock time and latitude that put Roblox's sun exactly there
function P.sun(name) local w = V3(table.unpack(D.sun[name])) P.suns = P.suns or {} local best = P.suns[name] if not best then best = {-2, 12, 0} local function try(t, la) L.GeographicLatitude = la L.ClockTime = t local d = L:GetSunDirection():Dot(w) if d > best[1] then best = {d, t, la} end end
	for t = 6, 18, .5 do for la = -90, 90, 5 do try(t, la) end end local st, sl = .25, 2.5 for _ = 1, 9 do local t0, l0 = best[2], best[3] for a = -1, 1 do for b = -1, 1 do try(t0 + a * st, l0 + b * sl) end end st /= 2 sl /= 2 end P.suns[name] = best end L.GeographicLatitude = best[3] L.ClockTime = best[2] return string.format("%s sun: fit %.5f clock %.3f latitude %.2f", name, best[1], best[2], best[3]) end
-- things that have their own mesh in every picture (bake18.py): hair, skirt, washing, flags. Only the piece of this picture is shown, the rest is parked
local A, B = game:GetService("AssetService"), "rbxasset://char2/" local flip, shown = {}, {} P.flip = flip P.flipfaults = {}
local function piece(e) local o = flip[e[1]] if o then return o end local ok, p = pcall(function() return A:CreateMeshPartAsync(Content.fromUri(B .. e[1] .. ".mesh"), {CollisionFidelity = Enum.CollisionFidelity.Box}) end) if not ok then table.insert(P.flipfaults, e[1]) return nil end
	p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.DoubleSided = true p.Name = e[1] p.Color = Color3.new(1, 1, 1) p.Material = Enum.Material.SmoothPlastic local s = Instance.new("SurfaceAppearance") s.ColorMapContent = P2.img(e[2]) if e[2] == "boy_hair" then s.EmissiveMaskContent = P2.img("boy_gold") s.EmissiveStrength = 3 s.EmissiveTint = Color3.fromRGB(255, 120, 140) s.Color = Color3.new(.8, .8, .8) end s.Parent = p
	p.CFrame = HID p.Parent = root o = {p, V3(e[5][1], e[5][2], e[5][3]), p.Size} flip[e[1]] = o return o end
function P.load(a, b) local n = 0 for f = a, b do for _, e in D.frames[f - D.first + 1].flip or {} do if piece(e) then n += 1 end end end return n .. " pieces, faults " .. #P.flipfaults end
function P.drop(a, b) for f = a, b do for _, e in D.frames[f - D.first + 1].flip or {} do local o = flip[e[1]] if o then o[1]:Destroy() flip[e[1]] = nil shown[e[1]] = nil end end end return "ok" end
function P.at(f, roll) local d = D.frames[f - D.first + 1] if P.place ~= d.place then P.place = d.place P.sun(d.place) end
	for n, r in who do if not d.act[n] then P2.hide(r) end end for n, a in d.act do if not who[n] then who[n] = P2.new(n, root) end P2.pose(who[n], mat(a.at), a.q, a.face, a.z) end
	local used = {} for _, m in d.mesh do local n, z = m[1], m[3] used[n] = (used[n] or 0) + 1 local at = mat(m[2]) for _, o in prop(n, used[n]) do o[1].Size = o[3] * z o[1].CFrame = at * CF(o[2] * z) end end
	if d.flip then for _, r in who do if r.p.Hair then r.p.Hair.part.CFrame = HID end if r.p.Gold then r.p.Gold.part.CFrame = HID end if r.p.skirt and r.who == "mom" then r.p.skirt.part.CFrame = HID end end
		local now = {} for _, e in d.flip do now[e[1]] = true local o = piece(e) if o then local z = e[4] o[1].Size = o[3] * z o[1].CFrame = mat(e[3]) * CF(o[2] * z) shown[e[1]] = true end end for k in shown do if not now[k] then if flip[k] then flip[k][1].CFrame = HID end shown[k] = nil end end end
	for n, c in pool do for i = (used[n] or 0) + 1, #c do for _, o in c[i] do o[1].CFrame = HID end end end
	local c = d.cam local cam = workspace.CurrentCamera cam.CameraType = Enum.CameraType.Scriptable local m = CFrame.lookAt(V3(c[1], c[2], c[3]), V3(c[4], c[5], c[6]))
	if roll then cam.FieldOfViewMode = Enum.FieldOfViewMode.MaxAxis cam.MaxAxisFieldOfView = c[7] cam.CFrame = m * CFrame.Angles(0, 0, math.rad(P.turn or 90)) else cam.FieldOfViewMode = Enum.FieldOfViewMode.Vertical cam.FieldOfView = c[7] cam.CFrame = m end cam.Focus = m * CF(0, 0, -12) return f .. " " .. d.place end
-- prep without the one-picture meshes: load those in blocks with P.load(first, last)
function P.prep() for i = 1, #D.frames, 1 do P.at(D.first + i - 1) if i % 40 == 0 then task.wait() end end return P2.count .. " people meshes, " .. #D.frames .. " pictures, " .. P.sun("street") .. ", " .. P.sun("yard") end
shared.P18 = P return "player ready, " .. #D.frames .. " pictures"
