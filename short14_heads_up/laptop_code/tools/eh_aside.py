"""python eh_aside.py shot,shot why : sets the pictures of whole shots aside (film/review_aside_<why>/), so that eh_run films them again"""
import sys, os, json, shutil
R = "SHORT14_FOLDER/"; d = json.load(open(R + "kit/egg_hunt_camera_frames.json", encoding="utf-8")); SH = d["shots"] if isinstance(d, dict) else d
o = R + f"film/review_aside_{sys.argv[2]}/"; os.makedirs(o, exist_ok=True); n = 0
for k in sys.argv[1].split(","):
    s = SH[int(k) - 1]
    for f in range(s["startFrame"], s["endFrame"]):
        p = R + f"film/review/{f:05d}.jpg"
        if os.path.exists(p): shutil.move(p, o + f"{f:05d}.jpg"); n += 1
print(n, "pictures set aside")
