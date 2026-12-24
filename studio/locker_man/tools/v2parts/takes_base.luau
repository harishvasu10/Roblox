-- TAKES for the rest of the film (24 Dec 2026). The action of every clip stays as in Clips1-3; this file joins the clips of a take:
-- one camera flies through, bodies flow from one clip into the next, nobody vanishes at a cut and the light stays the same.
-- take{first, last, keys, options}. Keys as in Flights. Options: n = part of the 300 that is still there, lone = no crowd, man = pose while a clip shows no monster (false = none),
-- hero / lily = {x, z, turn} fixed place for the whole take, nohero, nolily, own = {clip = true} (keeps its own light), light = f(T), act = f(T, i, p) for the crowd, gapk = blend time
return function(K)
local C, ST, PE, PL, AR, MV, LM, TK = K.C, K.ST, K.PE, K.PL, K.AR, K.MV, K.LM, K.TK local AC, P, with = PE.AC, LM.POSES, LM.with
local V3, CF, ANG, C3 = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB local rad, sin, cos, pi, clamp = math.rad, math.sin, math.cos, math.pi, math.clamp
local ss, HX, LX, HZ = K.ss, K.HX, K.LX, K.HZ local CUT = require(script.Parent.Cuts) local L = game:GetService("Lighting")
local function none() end
local PEOPLE = {Hero = true, Lily = true, Max = true, Principal = true, Teacher = true}
-- the real functions, and stand-ins that only write down who is where
local real = {pose = ST.pose, crowd = PE.crowd, lm = LM.pose, hall = K.hall300, kc = K.crowd, touch = K.touch, put = K.put, crumbs = K.crumbs, shake = K.shake, locker = ST.locker, arm = AR.go}
local rec, T0, dead, searching = nil, nil, false, false
-- places outside the hall have their own origin: everything that is written down is a finished CFrame, so it can be mixed as it is
ST.pose = function(n, root, q, f) if not rec or not PEOPLE[n] then return real.pose(n, root, q, f) end
	local fx = T0.o[string.lower(n)] if fx then local base = PL.nowO * CF(fx[1], 0, fx[2]) * (fx[3] and ANG(0, rad(fx[3]), 0) or root.Rotation) root = base end
	rec.who[n] = {root, q or {}, f} local b = not dead and rec.from and rec.from.who[n] if b and rec.k < 1 then local a = b[1] if (a.Position - root.Position).Magnitude < 9 then root = a:Lerp(root, rec.k) q = PE.mix(b[2], q or {}, rec.k) end end rec.shown[n] = true return real.pose(n, root, q, f) end
PE.crowd = function(l) if not rec then return real.crowd(l) end for i, q in l do rec.kids[i] = {q[1], q[2], q[3], q[4], q[5]} end return 0 end
LM.pose = function(root, p) local ht = rec and T0 and T0.o.headTurn if type(ht) == "function" then ht = ht(K.now) end if ht and not searching and root.Position.Y > -100 then p = with(p, {head = {(p.head[1] or 0) + (ht[2] or 0), (p.head[2] or 0) + ht[1], (p.head[3] or 0) + (ht[3] or 0)}}) end if rec and root.Position.Y > -100 then if searching then return real.lm(root, p) end rec.man = {root, p} local b = not dead and rec.from and rec.from.man if b and rec.k < 1 then return real.lm(b[1]:Lerp(root, rec.k), table.clone(LM.mix(b[2], p, rec.k))) end end return real.lm(root, p) end
K.touch = function(...) searching = true local g = real.touch(...) searching = false return g end
AR.go = function(i, k, ...) if rec and not dead and rec.k < 1 then local a = rec.from and rec.from.arm[i] or 0 k = a + (k - a) * rec.k end if rec then rec.arm[i] = k end return real.arm(i, k, ...) end
local LIGHTS = {"key", "fill", "up", "rim", "heroL", "face", "main"} local lit = {} for _, n in LIGHTS do lit[n] = ST[n] end
local lampOff = {} for _, n in LIGHTS do lampOff[lit[n]] = true end
local function hush(b) for _, n in LIGHTS do ST[n] = b and none or lit[n] end end
local offReal = ST.off ST.off = function(f) if f == none or type(f) ~= "function" and f == nil then return end return offReal(f) end
local function act(q, i) return type(q[2]) == "string" and AC[q[2]](q[3] or 0, i, q[5]) or q[2] end
local function fresh(from, k) return {who = {}, kids = {}, shown = {}, arm = {}, from = from, k = k or 1} end
-- the crowd of a take keeps its members; what one clip leaves out is filled with the crowd act of the take
local function filled(f, st, T) return function(i, p) if T0.o.skip and T0.o.skip(p) then return nil end if T0.o.n and PE.r(i, 21) > T0.o.n then return nil end local a, b, c, d, e = nil if f then a, b, c, d, e = f(i, p) end if not a then a, b, c, d = T0.o.act(T, i, p) end if T0.o.calm and (p - ST.cf.Position).Magnitude < T0.o.calm then a, b, d, e = {Torso = {0, 3 * sin(T * 2 + i), 0}, Head = {2, 10 * sin(T * 1.3 + i * 2), 0}, RA = {6, 0, 3}, LA = {6, 0, -3}}, T, nil, nil end return a, b, c, T0.o.face or d, e end end
local OLD = {}
local function silent(n, u) -- who is where at moment u of clip n, without showing it
	local keep, cf = rec, ST.cf dead = true rec = fresh() K.put, K.crumbs, K.shake, ST.locker = none, none, none, none hush(true)
	local D = CUT[n + 1] - CUT[n] local ok, e = pcall(OLD[n], D * u, u, D, {}) searching = false local r = rec rec = keep dead = false ST.cf = cf K.put, K.crumbs, K.shake, ST.locker = real.put, real.crumbs, real.shake, real.locker hush(false) if not ok then error(e) end return r end
local function merge(a, b, over) for _, w in {"who", "kids"} do for k, v in b[w] do if over or a[w][k] == nil then a[w][k] = v end end end if b.man and (over or not a.man) then a.man = b.man end if over then a.arm = b.arm end return a end
local function default(T, i, p) return "scared", T, i % 3 == 0 and "startled" or "scared" end
function K.take(a, b, keys, o) o = o or {} o.act = o.act or default local f = {a, b, keys} for k, v in o do f[k] = v end f.o = o f.nohang = o.nohang ~= false TK[#TK + 1] = f if #TK == 1 then error("order") end
	local place = C[a][1] local hall = place == "hall" o.lone = o.lone or not hall
	for n = a, b do OLD[n] = OLD[n] or C[n][3] local s0, stop = C[n][2], C[n][4]
		C[n] = {C[n][1], function(st, D) local own = o.own and (o.own == true or o.own[n]) T0 = f if not own then hush(true) end local ok, e = pcall(s0 or none, st, D) hush(false) if not ok then error(e) end
			if not own and hall then lit.main(o.lamp ~= false, o.lamp or 1.5) K.kidsLight(o.kids or 1.5) end if o.start then o.start(n) end
			-- before: everybody at the end of the clip before. after: who comes later is already there now
			local from = fresh() for m = a, n - 1 do merge(from, silent(m, 1), true) end st.from = from local later = fresh() for m = n, b do merge(later, silent(m, 0), false) end st.later = later T0 = nil end,
		function(t, u, D, st) local T = t + CUT[n] T0 = f local first = n == a rec = fresh(st.from, first and 1 or ss(0, o.gap or .34, t)) local own = o.own and (o.own == true or o.own[n])
			local cf = ST.cf if not own then hush(true) if hall then ST.face = lit.face end end
			K.hall300 = function(_, fn) if o.lone then return end K.takeCrowd(n, filled(fn, st, T)) rec.crowded = true end K.crowd = function(L0, fn, ...) if hall and L0 == K.R300 then if o.lone then return end K.takeCrowd(n, filled(fn, st, T)) rec.crowded = true else real.kc(L0, fn, ...) end end
			local ok, e = pcall(OLD[n], t, u, D, st) K.hall300, K.crowd = real.hall, real.kc hush(false) searching = false if not ok then rec = nil T0 = nil error(e) end
			-- the ones this clip does not show
			local want = {} for w, q in st.later.who do want[w] = q end for w, q in st.from.who do want[w] = q end
			for w, q in want do if not rec.shown[w] and not (o.gone and o.gone(w, T)) then K.seen(w) ST.pose(w, q[1], PE.mix(q[2], AC.idle(T, #w), .25), q[3]) end end
			if hall and not o.nohero and not rec.shown.Hero then K.hero(AC.worried(T, 1), T, "worried") end if hall and not o.nolily and not rec.shown.Lily then K.lily("scared", T, "scared") end
			if not rec.man and o.man ~= false and hall then local m = st.from.man or st.later.man or {CF(), P.stand} local p = with(o.man or m[2], {t = T, swing = 1.2}) K.manOn = true LM.pose(o.man and CF() or m[1], p) end
			if hall and not o.lone and not rec.crowded then K.takeCrowd(n, filled(nil, st, T)) end
			if not hall and not o.pop then for i, q in st.from.kids do if not rec.kids[i] then rec.kids[i] = q end end for i, q in st.later.kids do if not rec.kids[i] then rec.kids[i] = q end end end
			-- flow of the kids from the clip before
			if rec.k < 1 and not o.noflow then for i, q in rec.kids do local b0 = st.from.kids[i] if b0 then local d = (b0[1].Position - q[1].Position).Magnitude if d < 7 then q[2] = PE.mix(act(b0, i), act(q, i), rec.k) q[1] = b0[1]:Lerp(q[1], rec.k) q[5] = nil end end end end
			local kids = rec.kids local man = rec.man rec = nil T0 = nil real.crowd(kids) K.used = true ST.cf = cf if n and o.shake ~= false then K.reshake(n, t, u, D) end
			if not own and hall then local h = o.focus or V3(-.3, 3.6, HZ) lit.heroL(h + (o.from or V3(-5, 5, -11)), h, C3(255, 232, 210), o.hb or .75, o.hr or 24, 56) if man and man[1].Position.Y > -50 then K.faceLight(o.fb or 1.0, o.fo) if o.lamp ~= false then local hd = LM.F.head.Position local at = cf.Position:Lerp(hd, .35) + V3(0, 3, 0) lit.key(at, hd - V3(0, 4, 0), C3(236, 228, 230), o.kb or 1.15, 60, 62) end end end if o.light then o.light(T, n, t, u) end if o.run then o.run(T, n, t, u, D) end end, stop} end end
-- small knocks of the camera stay, a third as strong, because the camera is wide
function K.reshake(n, t, u, D) local s = K.SH and K.SH[n] if not s then return end for _, q in s do real.shake(t, q[1] * D, q[2]) end end
K.offReal = offReal
end
