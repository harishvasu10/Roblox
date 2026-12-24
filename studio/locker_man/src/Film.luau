-- LOCKER MAN, the film. F.at(t) builds the whole picture of second t. Clips are in Clips1, Clips2, Clips3: C[n] = {place, start, run}
-- start(st) runs once when a clip begins, run(t, u, D, st) runs for every picture (t = seconds in the clip, u = 0..1, D = length)
local RS = script.Parent local LM = require(RS:WaitForChild("LockerMan")) local ST = require(RS:WaitForChild("Stage"))
for _, n in {"LockerMan", "Hall"} do local o = workspace:FindFirstChild(n) if o then o:Destroy() end end LM.build(workspace, true) ST.hall(workspace)
for _, n in {"People", "Places", "Arms", "Moves"} do ST[n] = require(RS[n]) ST[n].init(ST) end ST.ready()
local PE, PL, AR, MV = ST.People, ST.Places, ST.Arms, ST.Moves
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos, pi, abs = math.rad, math.sin, math.cos, math.pi, math.abs
local F = setmetatable({}, {__index = ST}) local K = {} F.K = K local C = {} F.C = C K.C = C
local CUT = require(RS:WaitForChild("Cuts")) local N = #CUT - 1
local SLIDE = (RS:FindFirstChild("Aim") and require(RS.Aim) or {}).slide or {} do local lp = LM.pose LM.pose = function(r, p, ...) K.lastR, K.lastP = r, p return lp(r, p, ...) end end local HIDE = (RS:FindFirstChild("Aim") and require(RS.Aim) or {}).hide or {} local ss = PE.ss K.ss = ss K.ST, K.PE, K.PL, K.AR, K.MV, K.LM = ST, PE, PL, AR, MV, LM
for _, n in {"Hero", "HeroShow", "HeroSun", "Lily", "Max", "Teacher", "Principal"} do local m = ST.Cast:FindFirstChild(n) if m then for _, p in m:GetDescendants() do if p:IsA("BasePart") and p.Transparency < 1 and p.Size.Magnitude > .9 then p.CastShadow = true end end end end do local far = nil for _, q in ST.panes do local p = q[1].Position if math.abs(p.X) > 30 and p.X > 0 and (not far or p.Z < far[1].Position.Z) then far = q end end ST.moonPane = far or ST.panes[1] ST.moonPane[3].Image = "rbxasset://bubbleboy/lm_window_onemoon.png" end local FAR = CF(0, -500, 0) local HID = CF(0, -400, 0)
------------------------------------------------ props
local PR = Instance.new("Folder") PR.Name = "FilmProps" PR.Parent = workspace
local all = {} local function P(size, col, mat, ex) local p = Instance.new("Part") p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.TopSurface = 0 p.BottomSurface = 0 p.Size = size p.Color = col p.Material = mat or Enum.Material.SmoothPlastic p.CFrame = HID if ex then for k, v in ex do p[k] = v end end p.Parent = PR return p end
-- a thing made of several parts: K.put(thing, cframe, scale)
local function thing(l) local t = {} for i, q in l do t[i] = {P(q[1], q[3], q[4], q[5]), q[2], q[1]} end all[#all + 1] = t return t end
function K.put(t, cf, k) t.on = true for _, q in t do if type(q) == "table" then if k then q[1].Size = q[3] * k q[1].CFrame = cf * CF(q[2].Position * k) * q[2].Rotation else q[1].CFrame = cf * q[2] end end end end
local function away(t) if t.on then t.on = false for _, q in t do if type(q) == "table" then q[1].CFrame = HID end end end end
local WHT, TEAL = C3(246, 246, 244), C3(30, 150, 160)
K.shoe = thing({{V3(1.0, .22, 1.7), CF(0, .11, 0), C3(250, 250, 250)}, {V3(.92, .5, 1.0), CF(0, .45, .3), C3(214, 60, 60)}, {V3(.92, .32, .6), CF(0, .36, -.5), C3(214, 60, 60)}, {V3(.5, .08, .5), CF(0, .56, -.3) * ANG(rad(-18), 0, 0), WHT}, {V3(.7, .06, .7), CF(0, .71, .34), C3(30, 26, 30)}})
local RED = C3(220, 26, 38) local rd = RED:Lerp(C3(0, 0, 0), .28)
K.bow = thing({{V3(.62, .52, .24), CF(-.40, .02, 0) * ANG(0, 0, rad(-16)), RED}, {V3(.62, .52, .24), CF(.40, .02, 0) * ANG(0, 0, rad(16)), RED}, {V3(.20, .5, .16), CF(-.2, -.36, .02) * ANG(0, 0, rad(-24)), rd}, {V3(.20, .5, .16), CF(.2, -.36, .02) * ANG(0, 0, rad(24)), rd}, {V3(.3, .32, .32), CF(), RED:Lerp(C3(255, 255, 255), .12)}})
local GO = C3(250, 200, 70) K.medal = thing({{V3(.12, .8, .8), CF(0, .06, 0) * ANG(0, 0, rad(90)), GO, Enum.Material.Metal, {Shape = Enum.PartType.Cylinder}}, {V3(.14, .52, .52), CF(0, .065, 0) * ANG(0, 0, rad(90)), C3(255, 232, 150), Enum.Material.Metal, {Shape = Enum.PartType.Cylinder}}, {V3(.2, .05, 1.5), CF(.2, .03, 1) * ANG(0, .3, 0), C3(44, 90, 190)}, {V3(.2, .05, 1.5), CF(-.2, .035, 1) * ANG(0, -.3, 0), C3(44, 90, 190)}})
-- the torn-off number: a round plate with a 5 on both sides
K.five = thing({{V3(.12, 1.5, 1.5), CF() * ANG(0, rad(90), 0), C3(24, 26, 34), Enum.Material.Metal, {Shape = Enum.PartType.Cylinder}}, {V3(1.05, 1.15, .14), CF(), C3(24, 26, 34)}}) for _, f in {Enum.NormalId.Front, Enum.NormalId.Back} do local t = ST.label(K.five[2][1], "5", C3(255, 255, 255), f, 90) t.Parent.LightInfluence = .3 end
K.coffee = thing({{V3(.03, 2.4, 1.9), CF(0, .02, 0) * ANG(0, 0, rad(90)), C3(84, 50, 30), nil, {Shape = Enum.PartType.Cylinder, CastShadow = false}}, {V3(.035, 1.2, 1.0), CF(1.2, .022, .7) * ANG(0, 0, rad(90)), C3(84, 50, 30), nil, {Shape = Enum.PartType.Cylinder, CastShadow = false}}}) K.cup = thing({{V3(.62, .52, .52), CF(), C3(250, 250, 246), nil, {Shape = Enum.PartType.Cylinder}}})
local cupHid = false function K.cupOn(on) if on == not cupHid then return end cupHid = not on for _, q in ST.parts.Teacher do if q[1].Name == "Cup" then q[1].Transparency = on and 0 or 1 end end for _, p in ST.Cast.Teacher:GetDescendants() do if p:IsA("BasePart") and p.Name == "Cup" then p.Transparency = on and 0 or 1 end end end
K.scrape = thing({{V3(.10, .015, 6), CF(-.35, .02, 0), C3(158, 160, 172), nil, {CastShadow = false}}, {V3(.08, .015, 5.4), CF(0, .02, .2), C3(158, 160, 172), nil, {CastShadow = false}}, {V3(.10, .015, 5.8), CF(.36, .02, -.1), C3(158, 160, 172), nil, {CastShadow = false}}})
-- tears, sweat, small hearts
K.drop = {} for i = 1, 4 do K.drop[i] = thing({{V3(.12, .16, .08), CF(), C3(150, 206, 255), Enum.Material.Glass, {Shape = Enum.PartType.Ball, CastShadow = false}}}) end
K.dust1 = thing({{V3(.26, .06, .03), CF(0, 0, 0) * ANG(0, 0, .3), C3(120, 112, 104), nil, {CastShadow = false}}})
-- crumbs: dust, rust and sparks that fly and fall. K.crumbs(id, where, time since the hit, number, colour, speed, neon)
local CR = {} for i = 1, 60 do CR[i] = P(V3(.1, .1, .1), C3(120, 80, 60), nil, {CastShadow = false}) end local cn = 0
function K.crumbs(at, t, n, col, sp, up, neon, sz) if t < 0 or t > 1.6 then return end sp = sp or 3 for i = 1, n do cn += 1 local p = CR[cn] if not p then return end local a, b, c = PE.r(i, 1) * 6.283, PE.r(i, 2), PE.r(i, 3) local v = V3(cos(a) * sp * (.4 + b), (up or 3) * (.4 + c), sin(a) * sp * (.4 + b)) local q = at + V3(cos(a) * .3, 0, sin(a) * .3) + v * t - V3(0, 16 * t * t, 0) local s = (sz or .12) * (.5 + PE.r(i, 4)) * math.clamp(1.7 - t * 1.1, .05, 1) if q.Y < s / 2 + .01 then q = V3(q.X, s / 2 + .01, q.Z) end p.Material = neon and Enum.Material.Neon or Enum.Material.SmoothPlastic if neon then local w = v - V3(0, 32 * t, 0) if q.Y < .1 then w = V3(v.X, 0, v.Z) end local g = math.clamp(1 - t * 1.5, .05, 1) p.Size = V3(.028, .028, (.10 + .035 * w.Magnitude) * g) p.Color = C3(190, 62, 10) p.CFrame = t > .5 and CF(0, -400, 0) or CFrame.lookAt(q, q + w + V3(.001, 0, .001)) else p.Size = V3(s, s, s) p.Color = col p.CFrame = CF(q) * ANG(a * 3 + t * 8, b * 9, t * 6) end end end
-- chains for the props
K.ch = {} function K.chain(i, pts, k, lock) local c = K.ch[i] if not c then c = PL.chain(46, true) K.ch[i] = c end c.on = true c:set(pts, k, lock) end
------------------------------------------------ people
local EVERY = {"Hero", "Lily", "Max", "Principal", "Teacher", "Old1", "Old2", "Old3", "Old4", "Old5", "Old6"} local seen = {} local sc = {}
-- K.who(name, x, z, turn, act or turns, time, face, extra). turn 0 = looks to the camera side (-Z), 180 = to the back wall
function K.who(n, x, z, d, act, t, face, ex) local o = PL.nowO local q = type(act) == "string" and PE.AC[act](t or 0, #n * 1.7, ex) or act or {} seen[n] = true return ST.pose(n, o * CF(x, 0, z) * ANG(0, rad(d or 0), 0), q, face) end
function K.at(x, z, d) return PL.nowO * CF(x, 0, z) * ANG(0, rad(d or 0), 0) end
function K.seen(n) seen[n] = true end
local eyes = {} function K.eye(i, cf, e) local t = eyes[i] if not t then t = thing({{V3(.03, .26, .26), CF() * ANG(0, rad(90), 0), C3(255, 255, 255), Enum.Material.Neon, {Shape = Enum.PartType.Cylinder, CastShadow = false}}}) eyes[i] = t end if e > .02 then t[1][1].Size = V3(.03, .26 * e, .26 * e) K.put(t, cf) end end
function K.black(on) K.blk = on end
function K.bowOn(on) for _, p in ST.Cast.Lily:GetChildren() do if p.Name == "Bow" then p.Transparency = on and 0 or 1 end end end
function K.medalOn(on) for _, p in ST.Cast.Max:GetChildren() do if p.Name == "Medal" then p.Transparency = on and 0 or 1 end end end
function K.mix(a, b, k) return PE.mix(type(a) == "table" and a or {}, b, k) end
-- crowd: K.crowd(list of points, function(i, p) -> act, time, face, turn, extra). Default turn: to the middle of the hall
local cl = {} function K.crowd(L, f, n) table.clear(cl) for i = 1, n or #L do local p = L[i] if p then local act, t, face, turn, ex, off = f(i, p) if act then local r = turn and ANG(0, rad(turn), 0) or CFrame.lookAt(V3(p.X, 0, p.Z), V3(0, 0, 0)).Rotation local w = off and p + off or p cl[i] = {PL.nowO * CF(w.X, w.Y, w.Z) * r, act, t, face, ex} end end end local m = 0 for i in cl do m = math.max(m, i) end PE.crowd(cl) K.used = true end
-- the 300 places in the big hall: round the empty middle, away from the walls; a gap in front for hero and Lily
K.ROWS = PE.rows({x0 = -35, x1 = 35, z0 = -66, z1 = 6, dx = 3.95, dz = 2.75, near = V3(0, 0, -15), holes = {{0, 2, 17, 16.5}, {0, -17, 5.6, 3.4}, {0, 12, 60, 10}}})
------------------------------------------------ Locker Man
function K.man(name, t, x, z, d) local m = MV[name] local r, p, a = m[2](math.clamp(t, 0, m[1])) local b = CF(x or 0, 0, z or 0) * ANG(0, rad(d or 0), 0) K.manOn = true LM.pose(b * r, p) if a and a.k > .01 then for i = 1, 6 do AR.go(i, math.clamp(a.k * 1.12 - (i % 3) * .06, 0, 1), t, b * a.target, a.wrap) end K.arms = true end return p end
function K.manp(p, x, z, d) K.manOn = true LM.pose(CF(x or 0, 0, z or 0) * ANG(0, rad(d or 0), 0), p) end
function K.reach(k, t, target, wrap, n) K.arms = true for i = 1, 6 do AR.go(i, i <= (n or 6) and math.clamp(k * 1.12 - (i % 3) * .06, 0, 1) or 0, t, target, wrap) end end
function K.faceLight(b, off) local h = LM.F.head * V3(0, .8, -1.5) ST.face(h + (off or V3(-7, -4, -13)), h, C3(255, 232, 214), (b or 1.05) * (K.FL or 1.5), 34, 44) end
------------------------------------------------ camera and light
local function mixn(a, b, k) return a + (b - a) * k end
K.ez = {out = function(u) return 1 - (1 - u) ^ 2.4 end, ["in"] = function(u) return u ^ 1.9 end, lin = function(u) return u end, io = function(u) return u * u * (3 - 2 * u) end}
-- K.cam(u, {T, H, yaw, pitch}, {T, H, yaw, pitch}, ease, fov, roll0, roll1)
function K.cam(u, a, b, e, v, r0, r1) if K.flying then return end local k = K.ez[e or "out"](math.clamp(u, 0, 1)) b = b or a local T = a[1]:Lerp(b[1] or a[1], k) ST.cam(PL.nowO * T, mixn(a[2], b[2] or a[2], k), mixn(a[3] or 0, b[3] or a[3] or 0, k), mixn(a[4] or 0, b[4] or a[4] or 0, k), v or 45, mixn(r0 or 0, r1 or r0 or 0, k)) end
-- shake after a hit at time c
function K.shake(t, c, a) local d = t - c if d < 0 or d > .5 then return end local k = a * math.exp(-d * 9) ST.cf = ST.cf * CF(k * sin(d * 70), k * cos(d * 83), 0) end
-- soft lights at night: hero light from the camera side, and one wide light on the kids
function K.heroL(x, y, z, fx, fz, b, col, range) ST.heroL(V3(fx, y + 3.5, fz), V3(x, y, z), col or C3(255, 232, 210), b or .9, range or 22, 48) end
function K.crowdL(from, to, b, col) ST.fill(from, to, col or C3(150, 172, 236), b or 1.4, 60, 110) end
K.CASTCOL = C3(255, 232, 210)
------------------------------------------------ one picture
local cur, st = nil, nil
local function begin(k) if cur and C[cur] and C[cur][4] then C[cur][4]() end local c = C[k] if PL.now ~= c[1] then PL.go(c[1]) K.fresh = true else PL.LT[c[1]]() end
	LM.rest = k >= 82 and (k <= 100 and 4 or k <= 105 and 0 or k <= 127 and 4 or k <= 134 and 2 or k <= 136 and 1 or 0) or nil ST.contact({}) ST.dry(true) ST.main(true) if c[1] == "hall" or c[1] == "morning" then ST.main(c[1] == "hall") K.lock((k < 66 or k > 140) and 0 or k < 71 and 61 or k < 74 and 60 or k < 87 and 9 or k < 106 and 2 or 1) else ST.main(false) end ST.sensOff = nil K.bowOn(true) K.medalOn(true) st = {} if c[2] then c[2](st, CUT[k + 1] - CUT[k]) end end
function F.at(t) K.now = t ST.lampAt(t >= 42.02 - 1e-4 and t < CUT[38] - 1e-4 and -21 or 0) local k = 1 while k < N and t >= CUT[k + 1] - 1e-4 do k += 1 end if cur ~= k then begin(k) cur = k end
	K.used, K.manOn, K.arms, K.blk = false, false, false, false table.clear(seen) for _, a in all do a.on2 = a.on a.on = false end for _, c in K.ch do c.on = false end cn = 0
	local D = CUT[k + 1] - CUT[k] local x = t - CUT[k] K.flying = K.flyAt and K.flyAt(k, t) or false C[k][3](x, x / D, D, st)
	for _, a in all do if a.on2 and not a.on then a.on = true away(a) end end for _, c in K.ch do if not c.on then c:set({V3(0, -400, 0), V3(0, -401, 0)}, 0) end end for i = cn + 1, #CR do CR[i].CFrame = HID end
	for _, n in EVERY do if not seen[n] and (sc[n] ~= false or ST.Cast[n]:FindFirstChildWhichIsA("BasePart", true).Position.Y > -60) then ST.hide(n) sc[n] = false elseif seen[n] then sc[n] = true end end if not K.used then PE.crowd({}) end if not K.manOn then LM.pose(FAR, LM.POSES.stand) end if not K.arms then AR.hide() end K.endFingers() PL.quiet() if not K.cupOut then K.cupOn(true) end K.cupOut = nil do local out = t >= CUT[12] - .001 and t < CUT[15] - .001 if not K.bigDesk then local m = workspace:FindFirstChild("Place_class") if m then K.bigDesk = {} for _, p in m:GetDescendants() do if p:IsA("BasePart") then local q = p.Position - V3(400, 0, 0) if q.X > 2.6 and q.X < 12.4 and q.Y > .1 and q.Y < 7 and q.Z > 12.2 and q.Z < 17.2 and math.max(p.Size.X, p.Size.Y, p.Size.Z) < 9.6 then K.bigDesk[p] = p.CFrame end end end end end if K.bigDesk and K.deskOut ~= out then K.deskOut = out for p, c in K.bigDesk do p.CFrame = out and c + V3(0, -400, 0) or c end end end local up = not K.noaim and K.manOn and SLIDE[math.floor(t * 30 + .01)] if up and K.lastR then LM.pose(K.lastR + V3(0, up, 0), K.lastP) end if not K.noaim and HIDE[math.floor(t * 30 + .01)] then LM.pose(FAR, LM.POSES.stand) if K.arms then AR.hide() end end game:GetService("Lighting").Grade.Brightness = K.blk and (type(K.blk) == "number" and K.blk or -1) or 0 F.cf = ST.cf return k end
F.cut = CUT F.S = ST.S F.ST = ST
for _, n in {"Clips1", "Clips2", "Clips3", "Flights", "Takes"} do local m = RS:FindFirstChild(n) if m then require(m)(K) end end
return F
