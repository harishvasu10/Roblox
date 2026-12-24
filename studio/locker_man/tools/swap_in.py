"""python swap_in.py <new frames folder>: puts the wanted pictures (../again_want.json) of a second recording into frames_rv3 and frames_rv3_big; the old ones are kept in ../old_pictures_<date>/"""
import os, sys, json, shutil, time
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = sys.argv[1]; want = [i for q in sys.argv[2].split(",") for i in range(int(q.split("-")[0]), int(q.split("-")[-1]) + 1)] if len(sys.argv) > 2 else json.load(open(R + "/again_want.json")); K = R + "/old_pictures_" + time.strftime("%Y%m%d_%H%M"); lack = []; n = 0
for i in want:
    p = f"{i:04d}.jpg"
    if not (os.path.exists(f"{R}/{S}/{p}") and os.path.exists(f"{R}/{S}_big/{p}")): lack.append(i); continue
    for t in ("", "_big"):
        old = f"{R}/frames_rv3{t}/{p}"
        if os.path.exists(old): os.makedirs(f"{K}/frames_rv3{t}", exist_ok=True); shutil.move(old, f"{K}/frames_rv3{t}/{p}")
        shutil.copy2(f"{R}/{S}{t}/{p}", old)
    n += 1
print("put in", n, "old kept in", K); print("not recorded", len(lack), lack)
print("still missing in the film", [i for i in range(5093) if not os.path.exists(f"{R}/frames_rv3/{i:04d}.jpg") or not os.path.exists(f"{R}/frames_rv3_big/{i:04d}.jpg")])
