"""python s12_data.py : kit files -> src/Data12.luau (cuts, words, shots, camera moves). Prints a check of the shot list."""
import json, collections
R = "SHORT14_FOLDER/"; L = lambda f: json.load(open(R + "kit/" + f, encoding="utf-8"))
C = L("winner_pays_full_clips.json"); C = C if isinstance(C, list) else C["clips"]; L2 = lambda f: json.load(open(R + "kit_v2b/" + f, encoding="utf-8")); S = L2("winner_pays_camera_v2_frames.json"); S = S if isinstance(S, list) else S["shots"]; M = L2("sens_moves.json")["moves"]
def lua(v):
    if isinstance(v, bool): return "true" if v else "false"
    if v is None: return "nil"
    if isinstance(v, (int, float)): return repr(round(v, 4))
    if isinstance(v, str): return json.dumps(v, ensure_ascii=False).replace("\\/", "/")
    if isinstance(v, (list, tuple)): return "{" + ",".join(map(lua, v)) + "}"
    return "{" + ",".join(f"[{json.dumps(k)}]={lua(x)}" for k, x in v.items() if x is not None) + "}"
end = max(c["endFrame"] for c in C); cut = [c["startFrame"] for c in C] + [end]
drop = {"why", "reason", "words", "n"}; shots = [{k: v for k, v in s.items() if k not in drop} for s in S]
for s in shots: # the emotion decides the move (the owner, 27 Dec 2026)
    if s["clips"] == [20, 20]: s["move"] = "magic_push"; s.pop("part", 0)
    if s["clips"] == [22, 22]: s["move"] = "crash_in"; s["part"] = "short"
moves = {k: {"base": m["base"], "keys": m["keys"], "short": m.get("short")} for k, m in M.items()}
open(R + "src/Data12.luau", "w", encoding="utf-8", newline="\n").write("return {v2=true,cut=" + lua(cut) + ",\nplace=" + lua([c["place"] for c in C]) + ",\nshots={\n" + ",\n".join(map(lua, shots)) + "},\nmoves={\n" + ",\n".join(f'["{k}"]={lua(m)}' for k, m in moves.items()) + "}}\n")
print(len(C), "clips", len(S), "shots, end", end); print("fields", collections.Counter(k for s in S for k in s)); print("moves", collections.Counter(s["move"] for s in S)); print("unknown moves", sorted({s["move"] for s in S} - set(M)))
print("parts", collections.Counter(str(s.get("part")) for s in S), "mirror", collections.Counter(str(s.get("mirror")) for s in S), "sizeMul", collections.Counter(str(s.get("sizeMul")) for s in S)); print("places", collections.Counter(c["place"] for c in C))
f = 0
for s in S:
    if s["startFrame"] != f: print("GAP before shot", s["n"], f, s["startFrame"])
    if s["startFrame"] != cut[s["clips"][0] - 1] or s["endFrame"] != cut[s["clips"][1]]: print("inside a clip:", s["n"], s["clips"], s["startFrame"], s["endFrame"])
    f = s["endFrame"]
print("last", f)
