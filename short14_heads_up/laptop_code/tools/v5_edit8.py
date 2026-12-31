"""one time: legs seen from behind swing back less (clips 53-54, 89-91, 95). done 28 Dec"""
p = "SHORT14_FOLDER\\tools\\v5_shots5.lua.txt"; t = open(p, encoding="utf-8").read(); assert "SOLE5" not in t
t = t.rstrip() + '''
	-- SOLE5: seen from behind, the lower leg never swings up so far that only a dark sole is left
	do local function soft(p) for _, l in {"RL", "LL"} do local q = p[l] if q then p[l] = {math.max(q[1], -16), q[2], q[3]} end local e = p[l .. "e"] if e then p[l .. "e"] = math.max(e * .42, -30) end end return p end
		for _, n in {37, 63, 67} do local s0 = S[n] S[n] = function(...) local w, r = K.walk, PE.AC.run K.walk = function(...) return soft(w(...)) end PE.AC.run = function(...) return soft(r(...)) end s0(...) K.walk, PE.AC.run = w, r end end end
'''
open(p, "w", encoding="utf-8", newline="").write(t); print("ok")
