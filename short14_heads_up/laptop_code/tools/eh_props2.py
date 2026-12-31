"""More props of Egg Hunt (full film): the gray egg and its shell, the little birdhouse in parts, straw nest, lantern, tea cup, apple.
"<blender python.exe>" eh_props2.py q1
Writes the meshes and src/next/EHPropsB.json (lines for EHProps.luau); eh_props2.py join   puts the lines into src (only while nothing is filmed)."""
import sys, os, json, numpy as np
import eh_mesh as EM
from eh_mesh import *
J = os.path.join(EM.ROOT, "src", "next", "EHPropsB.json")
if sys.argv[1] == "join": EM.LINES.clear(); EM.LINES.update(json.load(open(J))); manifest("eh_props.py + eh_props2.py"); print("joined", len(EM.LINES)); raise SystemExit
VER = sys.argv[1]
def W(n, parts): write(VER, n, parts)
r = np.random.RandomState(11)
def eggf(R=.39):
    def f(u, v): y = np.cos(v * pi) * .5; q = np.sin(v * pi) * R * (1 - .28 * np.cos(v * pi) * .5 - .04); return np.stack([np.sin(u * 2 * pi) * q, y, -np.cos(u * 2 * pi) * q], -1)
    return f
GY = A3(126, 126, 130)
def gray(P, N): k = 1 + .10 * wv(P, 7.)[:, None] + .07 * wv(P, 19., 2)[:, None]; c = GY * k; s = np.sin(P[:, 0] * 41) * np.sin(P[:, 1] * 37 + 1) * np.sin(P[:, 2] * 43 + 2); c[s > .5] = GY * .72; return c
def warm(P, N):
    c = gray(P, N); w = wv(P, 5.5, 1.3) - .55 * (P[:, 1] + .1); k = np.clip((w - .15) / .35, 0, 1)[:, None]; return c * (1 - k) + A3(255, 150, 58) * k
W("egggray", [(rough(surf(eggf(), 90, 72), .006, 13.), gray)]); W("eggwarm", [(rough(surf(eggf(), 90, 72), .006, 13.), warm)])
for nm, side in (("shellgrayA", 0), ("shellgrayB", 1)):
    g = eggf(); K = np.random.RandomState(21).uniform(-.06, .06, 21); K[-1] = K[0]
    def cut(u): return .5 + np.interp(u % 1, np.linspace(0, 1, 21), K)
    def f(u, v, sc=1.): w = v * cut(u) if side == 0 else cut(u) + (1 - cut(u)) * v; return g(u, w) * sc
    o = surf(f, 72, 26); q = surf(lambda u, v: f(u, v, .94), 72, 26, inside=True); rim = surf(lambda u, v: f(u, np.full_like(u, 1. if side == 0 else 0.)) * (1 - .06 * v)[..., None], 72, 1); P2, N2, U2, F2 = rim.all(); m = Mesh(); m.add(P2, np.tile(A3(0, -1 if side == 0 else 1, 0), (len(P2), 1)), U2, F2); W(nm, [(o, gray), (q, (232, 226, 216)), (m, (246, 242, 234))])
# ------------------------------------------------ the little birdhouse: 2.5 studs high on its legs. Body: middle of the floor = 0, front = -z
TE, OR, SH = (30, 146, 146), (246, 134, 44), (150, 98, 62); HW, HD, WH_, TOP = .78, .62, 1.02, 1.66
T = [(box((2 * HW + .10, .12, 2 * HD + .10), (0, .06, 0), .03), var(OR, .06, 3.))]
def gable(x): return WH_ + (TOP - WH_) * (1 - abs(x) / HW)
n = 7
for i in range(n): # upright boards, front and back, with two round windows and a door left open in the front
    x = -HW + (i + .5) * 2 * HW / n; h = gable(x) - .12
    for s in (-1, 1): T.append((box((2 * HW / n - .012, h, .07), (x, .12 + h / 2, s * HD), .015), var(np.asarray(TE) * r.uniform(.92, 1.08), .05, 4., i)))
for i in range(6):
    z = -HD + (i + .5) * 2 * HD / 6
    for s in (-1, 1): T.append((box((.07, WH_ - .10, 2 * HD / 6 - .012), (s * HW, .12 + (WH_ - .10) / 2, z), .015), var(np.asarray(TE) * r.uniform(.92, 1.08), .05, 4., i)))
for s in (-1, 1):
    for t in (-1, 1): T.append((box((.12, WH_ - .04, .12), (s * HW, .10 + WH_ / 2, t * HD), .02), var(OR, .06, 3.)))
    a = np.degrees(np.arctan2(TOP - WH_, HW)); L = np.hypot(HW, TOP - WH_) + .30
    for t in (-1, 1): T.append((box((L, .13, .10), (s * (HW / 2 + .06), (WH_ + TOP) / 2 - .02, t * (HD + .10)), .02, rot("z", -s * a)), var(OR, .06, 3.)))
    for k in range(5): # rows of little shingles
        for j in range(7):
            w = (k + .5) / 5; x = s * (w * (HW + .22)); y = TOP + .10 - w * (HW + .22) * (TOP - WH_) / HW + .02 * (5 - k) * .5; T.append((box((.28, .05, .235), (x, y, -HD - .16 + (j + (.5 if k % 2 else .15)) * .235), .015, rot("z", -s * (a - 7))), np.asarray(SH) * r.uniform(.82, 1.18)))
T.append((box((.16, .10, 2 * HD + .40), (0, TOP + .15, 0), .03), var(OR, .06, 3.)))
for s in (-1, 1): # window: dark hollow and an orange ring, eye is its own piece
    a = np.linspace(0, 2 * pi, 33); T += [(pipe(np.c_[s * .36 + .215 * np.cos(a), .98 + .215 * np.sin(a), np.full(33, -HD - .055)], .045, 8), OR), (lathe([(0, 0), (.20, 0), (.20, .02), (0, .02)], 24), (30, 22, 24))]; T[-1] = (move(T[-1][0], (s * .36, .98, -HD - .03), rot("x", -90)), T[-1][1])
T += [(box((.46, .50, .03), (0, .40, -HD - .035), .01), (30, 22, 24)), (box((.07, .56, .07), (-.27, .40, -HD - .06), .015), OR), (box((.07, .56, .07), (.27, .40, -HD - .06), .015), OR), (box((.62, .07, .08), (0, .70, -HD - .06), .015), OR)]
W("babybody", T)
W("babydoor", [(box((.145, .48, .05), (.076 + i * .152, .24, 0), .012), var(np.asarray(TE) * (1.05 - .06 * (i % 2)), .05, 4.)) for i in range(3)] + [(box((.44, .06, .03), (.23, y, -.035), .01), OR) for y in (.11, .38)] + [(ball((.39, .25, -.06), .035, 8), (250, 206, 92))]) # hinge at x 0, y 0
def eye(P, N): q = np.hypot(P[:, 0], P[:, 1]); c = np.where((q < .205)[:, None], A3(255, 158, 40), A3(255, 196, 80)); c = np.where((q < .10)[:, None], A3(18, 12, 14), c); c = np.where((np.hypot(P[:, 0] + .055, P[:, 1] - .065) < .035)[:, None], A3(255, 255, 255), c); return np.where((P[:, 2] > 0)[:, None], A3(255, 158, 40), c)
W("babyeye", [(surf(lambda u, v: np.stack([.19 * np.sin(v * pi) * np.sin(u * 2 * pi), .19 * np.sin(v * pi) * np.cos(u * 2 * pi), -.10 * np.cos(v * pi)], -1), 48, 60), eye)])
W("babylid", [(box((.46, .46, .05), (0, -.23, 0), .02), var(TE, .05, 5.)), (box((.40, .05, .03), (0, -.10, -.035), .01), OR), (box((.40, .05, .03), (0, -.36, -.035), .01), OR)]) # hinge at the top
def scales(P, N): return A3(248, 140, 50) * (.88 + .16 * np.abs(np.sin(P[:, 1] * 22)))[:, None]
W("babyshin", [(rough(lathe([(0, 1), (.07, 1), (.062, .5), (.07, 0), (0, 0)], 14), .003, 20.), scales), (ball((0, 1, 0), .085, 9), (240, 128, 44))]) # 1 long from the lower end up, scaled in y
FT = [(ball((0, .07, .02), (.11, .07, .12), 10), scales)]
for a in (-34, 0, 34): d = A3(-np.sin(np.radians(a)), 0, -np.cos(np.radians(a))); FT += [(pipe(np.array([A3(0, .07, 0), d * .16 + A3(0, .075, 0), d * .30 + A3(0, .05, 0)]), [.055, .05, .042], 9), scales), (pipe(np.array([d * .28 + A3(0, .055, 0), d * .37 + A3(0, .06, 0), d * .45 + A3(0, .012, 0)]), [.036, .026, .004], 8), (54, 42, 44))]
W("babyfoot", FT)
# ------------------------------------------------ straw nest, 3.4 wide, .9 high; lantern; cup; apple; cap of the first egg
T = [(rough(lathe([(0, .30), (.95, .34), (1.25, .55), (1.42, .86), (1.62, .84), (1.74, .5), (1.60, .12), (1.2, 0), (0, 0)], 40), .05, 4.), var((206, 160, 84), .14, 5.))]
for i in range(420):
    a = r.uniform(0, 2 * pi); q, y = ((r.uniform(1.30, 1.72), r.uniform(.45, .92)) if i % 3 else (r.uniform(0, 1.1), .40)); d = a + pi / 2 + r.uniform(-.5, .5); l = r.uniform(.25, .55); c = A3(np.sin(a) * q, y, np.cos(a) * q); e = A3(np.sin(d), r.uniform(-.25, .30), np.cos(d)) * l; T.append((pipe(np.array([c - e, c + A3(0, .05, 0), c + e]), .016, 4), A3(236, 194, 108) * r.uniform(.80, 1.10)))
W("nest", T)
BK = (62, 54, 58); T = [(lathe([(0, .10), (.34, .10), (.36, 0), (0, 0)], 20), BK), (lathe([(0, 1.10), (.12, 1.08), (.36, .92), (.34, .88), (0, .88)], 20), BK), (lathe([(0, .86), (.17, .84), (.25, .50), (.17, .14), (0, .12)], 20), (255, 214, 130))]
for i in range(6): a = i * pi / 3; T.append((pipe([[.30 * np.sin(a), .08, .30 * np.cos(a)], [.30 * np.sin(a), .90, .30 * np.cos(a)]], .022, 6), BK))
a = np.linspace(0, pi, 15); T.append((pipe(np.c_[.22 * np.cos(a), 1.06 + .26 * np.sin(a), 0 * a], .024, 6), BK)); W("lantern", T)
W("cup", [(lathe([(0, .04), (.17, .06), (.21, .34), (.24, .34), (.20, .02), (.13, 0), (0, 0)], 24), (250, 246, 238)), (lathe([(0, .27), (.20, .27)], 20), (150, 86, 48)), (pipe(np.c_[.21 + .12 * np.sin(np.linspace(0, pi, 11)), .18 + .10 * np.cos(np.linspace(0, pi, 11)), 0 * np.linspace(0, 1, 11)], .025, 7), (94, 156, 214))])
W("apple", [(surf(lambda u, v: np.stack([np.sin(u * 2 * pi) * np.sin(v * pi) * (.42 + .05 * np.cos(v * pi)), .37 * np.cos(v * pi) - .10 * np.exp(-(v / .10) ** 2) + .08 * np.exp(-((1 - v) / .12) ** 2), -np.cos(u * 2 * pi) * np.sin(v * pi) * (.42 + .05 * np.cos(v * pi))], -1), 40, 28), lambda P, N: A3(206, 40, 40) * (1 + .12 * wv(P, 6.))[:, None] + A3(40, 34, 0) * np.clip(P[:, 1:2] * 2, 0, 1)), (pipe([[0, .24, 0], [.02, .40, 0], [.06, .50, 0]], .022, 6), (96, 64, 40)), (move(surf(lambda u, v: np.stack([(u * 2 - 1) * .10 * np.sin(v * pi), .03 * np.sin(v * pi), v * .32], -1), 6, 8), (.05, .42, 0), rot("y", 60)), (92, 160, 70))])
json.dump(dict(EM.LINES), open(J, "w"), indent=0); print("lines", len(EM.LINES))
