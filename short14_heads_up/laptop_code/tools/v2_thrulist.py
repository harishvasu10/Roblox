"""python v2_thrulist.py tag [limit] [cop] : short list out of look/thru_<tag>.json, by shot, worst first"""
import json, sys, collections, re
sys.stdout.reconfigure(encoding="utf-8")
R = "SHORT14_FOLDER/"; J = json.load(open(R + f"look/thru_{sys.argv[1]}.json")); lim = float(sys.argv[2]) if len(sys.argv) > 2 else 1; cop = len(sys.argv) > 3
S = json.load(open(R + "kit_v2b/winner_pays_camera_v2_frames.json", encoding="utf-8")); S = S if isinstance(S, list) else S["shots"]
sh = lambda f: next(s for s in S if s["startFrame"] <= f < s["endFrame"])
kid = lambda n: re.sub(r"^(Kid)\d+", r"\1", n)
if cop: # the same pair in many shots counts once
    g = collections.defaultdict(list); z = lambda n: re.sub(r"@.*", "", n)
    for r in J["cop"]: g[(z(r[1]), z(r[2]))].append(r)
    for k, v in sorted(g.items(), key=lambda e: -max(r[4] for r in e[1]))[:70]: b = max(v, key=lambda r: r[4]); print(k[0], "&", k[1], len(v), "x, gap", b[3], "size", b[4], "% shots", sorted({sh(r[0])["n"] for r in v})[:9], b[1].split("@")[1], b[2].split("@")[1])
    raise SystemExit
g = collections.defaultdict(list)
for r in J["through"]:
    o = re.sub(r"@.*", "", r[2]) if "/" in r[2] else kid(r[2]); g[(sh(r[0])["n"], kid(r[1]), o)].append(r)
last = 0
for k, v in sorted(g.items(), key=lambda e: (e[0][0], -max(r[4] for r in e[1]))):
    b = max(v, key=lambda r: r[4])
    if b[4] < lim: continue
    if k[0] != last: s = sh(v[0][0]); print(f"--- shot {k[0]} clips {s['clips']} {s['startFrame'] / 30:.1f} s"); last = k[0]
    print("  ", k[1], "x", k[2], f"{len(v)}x {v[0][0]}-{v[-1][0]} worst {b[0]}: depth {b[3]}, {b[4]} % at {b[5]} {b[6]}", b[2].split("@")[1] if "@" in b[2] else "")
