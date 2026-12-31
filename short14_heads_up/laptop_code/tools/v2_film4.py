"""The film in ONE pass, in order, with a scene stamp for every picture: python v2_film4.py [first last] [only 5,9,77]
stamp = hash of every scene script; look/film4.json keeps {picture: stamp}. Only pictures without the stamp of today's scene are filmed, old files of the same number are replaced.
Same command again = goes on where it stopped. STOPS if a scene script changes while it films (then the shots must be done again as a whole). Exit 5 = too little space."""
import os, sys, subprocess, shutil, time, json, hashlib, glob
from s12_power import state
_a = sys.argv; sys.argv = [_a[0], 'x']
from s12_look import cut
sys.argv = _a
clip = lambda f: next(k for k in range(len(cut) - 1) if cut[k] <= f < cut[k + 1])
R = "SHORT14_FOLDER/"; O = "frames_k2"; J = R + "look/film4.json"
os.environ["V2"] = "1"; os.environ["HOLD"] = "0.3"
def stamp():
    h = hashlib.sha256()
    for p in sorted(glob.glob(R + "src/*.luau")): h.update(os.path.basename(p).encode() + open(p, "rb").read())
    return h.hexdigest()[:12]
def done(): return {int(k): v for k, v in json.load(open(J)).items()} if os.path.exists(J) else {}
if __name__ == "__main__":
    a = sys.argv[1:]
    want = sorted(map(int, a[a.index("only") + 1].split(","))) if "only" in a else list(range(int(a[0]), int(a[1]))) if len(a) > 1 else list(range(5229))
    ST = stamp(); D = done(); T0 = time.time()
    if "only" in a: [D.pop(f, None) for f in want]
    print("scene", ST, "|", sum(D.get(f) == ST for f in want), "of", len(want), "already there", flush=True); n0 = None
    for rnd in range(3):
        L = [f for f in want if D.get(f) != ST]; c0 = {clip(f) for f in L}; L = [f for f in want if clip(f) in c0] # a clip is always filmed as a whole: one run, one light
        if not L: break
        n0 = n0 or len(L)
        i = 0; j = 0
        while j < len(L):
            i = j; j = min(len(L), i + 480)
            while j < len(L) and j > i + 60 and clip(L[j]) == clip(L[j - 1]): j -= 1
            q = L[i:j]; p, ac = state(); fr = shutil.disk_usage("C:/").free / 2**30
            if fr < 4.15: print(f"STOP: {fr:.2f} GB free", flush=True); sys.exit(5)
            if stamp() != ST: print("STOP: a scene script was changed", flush=True); sys.exit(6)
            t = time.time(); r = subprocess.run([sys.executable, "s12_rec.py", "list", ",".join(map(str, q)), O], capture_output=True, text=True, encoding="utf-8", errors="replace")
            ok = [f for f in q if os.path.exists(f"{R}{O}/{f:04d}.jpg") and os.path.getmtime(f"{R}{O}/{f:04d}.jpg") > t]
            for f in ok: D[f] = ST
            json.dump(D, open(J + ".new", "w")); os.replace(J + ".new", J)
            dn = sum(D.get(f) == ST for f in want); left = (len(want) - dn) * (time.time() - T0) / max(1, n0 - (len(want) - dn)) / 60
            bad = [l[:200] for l in r.stdout.splitlines() if any(w in l for w in ("ERROR", "STUDIO", "SILENT", "BLANK", "BATTERY"))]
            print(f"{q[0]}-{q[-1]}: {len(ok)} of {len(q)} in {time.time() - t:.0f} s | {dn} of {len(want)}, {left:.0f} min left | battery {p} % {'on' if ac else 'OFF'}, {fr:.1f} GB", *bad, r.stderr[-300:] if r.returncode else "", flush=True)
    m = [f for f in want if D.get(f) != ST]; print("still missing", len(m), m[:40])
