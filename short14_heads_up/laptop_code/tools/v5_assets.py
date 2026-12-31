"""after a Studio update: which files our older films keep and the new content folder has not. python v5_assets.py [copy]
Copies only files that are missing, the newest copy of each, never overwrites, deletes nothing."""
import os, glob, shutil, sys, time
D = "HOME_FOLDER/Downloads/"; N = max(glob.glob(os.environ["LOCALAPPDATA"] + "/Roblox/Versions/*/RobloxStudioBeta.exe"), key=os.path.getmtime).replace("\\", "/").rsplit("/", 1)[0] + "/content/bubbleboy/"
have = set(os.listdir(N)); best = {}; per = {}
for r in glob.glob(D + "roblox_studio*") + glob.glob(D + "*studio*"):
    for w, ds, fs in os.walk(r):
        ds[:] = [d for d in ds if d not in ("node_modules", "frames_k2", "frames_k2_v1", "look")and not d.startswith("frames")]
        for f in fs:
            if f.endswith((".mesh", ".png", ".jpg", ".ogg", ".mp3")) and "asset" in w.lower() or "bubbleboy" in w.lower():
                p = w + "/" + f; t = os.path.getmtime(p); per[w] = per.get(w, 0) + (f not in have)
                if f not in have and (f not in best or t > best[f][0]): best[f] = (t, p)
print("new folder", N, len(have)); [print(n, w) for w, n in per.items() if n]; print("missing and found elsewhere", len(best), "hero hair" , best.get("hair1_hero.mesh"))
if "copy" in sys.argv:
    for f, (t, p) in best.items(): shutil.copy2(p, N + f)
    print("now", len(os.listdir(N)))
