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
-- WIDE: person at most a third of the picture high (number = own share), others a fifth further back, CLOSE as planned
local WIDE, CLOSE = {[51] = .40, [6] = .40}, {} for _, n in {1, 3, 4, 5, 6, 7, 11, 12, 14, 15, 18, 20, 21, 22, 23, 27, 29, 31, 32, 37, 38, 39, 41, 42, 44, 47, 48, 52, 56, 57, 58, 59, 60, 61, 62, 63, 65, 67, 71, 73, 74, 76, 78, 80, 81, 82, 83, 84, 85, 87, 88, 90, 92, 93, 96, 97, 98, 100, 103, 104, 105} do WIDE[n] = WIDE[n] or true end for _, n in {26, 28, 33, 34, 46, 72, 77, 86, 101, 106} do CLOSE[n] = true end
CM.CLOSE = CLOSE function CM.play(s, u, dur, A, B, o) o = o or {} B = B or A local m = D.moves[o.move or s.move] or D.moves.calm_push local Z = o.Z or 1 if (o.part or s.part) == "short" and m.short then u = m.short[1] + (m.short[2] - m.short[1]) * u end
	local mir = s.mirror if o.mirror ~= nil then mir = o.mirror end local g = mir and -1 or 1 local fov = o.fov or (WIDE[o.n] and 66 or math.max(m.base.fov or 50, D.v2 and 58 or 0)) local t2 = tan(rad(fov) / 2)
	local size = val(m, "size", u) * (s.sizeMul or 1) * (o.sizeMul or 1) local at = o.at or val(m, "at", u) local ps = val(m, "pos", u) local wd = WIDE[o.n] local ey = o.py or 0 if wd then local top = 0 for i = 0, 4 do top = math.max(top, val(m, "size", i / 4)) end local function sh(q) return q.h < 9 and .36 or .54 end local wa, wb = A == B and sh(A) or math.min(.54, sh(A) + .06), sh(B) local w = wd == true and wa + (wb - wa) * ps or wd size = math.min(size, val(m, "size", u) * w / top) ey = math.max(ey, B.h < 9 and .13 or .08) else if o.smin then size = math.max(size, o.smin) end if not CLOSE[o.n] then size = size * .8 ey += .03 end end local lk = o.look or val(m, "look", u) local h = A.h + (B.h - A.h) * ps
	local pa, pb = A.at + V3(0, A.h * at, 0), B.at + V3(0, B.h * at, 0) local p = pa:Lerp(pb, ps) local d = h / (size * 2 * t2) local yaw = (A.yaw or 0) + ((B.yaw or 0) - (A.yaw or 0)) * ps
	local a = rad(yaw + g * val(m, "az", u) * (o.azm or 1) + (o.az or 0)) local e = rad(val(m, "el", u) + (o.el or 0)) local dir = V3(-sin(a) * cos(e), sin(e), -cos(a) * cos(e)) local C = p + dir * d
	local T = pa:Lerp(pb, lk) local W = 2 * d * t2 * 9 / 16 local side = V3(cos(a), 0, -sin(a)) -- to the left of the picture
	local dr = (o.drift or D.v2 and 0 or .115) * g * dur * (u - .5) local sl = (g * val(m, "slide", u) + dr) * W C -= side * sl T -= side * sl
	local fl = o.floor or .35 if C.Y < fl then C = V3(C.X, fl, C.Z) end local X = 540 + 1080 * (g * val(m, "px", u) + (o.px or 0)) local Y = 768 + 1920 * (val(m, "py", u) + ey) local r = o.roll == false and 0 or g * val(m, "roll", u)
	CM.fov = fov ST.aimAt(C * Z, T * Z, X, Y, fov, r) CM.C, CM.T = C, T return C end
return CM
