# sixth part of the v3 changes, run by v3patch.py after v3e.py
def once(name, a, b):   # files that are not rebuilt from before_review_v3: change them one time only
    p = R + "src/" + name; t = open(p, encoding="utf-8").read()
    if b in t: return
    assert t.count(a) == 1, (name, t.count(a), a[:80]); wr(p, t.replace(a, b))
################################ the reason why he hung in the air and flipped: mixing two poses could hand back the pose table itself, a jump then wrote its height into "stand" for the rest of the film
once("LockerMan.luau", "function LM.mix(a, b, k) if k <= 0 then return a elseif k >= 1 then return b end", "function LM.mix(a, b, k) if k <= 0 then return table.clone(a) elseif k >= 1 then return table.clone(b) end")
################################ 143: the black arms wind round his wrists, ankles and neck and drag them into the open chest
once("Arms.luau", "local P = AR.path(i, t, target, wrap) local fine, acc = {}, {0} for q = 0, 120 do fine[q + 1] = cr(P, q / 120)", "local P = AR.path(i, t, target, wrap) local G = AR.grab and AR.grab > 0 and AR.limb(i, t) or nil local fine, acc = {}, {0} for q = 0, 120 do fine[q + 1] = cr(P, q / 120) if G then fine[q + 1] = fine[q + 1]:Lerp(cr(G, q / 120), AR.grab) end")
once("Arms.luau", "function AR.go(i, k, t, target, wrap)", '''-- his own limbs: from the gap over the edge to the limb, then three turns round it
local LIMB = {{"foR", "paR", .95}, {"foL", "paL", .95}, {"shR", "ftR", 1.0}, {"shL", "ftL", 1.0}, {"neck2", "neck4", 1.15}, {"neck3", "head", 1.25}}
function AR.limb(i, t) local ch, K = LM.F.chest, LM.SCALE local row = (i - 1) / (N - 1) local g = (ch * CF((-.95 + .1 * (i % 2)) * K, (1.5 - row * 3.6) * K, -.1 * K)).Position local out = (ch * CF((-.98 + .1 * (i % 2)) * K, (1.35 - row * 3.6) * K, -2.0 * K)).Position
	local l = LIMB[i] local A, B = LM.F[l[1]].Position, LM.F[l[2]].Position local d = B - A if d.Magnitude < .2 then d = V3(0, .2, 0) end local ax = d.Unit local x = ax:Cross(math.abs(ax.Z) > .9 and V3(1, 0, 0) or V3(0, 0, 1)).Unit local y = ax:Cross(x) local far = math.min(1, (A - g).Magnitude / 4) local a0 = i * 1.3 + .15 * sin(t * 9 + i)
	local pts = {g, g:Lerp(out, .6), out, out:Lerp(A, .55) + V3(0, .5 * sin(t * 7 + i), -.9) * far} for k = 0, 14 do local u = k / 14 local a = a0 + u * 3 * 6.283 pts[#pts + 1] = A + d * (.12 + .78 * u) + (x * cos(a) + y * sin(a)) * l[3] * math.max(.12, far) end return pts end
function AR.go(i, k, t, target, wrap)''')
once("Moves.luau", "return O, p, {k = ss(.1, .9, t) * (1 - ss(2.0, 2.65, t)), target = V3(0, 0, -7.5)} end}", "return O, p, {k = 1 - ss(2.5, 2.8, t), target = V3(0, 0, -8.5)} end}")
D.r('man("pulled", .3 + u * 2.75)', 'local tp = .3 + u * 2.75 K.AR.grab = ss(.3, .72, tp) man("pulled", tp) K.AR.grab = nil')
# the camera of 141 to 144 looks at the middle of his body
X.r('{q(142), V3(15.5, 19, -26), V3(0, 8.6, -4), 70, 2}, {q(143), V3(12.5, 11, -20), V3(0, 9, -4), 70, 1}, {q(144), V3(6.6, 6, -14.6), V3(-.4, 6, -1), 68, 0}}, {hero', '{q(142), V3(15.5, 19, -26), V3(0, 8.6, -2), 70, 2}, {q(143), V3(12.5, 11, -20), V3(0, 9, .3), 70, 1}, {q(144), V3(8.6, 7, -21), V3(0, 5.6, .3), 68, 0}}, {near = 9, see = {{V3(0, 3.5, -1), 0, 99, 6}}, hero')
X.r('{q(144), V3(-6, 9.6, -21), V3(0, 4.6, -1), 68, -3}, {q(145), V3(-9.6, 13, -31), V3(0, 3.6, -4), 70, 0}}, {near = 4', '{q(144), V3(-6, 9.6, -21), V3(0, 4.6, .3), 68, -3}, {q(145), V3(-9.6, 13, -31), V3(0, 3.6, .3), 70, 0}}, {near = 9, see = {{V3(0, 2.5, -1), 0, 99, 5}}')
################################ 129, 130: one quick breath, then on the first picture of the scream he shoots up, turned to us, mouth wide open
i = D.t.index('C[129] = {'); D.t = D.t[:i] + D.t[i:].replace('local k = ss(.35, .95, u) K.hero({Torso = {10 * k}, Head = {10 * k + 2, 0, 0}, RA = {-16 * k, 0, 8 + 14 * k}, LA = {-16 * k, 0, -8 - 14 * k}, off = V3(0, .06 * k, 0)}', 'local k = ss(.12, .78, u) K.hero({Torso = {13 * k}, Head = {14 * k + 2, 0, 0}, RA = {-26 * k, 0, 8 + 22 * k}, LA = {-26 * k, 0, -8 - 22 * k}, off = V3(0, .10 * k, 0)}', 1)
D.r('K.hero(AC.scream(t, 1), t, "yell", 0, 0, HZ - 3)', '''local s = t + 1 / 30 local k = clamp(s / .13, 0, 1) k = 1 - (1 - k) ^ 2 local v = clamp(s / .60, 0, 1) local land = clamp((s - .60) / .10, 0, 1) * (1 - ss(.72, .92, s)) local j = sin(t * 70) * (1 - ss(.7, .9, s))
	K.hero({off = V3(0, 3.1 * 4 * v * (1 - v) - .30 * land, 0), Torso = {8 * k - 14 * land, 0, 1.5 * j}, Head = {20 * k - 8 * land, 0, 2 * j}, RA = {38 * k, 0, 112 * k + 5 * j}, LA = {38 * k, 0, -112 * k + 5 * j}, RL = {(-16 * (1 - v) + 26 * land) * k, 0, 34 * k * (1 - v) + 6}, LL = {(22 * (1 - v) + 26 * land) * k, 0, -34 * k * (1 - v) - 6}}, t, "yell", 0, 0, HZ - 3)''')
X.r('{q(130), V3(1.6, 2.2, -25), V3(0, 6.6, -12), 72, -2}, {q(130, .35), V3(.6, 4.4, -36), V3(0, 8, -9), 74, 3}, {q(131), V3(0, 6.6, -45), V3(0, 8.4, -8), 72, 0}}, {lone = true, nolily = true, still = true, hero = function(T, n) return {0, -17, n == 130 and 0 or 180} end, from = V3(5, 5, -10), focus = V3(0, 4, -17), hb = 1})',
    '{q(130), V3(1.6, 2.2, -25), V3(0, 6.6, -12), 72, -2}}, {lone = true, nolily = true, still = true, hero = {0, -17, 180}, from = V3(5, 5, -10), focus = V3(0, 4, -17), hb = 1})\ntake(130, 130, {{q(130), V3(.9, 4.0, -35), V3(0, 7.6, -9.6), 73, -2}, {q(130, .35), V3(.6, 4.8, -38.5), V3(0, 8, -9), 74, 2}, {q(131), V3(0, 6.6, -45), V3(0, 8.4, -8), 72, 0}}, {lone = true, nolily = true, still = true, hero = {0, -17, 0}, from = V3(4, 4, -10), focus = V3(0, 4, -17), hb = 1})')
################################ 113: his mouth opens on the real "Boo" (128.86 s)
i = D.t.index('C[113] = {'); j = D.t.index('C[114] = {'); s_ = D.t[i:j]
for a_, b_, k_ in (('ss(.34, .42, u)', 'ss(.545, .60, u)', 1), ('.36 * D', '.555 * D', 2)): assert s_.count(a_) == k_, (a_, s_.count(a_)); s_ = s_.replace(a_, b_)
D.t = D.t[:i] + s_ + D.t[j:]
X.r('{q(113, .32), V3(-17.8, 5.8, -12.4), V3(0, 6, -11.4), 65, 0}, {q(113, .6)', '{q(113, .53), V3(-17.6, 5.8, -12.5), V3(0, 6, -11.4), 65, 0}, {q(113, .78)')
X.r('take(127, 130, {', 'take(127, 129, {')
################################ 86: straight at the wall of name lockers, Lag and Lily before it; he is not in this picture. 87: the wide view, he is back whole
i = X.t.index('take(86, 87, {{q(86)'); j = X.t.index('\n', i); l_ = X.t[i:j]; k = l_.index('{q(87), V3(-8.0'); assert l_.count('{q(86), V3(-8.4, 9.4, -30), V3(3, 8, 10), 68, -1}, ') == 1
X.t = X.t[:i] + '''take(86, 86, {{q(86), V3(6.8, 10.6, -8.6), V3(6.4, 4.2, 15), 67, -2}, {q(87), V3(1.0, 10.8, -9), V3(1.4, 4.2, 15), 67, 1}}, {lone = true, man = false, hero = {5.0, 2.2, 176}, lily = {1.4, 2.6, 184}, from = V3(4, 7, -9), focus = V3(3.2, 3, 2.4), hb = 1, run = function(T, n) K.seven(T - q(86)) ST.key(V3(4, 13, -8), V3(3.4, 4.2, 15), C3(230, 234, 250), 1.9, 60, 120) end})
''' + l_.replace('take(86, 87', 'take(87, 87').replace('{q(86), V3(-8.4, 9.4, -30), V3(3, 8, 10), 68, -1}, ', '') + X.t[j:]
wr(R + "src/Clips3.luau", D.t); wr(R + "tools/v2parts/film_takes.luau", X.t)
################################ cuts on the real words (measured in the voice)
NEWCUT = {15: 541, 68: 2445, 70: 2522, 87: 3061, 100: 3466, 105: 3599, 117: 3959, 130: 4313, 144: 4804}
