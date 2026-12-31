"""films whole clips again: python v2_again.py list|film [extra clip numbers a,b,c] ; clips with a missing picture + the extra ones. Clip 49 starts at 1642 (its light must settle first).
Old pictures of these clips go to frames_k2_old (moved, not deleted). After filming the stamp of the film is set for them."""
import json, os, subprocess, sys, time
R = "SHORT14_FOLDER/"; J = R + "look/film4.json"; O = R + "frames_k2/"
C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); C = C if isinstance(C, list) else C["clips"]; CUT = [c["startFrame"] for c in C] + [5229]
D = {int(k): v for k, v in json.load(open(J)).items()}; ST = sorted(D.values())[len(D) // 2]
X = {int(x) for x in sys.argv[2].split(",")} if len(sys.argv) > 2 else set()
K = sorted({k + 1 for k in range(153) if any(D.get(n) != ST for n in range(CUT[k], CUT[k + 1]))} | X)
L = [n for k in K for n in range(1642 if k == 49 else CUT[k - 1], CUT[k])]
print("clips", K, "pictures", len(L), flush=True)
if sys.argv[1] == "film":
    os.environ["V2"] = "1"; os.environ["HOLD"] = "0.3"; i = 0
    clip = lambda n: next(k for k in range(153) if CUT[k] <= n < CUT[k + 1])
    while i < len(L):
        j = min(len(L), i + 480)
        while j < len(L) and clip(L[j]) == clip(L[j - 1]): j -= 1
        q = L[i:j]; t = time.time()
        for n in q: D.pop(n, None)
        json.dump(D, open(J, "w"))
        r = subprocess.run([sys.executable, "s12_rec.py", "list", ",".join(map(str, q)), "frames_k2"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        ok = [n for n in q if os.path.exists(f"{O}{n:04d}.jpg") and os.path.getmtime(f"{O}{n:04d}.jpg") > t]
        for n in ok: D[n] = ST
        json.dump(D, open(J, "w")); print(f"{q[0]}-{q[-1]}: {len(ok)} of {len(q)} in {time.time() - t:.0f} s, missing {[n for n in q if n not in ok]} {time.strftime('%H:%M')}", r.stderr[-300:] if r.returncode else "", flush=True); i = j
