-- (*16*) = Cam13 + o.tip (roll of a tipped room), o.fit(C, T) keeps the camera out of walls and ground
-- Plays the camera moves of the list (Data12.moves). Everything in set units; Z = zoom of the place.
-- CM.play(shot, u, dur, A, B, o) -> sets ST.cf, returns the camera place. A, B = {at = feet, h = height, yaw = degrees the subject looks (0 = to -Z, to us)}
-- o = {Z, fov, sizeMul, az, el (added), at, px, py (added), drift = share of the width per second (minus = other way), floor = lowest camera, roll = false}
local CM = {} local V3 = Vector3.new local rad, sin, cos, tan, clamp = math.rad, math.sin, math.cos, math.tan, math.clamp local ST, D
function CM.init(a, b) ST, D = a, b return CM end
local DEF = {size = .6, az = 0, el = 2, roll = 0, at = .5, px = 0, py = 0, slide = 0, pos = 0, look = 0}
local function get(m, k, i) local v = m.keys[i][k] if v ~= nil then return v end v = m.base[k] if v ~= nil then return v end return DEF[k] end
-- a soft curve through the keys that never swings past them
local function val(m, k, u) local K = m.keys local n = #K if u <= K[1].u then return get(m, k, 1) end if u >= K[n].u then return get(m, k, n) end local i = 1 while u > K[i + 1].u do i += 1 end
	local function sl(a) return (get(m, k, a + 1) - get(m, k, a)) / (K[a + 1].u - K[a].u) end local function tg(q) if q == 1 then return sl(1) elseif q == n then return sl(n - 1) end local a, b = sl(q - 1), sl(q) if a * b <= 0 then return 0 end return 2 * a * b / (a + b) end
	local h = K[i + 1].u - K[i].u local x = (u - K[i].u) / h local x2, x3 = x * x, x * x * x return get(m, k, i) * (2 * x3 - 3 * x2 + 1) + tg(i) * h * (x3 - 2 * x2 + x) + get(m, k, i + 1) * (3 * x2 - 2 * x3) + tg(i + 1) * h * (x3 - x2) end CM.val = val
-- o.sw = {turn from, turn to, up from, up to, distance from, distance to}: the big swing of the shot, fast first, then a slow drift (late = the other way round)
-- o.peak = greatest share of the picture height the subject may have in this shot, o.peakB = the same for the second subject, s.reverse = move played backwards, o.elmax = never higher than this, o.u = own progress
function CM.play(s, u, dur, A, B, o) o = o or {} B = B or A local m = D.moves[o.move or s.move] or D.moves.calm_push local Z = o.Z or 1 if (o.part or s.part) == "short" and m.short then u = m.short[1] + (m.short[2] - m.short[1]) * u end
	local mir = s.mirror if o.mirror ~= nil then mir = o.mirror end local g = mir and -1 or 1 local fov = o.fov or math.max(m.base.fov or 50, 58) local t2 = tan(rad(fov) / 2)
	if o.u then u = o.u end if s.reverse then u = 1 - u end local size = val(m, "size", u) * (o.sizeMul or 1) local at = o.at or val(m, "at", u) local ps = val(m, "pos", u) local ey = o.py or 0 if o.peak then local top = 0 for i = 0, 10 do top = math.max(top, val(m, "size", i / 10)) end size *= (o.peak + ((o.peakB or o.peak) - o.peak) * ps) / top end if o.smin then size = math.max(size, o.smin) end local lk = o.look or val(m, "look", u) local h = A.h + (B.h - A.h) * ps
	local pa, pb = A.at + V3(0, A.h * at, 0), B.at + V3(0, B.h * at, 0) local p = pa:Lerp(pb, ps) local d = h / (size * 2 * t2) local sw, sa, se = o.sw, 0, 0 if sw then local v = math.clamp(u, 0, 1) local w = .72 * (1 - (1 - v) ^ 2.4) + .28 * v if sw.late then w = .72 * v ^ 2.2 + .28 * v end sa = sw[1] + (sw[2] - sw[1]) * w se = (sw[3] or 0) + ((sw[4] or 0) - (sw[3] or 0)) * w d *= (sw[5] or 1) + ((sw[6] or 1) - (sw[5] or 1)) * w end local yaw = (A.yaw or 0) + ((B.yaw or 0) - (A.yaw or 0)) * ps
	local a = rad(yaw + g * val(m, "az", u) * (o.azm or 1) + (o.az or 0) + sa) local el = val(m, "el", u) + (o.el or 0) if o.elmax then el = math.min(el, o.elmax) end el += se local e = rad(el) local dir = V3(-sin(a) * cos(e), sin(e), -cos(a) * cos(e)) local C = p + dir * d
	local T = pa:Lerp(pb, lk) local W = 2 * d * t2 * 9 / 16 local side = V3(cos(a), 0, -sin(a)) -- to the left of the picture
	local dr = (o.drift or 0) * g * dur * (u - .5) local sl = (g * val(m, "slide", u) * (o.slideK or 1) + dr) * W C -= side * sl T -= side * sl
	local fl = o.floor or .35 if C.Y < fl then C = V3(C.X, fl, C.Z) end if o.cy then C = V3(C.X, C.Y + (o.cy - C.Y) * (o.cyK or 1), C.Z) end local X = 540 + 1080 * (g * val(m, "px", u) + (o.px or 0)) local Y = 768 + 1920 * (val(m, "py", u) + ey) local r = (o.roll == false and 0 or g * val(m, "roll", u)) + (o.tip or 0) if o.fit then C = o.fit(C, T) end
	CM.fov = fov ST.aimAt(C * Z, T * Z, X, Y, fov, r) CM.C, CM.T = C, T return C end
return CM
