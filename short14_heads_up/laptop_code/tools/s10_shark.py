"""Short 10: a smoother, more natural ink shark. blender -b --factory-startup -P s10_shark.py -- c none"""
import sys, os
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); __file__ = os.path.join(D, "s10_ink.py")
L = open(__file__, encoding="utf-8").read().split("\n"); n = next(i for i, q in enumerate(L) if q.startswith('if "letters"')); exec("\n".join(L[:n]))
def smooth(S, k=5):
    S = np.asarray(S, float); P = np.vstack([2 * S[0] - S[1], S, 2 * S[-1] - S[-2]]); o = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]
        for t in np.arange(k) / k: o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o = np.array(o + [S[-1]]); o[:, 2:] = np.maximum(o[:, 2:], .02); return o
def rnd(L, k=4):
    S = np.asarray(L, float); m = len(S); o = []
    for i in range(m):
        a, b, c, d = S[i - 1], S[i], S[(i + 1) % m], S[(i + 2) % m]
        for t in np.arange(k) / k: o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o)
S = smooth([(-7.1, .60, .03, .03), (-6.85, .59, .24, .18), (-6.3, .55, .54, .40), (-5.5, .49, .88, .66), (-4.6, .41, 1.15, .92), (-3.6, .29, 1.36, 1.18), (-2.5, .15, 1.50, 1.42), (-1.2, .04, 1.54, 1.55), (0, 0, 1.46, 1.52), (.4, 0, 1.34, 1.40)])
at = lambda z: [np.interp(z, S[:, 0], S[:, k]) for k in (1, 2, 3)]
F = FM(); loft(F, S, 30, v=(.02, .42))
fin(F, rnd([(-1.7, 1.25), (-.7, 2.15), (.25, 3.3), (.55, 3.35), (.32, 2.3), (.45, 1.2)]), .17, "x")
for s in (-1, 1):
    fin(F, rnd([(1.0 * s, -1.5), (2.5 * s, -.55), (4.1 * s, 1.25), (3.85 * s, 1.45), (2.5 * s, .85), (1.05 * s, .15)]), .15, "y", (0, -.55, 0), rot("z", s * -.36))
    y, rx, ry = at(-4.7); e = A3(s * np.sin(1.08) * rx * .86, y + np.cos(1.08) * ry * .86, -4.7); ball(F, tuple(e), .27, BK, 12); ball(F, tuple(e + A3(s * .17, .05, -.10)), .125, WH, 10)
    for k in range(5):  # gill slits, dark lines that follow the skin
        z0 = -2.75 + k * .27; R_ = []
        for i, q in enumerate(np.linspace(1.12, 2.02 - .05 * k, 11)):
            w = .062 * np.sin(np.pi * (i + .15) / 10.3); zz = z0 + .16 * np.cos((q - 1.55) * 1.6)
            R_.append([A3(s * np.sin(q) * at(z)[1] * 1.012, at(z)[0] + np.cos(q) * at(z)[2] * 1.012, z) for z in (zz - w, zz + w)])
        for a_, b_ in zip(R_[:-1], R_[1:]): F.quad(a_[0], a_[1], b_[1], b_[0], [BK] * 4, A3(s, 0, 0))
for k, q in enumerate(np.linspace(-1.35, 1.35, 24)):
    x, z = np.sin(q) * 1.02, -3.55 - np.cos(q) * 1.72; y, rx, ry = at(z); yb = y - ry * np.sqrt(max(0, 1 - (x / rx) ** 2)); cone(F, (x, yb + .10, z), (np.sin(q) * .10, -1, .10), .56 + .20 * (k % 2), .135)
M_ = FM(); loft(M_, [(z, at(z)[0] - at(z)[2] + .11, at(z)[1] * .62, .15) for z in np.linspace(-5.1, -2.9, 9)], 14, u=lambda q: .5, v=(.93, .94)); F.join(M_); save_s(F, pre + "sharkF", ang=70)
F = FM(); loft(F, smooth([(-2.35, .02, .05, .05), (-2.15, .0, .56, .20), (-1.6, -.05, .92, .32), (-.8, -.10, 1.10, .46), (.2, -.15, 1.14, .60), (1.0, -.10, .9, .5)]), 22, u=lambda q: .35 + .3 * q, v=(.02, .30))
for k, q in enumerate(np.linspace(-1.3, 1.3, 20)): cone(F, (np.sin(q) * .90, .12, -.35 - np.cos(q) * 1.68), (np.sin(q) * .12, 1, .06), .50 + .18 * (k % 2), .12)
save_s(F, pre + "sharkJ", ang=70)
F = FM(); T_ = [(-1.3 * np.cos(q), 0, 1.46 * np.sin(q), 1.52 * np.sin(q)) for q in np.linspace(.05, 1.35, 7)] + [tuple(q) for q in smooth([(0, 0, 1.46, 1.52), (1.0, .03, 1.24, 1.32), (2.2, .08, .88, 1.0), (3.4, .12, .54, .68), (4.5, .15, .29, .42), (5.2, .17, .19, .34), (5.7, .18, .08, .22)])]; loft(F, T_, 30, v=(.33, .78))
fin(F, rnd([(4.7, .32), (5.6, 1.15), (6.75, 2.95), (7.1, 3.0), (6.55, 1.55), (6.1, .35), (6.4, -.7), (6.9, -1.85), (6.6, -1.95), (5.7, -.95), (4.8, 0)], 3), .13, "x")
fin(F, rnd([(2.4, .85), (3.0, 1.45), (3.4, 1.55), (3.3, .75)]), .08, "x")
for s in (-1, 1): fin(F, rnd([(.4 * s, 1.5), (1.3 * s, 2.2), (1.7 * s, 2.9), (1.4 * s, 2.9), (.4 * s, 2.5)]), .08, "y", (0, -.55, 0), rot("z", s * -.55))
save_s(F, pre + "sharkT", ang=70)
print("SHARK OK", MAN)
if MAN: manifest("ink_shark")
