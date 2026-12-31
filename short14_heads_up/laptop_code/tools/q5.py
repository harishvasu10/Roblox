"""which shots stand on which place, and how many pictures"""
import re, glob, json
R = "SHORT14_FOLDER/"
C = {c["n"]: c for c in json.load(open(R + "kit/egg_hunt_full_clips.json", encoding="utf-8"))}
F = json.load(open(R + "kit/egg_hunt_camera_frames.json", encoding="utf-8")); F = F if isinstance(F, list) else F.get("shots") or list(F.values())[0]
print("table:", str(F[0])[:200]); P = {}
for f in sorted(glob.glob(R + "src/S13[a-f].luau")):
    s = open(f, encoding="utf-8").read(); m = list(re.finditer(r"\bS\[(\d+)\] = ", s))
    for a, b in zip(m, m[1:] + [None]): P[int(a[1])] = re.findall(r'K\.place\(([^)]{0,60})', s[a.end():b.start() if b else len(s)]) or ["? " + s[a.end():a.end() + 90].replace("\n", " ")]
for n in sorted(P): print(n, P[n])
print("missing", [n for n in range(1, 81) if n not in P])
