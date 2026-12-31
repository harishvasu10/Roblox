"""show.py "S[10],S[11],function inbed": prints the source lines (with line number) that contain one of the texts, and the lines up to the next top-level statement"""
import sys
sys.stdout.reconfigure(encoding="utf-8"); R = "SHORT14_FOLDER/src/"; K = sys.argv[1].split("|"); CUT = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
for f in ("film.luau", "film2.luau"):
    L = open(R + f, encoding="utf-8").read().split("\n"); i = 0
    while i < len(L):
        if any(k in L[i] for k in K):
            j = i + 1
            if L[i].startswith(("S[", "local function", "function")):
                while j < len(L) and L[j].startswith(("\t", " ", "end", "}")): j += 1
            print(f"--{f}:{i + 1}"); print("\n".join(L[i:j])[:CUT]); i = j
        else: i += 1
