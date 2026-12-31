"""The carved fountain of the square, one fifth of its real size: basin with sleeping faces, fluted foot with a scalloped bowl, and a stone child in a night cap that covers its eyes.
blender -b --factory-startup -P bf_fountain.py -- <version>"""
import sys, time; sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from ml_sdf import *
AR = sys.argv[sys.argv.index("--") + 1:]; pre = f"ml{AR[0]}_"; T0 = time.time(); pi = np.pi
src = open(__file__.replace("bf_fountain", "ml_casket"), encoding="utf-8").read().split("\n"); i0 = next(i for i, l in enumerate(src) if l.startswith("class Rel")); i1 = next(i for i in range(i0 + 1, len(src)) if src[i] and not src[i][0].isspace()); exec("\n".join(src[i0:i1]))
cl = np.clip
def look(moss, water):
    def f(P, N, F, bump=False):
        a, b, g = fbm(P, 2.2, 4, 11), fbm(P, 9, 3, 12), noise(P, 70, 13); H = .0022 * b + .0012 * g - .004 * sm(ridge(P, 5, 3, 14), .62, .9)
        if bump: return H
        ao = F.ao(P, N, (.02, .05, .12)); c = np.array((132, 128, 120), float) * (1 + .16 * a + .10 * b + .05 * g)[..., None]; c = mix(c, (92, 90, 92), sm(a, .1, .7) * .55); st = sm(fbm(P * np.array((9, .8, 9)), 1, 3, 15), .05, .6) * (np.abs(N[..., 1]) < .6); c = mix(c, (52, 54, 56), st * .5)
        m = sm(b + .7 * a + .9 * np.maximum(N[..., 1], 0) + 1.1 * sm(P[..., 1], water + .12, water) * 0 + moss - 1.0 * cl(ao, 0, 1), .05, .55); c = mix(c, np.array((62, 82, 44), float) * (1 + .25 * g)[..., None], m * .85); return c * (.16 + .84 * cl(ao, 0, 1) ** 1.3)[..., None], H, .82 - .10 * st + .08 * m
    return f
G = Group("stone", pre, 1440, 1440); h = .0115
# ---- basin: twelve panels round the wall, by turns a sleeping child and a moon with stars, thorns above and below
W = 2 * pi * 1.03 / 12; R1 = Rel(-W / 2, .0, W / 2, .42, 300); R1.face(0, .185, .070, .12); R1.thorn([(-W / 2 + .05, .075), (-.10, .09), (.10, .07), (W / 2 - .05, .085)], .009, .05, 1); [R1.star(v * .17, .25, .026) for v in (-1, 1)]
R2 = Rel(-W / 2, .0, W / 2, .42, 300); R2.moon(0, .20, .085); R2.star(.10, .27, .028); R2.star(-.16, .15, .022, .8); R2.star(.17, .14, .02, .1); R2.thorn([(-W / 2 + .05, .085), (-.10, .07), (.10, .09), (W / 2 - .05, .075)], .009, .05, 2)
B = Field((-1.18, -.03, -1.18), (1.18, .48, 1.18), h)
def basin(X, Y, Z):
    r = np.sqrt(X ** 2 + Z ** 2); t = np.arctan2(X, -Z) / (2 * pi) * 12; k = np.round(t); u = (t - k) * W; y = np.broadcast_to(Y, np.broadcast_shapes(r.shape, Y.shape)); uu = np.broadcast_to(u, y.shape); odd = np.broadcast_to(k.astype(int) % 2, y.shape); rel = np.where(odd == 0, R1.at(uu, y), R2.at(uu, y)) * (y > .05) * (y < .33); pil = np.abs(np.abs(uu) - W / 2)
    o = 1.005 + .030 * rel + .045 * sm(pil, .052, .040) + .012 * sm(np.abs(y - .20), .135, .125) * 0; w = np.maximum(np.maximum(r - o, .93 - r), np.maximum(-y, y - .36)); base = np.maximum(np.maximum(r - 1.085 + .35 * np.maximum(y - .035, 0), .93 - r), np.maximum(-y, y - .07)); q1, q2 = np.abs(r - 1.005) - .095, np.abs(y - .380) - .018; rim = np.sqrt(np.maximum(q1, 0) ** 2 + np.maximum(q2, 0) ** 2) + np.minimum(np.maximum(q1, q2), 0) - .020; chip = .012 * sm(noise(np.stack(np.broadcast_arrays(X, Y, Z), -1), 7, 5), .55, .9); fl = np.maximum(r - .95, np.abs(y - .10) - .03); return np.minimum(np.minimum(np.minimum(w, base), rim + chip), fl) * .8
B.fn(basin, 0, "add"); G.add("fbasin", B, 15000, look(.12, .3), 1.)
# ---- foot, bowl with shells, upper foot
C = Field((-.60, .08, -.60), (.60, 1.36, .60), h); ys = [.08, .16, .22, .26, .34, .46, .66, .78, .84, .88]; rs = [.27, .27, .23, .17, .14, .115, .105, .15, .19, .16]; yt = [.98, 1.02, 1.06, 1.14, 1.20, 1.25, 1.30, 1.335]; rt = [.15, .13, .095, .085, .12, .19, .215, .20]
def foot(X, Y, Z):
    r = np.sqrt(X ** 2 + Z ** 2); t = np.arctan2(X, -Z); a = r - np.interp(Y, ys, rs) + .012 * np.abs(np.sin(t * 8)) * sm(np.abs(Y - .56), .24, .18); a = np.maximum(a, np.maximum(.08 - Y, Y - .92)); b = np.maximum(r - np.interp(Y, yt, rt) + .008 * np.abs(np.sin(t * 6)), np.maximum(.96 - Y, Y - 1.335)); R = .505 + .022 * np.abs(np.cos(t * 8)); yb = .985 - .15 * np.sqrt(cl(1 - (r / R) ** 2, 0, 1)); shell = np.maximum(np.maximum(yb - .010 * np.abs(np.sin(t * 16)) * sm(r, .1, .4) - Y, Y - .995), r - R); dish = np.maximum(np.abs(r - 0) - .455, .925 + .10 * (r / .455) ** 4 - Y); return np.minimum(np.minimum(a, np.maximum(shell, -np.maximum(dish, Y - 1.2))), b) * .75
C.fn(foot, 0, "add"); G.add("ffoot", C, 11000, look(.05, .95), 1.)
# ---- the stone child: night gown, night cap, both hands over the eyes
S = Field((-.42, -.02, -.36), (.52, 1.02, .36), .0095); S.path([(0, .02, 0), (0, .20, .005), (0, .38, .01), (0, .52, .01)], [.185, .150, .115, .095], .03)
for k in range(11): a = k * 2 * pi / 11 + .2; S.path([(np.sin(a) * .185, .02, np.cos(a) * .185), (np.sin(a) * .150, .16, np.cos(a) * .150), (np.sin(a) * .100, .36, np.cos(a) * .100)], [.026, .018, .006], .02)
[S.ell((v * .07, .025, -.17), (.050, .035, .075), .015) for v in (-1, 1)]; S.ell((0, .685, -.01), (.158, .150, .150), .025); S.ell((0, .605, -.12), (.022, .016, .02), .02)
for v in (-1, 1):
    S.path([(v * .085, .495, .0), (v * .205, .47, -.075), (v * .150, .62, -.185)], [.048, .046, .036], .015); S.ell((v * .068, .690, -.168), (.056, .050, .026), .012); [S.path([(v * .10, .665 + .024 * q, -.182), (v * .050, .672 + .025 * q, -.196), (v * .010, .674 + .024 * q, -.188)], [.0135, .0135, .011], .004) for q in range(4)]
S.path([(0, .745, 0), (.02, .83, .02), (.10, .93, .04), (.21, .95, .05), (.29, .86, .05), (.31, .74, .05)], [.168, .135, .085, .056, .040, .026], .02); S.ell((.312, .70, .05), (.045, .045, .045), .008); S.fn(lambda X, Y, Z: np.sqrt((np.sqrt(X ** 2 + (Z + .005) ** 2) - .155) ** 2 + (Y - .775 + .12 * Z) ** 2) - .030, .01, "add"); G.add("fchild", S, 12000, look(.0, -1), 1.3)
G.finish(rough_k=4, metal=0.)
import os
lock = os.path.join(os.path.dirname(os.path.abspath(__file__)), "manifest.lock")
while True:
    try: os.close(os.open(lock, os.O_CREAT | os.O_EXCL)); break
    except FileExistsError: time.sleep(.3)
try: save_manifest("fountain")
finally: os.remove(lock)
print("seconds", round(time.time() - T0))