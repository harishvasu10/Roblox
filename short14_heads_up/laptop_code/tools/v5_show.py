"""prints whole code lines: python v5_show.py File:line File:line ..."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
for a in sys.argv[1:]:
    f, n = a.split(":"); x, *y = n.split("-")
    L = open("SHORT14_FOLDER\\src\\" + f + ".luau", encoding="utf-8-sig").read().split("\n")
    for i in range(int(x), int(y[0] if y else x) + 1): print(f"== {f}:{i}\n{L[i - 1].strip()}")
