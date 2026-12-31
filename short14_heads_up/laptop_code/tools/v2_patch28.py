"""Run once. 1. eyes of Crookfinger at 25 % from the top in every take (the owner, 21:38 IST). 2. own clouds in 3 distances, moved by the film time (repeatable, no engine clouds). 3. soft cloud shadows. Recorder: every 3rd picture without waits, no long rests inside one clip."""
R = r"SHORT14_FOLDER" + "\\"
def ed(p, L):
    t = open(R + p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (p, a[:90], t.count(a)); t = t.replace(a, b)
    return p, t
OUT = []
# the engine clouds of patch 27 run on real time: always off
t = open(R + "src\\Places12.luau", encoding="utf-8").read(); a = t.index(' do local cl = workspace.Terrain:FindFirstChildOfClass("Clouds") if not cl then'); z = "else cl.Enabled = false end end"; b = t.index(z, a) + len(z); t = t[:a] + t[b:]; OUT.append(("src\\Places12.luau", t))
SKY = """------------------------------------------------ clouds: 26 heaped clouds in 3 distances, moved by the film time only; soft shadows that slide over sand and grass
do local CL, SHD = {}, {} for i = 1, 26 do local p = KT.part(G, V3(1, 1, .05), HID, C3(255, 255, 255), nil, {Transparency = 1, CastShadow = false}) local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Front g.LightInfluence = 0 g.MaxDistance = 1e5 g.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize = Vector2.new(1024, 512) g.Enabled = false local m = Instance.new("ImageLabel") m.Size = UDim2.fromScale(1, 1) m.BackgroundTransparency = 1 m.Image = KT.B .. "s12_cloud_" .. (i * 3 % 5) .. ".png" m.Parent = g g.Parent = p CL[i] = {p, g, m} end
	for i = 1, 4 do local p = KT.part(G, V3(1, .02, 1), HID, C3(0, 0, 0), nil, {Transparency = 1, CastShadow = false}) local d = Instance.new("Decal") d.Face = Enum.NormalId.Top d.Texture = KT.B .. "lm_ao1.png" d.Transparency = .72 d.Parent = p SHD[i] = p end
	local TINT = {tue = C3(255, 246, 226), thu = C3(255, 208, 176), eve = C3(255, 210, 178), morn = C3(255, 214, 214), fri = C3(196, 206, 200), wed = C3(238, 242, 250), shade = C3(226, 234, 248)}
	function K.clouds(t) local q = PL.D[PL.day] local on = q ~= nil and q.fog ~= nil and q.sky ~= nil and not K.noclouds and (PL.name == "beach" or PL.name == "town" or PL.name == "play") local Z = K.Z local col = q and TINT[PL.day] or C3(252, 253, 255) local fog = q and q.fog or col
		for i, c in CL do c[2].Enabled = on if on then local far = i <= 11 and 1 or i <= 20 and 2 or 3 local dist = ({620, 500, 390})[far] * Z local ang = ({(i - 1) / 11, (i - 11.6) / 9, (i - 20.4) / 6})[far] * 2 * pi + t * ({.0016, .0030, .0052})[far] local el = rad(({7.5, 15, 25})[far] + 4.5 * (r(i, 31) - .5) * far) local w = ({330, 300, 270})[far] * (.8 + .5 * r(i, 32)) * Z local pos = V3(sin(ang) * cos(el), sin(el), cos(ang) * cos(el)) * dist
				c[1].Size = V3(w, w * .5, .05) c[1].CFrame = CFrame.lookAt(pos, V3(0, 6 * Z, 0)) c[3].ImageColor3 = col:Lerp(fog, ({.42, .20, .04})[far]) c[3].ImageTransparency = ({.22, .08, .03})[far] elseif c[1].Position.Y > -800 then c[1].CFrame = HID end end
		local sh = on and PL.name == "beach" for i, p in SHD do if sh then local s = (26 + 9 * i) p.Size = V3(s * 1.5, .02, s) * Z local x = ((i * 47 + t * 3.4) % 150) - 75 p.CFrame = CF(V3(x, .052 + i * .003, ({-16, 8, 26, -34})[i]) * Z) elseif p.Position.Y > -800 then p.CFrame = HID end end end end
------------------------------------------------ one picture"""
CAM = """ local function face() local f = K.crF if K.ghost or not crOn or not f or not f.eyeR then return end local e = (f.eyeR + f.eyeL) / 2 local c = ST.cf local v = c:PointToObjectSpace(e) if v.Z > -.5 then return end local cam = workspace.CurrentCamera local t2 = math.tan(rad(CM.fov or 58) / 2) local y, x = .5 + v.Y / v.Z / t2 / 2, v.X / -v.Z / t2 * 16 / 9 / 2 return y, x, (K.crS or 1) * K.Z * 3.4 / (-v.Z * 2 * t2), c, -v.Z, t2 end
	if o.face ~= false then local y, x, big, c, dep, t2 = face() if y then local w = clamp((.90 - y) / .22, 0, 1) * clamp((y + .50) / .22, 0, 1) * clamp((.80 - abs(x)) / .20, 0, 1) * clamp((big - .035) / .03, 0, 1) if o.faceU then w *= clamp(K.u / o.faceU, 0, 1) end w = w * w * (3 - 2 * w)
		if w > 0 then if big > .30 and o.back ~= false and not CM.CLOSE[K.n] then ST.cf = c * CF(0, 0, dep * (math.min(big / .30, 1.45) - 1) * w) y, x, big, c, dep, t2 = face() end local now, want = math.atan((.5 - y) * 2 * t2), math.atan((.5 - .25) * 2 * t2) ST.cf = c * ANG((now - want) * w, 0, 0) K.faceW = w end end end"""
OUT.append(ed("src\\Film12.luau", [("------------------------------------------------ one picture", SKY), ("PL.tick(t) PL.lamps()", "PL.tick(t) K.clouds(t) PL.lamps()"),
    ("local f = CK.pose(q) K.crHead", "local f = CK.pose(q) K.crF = f K.crHead"),
    (" if K.shk then local a, d = K.shk[1]", CAM + " if K.shk then local a, d = K.shk[1]"),
    ("return F\n", """-- where his eyes are in picture i: part from the top, part from the middle to the side, share of the picture
function F.eyes(i) local c = F.at(i / 30) local f = K.crF if not crOn or not f or not f.eyeR then return nil end local v = ST.cf:PointToObjectSpace((f.eyeR + f.eyeL) / 2) if v.Z > -.5 then return nil end local t2 = math.tan(rad(CM.fov or 58) / 2) return .5 + v.Y / v.Z / t2 / 2, v.X / -v.Z / t2 * 16 / 9 / 2, (K.crS or 1) * K.Z * 3.4 / (-v.Z * 2 * t2), c end
return F
""")]))
OUT.append(ed("src\\Cam12.luau", [("function CM.play(", "CM.CLOSE = CLOSE function CM.play("), ("ST.aimAt(C * Z, T * Z, X, Y, fov, r)", "CM.fov = fov ST.aimAt(C * Z, T * Z, X, Y, fov, r)")]))
OUT.append(ed("src\\T12a.luau", [("nil, {el = 5, az = 4, floor = 1.2}) end", "nil, {el = 5, az = 4, floor = 1.2, faceU = .9}) end")]))
OUT.append(ed("tools\\s12_rec.py", [("rest.append(0 if k and f == frames[k - 1] + 1 and n == p else", "rest.append(0 if k and 0 < f - frames[k - 1] <= 4 and n == p else")]))
for p, t in OUT: open(R + p, "w", encoding="utf-8", newline="\n").write(t)
print("ok")
