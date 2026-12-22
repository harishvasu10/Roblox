"""his corrections of 22 Dec, 11:20 PM: maze walls (1:05) flicker and have another colour; the exit door (1:13 on) flickers.
Cause: parts that share exactly the same surface. Every such pair now differs by a few hundredths of a stud."""
p = "C:/Users/Admin/Downloads/roblox_studio_sample/src/world2.luau"; t = open(p, encoding="utf-8").read()
def rep(x, y):
    global t
    assert t.count(x) == 1, (t.count(x), x[:90]); t = t.replace(x, y)
# exit door in the corridor: the frame stands a little proud of the wall on every side, the top piece rests on the side pieces
rep("P(H, V3(1, 12, 3.6), O * CF(s * 4.5, 6, -127.6), C3(240, 236, 220), M.Metal) end wall(H, V3(10, 4, 3), O * CF(0, 14, -128)) P(H, V3(10, 1, 3.6), O * CF(0, 12, -127.6), C3(240, 236, 220), M.Metal)",
    "P(H, V3(1.1, 11.6, 3.9), O * CF(s * 4.45, 5.8, -127.65), C3(240, 236, 220), M.SmoothPlastic) end wall(H, V3(8, 4, 3), O * CF(0, 14, -128)) P(H, V3(10, 1, 3.9), O * CF(0, 12.1, -127.65), C3(240, 236, 220), M.SmoothPlastic)")
# corridor walls seen from above: crossing walls no longer end at the same height
rep("wall(H, V3(16, 16, 3), O * CF(s * 17, 8, z - 5)) end end", "wall(H, V3(16, 15.9, 3), O * CF(s * 17, 7.95, z - 5)) end end")
rep("wall(H, V3(3, 16, 180), O * CF(s * 25, 8, -60)) end", "wall(H, V3(3, 15.8, 180), O * CF(s * 25, 7.9, -60)) end")
# sliding walls: same colour and same dark band as the other walls
rep("b(V3(11, 14, 3), CF(0, 7, 0), C3(92, 106, 146), M.Concrete)", "b(V3(11, 14, 3), CF(0, 7, 0), wc, M.Concrete)")
rep("b(V3(11.1, .6, 3.1), CF(0, 1.4, 0), C3(240, 180, 60), M.Metal) for k = -4, 4 do b(V3(.5, .62, 3.14), CF(k * 1.25, 1.4, 0) * ANG(0, 0, .5), BK) end", "b(V3(11.1, .3, 3.1), CF(0, 1.2, 0), C3(50, 60, 90), M.Metal)")
# the corner set of clip 66: every wall gets its own height
rep("local function wl(sx, sz, x, z) P(H, V3(sx, 11, sz), W2 * CF(x, 5.5, z), wc, M.Concrete) P(H, V3(sx + .2, .35, sz + .2), W2 * CF(x, 11.1, z), tc, M.Metal) P(H, V3(sx + .12, .3, sz + .12), W2 * CF(x, 1.2, z), C3(50, 60, 90), M.Metal) end",
    "local wn = 0 local function wl(sx, sz, x, z) wn += 1 local e = wn * .03 P(H, V3(sx, 11, sz), W2 * CF(x, 5.5 - e, z), wc, M.Concrete) P(H, V3(sx + .2, .35, sz + .2), W2 * CF(x, 11.1 - e, z), tc, M.Metal) P(H, V3(sx + .12, .3, sz + .12), W2 * CF(x, 1.2 - e, z), C3(50, 60, 90), M.Metal) end")
rep("P(H, V3(3.4, 1, 11.2), W2 * CF(31.7, 9.9, -24.6), C3(240, 236, 220), M.Metal)", "P(H, V3(3.5, 1, 11.3), W2 * CF(31.7, 9.88, -24.6), C3(240, 236, 220), M.SmoothPlastic)")
rep("P(H, V3(3.4, 9.4, 1), W2 * CF(31.7, 4.7, z), C3(240, 236, 220), M.Metal)", "P(H, V3(3.4, 9.4, 1), W2 * CF(31.7, 4.7, z), C3(240, 236, 220), M.SmoothPlastic)")
# top view: fixed walls in two heights (by direction), sliding walls lower, thinner, each its own height, all in one colour
rep("local w = wall(T2, sz, Q * CF(px, 4.5, pz)) w.Color = C3(120, 134, 176)", "if d[1] == 1 then sz -= V3(0, .08, .04) end local w = wall(T2, sz, Q * CF(px, sz.Y / 2, pz)) w.Color = C3(120, 134, 176)")
rep('w.Name = "Mv" w.Color = C3(214, 168, 84) w:SetAttribute("Home", w.Position)', 'w.Name = "Mv" local e = .2 + mv * .03 w.Size -= (d[1] == 1 and V3(.12 + mv * .01, e, 0) or V3(0, e, .12 + mv * .01)) w.CFrame = Q * CF(px, w.Size.Y / 2, pz) w:SetAttribute("Home", w.Position)')
rep("for _, s in {-1, 1} do wall(T2, V3(1.8, 9, N * S), Q * CF(s * N * S / 2, 4.5, 0)) wall(T2, V3(N * S, 9, 1.8), Q * CF(0, 4.5, s * N * S / 2)) end", "for _, s in {-1, 1} do wall(T2, V3(2, 9.12, N * S + 2.1), Q * CF(s * N * S / 2, 4.56, 0)).Color = C3(120, 134, 176) wall(T2, V3(N * S, 9.06, 2), Q * CF(0, 4.53, s * N * S / 2)).Color = C3(120, 134, 176) end")
# lamps in the garden behind the door: less glare around the opening
rep("C3(255, 214, 150), 40, 1.5) end", "C3(255, 214, 150), 40, 1) end")
open(p, "w", encoding="utf-8", newline="\n").write(t); print("ok")
