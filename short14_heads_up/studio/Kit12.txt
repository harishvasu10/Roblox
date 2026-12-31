-- Small building kit of "Winner Pays": parts, pictures, the meshes of S12Props
local RS = script.Parent local A = game:GetService("AssetService") local MF = require(RS:WaitForChild("S12Props")) for _, n in {"S5Props", "S5Props2"} do for k, v in require(RS:WaitForChild(n)) do MF[k] = v end end
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos, pi = math.rad, math.sin, math.cos, math.pi local M = Enum.Material
local KT = {B = "rbxasset://bubbleboy/", HID = CF(0, -900, 0), PIC = "s12_q1_", MF = MF} local B = KT.B
function KT.part(par, size, cf, col, mat, ex) local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.CanTouch = false p.CanQuery = false p.TopSurface = 0 p.BottomSurface = 0 p.Size = size p.CFrame = cf p.Color = col p.Material = mat or M.SmoothPlastic if ex then for k, v in ex do p[k] = v end end p.Parent = par return p end local part = KT.part
local CY, BL = Enum.PartType.Cylinder, Enum.PartType.Ball
-- cylinder standing up: radius, height, middle
function KT.cyl(par, r, h, cf, col, mat, ex) local p = part(par, V3(h, r * 2, r * 2), cf * ANG(0, 0, rad(90)), col, mat, ex) p.Shape = CY return p end
function KT.ball(par, r, at, col, mat, ex) local p = part(par, V3(r * 2, r * 2, r * 2), typeof(at) == "Vector3" and CF(at) or at, col, mat, ex) p.Shape = BL return p end
function KT.ell(par, size, cf, col, mat, ex) local p = part(par, size, cf, col, mat, ex) local q = Instance.new("SpecialMesh") q.MeshType = Enum.MeshType.Sphere q.Parent = p return p end
function KT.wedge(par, size, cf, col, mat) local p = Instance.new("WedgePart") p.Anchored = true p.CanCollide = false p.CanTouch = false p.CanQuery = false p.TopSurface = 0 p.BottomSurface = 0 p.Size = size p.CFrame = cf p.Color = col p.Material = mat or M.SmoothPlastic p.Parent = par return p end
-- repeating picture on a part. f = one face or nil for all six
local T5 = {cobble = 1, plaster = 1, brick = 1, fabric = 1, concrete = 1} function KT.tile(p, file, st, f, col, tr, sv) if T5[file] then file = "s12_q5_" .. file tr = math.min(tr or 0, .25) end for _, k in f and {f} or Enum.NormalId:GetEnumItems() do local t = Instance.new("Texture") t.Texture = B .. file .. ".png" t.StudsPerTileU = st t.StudsPerTileV = sv or st t.Face = k t.Color3 = col or C3(255, 255, 255) t.Transparency = tr or 0 t.Parent = p end return p end
function KT.decal(p, file, f, tr, col) local d = Instance.new("Decal") d.Texture = B .. file .. ".png" d.Face = f or Enum.NormalId.Front d.Transparency = tr or 0 d.Color3 = col or C3(255, 255, 255) d.Parent = p return d end
-- meshes. KT.mesh(parent, name, cf, scale, colour) and later KT.at(piece, cf, scale)
local first = {}
function KT.mesh(par, name, cf, sc, col, mat, ex) local q = MF[name] if not first[name] then local p = A:CreateMeshPartAsync(Content.fromUri(B .. q[4] .. ".mesh"), {CollisionFidelity = Enum.CollisionFidelity.Box}) p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.Material = M.SmoothPlastic pcall(function() p.DoubleSided = true end) if q[3] == "mix" then p.TextureID = B .. MF._pre .. "mix_c.png" elseif q[3] == "sand" then p.TextureID = B .. "s12_q5_sand_c.png" end first[name] = p end
	local p = first[name]:Clone() p.Name = name p.Color = col or C3(255, 255, 255) if mat then p.Material = mat end p.Parent = par if ex then for k, v in ex do p[k] = v end end KT.at(p, cf or KT.HID, sc or 1) return p end
function KT.at(p, cf, sc) local q = MF[p.Name] local s = typeof(sc) == "Vector3" and sc or V3(1, 1, 1) * (sc or 1) p.Size = q[1] * s p.CFrame = cf * CF(q[2] * s) end
------------------------------------------------ our dog: DG.pose{root, s, t, gait = "run" | "walk" | "stand", head = {pitch, yaw, roll}, tongue, lick}
local DG = {} KT.dog = DG
function DG.build(par) local m = Instance.new("Model") m.Name = "Dog" m.Parent = par DG.M = m DG.P = {body = KT.mesh(m, "dogbody"), head = KT.mesh(m, "doghead"), tail = KT.mesh(m, "dogtail"), tongue = KT.mesh(m, "dogtongue")} for i = 1, 4 do DG.P["l" .. i] = KT.mesh(m, "dogleg") end for _, s in {1, -1} do DG.P["e" .. s] = KT.ball(m, .15, KT.HID, C3(24, 16, 14)) DG.P["g" .. s] = KT.ball(m, .05, KT.HID, C3(250, 250, 250)) end
	DG.P.collar = KT.cyl(m, .62, .24, KT.HID, C3(214, 44, 52)) DG.P.tag = KT.ball(m, .16, KT.HID, C3(250, 206, 80), M.Metal) end
function DG.hide() for _, p in DG.P do p.CFrame = KT.HID end end
function DG.pose(o) local P, s, t = DG.P, o.s or 1, o.t or 0 local g = o.gait or "stand" local root = o.root local a = t * (g == "run" and 17 or 8) local up, pt, sw = 0, 0, {0, 0, 0, 0}
	if g == "run" then up = .55 * math.abs(sin(a * .5)) pt = 9 * sin(a) sw = {52 * sin(a), 52 * sin(a + .5), -52 * sin(a + .35), -52 * sin(a + .85)} elseif g == "walk" then up = .06 * sin(a * 2) sw = {24 * sin(a), -24 * sin(a), -24 * sin(a), 24 * sin(a)} else up = .03 * sin(t * 6) end
	local b = root * CF(0, (2.28 + up) * s, 0) * ANG(rad(pt + (o.pitch or 0)), 0, 0) KT.at(P.body, b, s) for i, q in {{1, -1}, {-1, -1}, {1, 1}, {-1, 1}} do KT.at(P["l" .. i], b * CF(q[1] * .44 * s, -.30 * s, q[2] * 1.12 * s) * ANG(rad(sw[i]), 0, 0), s) end
	local h = o.head or {0, 0, 0} local hd = b * CF(0, .92 * s, -1.62 * s) * ANG(rad(h[1] - pt * .7), rad(h[2]), rad(h[3])) DG.headAt = hd DG.body = b KT.at(P.head, hd, s) for _, x in {1, -1} do local e = P["e" .. x] e.Size = V3(.30, .30, .30) * s e.CFrame = hd * CF(x * .34 * s, .50 * s, -.86 * s) local l = P["g" .. x] l.Size = V3(.09, .09, .09) * s l.CFrame = hd * CF((x * .34 + .05) * s, .56 * s, -.99 * s) end
	KT.at(P.tail, b * CF(0, .35 * s, 1.55 * s) * ANG(0, 0, rad(24 * sin(t * 15))), s) local k = o.lick or 0 KT.at(P.tongue, o.tongue == false and KT.HID or hd * CF(0, -.02 * s, (-1.12 - .3 * k) * s) * ANG(rad(-6 * sin(t * 13) - 20 * k), 0, rad(o.tongueRoll or 6)), V3(1, 1, 1 + k * .8) * s)
	P.collar.Size = V3(.26, 1.72, 1.72) * s P.collar.CFrame = b * CF(0, .62 * s, -1.45 * s) * ANG(rad(-38), 0, 0) * ANG(0, 0, rad(90)) P.tag.Size = V3(.32, .32, .32) * s P.tag.CFrame = b * CF(0, -.02 * s, -2.22 * s) return hd end
return KT
