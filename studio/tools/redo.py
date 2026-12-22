"""python redo.py 60-70,12-14,22,107-112 [tag]: records these whole clips again -> frames_<tag>; when nothing is missing, old pictures go to frames_before_<tag> and the new ones into frames_final"""
import json, math, os, shutil, subprocess, sys, glob
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; tag = sys.argv[2] if len(sys.argv) > 2 else "redo"
cut = json.load(open(R + "source/cuts.json")); S = [math.ceil(c * 30 - 1e-3) for c in cut]; G = []; need = []
for q in sys.argv[1].split(","):
    a, _, b = q.partition("-")
    for n in range(int(a), int(b or a) + 1):
        s, e = S[n - 1], min(S[n], 4073); need += range(s, e)
        while s < e: G.append([s, min(e, s + 72)]); s += 72      # one clip per part: no light jump inside a part, 22 s at most
json.dump(G, open(R + "reel.json", "w")); print(len(G), "parts", len(need), "pictures", flush=True); [os.remove(f) for f in glob.glob(R + f"fast_{tag}_*.json")]
E = dict(os.environ, SENS="1", REEL="1"); run = lambda: (subprocess.run([sys.executable, "-u", "fast.py", "0", "10", "0.3", tag], env=E, check=True), subprocess.run([sys.executable, "-u", "allpick.py", tag, "frames_" + tag], check=True))
run()
for go in range(3):
    M = [f for f in need if not os.path.exists(R + f"frames_{tag}/{f:04d}.jpg")]; print("missing", M, flush=True)
    if not M: break
    json.dump([[max(0, f - 2), min(4073, f + 3)] for f in M], open(R + "reel.json", "w")); [os.remove(f) for f in glob.glob(R + f"fast_{tag}_*.json")]; run()
else: raise SystemExit("still missing pictures")
os.makedirs(R + "frames_before_" + tag, exist_ok=True)
for f in need: shutil.copy(R + f"frames_final/{f:04d}.jpg", R + f"frames_before_{tag}/{f:04d}.jpg"); shutil.copy(R + f"frames_{tag}/{f:04d}.jpg", R + f"frames_final/{f:04d}.jpg")
print("REPLACED", len(need))
