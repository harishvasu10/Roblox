"""text around a word in the scene scripts: python v5_ctx.py file,file word before after [max]"""
import sys, re
R = "SHORT14_FOLDER/src/"
fs, w, a, b = sys.argv[1].split(","), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); mx = int(sys.argv[5]) if len(sys.argv) > 5 else 6
for f in fs:
    t = open(R + f + ".luau", encoding="utf-8").read(); k = 0
    for m in re.finditer(w, t):
        k += 1
        if k > mx: break
        print(f"--- {f}:{t.count(chr(10), 0, m.start()) + 1}  " + t[max(0, m.start() - a):m.end() + b].replace("\n", "\n    "))
