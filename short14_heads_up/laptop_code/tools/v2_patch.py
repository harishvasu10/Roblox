import json
R="SHORT14_FOLDER/"
def ed(f,pairs):
    t=open(R+f,encoding="utf-8").read()
    for a,b in pairs:
        assert t.count(a)==1,(f,a[:60],t.count(a)); t=t.replace(a,b)
    open(R+f,"w",encoding="utf-8",newline="\n").write(t)
ed("src/Film12.luau",[
 ('for _, n in {"S12a", "S12b", "S12c", "S12d"} do','require(RS:WaitForChild("Act12"))(K)\nfor _, n in {"S12a", "S12b", "S12c", "S12d", "World12", "T12a"} do'),
 ('if fn then fn(K.t, K.u, K.D, c, K.x) end','if fn then local t0, u0, x0, now = K.t, K.u, K.x, K.now K.hit = nil K.ghost = true K.now = now - .1 K.t = t0 - .1 K.x = x0 - .1 fn(K.t, K.u, K.D, c, K.x) K.ghost = false K.now, K.t, K.x = now, t0, x0 table.clear(seen) table.clear(con) used, crOn, dogOn = false, false, false bn, qn, pn, rn = 0, 0, 0, 0 K.shk = nil K.hit = nil fn(t0, u0, K.D, c, x0) K.world() end'),
])
ed("src/Cam12.luau",[
 ('local fov = o.fov or m.base.fov or 50','local fov = o.fov or math.max(m.base.fov or 50, D.v2 and 56 or 0)'),
 ('g * val(m, "az", u) + (o.az or 0)','g * val(m, "az", u) * (o.azm or 1) + (o.az or 0)'),
 ('(o.drift or .115)','(o.drift or D.v2 and 0 or .115)'),
])
ed("src/Crook.luau",[
 ('CK.flush = flush','CK.flush = flush\n-- fur and fins that follow late, after CK.pose. lag = small turn of the head hair\nfunction CK.late(lag, t) local F = CK.F put("headK", F.head * lag * ANG(.012 * sin(t * 3.1), .012 * sin(t * 2.3), .016 * sin(t * 2.7))) put("headF", F.head * ANG(.004 * sin(t * 5), 0, .008 * sin(t * 4.1))) put("torsoH", F.hip * ANG(0, .010 * sin(t * 1.9), .006 * sin(t * 2.6)), 1 + .010 * sin(t * 2.4)) local x, y, z = lag:ToOrientation() for i, s in {"R", "L"} do for j, k in {"finU", "finA", "finL"} do local c = last[k .. s] if c and c ~= HID then local q = Q[k .. s] put(k .. s, c * CF(q[2] * q[4]):Inverse() * ANG(0, .07 * sin(t * 4.2 + i + j * .7) + y * .8, 0)) end end end flush() end'),
])
ed("tools/s12_look.py",[
 ('json.load(open(R + "kit/winner_pays_camera_frames.json"','json.load(open(R + "kit_v2/winner_pays_camera_v2_frames.json"'),
 ('"S12c", "S12d"]','"S12c", "S12d", "Act12", "World12", "T12a"]'),
])
ed("tools/s12_data.py",[
 ('S = L("winner_pays_camera_frames.json")','L2 = lambda f: json.load(open(R + "kit_v2/" + f, encoding="utf-8")); S = L2("winner_pays_camera_v2_frames.json")'),
 ('M = L("n0vix_moves.json")["moves"]','M = L2("sens_moves.json")["moves"]'),
 ('write("return {cut="','write("return {v2=true,cut="'),
])
