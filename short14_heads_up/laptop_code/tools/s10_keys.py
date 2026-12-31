"""python s10_keys.py 9|10 [v]  : the camera plans (keys) of Short 9 or Short 10 as numbers, one line per take (v) and the middle values.
way = studs a second along the path; one = how much of the way goes in ONE direction (1 = a single sweep, low = there and back); lean = degrees of roll from the first to the last key; high = camera height; lens = view angle; turns = how often the sideways direction flips"""
import re, sys, math, statistics as st
sys.stdout.reconfigure(encoding="utf-8")
D = r"HOME_FOLDER\Downloads" + "\\"; W = sys.argv[1]; sin, cos, pi, rad = math.sin, math.cos, math.pi, math.radians
class V(tuple):
    def __new__(c, x=0, y=0, z=0): return tuple.__new__(c, (x, y, z))
    def __add__(a, b): return V(*(p + q for p, q in zip(a, b)))
    def __sub__(a, b): return V(*(p - q for p, q in zip(a, b)))
class One:
    def __mul__(s, v): return v
def pol(a, r, y, c=V()): return c + V(sin(rad(a)) * r, y, cos(rad(a)) * r)
def tables(src):
    for m in re.finditer(r"local (K\d+[a-z]?) = (?:oh\(|rel\()?(\{\{)", src):
        i = m.start(2); d = 0
        for j in range(i, len(src)):
            d += (src[j] == "{") - (src[j] == "}")
            if d == 0: break
        yield m.group(1), src[i:j + 1]
def ev(s, src):
    E = dict(V3=V, pol=pol, O=One(), X=0, V=V, rad=rad, sin=sin, cos=cos, pi=pi)
    for n in set(re.findall(r"\b[A-Z][A-Za-z0-9]*\b", s)) - set(E): E[n] = V()
    return eval(s.replace("{", "[").replace("}", "]"), {"__builtins__": {}}, E)
F = {"9": ["roblox_studio_butterfingers/src/BHookB2.luau", "roblox_studio_butterfingers/src/BV2a.luau", "roblox_studio_butterfingers/src/BV2b.luau"], "10": [f"roblox_studio_short14/src/T10{q}.luau" for q in "abcde"]}[W]
A = []
for f in F:
    src = open(D + f, encoding="utf-8").read()
    for n, s in tables(src):
        try: K = ev(s, src)
        except Exception as e: print("  not read", n, str(e)[:60]); continue
        if len(K) < 2 or not isinstance(K[0][1], V): continue
        T = K[-1][0] - K[0][0]; P = [k[1] for k in K]; S = [math.dist(a, b) for a, b in zip(P, P[1:])]; dx = [b[0] - a[0] for a, b in zip(P, P[1:]) if abs(b[0] - a[0]) > .4]
        A.append(dict(n=n, T=T, way=sum(S) / T, one=math.dist(P[0], P[-1]) / max(sum(S), .01), lean=abs(K[-1][3] - K[0][3]), top=max(abs(k[3]) for k in K), high=st.median(p[1] for p in P), lens=st.median(k[2] for k in K), up=(max(p[1] for p in P) - min(p[1] for p in P)), flips=sum(a * b < 0 for a, b in zip(dx, dx[1:]))))
if "v" in sys.argv:
    for a in A: print(f"{a['n']:5} {a['T']:4.1f}s way {a['way']:5.1f} one {a['one']:.2f} lean {a['lean']:4.1f} top {a['top']:3.1f} high {a['high']:5.1f} lens {a['lens']:4.0f} up/down {a['up']:4.1f} flips {a['flips']}")
print("Short", W, "takes", len(A), " | ".join(f"{k} {st.median(a[k] for a in A):.2f}" for k in ("way", "one", "lean", "top", "high", "lens", "up", "T")), "| takes that turn back", sum(a["flips"] > 0 for a in A))
