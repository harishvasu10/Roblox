"""python solve.py : from ../dump_v3.json (approved v2 camera) makes ../src/Aim.luau: {step back, turn, tilt, wider lens} for every picture.
Order: first a longer distance along the same view, then a small turn, a wider lens only where a wall stops the way back."""
import sys, math, json, time
from cam3 import *
from filmio import CUT, N
D = load("../dump_v3.json"); F = D[2]; F0 = [round(c * 30) for c in CUT]
exec(open("takes_list.py").read())   # TAKES [(a, b)], KIDS = clips where he is taken out, NOMAN = clips he plays as a locker, FREE = clips left as they are
ROOM = (-35.2, 38.6, -77.5, 14.2, 30.6, 1.0)
def limit(p, d):
    """longest way back inside the hall"""
    m = 60
    for i, (lo, hi) in ((0, ROOM[0:2]), (2, ROOM[2:4]), (1, (ROOM[5], ROOM[4]))):
        g = -d[i]
        if g > 1e-5: m = min(m, (hi - p[i]) / g)
        elif g < -1e-5: m = min(m, (lo - p[i]) / g)
    return max(0, m)
def over(b, x0=X0, x1=X1, y0=Y0, y1=Y1): return max(0, x0 - b[0]) + max(0, b[2] - x1) + max(0, y0 - b[1]) + max(0, b[3] - y1)
B = [0, 1, 2, 3, 4.5, 6, 8, 10, 12.5, 15, 18, 21, 25, 30]; W = [0, 5, 10]   # steps back; extra lens degrees
def cost(n, bs, v, P, faces, dial, s, yaw, pitch):
    c = cam(bs, s[0], yaw, pitch, v + s[1]); e = (.10 * s[0]) ** 2 * .6 + s[0] * .05 + (s[1] / 6) ** 2 + (yaw / 14) ** 2 + (pitch / 12) ** 2
    if n in HEAD and P:
        b = box(c, P)
        if b is None: return 400 + e
        my = (b[1] + b[3]) / 2; h = b[3] - b[1]; e += min(300, over(b, X0 + 14, X1 - 14, Y0 + 12, Y1 - 12) * .25); e += abs(my - 480) * (.12 if my < 480 else .012 if n in LOWOK else .035)
        if h > 400: e += (h - 400) * .02
        if dial and n in DIAL:
            q = px(c, dial); e += 60 if q is None else min(60, .12 * (max(0, 190 - q[0]) + max(0, q[0] - 850) + max(0, 330 - q[1]) + max(0, q[1] - 1230)))
    for w, k in faces:
        q = px(c, w); e += k * (14 if q is None else min(14, .03 * (max(0, 210 - q[0]) + max(0, q[0] - 830) + max(0, 560 - q[1]) + max(0, q[1] - 1235))))
    return e
def best(n, bs, v, P, faces, dial, s, y, a):
    """small search of turn and tilt around y, a"""
    c0 = cost(n, bs, v, P, faces, dial, s, y, a); st = 12.0
    while st > .3:
        hit = False
        for dy, da in ((st, 0), (-st, 0), (0, st), (0, -st)):
            c = cost(n, bs, v, P, faces, dial, s, y + dy, a + da)
            if c < c0 - 1e-6: c0, y, a, hit = c, y + dy, a + da, True; break
        if not hit: st /= 2
    return c0, y, a
def take(a, b):
    f0, f1 = F0[a - 1], F0[b]; st = 3; ks = list(range(f0, f1, st)); ks += [f1 - 1] if ks[-1] != f1 - 1 else []; T = []
    for i in ks:
        f = F[i]; n = f[1]; bs = base(f); v = f[3]; P = corners(D, f) if n in HEAD else None; lim = limit(bs[0], bs[4]); faces = [(f[7], 1.0 if n not in HEAD else .8)] if f[7] else []; faces += [(f[8], .7 if n not in HEAD else .5)] if f[8] else []
        if n in NOKID: faces = []
        S = [(x, w) for x in B if x <= lim for w in W if v + w <= 86]; S += [(lim, w) for w in W if lim > 1 and lim not in B and lim < 30]; row = []; y0 = a0 = 0
        for s in S:
            w = min((best(n, bs, v, P, faces, f[10], s, *g) for g in {(0, 0), (y0, a0)}), key=lambda q: q[0]); y0, a0 = w[1], w[2]; row.append((w[0], s[0], s[1], w[1], w[2]))
        row = sorted(row)[:22]; T.append(row)
    # smoothest path through the good ones
    def step(p, q): return .16 * (p[1] - q[1]) ** 2 + .05 * (p[2] - q[2]) ** 2 + .10 * ((p[3] - q[3]) ** 2 + (p[4] - q[4]) ** 2)
    C = [[r[0] for r in T[0]]]; L = [None]
    for i in range(1, len(T)):
        c, l = [], []
        for r in T[i]: m = min(range(len(T[i - 1])), key=lambda j: C[-1][j] + step(T[i - 1][j], r)); c.append(C[-1][m] + step(T[i - 1][m], r) + r[0]); l.append(m)
        C.append(c); L.append(l)
    j = min(range(len(C[-1])), key=lambda j: C[-1][j]); path = []
    for i in range(len(T) - 1, -1, -1): path.append(T[i][j][1:]); j = L[i][j] if i else 0
    path.reverse(); out = []
    for f in range(f0, f1):
        k = max(m for m in range(len(ks)) if ks[m] <= f); m = min(k + 1, len(ks) - 1); u = (f - ks[k]) / (ks[m] - ks[k]) if m > k else 0; out.append([path[k][q] + (path[m][q] - path[k][q]) * u for q in range(4)])
    def smooth(o, r):
        w = [math.exp(-(i / r) ** 2 * 2) for i in range(-r, r + 1)]; z = []
        for i in range(len(o)):
            t = [0] * 4; s = 0
            for g, e in zip(w, range(i - r, i + r + 1)):
                if 0 <= e < len(o): s += g; [t.__setitem__(q, t[q] + g * o[e][q]) for q in range(4)]
                else: m = 0 if e < 0 else len(o) - 1; s += g; h = min(len(o) - 1, max(0, 2 * m - e)); [t.__setitem__(q, t[q] + g * (2 * o[m][q] - o[h][q])) for q in range(4)]
            z.append([x / s for x in t])
        return z
    out = smooth(out, 10)
    # repair: where a picture still misses, pull it in the shortest way, then smooth again
    for r in (7, 6, 5, 4, 3, 0):
        for i, g in enumerate(out):
            f = F[f0 + i]; bs = base(f); lim = limit(bs[0], bs[4]); g[0] = min(lim, max(0, g[0])); g[1] = max(0, g[1])
            if f[1] not in HEAD or not f[4]: continue
            P = corners(D, f); m = 5 if r else 1
            for _ in range(6):
                c = cam(bs, g[0], g[2], g[3], f[3] + g[1]); b = box(c, P)
                if b is None: break
                if b[2] - b[0] > X1 - X0 - 2 * m or b[3] - b[1] > Y1 - Y0 - 2 * m: g[0] = min(lim, g[0] + 1) if g[0] < lim else g[0]; g[1] += 0 if g[0] < lim else 1; continue
                q = c[4]; dx = max(0, X0 + m - b[0]) - max(0, b[2] - X1 + m); dy = max(0, Y0 + m - b[1]) - max(0, b[3] - Y1 + m)
                if not dx and not dy: break
                g[2] += math.degrees(dx / q) * .93; g[3] += math.degrees(dy / q) * .93   # picture right = world yaw down, handled by the sign below
        if r: out = smooth(out, r)
    return out
if __name__ == "__main__":
    # sign test: which way does a turn move the picture
    A = {}; t0 = time.time()
    only = [int(x) for x in sys.argv[1:]]
    try: old = json.load(open("../aim.json"))
    except Exception: old = {}
    from multiprocessing import Pool
    Q = [t for t in TAKES if not only or t[0] in only]
    with Pool(3) as p: R = p.starmap(take, Q)
    A = {int(k): v for k, v in old.items()} if only else {}
    for (a, b), o in zip(Q, R):
        for i, g in enumerate(o): A[F0[a - 1] + i] = [round(x, 3) for x in g]
    A = {i: g for i, g in A.items() if any(F0[a - 1] <= i < F0[b] for a, b in TAKES)}; HIDE = []
    for f in F:   # kids' clips: only claws or a leg in the picture
        g = A.get(f[0], [0, 0, 0, 0]); n = f[1]
        if n in HEAD or n >= 144 or n in (64, 101) or not f[4]: continue
        b = box(cam(base(f), g[0], g[2], g[3], f[3] + g[1]), corners(D, f))
        if n in (106, 107) or not (b and b[2] > 60 and b[0] < 1020 and b[3] > 60 and b[1] < 1860): HIDE.append(f[0])
    print("taken out in", len(HIDE), "pictures")
    json.dump(A, open("../aim.json", "w")); bad = {}; low = {}
    for i, g in sorted(A.items()):
        f = F[i]
        if f[1] in HEAD and f[4]:
            b = box(cam(base(f), g[0], g[2], g[3], f[3] + g[1]), corners(D, f))
            if not ok(b): bad.setdefault(f[1], []).append((i, b and [round(x) for x in b]))
            elif (b[1] + b[3]) / 2 > 700: low[f[1]] = low.get(f[1], 0) + 1
    for a, b in Q:
        for n in range(a, b + 1): r = [A[i] for i in range(F0[n - 1], F0[n])]; print(f"clip {n}{' H' if n in HEAD else ''}: back {min(q[0] for q in r):.1f}-{max(q[0] for q in r):.1f} lens +{max(q[1] for q in r):.0f} turn {min(q[2] for q in r):.0f}..{max(q[2] for q in r):.0f} tilt {min(q[3] for q in r):.0f}..{max(q[3] for q in r):.0f}" + (f"  OUT {len(bad[n])} {bad[n][0]} {bad[n][-1]}" if n in bad else ""))
    print("out", sum(len(x) for x in bad.values()), "low", low, round(time.time() - t0), "s")
    open("../src/Aim.luau", "w", newline="\n").write("return {" + ",".join(f"[{i}]={{{g[0]},{g[2]},{g[3]},{g[1]}}}" for i, g in sorted(A.items()) if max(map(abs, g)) > .004) + ",hide={" + ",".join(f"[{i}]=true" for i in HIDE) + "}}\n")
