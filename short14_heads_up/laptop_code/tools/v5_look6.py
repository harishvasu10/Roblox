"""show the pieces of code needed for round 2b"""
import re, glob
S = "SHORT14_FOLDER/src/"
def show(name, pat, a=120, b=900, m=2):
    for f in sorted(glob.glob(S + name)):
        t = open(f, encoding="utf-8-sig").read(); k = 0
        for q in re.finditer(pat, t):
            print("##", f[len(S):], t.count("\n", 0, q.start()) + 1, t[max(0, q.start() - a):q.start() + b].replace("\n", " // ")); k += 1
            if k >= m: break
show("S12*.luau", r"function K\.who\(", 20, 500); show("Film12.luau", r"function K\.who\(", 20, 500); show("Fix5.luau", r"w0\(n, k", 400, 300, 1)
show("T12b.luau", r"S\[88\]", 0, 1500, 1); show("S12c.luau", r"function K\.beam|local function beam", 0, 1200, 1)
show("Places12.luau", r"O\.jar\b", 200, 900, 1); show("*.luau", r"function PL\.jar", 0, 400, 1)
show("People.luau", r"scale = [\d.]+", 40, 60, 16); show("World12.luau", r"HID =", 60, 80, 1); show("*.luau", r"S5saucer", 100, 200, 3)
show("Fix5.luau", r"O\.foam\[?i?\]?", 60, 900, 3); show("*.luau", r"function K\.gulls", 0, 700, 2)
