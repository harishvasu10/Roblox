"""Films Short 12 in parts, resumable: python s12_filmall.py [folder] [first] [last]. Before every part: battery (the owner's rule) and more than 4.5 GB free on C.
Pictures that exist are skipped, every part is run twice if some are missing. Exit 3 = battery pause, 5 = too little space."""
import sys, os, subprocess, shutil
from s12_power import state, must_pause
R = "SHORT14_FOLDER/"; O = sys.argv[1] if len(sys.argv) > 1 else "frames_v1"; A = int(sys.argv[2]) if len(sys.argv) > 2 else 0; Z = int(sys.argv[3]) if len(sys.argv) > 3 else 5229
os.environ.setdefault("HOLD", ".25"); os.environ.setdefault("Q", "82")
miss = lambda a, b: [f for f in range(a, b) if not os.path.exists(f"{R}{O}/{f:04d}.jpg")]
for a in range(A, Z, 750):
    b = min(Z, a + 750)
    for go in range(3):
        m = miss(a, b)
        if not m: break
        p, ac = state(); fr = shutil.disk_usage("C:/").free / 2**30; print(f"== part {a}-{b}, missing {len(m)}, battery {p} %, charger {'on' if ac else 'OFF'}, {fr:.2f} GB free", flush=True)
        if must_pause(): print("PAUSE: battery low"); sys.exit(3)
        if fr < 4.5: print("STOP: less than 4.5 GB free"); sys.exit(5)
        q = subprocess.run([sys.executable, "s12_rec.py", "film", str(a), str(b), O], capture_output=True, text=True, encoding="utf-8", errors="replace"); print("\n".join(l for l in q.stdout.splitlines() if any(w in l for w in ("found", "ERROR", "STUDIO", "SILENT", "BLANK", "BATTERY", "missing"))), q.stderr[-400:] if q.returncode else "", flush=True)
print("still missing", len(miss(A, Z)), miss(A, Z)[:40])
