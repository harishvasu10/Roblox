"""python s10_aside.py folder 19,25-28 : moves the pictures of these clips to folder_old\\<date_time> (nothing is deleted), so that `film` records them again"""
import sys, json, os, time, shutil
R = r"SHORT14_FOLDER" + "\\"; C = json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8")); S = [c["startFrame"] for c in C] + [4993]
d = R + sys.argv[1]; o = d + "_old\\" + time.strftime("%Y%m%d_%H%M%S"); os.makedirs(o); n = 0; L = []
for p in sys.argv[2].split(","): a, *b = p.split("-"); L += range(int(a), int(b[0] if b else a) + 1)
for k in L:
    for f in range(S[k - 1], S[k]):
        p = f"{d}\\{f:04d}.jpg"
        if os.path.exists(p): shutil.move(p, o); n += 1
print(n, "pictures moved to", o)
