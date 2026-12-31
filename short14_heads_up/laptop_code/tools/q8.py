import re, sys, glob
R = "SHORT14_FOLDER/src/"
for f in sorted(glob.glob(R + "S13*.luau")):
    s = open(f, encoding="utf-8").read(); m = re.search(r"S\[%s\] = function" % sys.argv[1], s)
    if m: e = re.search(r"\n\s*(?:---|S\[|local \w+ = \{\} S\[)", s[m.end():]); print(f[-10:], s[m.start():m.end() + (e.start() if e else 3500)][:5200])
if len(sys.argv) > 2:
    s = open(R + "Film13.luau", encoding="utf-8").read()
    for n in sys.argv[2:]:
        i = s.find(n)
        while i >= 0: print("\n@@", s.count("\n", 0, i) + 1, s[max(0, i - 60):i + 1500]); break
