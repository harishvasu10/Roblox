"""python hu_planes.py [pattern] : reads the .mesh files of Sam's house in their place and lists faces that look the same way, lie in the same plane (closer than 0.03 studs) and cover each other.
Only flat faces along X, Y, Z. Result: normal, plane, the two meshes, common area in square studs, box of the area. look/planes.txt"""
import struct, glob, os, re, sys, collections
R = "SHORT14_FOLDER/"; A = R + "assets/bubbleboy/"; PAT = sys.argv[1] if len(sys.argv) > 1 else r"^SH_(back|left|right|front|mid)_"; GAP = .03; CELL = .05
def read(p):
    b = open(p, "rb").read(); head, rest = b.split(b"\n", 1); v = head.decode().split()[1]
    if v[0] == "1": raise SystemExit("version 1 " + p)
    hs = struct.unpack_from("<H", rest, 0)[0]
    if v.startswith("2"): _, vs, fs, nv, nf = struct.unpack_from("<HBBII", rest, 0)
    elif v.startswith("3"): _, vs, fs, ls, nl, nv, nf = struct.unpack_from("<HBBHHII", rest, 0)
    else: raise SystemExit("version " + v + " " + p)
    V = [struct.unpack_from("<3f", rest, hs + i * vs) for i in range(nv)]; o = hs + nv * vs; return V, [struct.unpack_from("<3I", rest, o + i * fs) for i in range(nf)]
S = open(R + "src/SamProps.luau", encoding="utf-8").read(); M = {}
for n, s, c in re.findall(r"(\w+) = \{V\(([^)]*)\), V\(([^)]*)\)", S): M[n] = ([float(x) for x in s.split(",")], [float(x) for x in c.split(",")])
G = collections.defaultdict(list); cnt = 0
def add(name, V, F):
    # connected pieces, so that two boxes of the same mesh count as two
    key = {}; ids = [key.setdefault(tuple(round(x, 3) for x in v), len(key)) for v in V]; par = list(range(len(key)))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b, c in F: par[f(ids[a])] = f(ids[b]); par[f(ids[b])] = f(ids[c])
    for a, b, c in F:
        p, q, r = V[a], V[b], V[c]; u = [q[i] - p[i] for i in range(3)]; w = [r[i] - p[i] for i in range(3)]; n = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]); l = sum(x * x for x in n) ** .5
        if l < 1e-6: continue
        for k in range(3):
            if abs(n[k]) / l > .9995: s = 1 if n[k] > 0 else -1; i, j = [x for x in range(3) if x != k]; G[k, s].append(((p[k] + q[k] + r[k]) / 3, name, f(ids[a]), ((p[i], p[j]), (q[i], q[j]), (r[i], r[j]))))
for n, (s, c) in M.items():
    if not re.search(PAT, n) or n in ("SH_mid_muntB", "SH_mid_barsB", "SH_mid_teeth"): continue
    V, F = read(A + n + ".mesh"); lo = [min(v[i] for v in V) for i in range(3)]; hi = [max(v[i] for v in V) for i in range(3)]; ms = [hi[i] - lo[i] for i in range(3)]; mc = [(hi[i] + lo[i]) / 2 for i in range(3)]
    add(n, [tuple((v[i] - mc[i]) * (s[i] / ms[i] if ms[i] > 1e-6 else 1) + c[i] for i in range(3)) for v in V], F); cnt += 1
fr = re.findall(r"\{\"(\w+)\", *(?:CFrame\.new|CF)\(([^)]*)\)([^,]*(?:\([^)]*\))?[^,]*), *([\d.]+), *([\d.]+), *\"(\w+)\"\}", S); print(cnt, "meshes,", len(fr), "pictures read as frames (not in this list)")
def cells(t):
    xs = [p[0] for p in t]; ys = [p[1] for p in t]; d = (t[1][0] - t[0][0]) * (t[2][1] - t[0][1]) - (t[2][0] - t[0][0]) * (t[1][1] - t[0][1])
    if abs(d) < 1e-9: return
    for i in range(int(min(xs) / CELL) - 1, int(max(xs) / CELL) + 2):
        for j in range(int(min(ys) / CELL) - 1, int(max(ys) / CELL) + 2):
            x, y = (i + .5) * CELL, (j + .5) * CELL; a = ((t[1][0] - x) * (t[2][1] - y) - (t[2][0] - x) * (t[1][1] - y)) / d; b = ((t[2][0] - x) * (t[0][1] - y) - (t[0][0] - x) * (t[2][1] - y)) / d
            if a > 1e-6 and b > 1e-6 and 1 - a - b > 1e-6: yield i, j
out = []
for (k, s), L in G.items():
    L.sort(key=lambda t: t[0]); C = {}; H = {}
    for d, n, comp, t in L:
        big = (max(p[0] for p in t) - min(p[0] for p in t)) * (max(p[1] for p in t) - min(p[1] for p in t))
        if big > 3000 or big < .004: continue
        for c in cells(t):
            q = C.setdefault(c, [])
            for d2, n2, c2 in q[-6:]:
                if (n2, c2) != (n, comp) and d - d2 < GAP:
                    e = H.setdefault((n2, n, round(d2, 2)), [0, 0, 9e9, -9e9, 9e9, -9e9]); e[0] += CELL * CELL; e[1] = max(e[1], d - d2); e[2] = min(e[2], c[0] * CELL); e[3] = max(e[3], c[0] * CELL); e[4] = min(e[4], c[1] * CELL); e[5] = max(e[5], c[1] * CELL)
            q.append((d, n, comp))
    ax = "XYZ"[k]; o = [x for x in "XYZ" if x != ax]
    for (a, b, d), e in H.items():
        if e[0] > .03: out.append((e[0], f"{e[0]:7.2f} sq  {'+' if s > 0 else '-'}{ax} at {ax}={d:.2f} gap<={e[1]:.3f}  {a} & {b}  {o[0]} {e[2]:.1f}..{e[3]:.1f}  {o[1]} {e[4]:.1f}..{e[5]:.1f}"))
out.sort(reverse=True); open(R + "look/planes.txt", "w").write("\n".join(x[1] for x in out)); print(len(out), "places"); print("\n".join(x[1] for x in out[:70]))
