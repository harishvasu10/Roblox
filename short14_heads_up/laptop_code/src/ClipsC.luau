-- Clips outside the school building: Sam's house (Sam14 + SamClips), three small rooms (Rooms14 + RoomClips), gate and playground (Street14 + StreetClips), with the raincoat (Coat14).
-- Every place is built at its first call. Only one place is in the picture at a time.
return function(S, E) local RS = script.Parent local ST, KT, RM, C, K, GR = E.ST, E.KT, E.RM, E.C, E.K, E.GR
	local S2, has, cur = {}, {}, nil E.S2 = S2 E.has = has
	local E2 = {K = E.K, ST = ST, KT = KT, RM = RM, C = C, GR = GR}
	local MK = {
		sam = function() local SM = require(RS.Sam14) SM.init(ST, KT, RM) E2.P = SM require(RS.SamClips)(S2, E2) return {show = function() SM.reset() end, hide = function() SM.show(false) S2.SamX.cube(nil) S2.SamX.fly(nil) end, m = SM} end,
		rooms = function() local RO = require(RS.Rooms14) RO.init(ST, KT, RM) E2.R = RO require(RS.RoomClips)(S2, E2) return {show = function() RO.lightOff = true end, hide = function() RO.show(false) end, m = RO} end,
		street = function() local OU = require(RS.Street14) OU.init(ST, KT, RM) E2.O = OU require(RS.StreetClips)(S2, E2) return {show = function() end, hide = function() OU.show(false) end, m = OU} end}
	local function enter(g) if cur == g then return end if cur then has[cur].hide() end cur = g if g then if not E2.CO then E2.CO = E.coat() end if not has[g] then has[g] = MK[g]() end has[g].show() end end
	-- back to the school: the other places go away, the classroom comes back, the light is set anew
	E.extra[#E.extra + 1] = function() if E.keep or not cur then return end enter(nil) RM.G.Parent = workspace for _, n in {"SamP", "SamQ", "Neon"} do if C.who[n] then C.hide(n) end end RM.reset() end
	local T = {sam = {2565, 77, 2601, 78, 2631, 79, 2666, 80, 2715, 81, 2764, 82, 2818, 84, 2933, 88, 2978, 89, 3019, 90, 3074, 92, 3138, 94, 3215, 96, 3292, 98, 3407, 103, 3482, 105, 3711, 112, 3777, 114, 3823, 115, 3885, 117, 3948, 119, 3971, 120, 4027, 122, 4068, 123, 4129, 127, 4175, 128, 4223, 129, 4304, 131, 4436, 134, 4485, 135, 4529, 136},
		rooms = {1204, 39, 1246, 40, 2427, 73, 2499, 75}, street = {1027, 34, 1060, 35, 2337, 70, 2390, 72, 2872, 86, 4362, 132}}
	for g, l in T do for i = 1, #l, 2 do local n for j, s in E.DT.shots do if s[1] == l[i] then n = j end end if not n then warn("ClipsC: no shot starts at " .. l[i]) else S[n] = function(f, u, a, b) E.keep = true E.clean() E.keep = false enter(g) K.placed = g S2["c" .. l[i + 1]](f, u, a, b) K.nogrim = not GR.did end end end end
end
