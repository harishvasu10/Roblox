"""python again3.py <tag> [pictures a-b or n, comma list]: third small recording. Wanted pictures -> ../again_want.json, each with 7 pictures run-up and one after."""
import os, sys, json, subprocess
w = set()
for q in sys.argv[2].split(","):
    a, _, b = q.partition("-"); w |= set(range(int(a), int(b or a) + 1))
json.dump(sorted(w), open("../again_want.json", "w")); rec = set()
for i in w: rec |= set(range(max(0, i - 7), min(5093, i + 2)))
print("pictures", len(w), "with run-up", len(rec), flush=True); os.environ["LIST"] = ",".join(map(str, sorted(rec))); sys.exit(subprocess.run([sys.executable, "-u", "fast_fill.py", "frames_rv3", sys.argv[1]]).returncode)
