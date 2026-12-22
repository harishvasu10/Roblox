"""the owner's corrections of 22 Dec 2026, camera and acting (run once on src/v3_before_corrections -> src)"""
import re
R = "C:/Users/Admin/Downloads/roblox_studio_sample/src/"
A = open(R + "v3_before_corrections/film.luau", encoding="utf-8").read(); B = open(R + "v3_before_corrections/film2.luau", encoding="utf-8").read()
def a(x, y, n=1):
    global A; assert A.count(x) == n, (A.count(x), x[:90]); A = A.replace(x, y)
def b(x, y, n=1):
    global B; assert B.count(x) == n, (B.count(x), x[:90]); B = B.replace(x, y)
def clip(k, x, y): # replace inside one clip only
    global B; i = B.index(f"\tS[{k}] = function"); j = min([p for p in (B.find("\n\tS[", i + 5), B.find("\n\tlocal ", i + 5), B.find("\n\t-----", i + 5)) if p > 0] + [len(B)])
    if f"\tS[{k}] = function" not in B: raise SystemExit(k)
    s = B[i:j]; assert s.count(x) == 1, (k, s.count(x), x[:80]); B = B[:i] + s.replace(x, y) + B[j:]
if "\n\tS[13]" not in B: B = re.sub(r"\nS\[", "\n\tS[", B); B = re.sub(r"\nlocal ", "\n\tlocal ", B); B = re.sub(r"\n-----", "\n\t-----", B)
# 9: the glow from the TV stood still now, no more colour changes on the house
a("B.TVGlow.PointLight.Brightness = .8 + .3 * sin(t * 23) * sin(t * 9) B.TVGlow.PointLight.Color = C3(120, 180, 255):Lerp(C3(190, 130, 255), .5 + .5 * sin(t * 7))", "B.TVGlow.PointLight.Brightness = .7 B.TVGlow.PointLight.Color = C3(170, 180, 255)")
# 11: energy orbs, a ribbon of stars between the hands
i = A.index('\tfor _, h in {{"GlowR", F.RA}'); j = A.index("\tlocal k = cl(u) k = .55 * settle(k)")
A = A[:i] + '''		local hp = {} for n, h in {{"R", F.RA}, {"L", F.LA}} do local c = (h[2] * CF(0, -1.75, 0)).Position hp[n] = c local o = World.Party["Orb" .. h[1]] local r = 3.1 * on * (1 + .05 * sin(t * 19 + n)) o.CFrame = CF(c + V3(0, 0, -.7)) o.Size = V3(1, 1, .02) * V3(math.max(.05, r), math.max(.05, r), 1) for q = 1, 3 do local im = o.SurfaceGui["I" .. q] im.ImageTransparency = on > .02 and ({.15, 0, .1})[q] or 1 im.Rotation = ({40, -170, 260})[q] * t + n * 60 end
			o.PointLight.Brightness = .55 * on end
		local n = 0 for _, x in World.Party:GetChildren() do if x.Name == "Star" then n += 1 local tw = .6 + .4 * sin(t * 21 + n * 2.1) local pos, z
			if n <= 18 then local k = ((n / 18 + t * .55) % 1) local w = sin(k * math.pi) pos = hp[1]:Lerp(hp[2], k) + V3(0, 2.1 * w + .22 * sin(k * 18 + t * 9), -.5 - .5 * w) z = (.34 + .3 * w) * tw else local h = (n * 13 % 22) / 22 local a = n * 2.4 + t * 2.4 local up = (h + t * .5) % 1 pos = Q + V3(cos(a) * (2.5 - up), 3.4 + up * 6, 5 + sin(a) * 1.6) z = .42 * tw * (1 - up) end
			x.CFrame = CF(pos) x.Size = V3(math.max(.05, z * on), math.max(.05, z * on), .02) x.SurfaceGui.I.ImageTransparency = on > .05 and .05 or 1 x.SurfaceGui.I.Rotation = t * 60 + n * 30 end end
''' + A[j:]
a("x.Size = V3(.17, .36 + .08 * sin(t * 29 + n * 3), .17)", "x.Size = V3(.62, .86 + .1 * sin(t * 29 + n * 3), .02)")
# 12: same move, then the camera pulls back and shows the whole street
a("local k = settle(u) cam(V3(mix(585, 592, k), mix(3.4, 4.6, k), rz - mix(13, 15, k)), V3(mix(597.6, 597.2, k), 3.6, mix(rz + 1, rz + 3, k)), 46, mix(-3.5, 1.5, k))",
  "local k = settle(u) local p = ss(.84, 1.42, a) p = p * p * .35 + p * .65 cam(V3(mix(585, 592, k), mix(3.4, 4.6, k), rz - mix(13, 15, k)):Lerp(V3(597, 17, rz - 46), p), V3(mix(597.6, 597.2, k), 3.6, mix(rz + 1, rz + 3, k)):Lerp(V3(599.5, 4.5, rz + 12), p), mix(46, 50, p), mix(-3.5, 1.5, k) * (1 - p)) if p > .5 then tip = 0 end")
# props that rest between clips
b('p.Name == "Spark" or p.Name:sub(1, 4) == "Glow"', 'p.Name == "Star" or p.Name:sub(1, 3) == "Orb"')
b('for _, p in party0 do p.Transparency = 1 local l', 'for _, p in party0 do p.CFrame = HID local l')
# 28: the bubble by his hand pops on the word "pop" (30.73 s)
clip(28, "bub(V3(302, 5.6 + .15 * sin(t * 4), HZ - 1.6), .7)", 'local hc = V3(302.35, 6.9 + .1 * sin(t * 4), HZ - 1.3) if t < 30.76 then local z = ss(30.64, 30.76, t) bub(hc, .8 + .16 * z, 1, 1 + .05 * sin(t * 40) * z) else burst(hc, t - 30.75, .42, 2.6) end')
clip(28, "H = 10.4, y = -12, p = 1, r = -1.5}, {H = 8.4, y = -3, r = 0}", "H = 12.4, y = -12, p = 1, r = -1.5}, {H = 11, y = -3, r = 0}")
# 37: from a high long shot down to the old end frame
clip(37, 'pose("Hero", at(0, .1, -30, 0), look(12)(t, 1)) pose("Mia", at(-4.6, .1, -30.4, 0), look(12)(t, 2)) pose("Leo", at(4.6, .1, -30.4, 0), look(12)(t, 3))', "hundred(t, nil, look(12))")
clip(37, 'fly(u, {T = V3(-2.5, 11, -56), H = 34, y = 180, p = 5, f = .33, v = 44}, {T = V3(-1.5, 9.2, -48), H = 17, p = 2, f = .33}, "glide")', 'local k = cl(a / 1.32) k = k * k * (3 - 2 * k) fly(k, {T = V3(-2, 12, -46), H = 104, y = 180, p = 40, f = .36, v = 44}, {T = V3(-1.5, 9.2, -48), H = 17, p = 2, f = .33}, "lin")')
clip(38, "H = 9.5, y = 196, p = -4, f = .33, r = 2}, {H = 11.4, y = 188, r = 0}", "H = 19, y = 194, p = 1, f = .32, r = 1.5}, {H = 17, y = 186, p = 2, r = 0}")
# 42: from the back, over the heads of the audience
clip(42, "fly(u, {T = V3(0, 9.5, -45), H = 12.5, y = 160, p = -5, f = .33, r = -2}, {H = 9.4, y = 172, r = 0})", 'hundred(t, nil, function(tt, k) local q = laugh(tt, k) if k % 3 > 0 then q = idle(tt, k) q.Head = {10, 5 * sin(tt * 2 + k), 0} end return q end) fly(u, {T = V3(0, 9.5, -45), H = 40, y = 202, p = 7, f = .31, v = 40, r = -1.5}, {H = 29, y = 190, p = 5, f = .31, r = 0})')
# stage shots wider
clip(44, "H = 74, y = 172", "H = 98, y = 172"); clip(44, "{H = 63, y = 180, p = 1", "{H = 88, y = 180, p = 3")
clip(57, "H = 72, y = 180, p = 12", "H = 104, y = 180, p = 13"); clip(57, "{H = 62, p = 11}", "{H = 94, p = 12}")
clip(58, "H = 62, y = 180, p = 9", "H = 90, y = 180, p = 10"); clip(58, "{H = 68, p = 11}", "{H = 98, p = 12}")
clip(59, "H = 62, y = 186, p = 1", "H = 86, y = 186, p = 3"); clip(59, "{H = 68, y = 180, r = 0}", "{H = 94, y = 180, p = 4, r = 0}")
clip(71, "H = 62, y = 176, p = 11", "H = 90, y = 176, p = 12"); clip(71, "{H = 70, y = 180, p = 13}", "{H = 100, y = 180, p = 13}")
clip(72, "H = 61, y = 184, p = 7", "H = 86, y = 184, p = 8"); clip(72, "{H = 66, y = 180}", "{H = 93, y = 180}")
# maze: space around the characters
clip(61, "H = 15, y = 22, p = 12, f = .34, v = 60}, {H = 10.5, y = -8, p = 4, f = .34}", "H = 21, y = 16, p = 14, f = .36, v = 60}, {H = 17, y = -6, p = 8, f = .36}")
clip(62, "H = 11, y = -14, p = 3, v = 50}, {H = 9, y = -4}", "H = 18, y = -10, p = 6, f = .36, v = 56}, {H = 15.5, y = -3, p = 5}")
clip(63, "H = 15, y = 12, p = 7, f = .34, v = 50}, {H = 12, y = 4, p = 5}", "H = 19, y = 10, p = 9, f = .36, v = 56}, {H = 17, y = 4, p = 7}")
clip(64, "H = 10, y = 0, p = 4, f = .36, v = 50}, {H = 9}", "H = 16.5, y = 0, p = 6, f = .38, v = 56}, {H = 15.5}")
clip(65, "H = 9.6, y = 12, p = 2, v = 50}, {H = 8.2, y = 5}", "H = 17, y = 10, p = 5, f = .36, v = 56}, {H = 15, y = 4}")
# 66: A = hero, a right turn, B = the way out
clip(66, 'pose("Hero", at(MX, .02, HZ - 60, 0), {RA = {30 + 40 * ss(.5, .9, a), 0, 6}, LA = {20, 0, -6}, Head = {14, 0, 5 * sin(t * 2)}}) stream(t, -54, -100, 13, 9.6) fly(u, {T = V3(MX, 9.4, HZ - 60), H = 15, y = 176, p = 2, f = .26, v = 50}, {H = 13, y = 180, p = 0, f = .25}, "glide")',
 'local P0 = V3(800, 0, HZ) pose("Hero", CF(P0 + V3(0, .02, 0)), hiccup(hiccup({RA = {50, 0, -24}, LA = {50, 0, 24}, Head = {6}}, a - .12), a - .78)) face("Hero", "hiccup") for i = 1, 15 do local s = ((t * .2 + i / 15) % 1) * 1.04 local L = s * 50 local x, z if L < 17 then x, z = 0, -1.6 - L elseif L < 26.4 then local w = (L - 17) / 9.4 * pi / 2 x, z = 6 * (1 - cos(w)), -18.6 - 6 * sin(w) else x, z = 6 + L - 26.4, -24.6 end bub(P0 + V3(x + .7 * sin(i * 2.3 + t * 1.3) * cl(L / 4), 4.9 + 1.4 * cl(L / 9) + .8 * sin(i * 1.7 + t * 1.6) * cl(L / 5), z + .7 * cos(i * 3.1 + t) * cl(L / 4)), (.62 + .34 * ((i * 7) % 5) / 5) * cl(.25 + L / 5), cl(s * 30) * cl((1 - s) * 14)) end fly(u, {T = P0 + V3(0, 5.4, -2), H = 24, y = 180, p = 20, f = .42, v = 50}, {T = P0 + V3(9.5, 2, -13), H = 56, y = 168, p = 55, f = .47}, "glide")')
clip(69, "H = 58, y = 180, p = 3, f = .33, v = 46}, {H = 26, p = 1, f = .33}", "H = 66, y = 180, p = 27, f = .35, v = 46}, {H = 34, p = 17, f = .34}")
# the dead need room too
clip(80, "H = 9.4, y = -14, p = 1}, {H = 8.4, y = -8}", "H = 17.5, y = -12, p = 3, f = .33}, {H = 15.5, y = -6}")
clip(81, "H = 8.4, y = -6, p = 0, v = 42}, {H = 10.6, y = 0}", "H = 15, y = -6, p = 0, v = 42}, {H = 17.5, y = 0}")
clip(82, "{T = V3(-1.1, 9.1, -40), H = 11, y = 168, p = 6, f = .33, v = 40, r = 2}, {T = V3(-1.1, 9.1, -40), H = 6.4, y = 172, p = 8, f = .35, r = 0}", "{T = V3(-.4, 9.5, -42), H = 21, y = 166, p = 4, f = .32, v = 40, r = 1.5}, {T = V3(-.4, 9.5, -42), H = 16.5, y = 172, p = 5, f = .32, r = 0}")
clip(89, "H = 15, y = 192, p = -5, f = .33, r = 2}, {H = 11, y = 184, r = 0}", "H = 23, y = 192, p = -1, f = .33, r = 1.5}, {H = 19, y = 184, p = 0, r = 0}")
clip(90, "H = 9.4, y = 170, p = -2}, {H = 8.4, y = 174}", "H = 18, y = 170, p = 0, f = .32}, {H = 16, y = 175}")
# 97: he floats up well clear of the platform, wide
clip(97, "inBub(-6, y, FZ + 3, 180, add(flo(t), {Head = {6}}))", "local hx = -13.4 + .3 * sin(t * 2) inBub(hx, y, FZ + 4, 180, add(flo(t), {Head = {6}}))")
clip(97, "{T = V3(-5, y + 4, FZ + 3), H = 20, y = 180, p = 14, f = .36, v = 46}, {H = 21, p = -2, f = .36}", "{T = V3(-5.6, mix(-2, 5, u), FZ + 2), H = 50, y = 180, p = 13, f = .4, v = 46}, {H = 46, p = 3, f = .4}")
clip(98, "H = 11.5, y = 186, p = -2}, {H = 8.4, y = 180}", "H = 20, y = 186, p = 0, f = .32}, {H = 16.5, y = 180}")
clip(99, "H = 13, y = 164, p = -7, f = .33, r = -4}, {H = 11, y = 170, r = -2}", "H = 20, y = 164, p = -3, f = .35, r = -3}, {H = 18, y = 170, r = -1.5}")
# 108: the big bubble stays around him; the new one slips out through it
clip(108, "bub(V3(0, y + 2.7, FZ - 14), 3.9, cl(1 - h * 9)) if h > .1 then burst(V3(0, y + 2.7, FZ - 14), h - .1, .5, 4.4) end mouthBubble(at(0, y, FZ - 14, 180), h - .06, 1.1, .35, -1.3)", "bub(V3(0, y + 2.7, FZ - 14), 3.9, 1, 1 + (h > 0 and .07 * sin(h * 26) * exp(-h * 4) or 0)) if h > .06 then local e = h - .06 local g = cl(e / .3) bub(V3(-2.6 * (1 - exp(-e * 2.4)), y + 4.2 + e * .7, FZ - 14 + .9 + 8.5 * (1 - exp(-e * 2))), 1.25 * (1 - (1 - g) ^ 3), 1, 1 + .1 * sin(e * 22) * exp(-e * 4)) end")
clip(108, "H = 11, y = 166, p = 2}, {H = 9.6, y = 174}", "H = 19, y = 166, p = 3, f = .35}, {H = 17, y = 174}")
# 109-112: long shots, the whole bubble in the picture
clip(109, 'fly(u, {T = V3(0, 6, FZ - 42), H = 24, y = 184, p = 4, f = .33, v = 46}, {H = 15, y = 180, p = 1, f = .34}, "ramp")', 'inBub(0, 3 + .3 * sin(t * 2), FZ - 14, 0, flo(t)) fly(u, {T = V3(-1, 6, FZ - 32), H = 50, y = 222, p = 14, f = .36, v = 46}, {T = V3(0, 6, FZ - 38), H = 38, y = 212, p = 9, f = .35}, "glide")')
clip(110, "H = 14, y = 170, p = 3, f = .33}, {H = 15.5, y = 182, p = 1}", "H = 25, y = 170, p = 5, f = .34}, {H = 23, y = 182, p = 3}")
clip(111, "H = 11.4, y = 194, p = 0, f = .34}, {H = 10, y = 188}", "H = 24, y = 194, p = 2, f = .34}, {H = 21.5, y = 188}")
clip(112, "H = 11, y = 170, p = -2, f = .33}, {H = 14, y = 174, p = 0}", "H = 21, y = 170, p = 0, f = .34}, {H = 23, y = 174, p = 1}")
# 117-118: a clear gap between Rex and the hero
clip(117, "at(-1.9, .1, 24, 180 + 8)", "at(-2.75, .1, 24, 180 + 6)"); clip(117, "at(1.9, .1, 24, 180 - 14 * k)", "at(2.75, .1, 24, 180 - 12 * k)"); clip(117, "RA = {20 + 16 * k, 0, 6}", "RA = {20 + 16 * k, 0, -3}"); clip(117, "bub(V3(-3.6, 8 ", "bub(V3(-5, 8.6 ")
clip(117, "H = 17, y = 186, p = 3, f = .33}, {H = 14, y = 181, p = 2}", "H = 22, y = 185, p = 4, f = .33}, {H = 19.5, y = 181, p = 3}")
clip(118, "at(-1.6, .1, 24, 180 + 6)", "at(-2.6, .1, 24, 180 + 5)"); clip(118, "CF(1.9 - .3 * l, .1, 24)", "CF(2.75, .1, 24)"); clip(118, "Torso = {-3, 0, -7 * l}", "Torso = {-3, 0, -4 * l}"); clip(118, "bub(V3(-3.4, 7.6 ", "bub(V3(-4.8, 8.4 ")
clip(118, "H = 14, y = 174, p = 1, f = .33}, {H = 12.4, y = 178}", "H = 20, y = 175, p = 3, f = .33}, {H = 18, y = 178, p = 2}")
# family photo for the walls (t = 950)
clip(900, "light(\"room\")", 'light("day") if t >= 950 then pose("Dad", at(-2.6, .1, 24.8, 172), {RA = {10}, LA = {10}}) face("Dad", "smile") pose("Mom", at(2.6, .1, 24.8, 188), {RA = {10}, LA = {10}}) face("Mom", "joy") pose("Hero", at(-1.2, .1, 22.6 + 5, 178), {RA = {10}, LA = {150, 0, -12}}) face("Hero", "joy") pose("Lily", at(1.4, .1, 27.6, 184), {RA = {60, 0, -30}, LA = {60, 0, 30}}) face("Lily", "joy") place(TV, CF(0, -300, -64)) fly(0, {T = V3(0, 4.2, 26), H = 13, y = 180, p = 2, f = .5, v = 30}) return end light("room")')
open(R + "film.luau", "w", encoding="utf-8", newline="\n").write(A); open(R + "film2.luau", "w", encoding="utf-8", newline="\n").write(B); print("ok")

