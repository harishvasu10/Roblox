"""one time: puts shots part 1 into Fix5 and the hooks into v5_fix.py, v2_fix1.py, s12_look.py"""
R = "SHORT14_FOLDER\\"; rd = lambda f: open(R + f, encoding="utf-8-sig").read()
def wr(f, t): open(R + f, "w", encoding="utf-8", newline="").write(t)
t = rd("tools\\v2_fix1.py"); t = t.replace("('Fix5', 'S5Props')", "('Fix5', 'S5Props', 'S5Props2')"); wr("tools\\v2_fix1.py", t)
t = rd("tools\\s12_look.py"); t = t.replace('"S5Props", "Data12"', '"S5Props", "S5Props2", "Data12"'); wr("tools\\s12_look.py", t)
t = rd("tools\\v5_props.py")
if "WORK ONCE" not in t: t = t.replace("LINES = []; ROOT", "if 'body' in sys.argv: sys.exit(0) # WORK ONCE, s12_build starts two\nLINES = []; ROOT"); wr("tools\\v5_props.py", t)
t = rd("tools\\v5_fix.py")
if "holding claw" not in t:
    t = t.rstrip() + '''
    # ---- new pieces in the piece list, sand picture on the castle, his holding claw
    e("Kit12", 'local MF = require(RS:WaitForChild("S12Props"))', 'local MF = require(RS:WaitForChild("S12Props")) for _, n in {"S5Props", "S5Props2"} do for k, v in require(RS:WaitForChild(n)) do MF[k] = v end end')
    e("Kit12", 'if q[3] == "mix" then p.TextureID = B .. MF._pre .. "mix_c.png" end', 'if q[3] == "mix" then p.TextureID = B .. MF._pre .. "mix_c.png" elseif q[3] == "sand" then p.TextureID = B .. "s12_q5_sand_c.png" end')
    e("Crook", 'local MF = require(script.Parent:WaitForChild("S12Manifest"))', 'local MF = require(script.Parent:WaitForChild("S12Manifest")) MF.gripR = require(script.Parent:WaitForChild("S5Props2")).gripR')
    e("Crook", 'for _, k in {"finA", "finL", "finU", "hand", "fist", "flat"} do piece(k .. s) end end return m end', 'for _, k in {"finA", "finL", "finU", "hand", "fist", "flat"} do piece(k .. s) end end piece("gripR") return m end')
    e("Crook", 'put(k .. s, (h.shape or "hand") == k and hc or HID, h.size) end if s == "R" then', 'put(k .. s, (h.shape or "hand") == k and hc or HID, h.size) end if s == "R" then put("gripR", h.shape == "grip" and hc or HID, h.size)')
    # ---- the match: both hands are one knot that leans left and right (sw -1 .. 1) before it goes down
    e("Act12", "local H = E + V3(-sin(tl), cos(tl) * cos(ph), cos(tl) * sin(ph)):Lerp(V3(-.88, .42, -.20), win).Unit * Lf", "local hold = not o.free local hs = o.hs or 1.0 local swa = hold and rad(25) * (o.sw or (1 - math.min(1, abs(q))) * .30 * sin(now * 4.3)) * (1 - win) or 0 local SW = ANG(0, 0, swa) local H = E + (SW * V3(-sin(tl), cos(tl) * cos(ph), cos(tl) * sin(ph))):Lerp(V3(-.88, .42, -.20), win).Unit * Lf if hold then H = V3(H.X, math.max(H.Y, TOP + .40 * s * hs + .20 * sc), H.Z) end")
    e("Act12", "local R = ANG(ph, 0, 0) * ANG(0, 0, win * rad(52)) local lk, pal = (ANG(ph, 0, 0) * V3(.14, .99, 0)):Lerp(V3(.30, -.08, -.95), win).Unit, (ANG(ph, 0, 0) * V3(0, 0, -1)):Lerp(V3(-.1, .99, -.2), win).Unit", "local R = SW * ANG(ph, 0, 0) * ANG(0, 0, win * rad(52)) local lk, pal = (SW * ANG(ph, 0, 0) * V3(.14, .99, 0)):Lerp(V3(.30, -.08, -.95), win).Unit, (ANG(ph, 0, 0) * V3(0, 0, -1)):Lerp(V3(-.1, .99, -.2), win).Unit if hold then local a = win * rad(80) lk = SW * ANG(ph, 0, 0) * ANG(0, 0, a) * V3(.10, .99, 0) pal = (ANG(ph, 0, 0) * V3(0, 0, -1)):Lerp(V3(.1, .95, -.3), win).Unit end")
    e("Act12", "if W.Y < TOP + .34 * s then W = V3(W.X, TOP + .34 * s, W.Z) end o.el = (o.el or", "if hold then W = Hc - hR * V3(0, -.88 * s * hs, -(.24 * s * hs + .24 * sc)) end if W.Y < TOP + .34 * s then W = V3(W.X, TOP + .34 * s, W.Z) end o.el = (o.el or")
    e("Act12", 'shape = win > .5 and "flat" or "hand", size = o.hs or .9, pole = pole}, L = o.L or {at = V3(LEFT - TW + .35', 'shape = hold and "grip" or win > .5 and "flat" or "hand", size = hold and hs or o.hs or .9, pole = pole}, L = o.L or {at = V3(LEFT - TW + .35')
    e("Act12", 'if n == "Hero" then K.hook(H, R, sc, o.free) end return H end', 'if n == "Hero" then if hold then PE.show("Hero", "Pinky", false) else K.hook(H, R, sc, o.free) end end return H end')
    # ---- real castles
    e("World12", "local function castle(x, z, s) s = s or 1", "local function castle(x, z, s) s = s or 1 do local c = K.wc(CF(x, 0, z) * ANG(0, x * 1.7 + z, 0)) KT.mesh(G, \\"S5castle\\", c, s * Z) KT.mesh(G, \\"S5flag\\", c * CF(0, 2.45 * s * Z, 0), s * Z) return end")
    e("T12a", "return K.thing(l) end", "return K.thing{{\\"S5castle\\", .78, CF()}, {\\"S5flag\\", .78, CF(0, 1.9, 0)}} end")
    e("T12a", "S[6] = function(t, u) for _, q in BEACH8 do K.put(q[1], K.at(q[2], 0, q[3], q[4]), .9) end", "function K.beach8() for _, q in BEACH8 do K.put(q[1], K.at(q[2], 0, q[3], q[4]), .9) end end S[6] = function(t, u) K.beach8()")
'''; wr("tools\\v5_fix.py", t)
t = rd("src_v5new\\Fix5.luau"); s = "".join(rd("tools\\v5_shots%d.lua.txt" % i) for i in (1, 2, 3, 4, 5, 6) if __import__("os").path.exists(R + "tools\\v5_shots%d.lua.txt" % i)); mark = "	--#SHOTS1\n"; end = "	--#END1\n"
line = '''	--#LINE
	-------------------------------- the monster's face stands a quarter from the top in every picture, also while the camera travels
	do local OFF = {[102] = true} local on = false local cr1 = K.cr function K.cr(o) on = true return cr1(o) end
		local function sm(x, a, b) x = clamp((x - a) / (b - a), 0, 1) return x * x * (3 - 2 * x) end
		-- middle of the whole head (top of the skull to the chin, without fins): height and side in the picture, size of the head in the picture
		function K.headMid(c) local f = K.crF if not f or not f.eyeR or not f.head then return end local s = (f.eyeR - f.eyeL).Magnitude / 1.16 local a, b = c:PointToObjectSpace(f.head * V3(0, 1.55 * s, -.1 * s)), c:PointToObjectSpace(f.head * V3(0, -1.75 * s, -.4 * s)) if a.Z > -.3 or b.Z > -.3 then return end local t2 = math.tan(rad(workspace.CurrentCamera.FieldOfView) / 2) * 16 / 9 local ya, yb = .5 + a.Y / a.Z / t2 / 2, .5 + b.Y / b.Z / t2 / 2 local xa, xb = a.X / -a.Z / t2 * 16 / 9 / 2, b.X / -b.Z / t2 * 16 / 9 / 2 return (ya + yb) / 2, (xa + xb) / 2, s * 3.4 / (-(a.Z + b.Z) * t2), t2 end
		local RAMP = {[51] = {.20, .80}, [59] = {.27, .97}, [81] = {.40, 1.10}, [87] = {.85, 1.38}} function K.line(n, tt) if K.ghost or not on or OFF[n] then return end local c0 = ST.cf * ANG(0, 0, -pi / 2) local y, x, big, t2 = K.headMid(c0) if not y then return end
			local w = (1 - sm(abs(x), .62, .85)) * sm(y, -.9, -.5) * (1 - sm(y, 1.3, 1.7)) * sm(big, .012, .02) local rp = RAMP[n] if rp then w = sm(tt or 9, rp[1], rp[2]) end if w <= 0 then return end local want, a = math.atan(.5 * t2), 0 for _ = 1, 4 do if rp then y = math.clamp(y, -1.2, 1.8) end a += math.atan((.5 - y) * 2 * t2) - want local q = K.headMid(c0 * ANG(a, 0, 0)) if not q then break end y = q end ST.cf = c0 * ANG(a * w, 0, 0) * ANG(0, 0, pi / 2) end
		for n = 1, 106 do local f = S[n] if f then S[n] = function(...) on = false f(...) K.line(n, (...)) end end end end
end
'''
if mark in t: t = t[:t.index(mark)]
else: t = t.rstrip(); assert t.endswith("end"); t = t[:-3]
wr("src_v5new\\Fix5.luau", t.rstrip("\t ") + mark + s + end + line)
