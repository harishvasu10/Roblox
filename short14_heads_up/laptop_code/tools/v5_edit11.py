"""one time: round 2b"""
import random, math
T = "SHORT14_FOLDER\\tools\\"
def ed(f, L):
    t = open(T + f, encoding="utf-8-sig").read()
    for a, b in L: assert t.count(a) == 1, (f, t.count(a), a[:70]); t = t.replace(a, b)
    open(T + f, "w", encoding="utf-8", newline="").write(t); print(f, len(L))
ed("v5_shots1.lua.txt", [
 ("{{-17.4, 26.6, .9, 30}, {-11.2, 24.4, .8, -20}}", "{{-17.0, 31.8, .40, 30}, {-10.7, 32.8, .34, -20}}"),
 ("snap(t, .4, .7), {Head = {-20 * snap(t, .4, .7), 0, 5}", "1, {Head = {-20 * snap(t, .4, .7), 0, 5}"),
 ("bar(12, sh + V3(-.015, .06, 0), sh + V3(-.07, .02, 0), .05)", "bar(12, sh, hp, .11)"),
 ("* ANG(0, 0, .10) hd[2]", "hd[2]"), ("(hp + V3(-.095, .012, 0))", "(hp + V3(-.095, .006, 0))"),
 ("bar(13, hp + V3(-.075, -.018, 0), hp + V3(-.128, -.040, 0), .040) bar(14, hp + V3(-.118, -.036, 0), hp + V3(-.140, -.078, 0), .026)", "bar(13, hp + V3(-.06, -.030, 0), hp + V3(-.116, -.030, 0), .034) bar(14, hp + V3(-.104, -.036, 0), hp + V3(-.110, -.074, 0), .022)"),
])
ed("v5_shots5.lua.txt", [
 ("return V3(-.10, .11, -.90), V3(-.12, .12, -1.06) end)", "return V3(.03, .11, -.92), V3(.01, .12, -1.08) end)"),
 ("o.to = V3(8.5, lerp(27, 17, u), 30)", "o.to = V3(15, lerp(29, 19, u), 34)"),
 ("return V3(-1.10, .30, -2.30), V3(-1.04, .29, -2.15), 1, .17, 68 end)", "return V3(-.12, .30, -2.40), V3(-.06, .29, -2.25), 1, -.13, 68 end)"),
 ("o.to = V3(-6.5, lerp(11, 9.5, u), 8) end, function() return V3(-.22, .15, -.74), V3(-.18, .13, -.62) end)", "PE.show(\"Hero\", \"Snail\", true) o.to = V3(-8.5, lerp(11, 9.5, u), 10) end, function() return V3(.07, .15, -.80), V3(.06, .14, -.70) end)"),
 ("o.to = V3(-6.5, 9.5, 8) o.jaw = .10", "PE.show(\"Hero\", \"Snail\", true) o.to = V3(-8.5, 9.5, 10) o.jaw = .10"),
])
ed("v5_shots6.lua.txt", [
 ("{{-7.9, .2}, {-.1, .2}, {-8.0, 4.0}, {0, 4.0}, {-5.7, 5.6}, {-2.3, 5.6}}", "{{-7.7, -1.9}, {-.3, -1.9}, {-7.6, 2.0}, {-.4, 2.0}, {-5.9, 4.4}, {-2.1, 4.4}}"),
 ("V3(-4.4, 6.4, -15.4), V3(-4.2, 5.4, -13.6)", "V3(-4.4, 6.6, -18.6), V3(-4.2, 5.6, -16.8)"),
 ("V3(hx + 15.6, 5.2, -7.4), V3(hx + 14.0, 5.0, -6.4), V3(hx + .4, 4.4, 0), V3(hx + .4, 4.7, 0), {fov = 54", "V3(hx + 16.4, 5.4, -2.2), V3(hx + 14.8, 5.2, -1.4), V3(hx + .4, 4.4, .2), V3(hx + .4, 4.7, .2), {fov = 54"),
 ("K.cam(A(2.7, 1.0, 1.6, 7.4, 0), nil, {sizeMul = .84, py = .04, el = 5})", "K.cam(A(3.2, 1.0, 1.6, 7.4, 0), nil, {sizeMul = 1.0, py = .04, el = 5})"),
 ("PL.foamk = .16 s57(...)", "PL.foamk = .5 s57(...) PL.foamsoft = true"),
 ("function K.world(...) PL.foamk = nil w0(...) end", "function K.world(...) w0(...) end"),
 ("lerp(18, -3.4, e), lerp(44, 4.22, q), lerp(20, .8, e)", "lerp(18, -2.6, e), lerp(44, 4.22, q), lerp(20, 2.2, e)"),
 ("V3(3.7, 4.75, -7.4), V3(3.5, 4.65, -6.4), h, h, {fov = 66", "V3(4.6, 5.3, -12.0), V3(4.4, 5.2, -11.0), h, h, {fov = 54"),
 ("A(BR.X, BR.Y - .08, BR.Z, .50, 0), A(BR.X, BR.Y - .08, BR.Z, .74, 0), {el = 38", "A(BR.X, BR.Y - .04, BR.Z, .34, 0), A(BR.X, BR.Y - .06, BR.Z, .52, 0), {el = 38"),
 ("A(BT.X, BT.Y - .7, BT.Z, 2.4, 180), nil, {el = 16, sizeMul = .95, fcol = NIGHT}", "A(BT.X, BT.Y - .35, BT.Z, 1.25, 180), nil, {el = 40, sizeMul = .95, fcol = NIGHT, fill = 1.2}"),
 ("K.free(h - d * .80 + sd * .30 + up * .34, h - d * .72 + sd * .30 + up * .33, h + d * 2 + sd * .28 + up * .12, h + d * 2 + sd * .28 + up * .12, {fov = 50", "K.free(h - d * .92 + sd * .10 + up * .30, h - d * .84 + sd * .10 + up * .29, h + d * 2 + sd * .22 + up * .12, h + d * 2 + sd * .22 + up * .12, {fov = 50"),
 ("CF(.02, .272, -1.63)", "CF(-.05, .272, -1.63)"), ("d * CF(-.12, lerp(.44, .535, go)", "d * CF(-.165, lerp(.44, .545, go)"),
 # fur of the shadow arm: a row of points instead of bristles
 ("for i = 0, 8 do local p = eb + d * (.05 + i * .20) for _, q in {-1, 1} do local n = s * q local L = .34 + .12 * r(i, 3 + q) bar(p + n * .38, p + n * (.42 + L) - d * (.16 + .1 * r(i, 6)), .13) bar(p + n * (.40 + L * .6) - d * .08, p + n * (.44 + L * 1.35) - d * .30, .06) end end",
  "for i = 0, 7 do local p = eb + d * (.02 + i * .235) for _, q in {-1, 1} do local n = s * q local L = .10 + .10 * r(i, 3 + q) for k, w in {{0, .34}, {.09, .24}, {.17, .14}, {.24, .07}} do local c = p + n * (.36 + L * .5 + w[1]) - d * w[1] * .9 bar(c - (n - d).Unit * .10, c + (n - d).Unit * .10, w[2]) end end end"),
 ("for i = 1, 90 do SB[i]", "for i = 1, 130 do SB[i]"),
 ("K.who(\"Hero\", 1, 12.6, 0, 3.4, 160", "K.who(\"Hero\", 1, 11.6, 0, 4.2, 168"),
 ("for i = 1, 9 do K.puff(V3(-46 + i * 9 + 3 * r(i, 3), 82 + 9 * r(i, 1), 74 + 10 * r(i, 2)), .20 + .10 * r(i, 5), 7 + 4 * r(i, 4), C3(255, 255, 255), 5) end", ""),
 ("lerp(72, 112, up) - 72 * dn", "lerp(70, 98, up) - 64 * dn"),
 ("V3(30, 13, -92), V3(27, 12, -84), V3(-22, 44, 52), V3(-22, 44, 52), {fov = 58", "V3(20, 9, -62), V3(18, 8, -56), V3(-24, 44, 52), V3(-24, 44, 52), {fov = 64"),
 ("rise = snap(x, -.25, .30)", "rise = 1"),
 ("fcol = C3(236, 246, 255), fill = 1.5})", "fcol = C3(236, 246, 255), fill = 1.0})"), ("o.fill = 1.6 end", "o.fill = 1.0 end"),
])
t = open(T + "v5_shots6.lua.txt", encoding="utf-8").read().rstrip("\n") + '''
	-- in the pickle jar the glass is clear: nothing of the stove shines through like a second lid. The gulls are real birds
	do local w0 = K.world function K.world(...) w0(...) local O = PL.O if O.jar then for i = 1, 2 do O.jar[i][1].Material = Enum.Material.SmoothPlastic O.jar[i][1].Transparency = i == 1 and .72 or .60 end end
		if O.foam then local soft = PL.foamsoft for i, q in O.foam do local x = q[3] local id = (soft and "rbxasset://bubbleboy/s12_q5_foams" or "rbxasset://bubbleboy/s12_q5_foam") .. i % 2 .. ".png" if x.Texture ~= id then x.Texture = id end end end PL.foamsoft, PL.foamk = nil, nil end end
	function K.gulls(n, c, sp) for i = 1, math.min(n or 6, 7) do local function at(q) local a = q * .22 + i * 1.3 return (c or V3(0, 24, 50)) + V3(cos(a + i) * (16 + i * 5), 3 * sin(q * .7 + i) + i * 1.6, sin(a + i) * 14) end K.bird(i, at(K.now), at(K.now + .05) - at(K.now), 1.7, K.now * .45 + i) end end
	do local NOGU = {[82] = 1, [83] = 1, [84] = 1, [85] = 1, [86] = 1, [87] = 1} local g0 = K.gulls function K.gulls(...) if NOGU[K.n] then return end return g0(...) end end
'''; open(T + "v5_shots6.lua.txt", "w", encoding="utf-8", newline="").write(t)
t = open(T + "v5_fix.py", encoding="utf-8-sig").read(); a = "O.wet.CFrame = zc(w * CF(0, .03, 0) + SN * (-6.2 + .5 * sin(t * 1.1 - .6)))"; print("wet", t.count(a))
t = t.replace(a, "O.wet.CFrame = zc(w * CF(0, .03, 0) + SN * (-3.6 + .5 * sin(t * 1.1 - .6))) * ANG(0, math.pi, 0)"); open(T + "v5_fix.py", "w", encoding="utf-8", newline="").write(t)
# soft foam: the old lines blurred, broken up by slow noise
from PIL import Image, ImageFilter, ImageChops
A = "SHORT14_FOLDER/assets/bubbleboy/"; B = "HOME_FOLDER/AppData/Local/Roblox/Versions/version-f5b76192db064e09/content/bubbleboy/"; random.seed(5)
def noise(W, H, nx, ny):
    g = Image.new("L", (nx, ny)); g.putdata([random.randrange(256) for _ in range(nx * ny)]); w = Image.new("L", (nx * 3, ny)); [w.paste(g, (k * nx, 0)) for k in range(3)]
    return w.resize((W * 3, H), Image.BICUBIC).crop((W, 0, 2 * W, H))
for k in (0, 1):
    im = Image.open(A + f"s12_q5_foam{k}.png").convert("RGBA"); W, H = im.size; al = im.getchannel("A"); w = Image.new("L", (3 * W, H)); [w.paste(al, (q * W, 0)) for q in range(3)]
    s = w.filter(ImageFilter.GaussianBlur(9)).crop((W, 0, 2 * W, H)); f = w.filter(ImageFilter.GaussianBlur(2)).crop((W, 0, 2 * W, H)); n = Image.blend(noise(W, H, 14, 5), noise(W, H, 60, 18), .45).point(lambda v: max(0, min(255, int((v - 95) * 3.0))))
    m = ImageChops.multiply(Image.blend(s, f, .30), n).point(lambda v: min(255, int(v * 1.25))); o = Image.new("RGBA", (W, H), (250, 253, 255, 0)); o.putalpha(m)
    for d in (A, B): o.save(d + f"s12_q5_foams{k}.png")
