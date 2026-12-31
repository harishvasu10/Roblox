"""moves the pictures of K.FT (look/fit_changed.json) and of the clips given (48,49) to frames_v2_old\\<time>"""
import sys, os, time, json
R = r"SHORT14_FOLDER" + "\\"
S = [c["startFrame"] for c in json.load(open(R + "kit/studio_brief/butterfingers_full_clips.json", encoding="utf-8"))] + [5070]
F = set(json.load(open(R + "look/fit_changed.json")))
for c in (sys.argv[1].split(",") if len(sys.argv) > 1 else []): F |= set(range(S[int(c) - 1], S[int(c)]))
o = R + "frames_v2_old\\" + time.strftime("%H%M%S") + "\\"; os.makedirs(o); n = 0
for f in F:
    p = R + f"frames_v2\\{f:04d}.jpg"
    if os.path.exists(p): os.replace(p, o + f"{f:04d}.jpg"); n += 1
print("moved", n, "missing now", sum(not os.path.exists(R + f"frames_v2\\{f:04d}.jpg") for f in range(5070)))
