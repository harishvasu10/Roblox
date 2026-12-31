"""python hu_same.py go : takes the middle picture of every clip with the newest code (same groups as hu_4k.py) into film/same and compares it with the film (rB, else r1).
Without go only the comparison. Shows if the 4K film would look like the review film. Sheet of the biggest differences: look/same_<n>.jpg"""
import sys, os, json, subprocess, re
from PIL import Image, ImageChops, ImageStat, ImageDraw
R = "SHORT14_FOLDER/"; O = R + "film/same/"; os.makedirs(O, exist_ok=True)
JOBS = eval(re.search(r"JOBS = (\[.*?\)\])", open(R + "tools/hu_4k.py", encoding="utf-8").read(), re.S)[1])
C = json.load(open(R + "final/heads_up_full_clips.json", encoding="utf8")); M = {}
for c in C:
    f = (c["startFrame"] + c["endFrame"]) // 2; M[f + (10000 if f < 91 else 0)] = c["n"]
small = lambda f: next(s for a, b, s in JOBS if a <= f <= b)
if "go" in sys.argv:
    for s in (0, 1):
        L = [f for f in M if small(f) == s and not os.path.exists(O + f"{f:05d}.jpg")]
        for i in range(0, len(L), 18):
            e = dict(os.environ, PAR="1", STILL="1", LIST=",".join(f"{f}-{f}" for f in L[i:i + 18])); e.pop("SMALL", None)
            if s: e["SMALL"] = "1"
            subprocess.run([sys.executable, "-u", "hu_recp.py", "0", "0", "same", "1920", ".2", "8"], cwd=R + "tools", env=e, stdout=open(R + "look/same_rec.txt", "a"), stderr=subprocess.STDOUT)
            print(s, i, "of", len(L), flush=True)
res = []
for f, n in M.items():
    a = O + f"{f:05d}.jpg"; b = next((p for p in (R + f"film/{d}/{f:05d}.jpg" for d in ("rB", "r1")) if os.path.exists(p)), None)
    if not os.path.exists(a) or not b: print("no picture", n, f); continue
    x, y = (Image.open(p).convert("RGB").resize((270, 480), Image.LANCZOS) for p in (a, b)); d = ImageChops.difference(x, y); res.append((round(sum(ImageStat.Stat(d).mean) / 3, 2), n, f, x, y))
res.sort(key=lambda r: -r[0]); print(len(res), "compared; difference, clip, picture:", " ".join(f"{r[0]}/{r[1]}/{r[2]}" for r in res[:60]))
for k in range(0, 16, 8):
    w = Image.new("RGB", (8 * 270, 2 * 500))
    for i, (v, n, f, x, y) in enumerate(res[k:k + 8]):
        w.paste(x, (i * 270, 20)); w.paste(y, (i * 270, 520)); ImageDraw.Draw(w).text((i * 270 + 4, 4), f"clip {n} picture {f} diff {v}  top = new, below = film", fill="white")
    w.save(R + f"look/same_{k // 8}.jpg")
