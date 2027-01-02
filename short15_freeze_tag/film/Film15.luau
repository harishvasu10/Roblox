-- "Freeze Tag" (Short 15), acting and cameras of all shots. return function(D, ST, DT) -> F. F.at(f) builds picture f (30 a second).
-- Studs, 1 H = 5.6 = our boy. Camera at -Z looks to +Z: LEFT of the picture = +X. yaw 0 looks to the camera (-Z), yaw 90 looks to the right of the picture (-X), -90 to the left (+X), 180 away.
-- STREET: +Z = north (clock tower), +X = west (bakery, barber, our house), -X = east (supermarket, sunrise). ROOMS: own coordinates, floor y = 0, plans in ROOMS15.txt.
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
	local function A(name, x, y, z, w, q, face, o) local root = yawCF(x, y, z, w) q = q or {} D.act(name, root, q, face, o or {}) return root end
	local function run(t, k, lean) k = k or 1 local s = sin(t) return {Torso = {-(lean or 12), 0, 0}, Head = {(lean or 12) * .7, 0, 0}, RL = {48 * k * s, 0, 0}, LL = {-48 * k * s, 0, 0}, RA = {-52 * k * s + 8, 0, 6}, LA = {52 * k * s + 8, 0, -6}, off = V3(0, .16 * abs(cos(t)) * k, 0)} end
	local function walk(t, k) k = k or 1 local s = sin(t) return {RL = {26 * k * s, 0, 0}, LL = {-26 * k * s, 0, 0}, RA = {-22 * k * s, 0, 4}, LA = {22 * k * s, 0, -4}, off = V3(0, .05 * abs(cos(t)), 0)} end
	local function idle(f, i) local a = sin(f / 30 * 2.1 + (i or 0)) return {Torso = {1.2 * a, 0, 0}, Head = {-1.2 * a, 0, 0}, RA = {3, 0, 4}, LA = {3, 0, -4}} end
	local function sit(h, q) q = q or {} q.off = V3(0, h - 1.5, 0) q.RL = q.RL or {88, 0, 3} q.LL = q.LL or {88, 0, -3} return q end
	local function with(a, b) for k, v in b do a[k] = v end return a end
	local function shiver(f, k) return k * sin(f * 1.9) end
	local PANIC = {"yell", "startled", "scared", "yell", "worried", "startled"}
	-- Rattlecoat. o: x y z yaw | fold 0..1 (folds down joint by joint, 11.2 to 6.6 studs) | lean, side | head = {x, y, z} | R, L = {at = palm point, f = fingers, k = "open" "point" "hold" "fist"} | coat 0..1 open | door 0..1 open | heat 0..1 | eyes 0 blue .. 1 orange | steam 0..1 | teeth 0..1 | smile 0..1 | sunk 0..1 | walk = phase, stride
	local function RC(f, o) local root = yawCF(o.x or 0, o.y or 0, o.z or 0, o.yaw) o.root = root o.t = f / 30 o.eyes = o.eyes or o.heat or 0 o.heat = o.heat or 0 D.rc(o) return root end
	-- ---- camera: play the SensBlox move, the point T lies exactly on the picture's cross (py = .5). fh = height of the whole picture in studs at T at the END of the move
	local function get(m, k, i, d) local v = m.keys[i][k] if v ~= nil then return v end v = m.base[k] if v ~= nil then return v end return d end
	local function val(m, k, u, d) local K = m.keys local n = #K if u <= K[1].u then return get(m, k, 1, d) end if u >= K[n].u then return get(m, k, n, d) end local i = 1 while u > K[i + 1].u do i += 1 end
		local function sl(a) return (get(m, k, a + 1, d) - get(m, k, a, d)) / (K[a + 1].u - K[a].u) end local function tg(q) if q == 1 then return sl(1) elseif q == n then return sl(n - 1) end local a, b = sl(q - 1), sl(q) if a * b <= 0 then return 0 end return 2 * a * b / (a + b) end
		local h = K[i + 1].u - K[i].u local x = (u - K[i].u) / h local x2, x3 = x * x, x * x * x return get(m, k, i, d) * (2 * x3 - 3 * x2 + 1) + tg(i) * h * (x3 - 2 * x2 + x) + get(m, k, i + 1, d) * (3 * x2 - 2 * x3) + tg(i + 1) * h * (x3 - x2) end
	-- o: yaw (side the camera stands on, 0 = -Z), azk (how much of the turn), az, el (added), max (widest fh as a multiple of the end), px, py, fov, floor, roll
	function F.bdir(x) return x < 0 and -1 or 1 end
	-- BOOST: shots whose camera was too quiet (the owner 31 Dec 07:05 IST: the moves must be seen): extra turn + push in, the target stays on the cross
	local BOOST = {[1] = 0.49, [2] = 1, [3] = 1, [4] = 0.33, [7] = 0.12, [8] = 1, [9] = 0.2, [11] = 0.07, [12] = 1, [13] = 0.77, [17] = 0.62, [18] = 0.43, [19] = 0.09, [21] = 0.77, [22] = 0.55, [23] = 1, [24] = 0.94, [25] = 0.3, [26] = 0.56, [28] = 1, [29] = 0.26, [30] = 0.77, [31] = 0.58, [32] = 0.75, [33] = 0.35, [35] = 1, [36] = 0.82, [37] = 1, [39] = 0.86, [40] = 0.97, [41] = 1, [42] = 0.88, [43] = 1, [44] = 0.4, [45] = 1, [47] = 0.95, [48] = 1, [53] = 0.88, [55] = 0.4, [57] = 0.24, [58] = 0.99, [59] = 0.52, [60] = 0.57, [61] = 1, [63] = 0.78, [64] = 0.27, [66] = 0.98, [69] = 1, [70] = 0.99, [71] = 1, [72] = 1, [73] = 0.64, [76] = 1, [77] = 0.65, [80] = 0.52, [81] = 0.4, [82] = 0.85, [83] = 0.61, [84] = 1, [85] = 0.96} F.BOOST = BOOST F.FIX = {[80] = {0, 1.14, 0.6, 0}, [7] = {0, 1.12, 1, 0}, [63] = {0, 1.42, 1, 0}, [82] = {0, 1.17, 0.4, 0}, [85] = {0, 1.08, 1, 0}, [2] = {0, 1.16, 0.5, 0}, [3] = {6, 1, 1, 0}, [28] = {0, 1.08, 0.5, 0}, [30] = {0, 1.5, 0.5, 0}, [31] = {0, 1.5, 1, 0}, [32] = {16, 1.65, 1, 0}, [33] = {0, 1.25, -1, 0}, [36] = {0, 1.25, -0.6, 0}, [40] = {12, 1, -0.6, 0}, [43] = {0, 1, -0.6, 0}, [44] = {8, 1.25, 1, 0}, [47] = {16, 1.08, -1, 0}, [48] = {8, 1.16, 0.5, 0}, [64] = {0, 1.15, -1, 0}, [68] = {-18, 1.2, 1, 0}, [70] = {0, 1.5, 0.5, 0}, [71] = {0, 1.35, 0.5, 0}, [72] = {0, 1.25, 0.5, 0}, [73] = {0, 1.21, 1, 0}, [35] = {0, 1.5, 0.5, 0}, [74] = {0, 1.438, 1, 0}, [37] = {0, 1.16, -0.6, 0}, [45] = {8, 1.08, -0.6, 0}, [13] = {0, 1.46, 1, 0}, [14] = {0, 1.3, 1, 0}, [17] = {0, 1.1, 1, 0}, [18] = {0, 1.45, 1, 0}, [19] = {0, 1.4, 1, 0}, [12] = {0, 1.1, 1, 0}, [60] = {0, 1.12, 1, 0}, [61] = {0, 1.08, 1, 0}, [62] = {0, 1.1, 1, 0}, [66] = {0, 1, 1, 0}, [67] = {0, 1, 1, 0}, [78] = {0, 1.06, 1, 0}, [27] = {0, 1, 1, 0}} F.TURN = {[1] = {1, 0, .7}, [2] = {1, 0.25, 0.75}, [3] = {1, 0.5, 1}, [4] = {1, 0.5, 1}, [7] = {1, 0.5, 1}, [8] = {1, 0.5, 1}, [9] = {1, 0.5, 1}, [11] = {1, 0.5, 1}, [12] = {1, 0.5, 1}, [13] = {1, 0.5, 1}, [17] = {1, 0.5, 1}, [18] = {1, 0.5, 1}, [19] = {1, 0.5, 1}, [21] = {1, 0.5, 1}, [22] = {1, 0.5, 1}, [23] = {1, 0.5, 1}, [24] = {1, 0.5, 1}, [25] = {1, 0.5, 1}, [26] = {1, 0.5, 1}, [28] = {1, 0.25, 1}, [29] = {1, 0.5, 1}, [30] = {-1, 0, 1}, [31] = {1, 0.5, 1}, [32] = {-1, 0.5, 1}, [33] = {1, 0.5, 1}, [35] = {-1, 0.5, 1}, [36] = {1, 0.5, 1}, [37] = {-1, 0.5, 1}, [39] = {1, 0.5, 1}, [40] = {1, 0.5, 1}, [41] = {1, 0.5, 1}, [42] = {1, 0.5, 1}, [43] = {-1, 0.25, 1}, [44] = {1, 0.5, 1}, [45] = {-1, 0.5, 0.75}, [47] = {-1, 0.5, 1}, [48] = {1, 0, 0.75}, [53] = {-1, 0.5, 1}, [55] = {1, 0.5, 1}, [57] = {1, 0.5, 1}, [58] = {1, 0.5, 1}, [59] = {1, 0.5, 1}, [60] = {1, 0.5, 1}, [61] = {-1, 0.5, 1}, [63] = {1, 0.5, 1}, [64] = {1, 0.5, 1}, [66] = {1, 0.75, 0.75}, [69] = {1, 1, 0.5}, [70] = {1, 0.5, 1}, [71] = {1, 0.5, 1}, [72] = {1, 0.5, 0.75}, [73] = {1, 0.5, 1}, [76] = {-1, 0.5, 1}, [77] = {1, 1, 1}, [80] = {-1, 0.5, 1}, [81] = {1, 0.5, 1}, [82] = {-1, 0, 1}, [83] = {1, 0.5, 1}, [84] = {1, 0.5, 1}, [85] = {1, 0.5, 1}}
	local function cam(move, u, T, fh, o) o = o or {} local bk = o.boost or (not D.over and BOOST[F.shot]) or 0 local TN = F.TURN[F.shot] or {} local FX = not D.over and F.FIX[F.shot] or {0, 1, 1, 0} fh = fh * FX[2] local dur0, u0 = F.dur or 2, u local m = DT.moves[move] if o.short ~= false and m.short and (o.dur or 9) < m.dur[2] then u = m.short[1] + (m.short[2] - m.short[1]) * u end
		local s1 = val(m, "size", (m.short and o.dur and o.dur < m.dur[2]) and m.short[2] or 1, .6) local h = math.min(fh * s1 / val(m, "size", u, .6), fh * (o.max or 1.7)) local fov = o.fov or math.max(m.base.fov or 40, 38) h = h * (1 + bk * math.min(.3, .16 * dur0) * (1 - u0)) local d = h / (2 * tan(rad(fov) / 2))
		local g = o.mirror and -1 or 1 local az = val(m, "az", u, 0) if abs(o.yaw0 or 0) > 0 then az = az - o.yaw0 end local ue = u0 + .06 * math.sin(2 * pi * u0) * -1 local a = rad((o.yaw or 0) + g * az * (o.azk or 1) * (TN[1] and 1 - bk or 1) + (o.az or 0) + FX[1] + FX[3] * bk * (TN[1] or g * F.bdir(val(m, "az", 1, 0) - val(m, "az", 0, 0))) * (ue - (TN[2] or .5)) * (TN[3] or 1) * math.min(34, 17 * dur0)) local el = rad(o.elev or (val(m, "el", u, 4) * (o.elk or 1) + (o.el or 0) + FX[4]))
		local C = T + V3(-sin(a) * cos(el), sin(el), -cos(a) * cos(el)) * d if C.Y < (o.floor or .5) then C = V3(C.X, o.floor or .5, C.Z) end
		ST.aimAt(C, T, 1080 * (o.px or .5), 1920 * (o.py or .5), fov, o.roll or g * val(m, "roll", u, 0) * .6) F.T = T return C end F.cam = cam
	-- look = plain framed picture for places where the subject changes: from C to the point T on the cross
	local function look(C, T, fov, px, py) ST.aimAt(C, T, 1080 * (px or .5), 1920 * (py or .5), fov or 40, 0) F.T = T end
	local E = {D = D, ST = ST, M = M, S = S, F = F, V3 = V3, CF = CF, ANG = ANG, ss = ss, lin = lin, lerp = lerp, out = out, bump = bump, pop = pop, r = r, P = P, c = c, A = A, run = run, walk = walk, idle = idle, sit = sit, with = with, shiver = shiver, RC = RC, cam = cam, look = look, yawCF = yawCF, PANIC = PANIC, SC = SC}
	F.E = E
	function F.at(f, over) local n for i, q in DT.shots do if f >= q[1] and f < q[2] then n = i break end end n = n or #DT.shots local a, b = DT.shots[n][1], DT.shots[n][2] F.shot = n F.dur = (b - a) / 30 D.begin(f, n) local fn = (over and S[over]) or S[n] fn(f, (f - a) / (b - a), a, b) D.done(f, n) return n end
	return F
end
