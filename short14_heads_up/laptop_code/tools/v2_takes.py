"""python v2_takes.py 19 40 [part=.6]  : one test picture for each take (plan number) at that part of the take. Sheets look\\takeAA_n.jpg"""
import json, sys, subprocess
S = json.load(open(r"SHORT14_FOLDER\kit_v2b\winner_pays_camera_v2_frames.json", encoding="utf-8")); S = S if isinstance(S, list) else S["shots"]
a, b = int(sys.argv[1]), int(sys.argv[2]); u = float(sys.argv[3]) if len(sys.argv) > 3 else .6
F = [int(s["startFrame"] + (s["endFrame"] - s["startFrame"] - 1) * u) for s in S if a <= s["n"] <= b]
print("take:picture", " ".join(f"{n}:{f}" for n, f in zip(range(a, b + 1), F)), flush=True)
q = subprocess.run([sys.executable, "s12_rec.py", "pics", ",".join(map(str, F)), f"take{a}", "8"], capture_output=True, text=True, encoding="utf-8", errors="replace"); print(q.stdout[-1800:], q.stderr[-1500:])
