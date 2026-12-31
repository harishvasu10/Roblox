"""python eh_data.py : kit files -> src/Data13.luau (cuts, shots, camera moves); Act12 -> src/Act13.luau (elbows, knees, life, acts, without the old creature); Cam12 -> src/Cam13.luau"""
import json
R = "SHORT14_FOLDER/"; L = lambda f: json.load(open(R + "kit/" + f, encoding="utf-8"))
C = L("egg_hunt_full_clips.json"); C = C if isinstance(C, list) else C["clips"]; S = L("egg_hunt_camera_frames.json"); M = L("sens_moves.json")["moves"]
def lua(v):
    if isinstance(v, bool): return "true" if v else "false"
    if v is None: return "nil"
    if isinstance(v, (int, float)): return repr(round(v, 4))
    if isinstance(v, str): return json.dumps(v, ensure_ascii=False)
    if isinstance(v, (list, tuple)): return "{" + ",".join(map(lua, v)) + "}"
    return "{" + ",".join(f"[{json.dumps(k)}]={lua(x)}" for k, x in v.items() if x is not None) + "}"
end = max(c["endFrame"] for c in C); cut = [c["startFrame"] for c in C] + [end]; f = 0
for s in S:
    assert s["startFrame"] == f == cut[s["clips"][0] - 1] and s["endFrame"] == cut[s["clips"][1]] and s["move"] in M, s; f = s["endFrame"]
assert f == end == 4924 and len(C) == 144
shots = [{k: s.get(k) for k in ("clips", "move", "startFrame", "endFrame", "reverse", "part")} for s in S]; moves = {k: {"base": m["base"], "keys": m["keys"], "short": m.get("short")} for k, m in M.items()}
open(R + "src/Data13.luau", "w", encoding="utf-8", newline="\n").write("return {cut=" + lua(cut) + ",\nshots={\n" + ",\n".join(map(lua, shots)) + "},\nmoves={\n" + ",\n".join(f'["{k}"]={lua(m)}' for k, m in moves.items()) + "}}\n")
A = open(R + "src/Act12.luau", encoding="utf-8").read().split("\n"); i = next(k for k, l in enumerate(A) if l.strip().startswith("-- places round the table")); B = [l for l in A[:i] if "local cr0 = K.cr" not in l and "Crookfinger: late fur" not in l]
B = [l.replace("local MIX = ", "K.MIX = ").replace("local ST, PE, PL, KT, CK = K.ST, K.PE, K.PL, K.KT, K.CK", "local ST, PE, KT = K.ST, K.PE, K.KT") for l in B]; open(R + "src/Act13.luau", "w", encoding="utf-8", newline="\n").write("\n".join(B) + "\nend\n")
t = open(R + "src/Cam12.luau", encoding="utf-8").read(); a = t.index("-- WIDE: person"); b = t.index("function CM.play"); t = t[:a] + "-- o.peak = greatest share of the picture height the subject may have in this shot, o.peakB = the same for the second subject, s.reverse = move played backwards, o.elmax = never higher than this, o.u = own progress\n" + t[b:]
old = t[t.index("local size = val(m,"):t.index("local h = A.h + (B.h - A.h) * ps")]
new = 'if o.u then u = o.u end if s.reverse then u = 1 - u end local size = val(m, "size", u) * (o.sizeMul or 1) local at = o.at or val(m, "at", u) local ps = val(m, "pos", u) local ey = o.py or 0 if o.peak then local top = 0 for i = 0, 10 do top = math.max(top, val(m, "size", i / 10)) end size *= (o.peak + ((o.peakB or o.peak) - o.peak) * ps) / top end if o.smin then size = math.max(size, o.smin) end local lk = o.look or val(m, "look", u) '
t = t.replace(old, new).replace('local fov = o.fov or (WIDE[o.n] and 66 or math.max(m.base.fov or 50, D.v2 and 58 or 0))', 'local fov = o.fov or math.max(m.base.fov or 50, 58)').replace('local e = rad(val(m, "el", u) + (o.el or 0))', 'local el = val(m, "el", u) + (o.el or 0) if o.elmax then el = math.min(el, o.elmax) end local e = rad(el)').replace("(o.drift or D.v2 and 0 or .115)", "(o.drift or 0)")
for w in ("WIDE", "CLOSE", "D.v2", "wd "): assert w not in t, w
open(R + "src/Cam13.luau", "w", encoding="utf-8", newline="\n").write(t); print("data ok", len(S), "shots", len(B), "act lines")
