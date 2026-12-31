"""python v2_real.py tag [limit %] [shots a-b] : hits of v2_thru without the allowed contacts, one short line each"""
import json, sys, re, collections
sys.stdout.reconfigure(encoding="utf-8")
R = "SHORT14_FOLDER/"; J = json.load(open(R + f"look/thru_{sys.argv[1]}.json")); lim = float(sys.argv[2]) if len(sys.argv) > 2 else 1
A, B = map(int, sys.argv[3].split("-")) if len(sys.argv) > 3 else (1, 999)
S = json.load(open(R + "kit_v2b/winner_pays_camera_v2_frames.json", encoding="utf-8")); S = S if isinstance(S, list) else S["shots"]
sh = lambda f: next(s["n"] for s in S if s["startFrame"] <= f < s["endFrame"])
kid = lambda n: re.sub(r"^(Kid)\d+", r"\1", n)
def ok(a, b):
    if "ring[" in b or "/palm[" in b: return "drops, ripples, palm leaves box"
    if re.match(r"wuggy\.(hand|flat|arm)", a) and "Film12/Part[" in b: return "his hand and what is in it"
    if re.search(r"\.(RA|RAx|LA|LAx)$", a) and re.match(r"wuggy\.(hand|flat)", b): return "locked hands"
    if re.search(r"\.(RAx)$", a) and "Film12/Part[" in b and max(map(float, re.search(r"\[([\d. ]+)", b).group(1).split())) < 1.2: return "locked hands"
    if a.startswith("wuggy") and re.search(r"\[(20\d\d\.0)", b): return "sea and sand round him"
    if "/mth" in b: return "inside the mouth"
    if a == "CAMERA" and ("/table[" in b or "Crookfinger" in b): return "camera near a big hollow shape"
    if "/doghead[" in b or "/dogbody" in b: return "riding the dog"
    q = re.search(r"\[([\d.]+) ([\d.]+) ([\d.]+)", b)
    if a.startswith("wuggy") and "Film12/Part" in b and q and q.group(1) == q.group(2) == q.group(3): return "foam and water balls"
    if a == "CAMERA" and "room8" in b: return "tiny boy: camera close, not inside"
    if "/boat[" in b: return "sitting in the boat"
    if a.startswith("wuggy.headH") and "Film12/Part" in b: return "in his mouth"
    return None
al = collections.Counter(); g = collections.defaultdict(list)
for r in J["through"]:
    n = sh(r[0])
    if not A <= n <= B or r[4] < lim: continue
    w = ok(r[1], r[2])
    if w: al[w] += 1; continue
    g[(n, kid(r[1]), kid(re.sub(r"@.*", "", r[2])).replace("Place_", ""))].append(r)
for k, v in sorted(g.items(), key=lambda e: (e[0][0], -max(r[4] for r in e[1]))):
    w = max(v, key=lambda r: r[4]); print(f"{k[0]} {k[1]} x {k[2]} {len(v)}x {v[0][0]}-{v[-1][0]} worst {w[0]} d{w[3]} {w[4]}% ({w[5]},{w[6]})" + (w[2].split("@")[1] if "@" in w[2] else ""))
print(len(g), "to look at; allowed:", dict(al))
