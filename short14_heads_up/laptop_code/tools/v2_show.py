"""show source pieces: v2_show.py File word [chars before] [chars after]  |  File S:88,93  (whole shot line)"""
import sys, re
D = r"SHORT14_FOLDER\src" + "\\"
f, w = sys.argv[1], sys.argv[2]
t = open(D + f + ".luau", encoding="utf-8").read()
if w.startswith("S:"):
    for n in w[2:].split(","):
        for i, l in enumerate(t.split("\n"), 1):
            if re.match(r"\s*S\[%s\] = " % n, l): print(f"{f}:{i} {l.strip()}\n")
else:
    a = int(sys.argv[3]) if len(sys.argv) > 3 else 80
    b = int(sys.argv[4]) if len(sys.argv) > 4 else 200
    for m in re.finditer(re.escape(w), t):
        print(f"{f}:{t.count(chr(10),0,m.start())+1} ..{t[max(0,m.start()-a):m.end()+b]!r}")
