# fourth part of the v3 changes, run by v3patch.py after v3c.py
################################ windows: trees everywhere, the moon in exactly one, always the same (long wall, farthest from the lamp)
FI.r('local FAR = CF(0, -500, 0)', 'do local far = nil for _, q in ST.panes do local p = q[1].Position if math.abs(p.X) > 30 and p.X > 0 and (not far or p.Z < far[1].Position.Z) then far = q end end ST.moonPane = far or ST.panes[1] ST.moonPane[3].Image = "rbxasset://bubbleboy/lm_window_onemoon.png" end local FAR = CF(0, -500, 0)')
# his body never without his head: in these pictures of the kids' clips he is taken out of the room
FI.r('K.cupOut = nil ', 'K.cupOut = nil if not K.noaim and HIDE[math.floor(t * 30 + .01)] then LM.pose(FAR, LM.POSES.stand) if K.arms then AR.hide() end end ')
FI.r('local ss = PE.ss', 'local HIDE = (RS:FindFirstChild("Aim") and require(RS.Aim) or {}).hide or {} local ss = PE.ss')
wr(R + "src/Film.luau", FI.t)
# 76, 77: both stand in front of the tips of his claws
X.r('hero = {3.2, -19.4, 0}, lily = {-4.6, -20.2, 170}, far = 16, manAt', 'hero = {2.7, -23.3, 0}, lily = {-2.7, -23.6, 176}, far = 16, manAt')
# 78, 79: Lily stands clear of Lag
X.r('lily = {5.4, -15.6, 170}, focus = V3(0, 3, HZ)', 'hero = {-8, -11.2, 180}, lily = {-5, -15.2, 170}, focus = V3(0, 3, HZ)')
wr(R + "tools/v2parts/film_takes.luau", X.t)
# 76, 77: light on both from the camera's side
X.r('hero = {2.7, -23.3, 0}, lily = {-2.7, -23.6, 176}, far = 16, manAt', 'hero = {2.7, -23.3, 0}, lily = {-2.7, -23.6, 176}, far = 16, run = function() K.heroL(0, 3.6, -23.5, 3, -37, 1.25, nil, 28) end, manAt')
wr(R + "tools/v2parts/film_takes.luau", X.t)
# 145, 146: her legs on top of his, not in them
D.r('-1.24 + .14 * e - 6.6', '-1.24 - .10 * e - 6.6')
wr(R + "src/Clips3.luau", D.t)
# 8: he sits flat on the floor, bent forward: his head stays well under the table top
C.r('{off = V3(0, -1.98, 0), Torso = {-48, 0, s * .8}, Head = {44, 12 * sin(t * 3), s}, RA = {146 + s, 0, -12}, LA = {138 + s, 0, 14}, RL = {88 + 2 * s, 0, 7}, LL = {88 - 2 * s, 0, -7}}', '{off = V3(0, -3.42, 0), Torso = {-40, 0, s * .8}, Head = {38, 12 * sin(t * 3), s}, RA = {152 + s, 0, 6}, LA = {146 + s, 0, -6}, RL = {129 + s, 0, 7}, LL = {129 - s, 0, -7}}')
C.r('{V3(7.4, 2.9, 14), 7.4, -6, 2}, {V3(7.4, 2.6, 14), 5.8, 3, 1}', '{V3(7.4, 2.5, 14), 7.4, -6, 2}, {V3(7.4, 2.1, 14), 5.8, 3, 1}')
wr(R + "src/Clips1.luau", C.t)
# 78, 79: light on both; 93-95: Lily beside Lag, seen from the side
X.r('hero = {-8, -11.2, 180}, lily = {-5, -15.2, 170}, focus = V3(0, 3, HZ)', 'hero = {-8, -11.2, 180}, lily = {-5, -15.2, 170}, run = function() K.heroL(-7, 3.6, -13, -20, -19, 1.2, nil, 30) end, focus = V3(0, 3, HZ)')
X.r('66, 1}}, {lone = true, from = V3(-8, 5, 7), hb = .9})', '66, 1}}, {lone = true, lily = {-1.4, -18.6, 178}, from = V3(-8, 5, 7), hb = .9})')
wr(R + "tools/v2parts/film_takes.luau", X.t)
# 12-14: the camera flies where the principal's desk stands (higher since version 3), so that desk is taken out there
FI.r('K.cupOut = nil if not K.noaim', """K.cupOut = nil do local out = t >= CUT[12] - .001 and t < CUT[15] - .001 if not K.bigDesk then local m = workspace:FindFirstChild("Place_class") if m then K.bigDesk = {} for _, p in m:GetDescendants() do if p:IsA("BasePart") then local q = p.Position - V3(400, 0, 0) if q.X > 2.6 and q.X < 12.4 and q.Y > .1 and q.Y < 7 and q.Z > 12.2 and q.Z < 17.2 and math.max(p.Size.X, p.Size.Y, p.Size.Z) < 9.6 then K.bigDesk[p] = p.CFrame end end end end end if K.bigDesk and K.deskOut ~= out then K.deskOut = out for p, c in K.bigDesk do p.CFrame = out and c + V3(0, -400, 0) or c end end end if not K.noaim""")
wr(R + "src/Film.luau", FI.t)
# 17-18: a little wider, Lag whole in the picture
X.r('{q(17), V3(-7.6, 3.4, -5), V3(1, 3.6, 2.6), 68, -2}, {q(18, .2), V3(-3.4, 4.0, -8.8), V3(.9, 4.0, 2.4), 68, -1}', '{q(17), V3(-9.4, 3.6, -7), V3(.1, 3.6, 2.4), 68, -2}, {q(18, .2), V3(-4.2, 4.0, -10.8), V3(.2, 4.0, 2.4), 68, -1}')
wr(R + "tools/v2parts/film_takes.luau", X.t)
# 26-28: wider, both of them whole and near the middle
X.r('{q(26, .3), V3(-1.6, 4, -4.4), V3(0, 3.4, 6), 66, 0}, {q(27, .4), V3(-.6, 4, -4.2), V3(0, 3.5, 6), 64, 1}, {q(28, .3), V3(1.8, 4, -3.6), V3(0, 3.6, 6), 60, 1}, {q(29), V3(2.8, 4, -2), V3(0, 3.7, 6), 56, 1}', '{q(26, .3), V3(-1.6, 4.1, -6.4), V3(0, 3.3, 6), 66, 0}, {q(27, .4), V3(-.6, 4.1, -7.2), V3(0, 3.3, 6), 64, 1}, {q(28, .3), V3(1.6, 4.1, -7.4), V3(0, 3.3, 6), 61, 1}, {q(29), V3(2.6, 4.1, -7.0), V3(0, 3.3, 6), 60, 1}')
wr(R + "tools/v2parts/film_takes.luau", X.t)# he leaps up out of the picture instead of vanishing (slide.py writes the heights)
FI.r('local HIDE = (RS:FindFirstChild("Aim")', 'local SLIDE = (RS:FindFirstChild("Aim") and require(RS.Aim) or {}).slide or {} do local lp = LM.pose LM.pose = function(r, p, ...) K.lastR, K.lastP = r, p return lp(r, p, ...) end end local HIDE = (RS:FindFirstChild("Aim")')
FI.r('if not K.noaim and HIDE[math.floor(t * 30 + .01)]', 'local up = not K.noaim and K.manOn and SLIDE[math.floor(t * 30 + .01)] if up and K.lastR then LM.pose(K.lastR + V3(0, up, 0), K.lastP) end if not K.noaim and HIDE[math.floor(t * 30 + .01)]')
wr(R + "src/Film.luau", FI.t)# 76, 77: the camera starts farther back, Lag no longer fills the picture
X.r('{{q(76), V3(1.8, 2.4, -23), V3(.6, 9, -4), 74, 3}, {q(76, .7), V3(1.6, 2.6, -25), V3(.6, 7.6, -7), 72, 1}, {q(77, .4), V3(1, 3.2, -27), V3(.3, 6, -11), 70, 0}, {q(78), V3(.4, 3.8, -27.6), V3(.2, 5.6, -12.6), 68, 0}}', '{{q(76), V3(1.8, 2.8, -36), V3(.6, 7.4, -8), 72, 3}, {q(76, .7), V3(1.6, 2.8, -36), V3(.6, 7, -9), 71, 1}, {q(77, .4), V3(1, 3.2, -35), V3(.3, 6, -11), 70, 0}, {q(78), V3(.4, 3.8, -34), V3(.2, 5.6, -12.6), 68, 0}}')
wr(R + "tools/v2parts/film_takes.luau", X.t)# 26-28: nobody walks close past the lens
X.r('lily = {-2.25, 6, -14}, cast = leaving,', 'lily = {-2.25, 6, -14}, cast = function(T, ...) local l = leaving(T, ...) if T < q(26) then return l end local c = K.view(K.takeOf(26), T) local m = {} for _, k in l do local dx, dz = k[2] - c.X, k[3] - c.Z if not (dz < 14.5 and math.abs(dx) < 11) then m[#m + 1] = k end end return m end,')
wr(R + "tools/v2parts/film_takes.luau", X.t)# 15: the camera flies past Lag with a clear gap, not through his sleeve
X.r('{q(15), V3(5.6, 4.4, 21), V3(-2.6, 3.8, 34), 70, -4}, {q(15, .28), V3(5.2, 4.0, -10), V3(.2, 3.5, 7), 70, -2}', '{q(15), V3(7.3, 4.4, 21), V3(-1.4, 3.8, 34), 70, -4}, {q(15, .28), V3(7.3, 4.0, -9), V3(.9, 3.5, 7), 70, -2}')
wr(R + "tools/v2parts/film_takes.luau", X.t)
# 25-28: walking kids are not blended with their old places at the start of a clip
B0.r('if rec.k < 1 then for i, q in rec.kids', 'if rec.k < 1 and not o.noflow then for i, q in rec.kids'); X.r('{hero = {2.35, 6, 14}, lily = {-2.25, 6, -14}, cast', '{noflow = true, hero = {2.35, 6, 14}, lily = {-2.25, 6, -14}, cast')
wr(R + "tools/v2parts/takes_base.luau", B0.t); wr(R + "tools/v2parts/film_takes.luau", X.t)