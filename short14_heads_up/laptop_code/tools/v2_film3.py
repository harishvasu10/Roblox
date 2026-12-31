"""The big film in two passes, resumable: python v2_film3.py 1   every 3rd picture (0, 3, 6 ...)     python v2_film3.py 2   all others
Saves 1800x3200 pictures in frames_k2. One Studio run for 240 pictures, then battery and space are checked. Lost pictures are filmed again at the end of the pass, together.
Same command again = goes on where it stopped. Exit 3 = battery pause, 5 = too little space. Optional: first last (pictures) to film only a part."""
import os, sys, subprocess, shutil, time
from s12_power import state, must_pause
R = "SHORT14_FOLDER/"; O = "frames_k2"; P = sys.argv[1]; A = int(sys.argv[2]) if len(sys.argv) > 2 else 0; Z = int(sys.argv[3]) if len(sys.argv) > 3 else 5229
os.environ["V2"] = "1"; os.makedirs(R + O, exist_ok=True)
SK = set()
if os.path.exists(R + 'look/skip_takes.txt'): # takes that are being repaired: left out until the file is empty
    import json; T = set(map(int, open(R + 'look/skip_takes.txt').read().split())); S = json.load(open(R + 'kit_v2b/winner_pays_camera_v2_frames.json', encoding='utf-8')); S = S if isinstance(S, list) else S['shots']; SK = {f for s in S if s['n'] in T for f in range(s['startFrame'], s['endFrame'])}
want = [f for f in range(A, Z) if (P == "0" or (f % 3 == 0) == (P == "1")) and f not in SK]; miss = lambda L: [f for f in L if not os.path.exists(f"{R}{O}/{f:04d}.jpg")]
def run(L, hold):
    p, ac = state(); fr = shutil.disk_usage("C:/").free / 2**30; t = time.time()
    if must_pause(): print(f"PAUSE: battery {p} %, still missing {len(miss(want))}", flush=True); sys.exit(3)
    if fr < 4.15: print(f"STOP: {fr:.2f} GB free", flush=True); sys.exit(5)
    os.environ["HOLD"] = str(hold); q = subprocess.run([sys.executable, "s12_rec.py", "list", ",".join(map(str, L)), O], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("\n".join(l[:300] for l in q.stdout.splitlines() if any(w in l for w in ("found", "ERROR", "STUDIO", "SILENT", "BLANK", "BATTERY"))), q.stderr[-400:] if q.returncode else "", f"| {L[0]}-{L[-1]}: {len(L) - len(miss(L))} of {len(L)} in {time.time() - t:.0f} s, battery {p} % {'on' if ac else 'OFF'}, {fr:.1f} GB", flush=True)
for hold in (.25, .4, .6):
    L = miss(want)
    if not L: break
    print(f"== {len(L)} missing, hold {hold}", flush=True)
    for i in range(0, len(L), 240): run(L[i:i + 240], hold)
print("still missing", len(miss(want)), miss(want)[:40])
