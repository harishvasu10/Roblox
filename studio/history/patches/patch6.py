"""Clothes: the marbled pattern and stitched cuffs belong to the hero only; everybody else gets their own outfit."""
import os, math, re, random
from PIL import Image, ImageDraw, ImageFont
from patch_util import edit
OUT = os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "version-f4c79f07a7ec40d0", "content", "bubbleboy")
S = 512
def new(): return Image.new("RGBA", (S, S), (255, 255, 255, 0))
def save(im, n): im.save(os.path.join(OUT, n + ".png"))
W, K = (255, 255, 255), (0, 0, 0)
im = new(); d = ImageDraw.Draw(im); d.rectangle((0, 0, S, S // 2 - 1), fill=(*W, 235)); save(im, "pat_stripe")
im = new(); d = ImageDraw.Draw(im); [d.rectangle((x, 0, x + 9, S), fill=(*W, 150)) for x in range(20, S, 128)]; save(im, "pat_pin")
im = new(); p = im.load()
for y in range(S):
    for x in range(S):
        a = (x % 256 < 128) + (y % 256 < 128); l = 110 < 0
        thin = (x % 256) in range(184, 196) or (y % 256) in range(184, 196)
        p[x, y] = (*W, 170) if thin else (*K, (0, 70, 140)[a])
save(im, "pat_plaid")
im = new(); d = ImageDraw.Draw(im); [d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=(*W, 240)) for x, y in ((128, 128), (384, 128), (0, 384), (256, 384), (512, 384))]; save(im, "pat_dots")
im = new(); d = ImageDraw.Draw(im); [d.polygon([(x, 256), (x + 64, 160), (x + 128, 256), (x + 128, 330), (x + 64, 234), (x, 330)], fill=(*W, 235)) for x in range(0, S, 128)]; save(im, "pat_zig")
im = new(); d = ImageDraw.Draw(im); [d.polygon([(x + 128, 0), (x + 230, 256), (x + 128, 512), (x + 26, 256)], fill=(*K, 85)) for x in (0, 256)]; save(im, "pat_argyle")
def poly(n, f): im = new(); f(ImageDraw.Draw(im)); save(im, "print_" + n)
star = [(256 + (215 if i % 2 == 0 else 92) * math.sin(i * math.pi / 5), 266 - (215 if i % 2 == 0 else 92) * math.cos(i * math.pi / 5)) for i in range(10)]
poly("star", lambda d: d.polygon(star, fill=(255, 255, 255, 255)))
poly("bolt", lambda d: d.polygon([(300, 30), (120, 290), (240, 290), (190, 490), (400, 205), (275, 205)], fill=(255, 214, 50, 255)))
poly("heart", lambda d: (d.ellipse((70, 90, 270, 290), fill=(255, 255, 255, 255)), d.ellipse((242, 90, 442, 290), fill=(255, 255, 255, 255)), d.polygon([(85, 240), (427, 240), (256, 455)], fill=(255, 255, 255, 255))))
poly("sun", lambda d: (d.ellipse((90, 90, 422, 422), fill=(255, 176, 60, 255)), [d.rectangle((60, y, 452, y + h), fill=(255, 255, 255, 0)) for y, h in ((270, 12), (315, 18), (365, 24))]))
poly("mount", lambda d: (d.polygon([(40, 420), (200, 130), (300, 310), (350, 230), (472, 420)], fill=(255, 255, 255, 255)),))
F = ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 440)
for n in ("7", "10", "23", "4"):
    im = new(); d = ImageDraw.Draw(im); b = d.textbbox((0, 0), n, font=F, stroke_width=10); d.text(((S - b[2] - b[0]) / 2, (S - b[3] - b[1]) / 2), n, font=F, fill=(255, 255, 255, 255), stroke_width=10, stroke_fill=(20, 20, 26, 255)); save(im, "print_" + n)

edit("../src/cast.luau", [
    ("local function cloth(p, tex, tr)\n", """local function pat(p, t, st) if t then for _, f in Enum.NormalId:GetEnumItems() do local x = Instance.new("Texture") x.Texture = TEX .. "pat_" .. t .. ".png" x.StudsPerTileU = st * s x.StudsPerTileV = st * s x.Face = f x.Parent = p end end end
	local function cloth(p, tex, tr)
		if not o.hero then return end -- this marbled pattern is the hero's alone
"""),
    ("if o.fold", "if o.fold") if False else ("cu = part(a, V3(1.12, .22, 1.12), CF(0, 1.02 - len, 0), o.cuff or o.sleeve:Lerp(C3(0, 0, 0), .3), M.Fabric)\n", "cu = part(a, V3(1.12, o.hero and .22 or .12, 1.12), CF(0, 1.02 - len, 0), o.cuff or o.sleeve:Lerp(C3(0, 0, 0), .18), M.Fabric) if not o.plainSleeve then pat(sl, o.pat, o.st or 1) end\n"),
    ('for _, f in {"Front", "Back", "Left", "Right"} do local d = Instance.new("Decal") d.Texture = TEX .. "stitch.png"', 'if o.hero then for _, f in {"Front", "Back", "Left", "Right"} do local d = Instance.new("Decal") d.Texture = TEX .. "stitch.png"'),
    ("d.Transparency = .25 d.Parent = cu end\n", "d.Transparency = .25 d.Parent = cu end end\n"),
    ("cloth(part(\"Torso\", V3(2.06, 2.04, 1.06), CF(0, .01, 0), o.shirt, M.Fabric), o.fold or \"folds2.png\")", """local b = part("Torso", V3(2.06, 2.04, 1.06), CF(0, .01, 0), o.shirt, M.Fabric) pat(b, o.pat, o.st or 1)
		part("Torso", V3(1.1, .1, 1.09), CF(0, 1, 0), o.collar or o.shirt:Lerp(C3(0, 0, 0), .2))
		if o.print then local g = part("Torso", V3(1.15, 1.15, .02), CF(0, .15, -.545), o.shirt) g.Transparency = 1 local d = Instance.new("Decal") d.Texture = TEX .. "print_" .. o.print .. ".png" d.Color3 = o.ink or C3(255, 255, 255) d.Face = Enum.NormalId.Front d.Parent = g end
		if o.vest then for _, sx in {-1, 1} do part("Torso", V3(.66, 2.06, .12), CF(sx * .72, -.01, -.57), o.vest) part("Torso", V3(.06, 2.06, 1.2), CF(sx * 1.04, -.01, 0), o.vest) end part("Torso", V3(2.12, 2.06, .1), CF(0, -.01, .57), o.vest) end
		if o.bib then part("Torso", V3(2.1, .75, 1.1), CF(0, -.66, 0), o.bib) part("Torso", V3(1.3, 1.05, .09), CF(0, .1, -.56), o.bib) part("Torso", V3(.6, .4, .05), CF(0, .15, -.62), o.bib:Lerp(C3(0, 0, 0), .2)) for _, sx in {-1, 1} do part("Torso", V3(.24, .5, .09), CF(sx * .5, .8, -.56), o.bib) part("Torso", V3(.24, 1.5, .09), CF(sx * .5, .3, .56), o.bib) part("Torso", V3(.14, .14, .06), CF(sx * .5, .55, -.62), C3(230, 200, 110)) end end
		if o.hood then part("Torso", V3(1.5, .5, .42), CF(0, .95, .62), o.hood) for _, sx in {-1, 1} do part("Torso", V3(.06, .6, .05), CF(sx * .22, .62, -.56), C3(245, 245, 240)) end part("Torso", V3(1.15, .55, .08), CF(0, -.55, -.55), o.hood) end
		if o.tie then part("Torso", V3(.26, 1.15, .06), CF(0, .3, -.56), o.tie) end
		if o.zip then part("Torso", V3(.08, 2.04, .05), CF(0, 0, -.55), o.zip) end
		if o.belt then part("Torso", V3(2.1, .2, 1.1), CF(0, -.92, 0), o.belt) part("Torso", V3(.32, .24, .06), CF(0, -.92, -.56), C3(222, 186, 92)) end"""),
    ('rig("Hero", {', 'rig("Hero", {hero = true, '), ('rig("HeroWindow", {', 'rig("HeroWindow", {hero = true, '),
    ("tee = C3(250, 250, 250), jacket = C3(38, 142, 150), sleeve = C3(38, 142, 150), cuff = C3(28, 92, 98), pants = C3(44, 43, 49)", "tee = C3(20, 20, 22), jacket = C3(0, 186, 176), sleeve = C3(0, 186, 176), cuff = C3(0, 122, 118), pants = C3(14, 14, 15)"),
    ("fold = \"folds2.png\"}", "pat = \"pin\"}"),
    ('shirt = C3(228, 116, 52), pocket = true, sleeve = C3(228, 116, 52), pants = C3(66, 92, 134)', 'shirt = C3(214, 84, 48), pat = "plaid", st = 1, sleeve = C3(214, 84, 48), pants = C3(66, 92, 134), belt = C3(92, 60, 40)'),
    ('shirt = C3(244, 196, 72), band = C3(250, 250, 245), sleeve = C3(244, 196, 72)', 'shirt = C3(250, 250, 245), print = "10", ink = C3(255, 120, 130), sleeve = C3(244, 180, 40)'),
    ('shirt = C3(200, 44, 48), band = C3(248, 248, 248), sleeve = C3(200, 44, 48)', 'shirt = C3(206, 36, 44), print = "7", collar = C3(250, 250, 250), cuff = C3(250, 250, 250), sleeve = C3(206, 36, 44)'),
])
t = open("../src/cast.luau", encoding="utf-8").read()
a = t.index("local sh = {C3("); b = t.index("-- the kid as static blocks")
t = t[:a] + '''local ha = {{"dad", "brown"}, {"mom", "dark"}, {"hero", "brown"}, {"lily", "brown"}, {"dad", "blonde"}, {"mom", "ginger"}, {"hero", "ginger"}, {"lily", "dark"}, {"dad", "dark"}, {"mom", "brown"}}
local jean, navy, khaki, grey, black, wht = C3(66, 98, 150), C3(38, 48, 78), C3(176, 146, 104), C3(118, 122, 130), C3(34, 34, 38), C3(248, 248, 244)
local FIT = {
	{shirt = C3(70, 120, 196), pat = "stripe", st = .7, sleeve = C3(70, 120, 196), short = true, pants = khaki},
	{shirt = C3(246, 214, 222), sleeve = C3(246, 214, 222), skirt = C3(150, 96, 176), shoe = C3(150, 96, 176)},
	{shirt = C3(92, 160, 104), hood = C3(74, 134, 86), sleeve = C3(92, 160, 104), pants = jean},
	{shirt = C3(250, 206, 84), pat = "dots", st = .9, sleeve = C3(250, 206, 84), short = true, bib = C3(62, 92, 146), pants = C3(62, 92, 146), shoe = C3(200, 60, 56)},
	{shirt = wht, sleeve = wht, tie = C3(180, 40, 48), vest = C3(48, 58, 92), pants = navy, shoe = C3(70, 46, 34)},
	{shirt = C3(232, 104, 128), print = "heart", sleeve = wht, short = true, pants = jean, shoe = C3(236, 110, 140)},
	{shirt = C3(48, 50, 58), print = "bolt", sleeve = C3(48, 50, 58), short = true, pants = grey, shoe = C3(240, 190, 50)},
	{shirt = C3(238, 134, 60), sleeve = C3(238, 134, 60), short = true, skirt = C3(238, 134, 60), pat = "dots", st = .8, shoe = wht},
	{shirt = C3(176, 44, 54), zip = C3(240, 240, 235), sleeve = wht, cuff = C3(176, 44, 54), pants = black},
	{shirt = C3(120, 88, 170), pat = "zig", st = 2, sleeve = C3(120, 88, 170), plainSleeve = true, pants = black},
	{shirt = C3(150, 110, 76), pat = "plaid", st = 1, sleeve = C3(150, 110, 76), pants = navy, belt = C3(74, 48, 34)},
	{shirt = C3(120, 204, 190), print = "star", sleeve = C3(120, 204, 190), short = true, pants = wht},
	{shirt = C3(236, 232, 220), print = "sun", sleeve = C3(210, 90, 70), pants = C3(104, 84, 66)},
	{shirt = C3(200, 60, 66), pat = "stripe", st = .5, sleeve = C3(200, 60, 66), skirt = C3(52, 62, 96), shoe = C3(200, 60, 66)},
	{shirt = C3(54, 96, 84), print = "mount", sleeve = C3(54, 96, 84), pants = khaki, shoe = C3(120, 78, 50)},
	{shirt = C3(90, 170, 226), hood = C3(66, 140, 196), sleeve = C3(90, 170, 226), pants = grey},
	{shirt = C3(250, 250, 246), print = "23", ink = C3(90, 140, 230), sleeve = C3(70, 110, 200), short = true, pants = C3(70, 110, 200)},
	{shirt = C3(250, 196, 206), pat = "argyle", st = 1, sleeve = C3(250, 196, 206), pants = C3(120, 70, 96)},
	{shirt = C3(178, 176, 60), print = "4", sleeve = C3(178, 176, 60), short = true, pants = black},
	{shirt = C3(64, 66, 74), vest = C3(226, 120, 56), sleeve = C3(64, 66, 74), pants = jean},
}
for i = 1, 20 do local f = FIT[i] f.scale = .9 + (i * 7 % 5) * .03 f.skin = sk[(i * 3) % 5 + 1] f.hair = ha[(i - 1) % 10 + 1] if f.skirt then f.pants = f.skin end rig("Kid" .. i, f) end
''' + t[b:]
open("../src/cast.luau", "w", encoding="utf-8").write(t)
