"""python hu_fr_solve.py : solves one constant camera correction per line of hu_fr_spec.txt from look/fr/dump.txt and writes src/Frame14.luau. Prints what does not fit.
Rules: action point at 50/50 (42-58 all the time), main parts inside 25-75 and 6-94, his tower from 15, faces below 25 and not in 64-72 (x 18-82). Correction = wider view (up to MAXV), then camera back, then turned."""
import sys, math, json, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from hu_fr_dump import spec, frames
mean = lambda l: sum(l) / len(l)
R = "SHORT14_FOLDER/"; MAXV = 62.0
OV = json.load(open(R + "tools/hu_fr_over.json")) if os.path.exists(R + "tools/hu_fr_over.json") else {}   # by hand: {"first picture": {"dx":..,"dy":..,"s":..,"up":..}}
D, BOX = {}, {}
for l in open(R + "look/fr/dump.txt", encoding="utf-8").read().split("\n"):
    p = l.split("|"); v = lambda s: [float(x) for x in s.split(",")]
    if len(p) < 5: continue
    g = {}
    for q in p[5:]:
        k, s = q.rsplit("=", 1)
        if s: g[k] = [[float(x) for x in t.split(",")] for t in s.split("/")]
    D[int(p[0])] = (v(p[1]), v(p[2]), float(p[3]), float(p[4]), g); BOX.update({k: x for k, x in g.items() if k.startswith("box@")})
def cam(c, K):
    C, F, V, ro, _ = c; w, back, yaw, pit, up = K; C2 = [C[i] - F[i] * back + (up if i == 1 else 0) for i in range(3)]
    h = math.hypot(F[0], F[2]); a = math.atan2(F[0], F[2]) + yaw; e = math.atan2(F[1], h) + pit
    F2 = [math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)]; return C2, F2, 2 * math.atan(math.tan(math.radians(V) / 2) * w), ro
def proj(c, K, P):
    C, F, V, ro = cam(c, K); h = math.hypot(F[0], F[2]); r = (-F[2] / h, 0.0, F[0] / h)   # F x up
    u = (r[1] * F[2] - r[2] * F[1], r[2] * F[0] - r[0] * F[2], r[0] * F[1] - r[1] * F[0]); a = math.radians(ro); ca, sa = math.cos(a), math.sin(a)
    r, u = [r[i] * ca + u[i] * sa for i in range(3)], [u[i] * ca - r[i] * sa for i in range(3)]; t = math.tan(V / 2); o = []
    for p in P:
        d = (p[0] - C[0], p[1] - C[1], p[2] - C[2]); z = max(.3, d[0] * F[0] + d[1] * F[1] + d[2] * F[2])
        o.append((50 + 50 * (d[0] * r[0] + d[1] * r[1] + d[2] * r[2]) / z / (t * 9 / 16), 50 - 50 * (d[0] * u[0] + d[1] * u[1] + d[2] * u[2]) / z / t, z))
    return o
def grp(f, names):
    L = [BOX[n] if n.startswith("box@") else D[f][4].get(n) for n in names]; return [x for x in L if x is not None and len(x)]
def bb(c, K, L): P = [q for x in L for q in proj(c, K, x)]; X = [q[0] for q in P]; Y = [q[1] for q in P]; return min(X), max(X), min(Y), max(Y)
def act(c, K, L):   # middle of the middles of all action groups
    m = [bb(c, K, [x]) for x in L]; return mean([(b[0] + b[1]) / 2 for b in m]), mean([(b[2] + b[3]) / 2 for b in m])
def solve(s):
    ov = OV.get(str(s["a"]), {}); tx, ty = 50 + ov.get("dx", 0), 50 + ov.get("dy", 0)
    fr = [f for f in frames(s) if f in D and grp(f, s["act"])]
    if not fr: return None, "no points", []
    K = [1.0, 0.0, 0.0, 0.0, ov.get("up", 0.0)]; T = "T" in s["fl"]; keep = "keep" in s["fl"]
    def centre():
        for _ in range(8):
            A = [act(D[f], K, grp(f, s["act"])) for f in fr]; ex = (min(a[0] for a in A) + max(a[0] for a in A)) / 2 - tx; ey = (min(a[1] for a in A) + max(a[1] for a in A)) / 2 - ty
            V = mean([cam(D[f], K)[2] for f in fr]); t = math.tan(V / 2); K[2] -= math.atan(ex / 50 * t * 9 / 16); K[3] -= math.atan(ey / 50 * t)
    def need():   # by which factor everything must shrink around the centre
        n = .01
        for f in fr:
            c = D[f]; L = grp(f, s["main"] or s["act"]); x0, x1, y0, y1 = bb(c, K, L); n = max(n, (tx - x0) / (tx - 7), (x1 - tx) / (93 - tx), (ty - y0) / (ty - 25.5))
            if not T: n = max(n, (y1 - ty) / ((78 if "C" in s["fl"] else 75) - ty))
            else:
                fa = grp(f, [g for g in s["main"] if not g.endswith("^")])
                tw = grp(f, ["TOWER"]); n = max(n, (ty - bb(c, K, tw)[2]) / (ty - 15.5)) if tw else n
        return n
    centre()
    for _ in range(12):
        n = need() * (1 / ov["s"] if "s" in ov else 1); n = max(n, .8 / max(.2, K[0])) if not keep else 1
        V = mean([cam(D[f], K)[2] for f in fr]); cap = max(math.tan(math.radians(ov.get("maxv", MAXV)) / 2), math.tan(math.radians(mean([D[f][2] for f in fr])) / 2)); t = math.tan(V / 2)
        if abs(n - 1) < .004: break
        if n < 1 and K[1] > 0: K[1] = max(0, K[1] * .8)
        else:
            w = min(n, cap / t) if n > 1 else n; K[0] *= w; r = n / w
            if r > 1.002: z = mean([mean([q[2] for x in grp(f, s["act"]) for q in proj(D[f], K, x)]) for f in fr]); K[1] = min(ov.get("maxback", 99), K[1] + (r - 1) * z)
        centre()
        if keep: break
    rep = []; A = [act(D[f], K, grp(f, s["act"])) for f in fr]; B = [bb(D[f], K, grp(f, s["main"] or s["act"])) for f in fr]
    r = (min(a[0] for a in A), max(a[0] for a in A), min(a[1] for a in A), max(a[1] for a in A)); m = (min(b[0] for b in B), max(b[1] for b in B), min(b[2] for b in B), max(b[3] for b in B))
    if r[0] < 42 or r[1] > 58 or r[2] < 42 or r[3] > 58: rep.append("ACTION")
    if m[0] < 5 or m[1] > 95: rep.append("SIDE")
    if m[2] < 24.5: rep.append("TOP")
    if m[3] > 78 and not T: rep.append("LOW")
    for g in s["main"]:
        if g.endswith("!") or g[0] in "HLJSPBNK":
            h = g.rstrip("^!*") + "!"; q = [bb(D[f], K, [D[f][4][h]]) for f in fr if h in D[f][4]]
            if q: y = (min(b[2] for b in q), max(b[3] for b in q)); rep += [f"{h}{y[0]:.0f}-{y[1]:.0f}" + (" CAPTION" if y[1] > 65 and y[0] < 72 else "")]
    vv = [math.degrees(cam(D[f], K)[2]) for f in fr]; old = act(D[fr[0]], (1, 0, 0, 0, 0), grp(fr[0], s["act"]))
    return K, f"act x{r[0]:.0f}-{r[1]:.0f} y{r[2]:.0f}-{r[3]:.0f} | main x{m[0]:.0f}-{m[1]:.0f} y{m[2]:.0f}-{m[3]:.0f} | fov {vv[0]:.0f}-{vv[-1]:.0f} back {K[1]:.1f}", rep
S = spec(); out = []
D14 = open(R + "src/Data14.luau", encoding="utf-8").read(); D14 = D14[D14.index("shots"):]; ST0 = sorted({int(m.group(1)) for m in re.finditer(r"\{\s*(\d+)\s*,\s*\d+", D14)})
INNER = {1337: 1337, 1770: 1770, 1834: 1834, 2608: 2601, 2648: 2648, 5092: 5092}   # cuts inside one take
def start(s): return INNER[s["a"]] if s["a"] in INNER else s["a"] if "cut" not in s["fl"] or s["a"] > 9000 else max([x for x in ST0 if x <= s["a"]] or [s["a"]])
for s in S:
    if start(s) != s["a"]: print("take of", s["a"], "begins at", start(s))
for s in S:
    K, t, rep = solve(s)
    if K is None: print(s["a"], t); K = [1, 0, 0, 0, 0]
    else: print(f"{s['a']}-{s['b']}", t, "|", " ".join(rep))
    hd = OV.get(str(s["a"]), {}).get("hide", [])
    out.append("{%d, %d, %s, %.4f, %.3f, %.5f, %.5f, %.2f, {%s}}" % (start(s), s["b"], "true" if "cut" in s["fl"] else "false", *K, ",".join(f'"{n}"' for n in hd)))
open(R + "src/Frame14.luau", "w", encoding="utf-8", newline="\n").write("-- written by tools/hu_fr_solve.py : {first, last, cut begins here, view factor, camera back, turn, tilt, up, people that step out}\nreturn {\n" + ",\n".join(out) + "}\n")
