-- (*16*) Tilt: starts everything. local S, E = unpack(require(folder.TiltFilm)(Stage16))   then S["c" .. clip](f) sets picture f (0..4679) of the film; S.hA(f), S.hB(f), S.hC(f), f = 0..104, are the three starting hooks.
-- E.F[clip] = first picture of a clip, E.clip(f) = clip number of a picture. E.only(n) builds nothing new: it is one film, one cast, one set of rooms.
return function(T)
	local P = script.Parent local function R(n) return require(P:WaitForChild(n)) end
	local ST, KT, PE = R("Base"), R("Kit12"), R("People") local RM = R("TiltRM").init(ST, KT)
	local C = R("Cast14")(PE, ST, KT, RM) C.build() ST.ready() C.start() C.none() C.flush()
	R("TiltExtra")(T)
	local S = {} local E = R("TiltStage")(S, {ST = ST, KT = KT, RM = RM, C = C, PE = PE, T = T})
	if not T.farModel then R("TiltTown")(S, E) end
	for _, n in {"TiltClipsA", "TiltClipsB", "TiltClipsC", "TiltHooks"} do R(n)(S, E) end
	if T.real then for k, fn in S do S[k] = function(f) T.real(true) return fn(f) end end end
	function E.clip(f) for i = 134, 1, -1 do if f >= E.F[i] then return i end end end
	function E.show(f) local c = E.clip(f) S["c" .. c](f) return c end
	return {S, E}
end
