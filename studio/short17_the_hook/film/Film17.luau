-- "The Hook" (Short 17), acting and cameras of all shots. return function(D, ST, DT) -> F. F.at(f) builds picture f (30 a second).
-- Studs, 1 H = 5.6 = our boy. Camera at -Z looks to +Z: LEFT of the picture = +X. yaw 0 looks to the camera (-Z), yaw 90 looks to the right of the picture (-X), -90 to the left (+X), 180 away.
-- SHIP: back rail z 0, bow +Z, deck y 0, +X = left when seen from behind. 1 H = 5.6 studs = our boy. Giant behind the ship at -Z, looks to +Z.
-- D = driver (Drive15): scene, act, rc, prop, stream, flush. Only the driver knows our real figures.
return function(D, ST, DT)
	local F = {S = {}, warn = {}} local S = F.S
	local V3, CF, ANG = Vector3.new, CFrame.new, CFrame.Angles local rad, deg, sin, cos, pi, clamp, abs, tan = math.rad, math.deg, math.sin, math.cos, math.pi, math.clamp, math.abs, math.tan
	local M = D.MAP
	-- ---- numbers
	local function ss(x, a, b) local k = clamp((x - a) / (b - a), 0, 1) return k * k * (3 - 2 * k) end
	local function lin(x, a, b) return clamp((x - a) / (b - a), 0, 1) end
	local function lerp(a, b, k) return a + (b - a) * k end
	local function out(x, a, b, n) return 1 - (1 - lin(x, a, b)) ^ (n or 2.4) end
	local function bump(x, a, b) return sin(pi * lin(x, a, b)) end
	local function pop(x, a, d) local k = lin(x, a, a + d) return k >= 1 and 1 or 1 - (1 - k) ^ 2 * cos(k * 5) end -- fast, swings a little past
	local function r(i, k) local v = sin(i * 12.9898 + (k or 0) * 78.233) * 43758.5453 return v - math.floor(v) end
	local function P(f, L) if f <= L[1][1] then return L[1][2] end for i = 1, #L - 1 do if f <= L[i + 1][1] then return lerp(L[i][2], L[i + 1][2], ss(f, L[i][1], L[i + 1][1])) end end return L[#L][2] end
	local function c(n, dt) return DT.clip[n][1] + (dt or 0) * 30 end -- first picture of clip n, dt seconds later
	F.ss, F.lin, F.lerp, F.c = ss, lin, lerp, c
	-- ---- people. q: Torso Head RA LA RL LL = {x, y, z} degrees (arm/leg x + = forward/up), off, R / L = {at = wrist point in the world, f = finger direction, t = thumb side, k = "flat" | "fist"}
	local SC = D.SCALE
	local function yawCF(x, y, z, w) return CF(x, y, z) * ANG(0, rad(w or 0), 0) end
	local SNAP = {[43] = 1, [44] = 1, [48] = 1, [49] = 1, [51] = 1, [56] = 1, [57] = 1, [66] = 1, [67] = 1} -- people stand / sit right on the deck
	local function A(name, x, y, z, w, q, face, o) local root = yawCF(x, y, z, w) q = q or {} o = o or {} if SNAP[F.shot] and name:match("^[MH]") and not o.fly then o.snap = o.snap or (name == "Mayor" and .02 or .1) end D.act(name, root, q, face, o) return root end
	local function run(t, k, lean) k = k or 1 local s = sin(t) return {Torso = {-(lean or 12), 0, 0}, Head = {(lean or 12) * .7, 0, 0}, RL = {48 * k * s, 0, 0}, LL = {-48 * k * s, 0, 0}, RA = {-52 * k * s + 8, 0, 6}, LA = {52 * k * s + 8, 0, -6}, off = V3(0, .16 * abs(cos(t)) * k, 0)} end
	local function walk(t, k) k = k or 1 local s = sin(t) return {RL = {26 * k * s, 0, 0}, LL = {-26 * k * s, 0, 0}, RA = {-22 * k * s, 0, 4}, LA = {22 * k * s, 0, -4}, off = V3(0, .05 * abs(cos(t)), 0)} end
	local function idle(f, i) local a = sin(f / 30 * 2.1 + (i or 0)) return {Torso = {1.2 * a, 0, 0}, Head = {-1.2 * a, 0, 0}, RA = {3, 0, 4}, LA = {3, 0, -4}} end
	local function sit(h, q) q = q or {} q.off = V3(0, h - 1.5, 0) q.RL = q.RL or {88, 0, 3} q.LL = q.LL or {88, 0, -3} return q end
	local function with(a, b) for k, v in b do a[k] = v end return a end
	local function shiver(f, k) return k * sin(f * 1.9) end
	local PANIC = {"yell", "startled", "scared", "yell", "worried", "startled"}
	-- ---- camera: play the SensBlox move, the point T lies exactly on the picture's cross (py = .5). fh = height of the whole picture in studs at T at the END of the move
	local function get(m, k, i, d) local v = m.keys[i][k] if v ~= nil then return v end v = m.base[k] if v ~= nil then return v end return d end
	local function val(m, k, u, d) local K = m.keys local n = #K if u <= K[1].u then return get(m, k, 1, d) end if u >= K[n].u then return get(m, k, n, d) end local i = 1 while u > K[i + 1].u do i += 1 end
		local function sl(a) return (get(m, k, a + 1, d) - get(m, k, a, d)) / (K[a + 1].u - K[a].u) end local function tg(q) if q == 1 then return sl(1) elseif q == n then return sl(n - 1) end local a, b = sl(q - 1), sl(q) if a * b <= 0 then return 0 end return 2 * a * b / (a + b) end
		local h = K[i + 1].u - K[i].u local x = (u - K[i].u) / h local x2, x3 = x * x, x * x * x return get(m, k, i, d) * (2 * x3 - 3 * x2 + 1) + tg(i) * h * (x3 - 2 * x2 + x) + get(m, k, i + 1, d) * (3 * x2 - 2 * x3) + tg(i + 1) * h * (x3 - x2) end
	-- o: yaw (side the camera stands on, 0 = -Z), azk (how much of the turn), az, el (added), max (widest fh as a multiple of the end), px, py, fov, floor, roll
	function F.bdir(x) return x < 0 and -1 or 1 end
	local BOOST = {} F.BOOST = BOOST F.FIX = {} F.TURN = {}
	-- big swing round the subject, quick first, then a slow drift; ends on the old last view. [shot] = {degrees, height degrees}
	local SW = {[2] = {10, 3}, [3] = {14, 2}, [5] = {-14, 3}, [7] = {-16, 4}, [8] = {28, 4}, [10] = {28, 4}, [12] = {-30, 4}, [14] = {-34, 4}, [16] = {24, 4}, [22] = {15, 4}, [24] = {-34, 5}, [25] = {-18, 3}, [26] = {28, 4}, [27] = {32, 5}, [28] = {26, 4}, [29] = {30, 5}, [30] = {20, 4}, [31] = {-28, 5}, [33] = {9, 3}, [34] = {24, 4}, [38] = {-24, 5}, [39] = {22, 4}, [40] = {26, 4}, [44] = {22, 4}, [45] = {10, 4}, [47] = {26, 4}, [49] = {9, 3}, [51] = {13, 4}, [53] = {26, 4}, [54] = {30, 5}, [55] = {30, 4}, [56] = {14, 4}, [60] = {26, 5}, [61] = {24, 4}, [66] = {22, 4}, [70] = {6, 2}, [71] = {10, 3}, [73] = {14, 5}, [75] = {-26, 4}, [76] = {30, 5}, [78] = {22, 4}, [80] = {28, 4}, [81] = {24, 4}, [82] = {32, 4}, [83] = {30, 5}, [84] = {24, 4}, [85] = {9, 3}} F.SW = SW
	local function swing(C, T) local w = not D.over and SW[F.shot] if not w then return C end local k = (1 - math.clamp(F.u or 0, 0, 1)) k = .8 * k * k + .2 * k local v = C - T local r = v.Magnitude local h = math.sqrt(v.X * v.X + v.Z * v.Z) local az = math.atan2(v.X, v.Z) - rad(w[1]) * k local el = math.min(math.atan2(v.Y, h) + rad(w[2]) * k, 1.4) return T + V3(sin(az) * cos(el), sin(el), cos(az) * cos(el)) * r end
	local function cam(move, u, T, fh, o) o = o or {} local bk = o.boost or (not D.over and BOOST[F.shot]) or 0 local TN = F.TURN[F.shot] or {} local FX = not D.over and F.FIX[F.shot] or {0, 1, 1, 0} fh = fh * FX[2] local dur0, u0 = F.dur or 2, u local m = DT.moves[move] if o.short ~= false and m.short and (o.dur or 9) < m.dur[2] then u = m.short[1] + (m.short[2] - m.short[1]) * u end
		local s1 = val(m, "size", (m.short and o.dur and o.dur < m.dur[2]) and m.short[2] or 1, .6) local h = math.min(fh * s1 / val(m, "size", u, .6), fh * (o.max or 1.7)) local fov = o.fov or math.max(m.base.fov or 40, 38) h = h * (1 + bk * math.min(.3, .16 * dur0) * (1 - u0)) local d = h / (2 * tan(rad(fov) / 2))
		local g = o.mirror and -1 or 1 local az = val(m, "az", u, 0) if abs(o.yaw0 or 0) > 0 then az = az - o.yaw0 end local ue = u0 + .06 * math.sin(2 * pi * u0) * -1 local a = rad((o.yaw or 0) + g * az * (o.azk or 1) * (TN[1] and 1 - bk or 1) + (o.az or 0) + FX[1] + FX[3] * bk * (TN[1] or g * F.bdir(val(m, "az", 1, 0) - val(m, "az", 0, 0))) * (ue - (TN[2] or .5)) * (TN[3] or 1) * math.min(34, 17 * dur0)) local el = rad(o.elev or (val(m, "el", u, 4) * (o.elk or 1) + (o.el or 0) + FX[4]))
		local C = T + V3(-sin(a) * cos(el), sin(el), -cos(a) * cos(el)) * d if C.Y < (o.floor or .5) then C = V3(C.X, o.floor or .5, C.Z) end
		C = swing(C, T) ST.aimAt(C, T, 1080 * (o.px or .5), 1920 * (o.py or .5), fov, o.roll or g * val(m, "roll", u, 0) * .6) F.T = T return C end F.cam = cam
	-- look = plain framed picture for places where the subject changes: from C to the point T on the cross
	local function look(C, T, fov, px, py) ST.aimAt(C, T, 1080 * (px or .5), 1920 * (py or .5), fov or 40, 0) F.T = T end
	-- ---- camera on a smooth path: keys {time 0..1, camera, point, fov}. Speed never jumps.
	local function herm(L, u, g) local n = #L if u <= L[1][1] then return g(L[1]) end if u >= L[n][1] then return g(L[n]) end local i = 1 while u > L[i + 1][1] do i += 1 end local function sl(a) return (g(L[a + 1]) - g(L[a])) / (L[a + 1][1] - L[a][1]) end local function tg(q) if q == 1 then return sl(1) * .6 elseif q == n then return sl(n - 1) * .25 end return (sl(q - 1) + sl(q)) * .5 end local h = L[i + 1][1] - L[i][1] local x = (u - L[i][1]) / h local x2, x3 = x * x, x * x * x return g(L[i]) * (2 * x3 - 3 * x2 + 1) + tg(i) * h * (x3 - 2 * x2 + x) + g(L[i + 1]) * (3 * x2 - 2 * x3) + tg(i + 1) * h * (x3 - x2) end
	local function path(u, L, o) o = o or {} local C, T, v = herm(L, u, function(k) return k[2] end), herm(L, u, function(k) return k[3] end), herm(L, u, function(k) return k[4] or 42 end) C = swing(C, T) ST.aimAt(C, T, 1080 * (o.px or .5), 1920 * (o.py or .5), v, o.roll or 0) F.T = T return C end F.path = path
	-- ---- the giant. o: at = middle of his head, yaw, head = {x, y, z} degrees, m = mouth 0..1, kind, shut, L / R = {at = wrist, r = {x, y, z} turn, c = fingers -1 flat .. 0 .. 1 fist}. L = the hand on -X when he looks to +Z
	local function G(o) D.giant(o) return o end
	-- a hand that holds somebody: thumb side up, fist; returns the place where the person sticks out
	local GS = 44.8 F.GS = GS
	local E = {path = path, G = G, GS = GS, D = D, ST = ST, M = M, S = S, F = F, V3 = V3, CF = CF, ANG = ANG, ss = ss, lin = lin, lerp = lerp, out = out, bump = bump, pop = pop, r = r, P = P, c = c, A = A, run = run, walk = walk, idle = idle, sit = sit, with = with, shiver = shiver, cam = cam, look = look, yawCF = yawCF, PANIC = PANIC, SC = SC}
	F.E = E
	function F.at(f, over) local n for i, q in DT.shots do if f >= q[1] and f < q[2] then n = i break end end n = n or #DT.shots local a, b = DT.shots[n][1], DT.shots[n][2] F.shot = n F.dur = (b - a) / 30 F.u = (f - a) / (b - a) D.begin(f, n) if E.begin then E.begin() end local fn = (over and S[over]) or S[n] fn(f, (f - a) / (b - a), a, b) if E.finish then E.finish(f) end D.done(f, n) return n end
	return F
end
