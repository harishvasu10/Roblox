"""clip 140: both the mailman and the whole face in the picture. python v5_edit9.py b size"""
import re, sys
p = "SHORT14_FOLDER\\tools\\v5_fix.py"; t = open(p, encoding="utf-8-sig").read()
t, n = re.subn(r"local b = lerp\(\.24, [\d.]+, w\)", "local b = lerp(.24, %s, w)" % sys.argv[1], t); t, m = re.subn(r"lerp\(6\.8, [\d.]+, w\), -70\)", "lerp(6.8, %s, w), -70)" % sys.argv[2], t)
assert n == 1 and m == 1, (n, m); open(p, "w", encoding="utf-8", newline="").write(t); print("ok")
