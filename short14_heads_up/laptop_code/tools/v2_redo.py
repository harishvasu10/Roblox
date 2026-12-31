"""python v2_redo.py 10,23,47-49 : moves the finished pictures of these clips from frames_v2 to frames_v2_old\\<time>, so that `bf_rec.py film 0 5070 frames_v2` films them again"""
import sys, os, time
R = r"SHORT14_FOLDER" + "\\"; import json
S = [c["startFrame"] for c in json.load(open(R + "kit/studio_brief/butterfingers_full_clips.json", encoding="utf-8"))] + [5070]
o = R + "frames_v2_old\\" + time.strftime("%H%M%S") + "\\"; os.makedirs(o); n = 0
for q in sys.argv[1].split(","):
    a, b = (q.split("-") + [q])[:2] if "-" in q else (q, q)
    for c in range(int(a), int(b) + 1):
        for f in range(S[c - 1], S[c]):
            p = R + f"frames_v2\\{f:04d}.jpg"
            if os.path.exists(p): os.replace(p, o + f"{f:04d}.jpg"); n += 1
print("moved", n, "to", o)
