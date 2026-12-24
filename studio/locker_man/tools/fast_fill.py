"""python fast_fill.py <frames folder> <tag>: records only the pictures that are missing in the folder. Short parts (under 17 s), so Studio's 30 s limit never cuts them. Then ffpick2.py <tag> <folder>."""
import sys, os
D = "../" + sys.argv[1] + "/"; TAG = sys.argv[2]
miss = [i for i in range(5093) if not os.path.exists(D + f"{i:04d}.jpg")]; miss = list(map(int, os.environ["LIST"].split(","))) if os.environ.get("LIST") else miss; print("missing", len(miss)); assert miss
Z = open("fast.py", encoding="utf-8").read().replace("\ufeff", "")
def r(a, b):
    global Z; assert Z.count(a) == 1, a; Z = Z.replace(a, b)
r("if os.environ.get('REEL'): G = [list(range(x, y)) for x, y in json.load(open('../reel.json'))]", """
G, cur, sec = [], [], 0
for n_, f in enumerate(MISS):
    c = hold + (4.7 if cur and f != cur[-1] + 1 else 0)
    if cur and sec + c > 14: G.append(cur); cur, sec, c = [], 0, hold
    cur.append(f); sec += c
G.append(cur)""")
r("for i={g[0]},{g[-1]} do", "for _,i in {{{','.join(map(str, g))}}} do")
r("if cut and cut~=k then", "if cut and cut~=k or prev and i~=prev+1 then") ; r("cut=k shared.lp", "cut=k prev=i shared.lp"); r("RenderStepped local cut\n", "RenderStepped local cut,prev\n")
Z = Z.replace("task.wait(4.5)", "task.wait(8)").replace("far and 4.5 or 2", "far and 7 or 2")
sys.argv = ["fast.py", "0", "5093", "0.3", TAG]; exec(compile(Z, "fast_fill", "exec"), {"__name__": "__main__", "MISS": miss})
