"""Mr. Lullaby's head, cap, skin. blender -b --factory-startup -P ml_body.py -- <version> head|cap|skinA|skinB
Bones hang down (-Y) from their joint, front = -Z, his right hand is at +X. Studs."""
import sys, time; sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from ml_sdf import *
VER, WHAT = sys.argv[sys.argv.index("--") + 1:][:2]; pre = f"ml{VER}_"; T0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True)
# ------------------------------------------------ paint
def skin(base=(176, 160, 145), dark=(44, 36, 32), scale=1., wr=1., rough=.62):
    def f(P, N, F, bump=False):
        w = ridge(P, (2.2 * scale, 7 * scale, 2.2 * scale), 3, 11); a = fbm(P, 3.0 * scale, 3, 3); fine = noise(P, 34, 5) * .6 + noise(P, 70, 6) * .4
        H = wr * (.024 * w + .012 * a + .0026 * fine)
        if bump: return H
        ao = F.ao(P, N); big = fbm(P, 1.1, 3, 8); vein = sm(ridge(P + .15 * noise(P, 2, 4)[..., None], 2.0, 2, 21), .72, 1.0)
        c = np.array(base, float) * (1 + .16 * big + .10 * a + .05 * fine)[..., None]; c = mix(c, (150, 132, 116), sm(big, .25, 1.) * .35); c = mix(c, (92, 78, 82), vein * .30); c = mix(c, dark, sm(-w, .25, 1.) * .60); c = mix(c, (88, 68, 52), sm(fbm(P, 2.4, 3, 14), .25, .8) * .45); c = c * (.20 + .80 * ao ** 1.25)[..., None]
        return c, H, rough + .10 * a - .08 * sm(w, .2, 1)
    return f
def cloth(P, N, F, bump=False, seam=None):
    cr = ridge(P + .10 * noise(P, 3, 2)[..., None], (3.2, 2.0, 3.2), 3, 31); wv = np.sin(P[..., 1] * 210) * .5 + np.sin((P[..., 0] * .8 + P[..., 2] * .6) * 210) * .5; f = noise(P, 60, 7); H = .016 * cr + .0011 * wv + .002 * f
    if bump: return H
    ao = F.ao(P, N, (.04, .10, .22)); a, b = fbm(P, 1.3, 4, 41), fbm(P, 3.4, 4, 45); c = np.array((206, 190, 152), float) * (1 + .07 * b + .05 * f + .03 * wv)[..., None]
    c = mix(c, (190, 158, 88), sm(a, .02, .55) * .62); c = mix(c, (118, 86, 46), sm(b, .28, .75) * .60); c = mix(c, (72, 56, 40), sm(fbm(P, 7, 3, 49), .35, .9) * .45); c = mix(c, (96, 76, 52), sm(-cr, .1, .9) * .45); return c * (.22 + .78 * ao ** 1.2)[..., None], H, .88 + .04 * b
ico = lambda P, n=8: P
# ------------------------------------------------ head. Origin = middle of the head, face = -Z
yU = lambda x: -.40 + 1.02 * x * x; yL = lambda x: -.95 + 2.62 * x * x; MX = .585   # upper and lower lip
JC = A3(0, -.14, .12)   # the jaw turns here
def skullfield(h=.013):
    F = Field((-.95, -1.62, -1.12), (.95, 1.15, .95), h)
    F.ell((0, .36, 0), (.71, .80, .74), 0); F.ell((0, -.36, -.13), (.56, .86, .55), .22); F.ell((0, -1.02, -.30), (.235, .47, .235), .20)
    for s in (-1, 1):
        F.cap((s * .47, -.06, -.45), (s * .57, .02, -.14), .13, .12, .16); F.cap((s * .10, .50, -.66), (s * .56, .52, -.40), .085, .10, .12); F.cap((s * .30, -.30, -.50), (s * .50, -.12, -.40), .10, .10, .12)
        F.path([(s * .10, -.24, -.64), (s * .33, -.30, -.56), (s * .54, -.06, -.40)], .035, .06)     # fold from the nose round the smile
    F.path([(0, .46, -.69), (0, .16, -.715), (0, -.12, -.70)], [.040, .045, .052], .10)
    for s in (-1, 1): F.cap((s * .034, -.17, -.80), (s * .046, -.07, -.76), .015, .021, .02, "cut"); F.ell((s * .30, .20, -.66), (.185, .265, .30), .07, rot("z", -s * 13), "cut")
    F.path([(-.40, .74, -.62), (0, .80, -.72), (.40, .74, -.62)], .012, .03, op="cut"); return F
def front(F, x, y):   # where the face is at (x, y)
    x, y = np.atleast_1d(x), np.atleast_1d(y); z = np.linspace(-1.08, .3, 280); d = F.at(np.stack([np.repeat(x[:, None], 280, 1), np.repeat(y[:, None], 280, 1), np.repeat(z[None], len(x), 0)], -1)); i = (d < 0).argmax(1); return z[i]
if WHAT == "head":
    S = skullfield(); S0 = S.copy(); LIPK = .02
    mouth = lambda X, Y, Z: np.maximum(np.maximum(Y - yU(X), yL(X) - Y) * .75, np.maximum(np.abs(X) - MX, Z + .02))
    S.fn(mouth, LIPK); jawcut = lambda X, Y, Z: np.minimum(yL(X), -.13 + 0 * X) + .012 - Y
    U, J = S.copy(), S0.copy(); U.fn(lambda X, Y, Z: -jawcut(X, Y, Z) * .8, .015); J.fn(lambda X, Y, Z: jawcut(X, Y, Z) * .8 + .014, .015)
    # hollow jaw: a deep dark dish behind the lower teeth
    J.ell((0, -.36, -.05), (.44, .52, .44), .03, op="cut"); J.ell((0, -.55, -.32), (.30, .36, .22), .05, op="cut")
    def mask(P, N, F, bump=False):
        cr = ridge(P + .08 * noise(P, 3, 2)[..., None], (5, 2.6, 5), 3, 51); fine = noise(P, 40, 5); rim = np.abs(P[..., 1] - yU(P[..., 0])); crack = sm(ridge(P + .05 * noise(P, 6, 9)[..., None], 2.6, 1, 77), .600, .622); H = .009 * cr + .0020 * fine - .010 * crack + .004 * fbm(P, 9, 2, 6)
        if bump: return H
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; ao = F.ao(P, N, (.04, .10, .22)); a, b = fbm(P, 1.6, 3, 61), fbm(P, 5, 3, 65); c = np.array((232, 216, 188), float) * (1 + .07 * a + .07 * b + .04 * fine)[..., None]
        c = mix(c, (150, 118, 82), sm(a, .05, .6) * .50); c = mix(c, (92, 68, 50), sm(fbm(P, (7, 1.6, 7), 3, 71), .25, .8) * .42 * sm(.5 - y, -.3, .5)); c = mix(c, (70, 52, 42), crack * .30); c = mix(c, (110, 88, 68), sm(-cr, .2, .9) * .4)
        for s in (-1, 1):   # soot round the eyes and thin runs under them
            e = np.sqrt(((x - s * .30) / .20) ** 2 + ((y - .20) / .29) ** 2); c = mix(c, (14, 11, 11), sm(e + .20 * b, 1.75, .98) * sm(-z, .1, .35)); c = mix(c, (24, 18, 17), sm(np.abs(x - s * .30 - .05 * noise(P, 3, 81)), .15, .02) * sm(y, -.75, .05) * (y < .1) * sm(noise(P, (16, 1.2, 16), 83), -.15, .5) * .75 * sm(-z, .1, .3))
        lip = np.minimum(np.abs(y - yU(x)), np.abs(y - yL(x))); c = mix(c, (72, 34, 30), sm(lip, .075, .01) * (np.abs(x) < .66) * sm(-z, .0, .2) * .85)
        ins = sm(-S0.at(P), .035, .075); c = c * (.18 + .82 * ao ** 1.2)[..., None]; c = mix(c, (5, 4, 4), ins); return c, H, np.clip(.50 + .10 * a + .25 * ins, 0, 1)
    G = Group("face", pre, 1024, 1024); G.add("skull", U, 15000, mask); G.add("jaw", J, 9000, mask); G.finish()
    # teeth: a steel comb, one long thin tooth beside the other
    TU, TL, W, K = Mesh(), Mesh(), Mesh(), Mesh(); rs = np.random.RandomState(4); n = 19
    for up, M, n in ((True, TU, 25), (False, TL, 23)):
        for i in range(n):
            x = (i - (n - 1) / 2) / ((n - 1) / 2) * (MX - (.065 if up else .115)); g = yU(x) + .05 if up else yL(x) - .05; mid = (yU(x) + yL(x)) / 2; e = mid + (rs.uniform(-.055, .035) if up else rs.uniform(-.02, .05) - .03); e = min(e, g - .05) if up else max(e, g + .05); t = np.linspace(0, 1, 7); y = g + (e - g) * t
            z = np.interp(t, [0, 1], front(S0, [x, x], [np.clip(g, yL(x), yU(x)), mid])) + .070 + (0 if up else .034); xx = x + rs.uniform(-.008, .008) * t; w = (.0190 if up else .0185) * (1 - .30 * t ** 3) * rs.uniform(.9, 1.05); w[-1] *= .55
            tube(M, np.c_[xx, y, z], w, 8, lambda C: C + A3(0, 0, 1), v01=True, flat=1.0)
    for up, M in ((True, TU), (False, TL)):   # the bar that holds them
        x = np.linspace(-MX + .03, MX - .03, 40); y = yU(x) + .035 if up else yL(x) - .035; tube(M, np.c_[x, y, front(S0, x, np.clip(y, yL(x), yU(x))) + (.080 if up else .115)], .030, 7, None, 1.)
    TU.save(pre + "teethU", "steel"); TL.save(pre + "teethL", "steel")
    for s in (-1, 1):   # wires that pull the smile up: out of the corner, round a hook in the cheek, up under the cap
        c0 = A3(s * (MX - .05), -.08, front(S0, [s * (MX - .05)], [-.08])[0]); q = lambda x, y, o=.02: (lambda p: p + S0.grad(p[None])[0] * o)(S0.snap(A3(s * x, y, front(S0, [min(x, .60)], [y])[0])[None])[0])
        tube(W, spline([c0 + [0, -.06, .06], c0 + [s * .02, 0, -.045], q(.60, .03, .05), q(.655, .13, .03), q(.68, .30, .022), q(.67, .50, .022), q(.62, .70, .02)], 30), .0155, 7, None, 1.); tube(W, spline([q(.56, -.16, -.02), q(.60, -.15, .05), q(.625, -.04, .06), q(.60, .06, .055), q(.56, .10, -.02)], 26), .0135, 7, None, 1.)
        P = q(.672, .33, .0); rivet(W, P, S0.grad(P[None])[0], .045)
    W.save(pre + "wire", "steel")
    x = np.linspace(-.54, .54, 60); L = np.c_[x, yU(x) + .062, front(S0, x, yU(x) + .062)]; stitch(K, L, S0.grad(L), .072, .105, .0085, True, 3); L = np.array([(.16, .98, -.6), (.10, .72, -.7), (.13, .56, -.7)]); K.save(pre + "facestitch", "thread"); print("eye hole", front(S, [.30], [.20]))
# ------------------------------------------------ cap, collar round the neck, hanging tip
if WHAT == "cap":
    S0 = skullfield(.02); h = .017; F = Field((-1.45, -.75, -1.05), (1.0, 1.95, 1.12), h); X, Y, Z = np.meshgrid(*[a.astype(np.float32) for a in F.ax], indexing="ij"); P = np.stack([X, Y, Z], -1); d0 = S0.at(P); out = np.linalg.norm(np.maximum(0, np.maximum(S0.lo - P, P - (S0.lo + S0.h * (S0.n - 1)))), axis=-1); d0 = d0 + out
    d0 = np.minimum(d0, 1.0); rim = Y - (.60 - .80 * sm(Z, -.55, .75) + .05 * np.sin(X * 5)); fold = .020 * np.sin(rim * 24 + 2.2 * noise(P, 1.7, 2)) + .022 * ridge(P, (2, 3.5, 2), 2, 9)
    shell = np.maximum(np.abs(d0 - .075 - .10 * sm(rim, .0, .9) + fold) - .040, -rim * .85); roll = np.sqrt((np.maximum(np.abs(rim - .055) - .045, 0)) ** 2 + (d0 - .095 + .6 * fold) ** 2) - .062; F.d = np.minimum(np.minimum(shell, roll), 9).astype(np.float32); hole = np.sqrt(X ** 2 + (Y - .02) ** 2) - .50; F.d = np.where(Z > .30, np.maximum(F.d, -hole), F.d).astype(np.float32)   # the neck goes in here
    F.path([(.02, 1.10, .10), (-.30, 1.30, .10), (-.66, 1.28, .06), (-.95, 1.00, .02), (-1.07, .70, 0)], [.56, .50, .36, .26, .20], .16)
    for q, r in ((.0, .03), (.4, .034), (.75, .03)): F.path([(-.10 - q * .8, 1.62 - q * .3, -.35 + .2 * q), (-.22 - q * .7, 1.50 - q * .25, .1), (-.10 - q * .7, 1.5 - q * .3, .5)], r, .09)
    G = Group("cap", pre, 1024, 1024); G.add("cap", F, 15000, cloth); tip = []
    for i in range(5):   # links of the hanging tip, each .36 long
        r0, r1 = .205 - .022 * i, .185 - .022 * i; T = Field((-.36, -.56, -.36), (.36, .24, .36), .014); T.path([(0, .04, 0), (.012 * (-1) ** i, -.18, .01), (0, -.38, 0)], [r0, (r0 + r1) / 2 + .012, r1], 0); T.d += (.016 * ridge(np.stack(np.meshgrid(*T.ax, indexing="ij"), -1) + i, (3.5, 1.6, 3.5), 2, 13 + i)).astype(np.float32); tip.append(T); G.add(f"tip{i}", T, 1500, cloth)
    T = Field((-.34, -.75, -.34), (.34, .25, .34), .013); T.ell((0, -.13, 0), (.165, .15, .165), 0); T.path([(-.14, -.02, 0), (0, .02, -.15), (.14, -.02, 0), (0, .02, .15), (-.14, -.02, 0)], .040, .03); r = np.random.RandomState(3)
    for k in range(9): a = k * .698 + r.uniform(-.2, .2); L = r.uniform(.2, .40); T.path([(np.cos(a) * .06, -.22, np.sin(a) * .06), (np.cos(a) * .12, -.26 - L * .5, np.sin(a) * .12), (np.cos(a) * .15, -.26 - L, np.sin(a) * .13)], [.055, .038, .008], .03)
    G.add("knot", T, 3500, cloth)
    # collar: a thick rolled ring of blanket round the neck, high behind, open to a V in front. Origin = foot of the neck
    q = Field((-1.15, -.85, -1.05), (1.15, .85, 1.05), .017); a = np.linspace(-np.pi, np.pi, 49); v = np.cos(a)   # a = 0 front
    for R, dy, r, k in ((.62, .00, .15, 0), (.55, .16, .115, .05), (.70, -.13, .13, .05)):
        K = np.c_[np.sin(a) * R * 1.06, dy + .16 * np.clip(-v, 0, 1) - .50 * np.clip(v, 0, 1) ** 5 + .02 * np.sin(5 * a), -np.cos(a) * R * .86]; q.path(K, r * (1 + .12 * np.sin(a * 4 + R * 9)), k, 90)
    PP = np.stack(np.meshgrid(*q.ax, indexing="ij"), -1); q.d += (.024 * ridge(PP, (2.2, 5.0, 2.2), 2, 23)).astype(np.float32); G.add("collar", q, 9000, cloth); G.finish()
    K = Mesh(); line = lambda L, F: (lambda p: (p, F.grad(p)))(F.snap(spline(L, 60), 8))
    for L in ([(0, .72, -.92), (.02, 1.15, -.80), (-.05, 1.62, -.30)], [(.62, .55, -.62), (.70, .95, -.20), (.45, 1.35, .10), (-.1, 1.70, .2)], [(-.62, .55, -.62), (-.72, .85, -.35), (-.95, 1.15, -.2), (-1.12, .95, -.15), (-1.2, .72, -.12)], [(-.55, 1.62, -.25), (-.45, 1.45, -.45), (-.42, 1.1, -.62), (-.40, .72, -.85)]): stitch(K, *line(L, F), .125, .15, .0125, True, 5)
    K.save(pre + "capstitch", "thread")
    for i in (0, 2, 3): K = Mesh(); a = np.linspace(0, 6.283, 40); r = .23 - .022 * i; stitch(K, *line(np.c_[np.cos(a) * r, -.20 + .04 * np.sin(2 * a), np.sin(a) * r], tip[i]), .11, .12, .011, True, i); K.save(pre + f"tipstitch{i}", "thread")
    K = Mesh(); a = np.linspace(-2.7, 2.7, 80); v = np.cos(a); L = np.c_[np.sin(a) * .95, -.16 - .50 * np.clip(v, 0, 1) ** 5 + .16 * np.clip(-v, 0, 1), -np.cos(a) * .80]; stitch(K, *line(L, q), .13, .15, .0125, True, 8); K.save(pre + "collarstitch", "thread")
# ------------------------------------------------ skin of the trunk and the neck. Trunk origin = hips (between the legs' joints)
if WHAT == "skinA":
    F = Field((-1.25, -.55, -.95), (1.25, 4.15, .95), .021); sp = [(0, .0, .10), (0, .75, .16), (0, 1.5, .24), (0, 2.3, .34), (0, 3.0, .28), (0, 3.55, .02), (0, 3.85, -.20)]; C = spline(sp, 24)
    F.ell((0, .10, 0), (.62, .38, .38), 0); F.cap((0, .2, .02), (0, 1.5, .05), .34, .36, .15); F.ell((0, 2.55, 0), (.80, 1.02, .50), .25); F.ell((0, 1.85, .06), (.60, .95, .37), .25); F.ell((0, 3.25, .0), (.72, .42, .40), .2); F.cap((0, 3.4, .0), (0, 3.95, -.18), .40, .36, .18); F.path(sp, .13, .10)
    RB = []
    for s in (-1, 1):
        F.cap((s * .25, 3.38, .0), (s * .98, 3.28, .02), .20, .20, .14); F.ell((s * .48, 2.92, .36), (.28, .46, .12), .08, rot("z", s * 14)); F.cap((s * .30, 3.30, .36), (s * .92, 3.36, .12), .05, .07, .06); F.ell((s * .42, .28, .20), (.22, .30, .14), .1)
        for i in range(8): y = 3.05 - .24 * i; w = [.74, .80, .83, .82, .79, .73, .64, .52][i]; RB.append((s, i, y, w))
        F.path([(s * .20, 2.0, .42), (s * .20, 1.2, .30), (s * .24, .4, .28)], [.07, .09, .07], .08)
    B0 = F.copy()
    for s, i, y, w in RB: K = B0.snap(spline([(s * .10, y + .10, .60), (s * w * .55, y + .02, .60), (s * w * 1.05, y - .16, .26), (s * w * 1.05, y - .30, -.12), (s * w * .5, y - .42, -.55)], 22), 12); F.path(K + B0.grad(K) * .004, [.060, .064, .060, .055, .045], .030, 26)
    for i in range(15): c = np.array([np.interp(i / 14, np.linspace(0, 1, 24), C[:, k]) for k in range(3)]); b = 1 - .35 * abs(i / 14 - .55); F.ell(c + [0, 0, .13], (.085 * b, .080, .10), .035); F.cap(c + [0, 0, .15], c + [0, -.05, .27 * b + .02], .045, .030, .03); [F.cap(c + [0, .02, .10], c + [s * .19 * b, .04, .08], .045, .035, .04) for s in (-1, 1)]
    G = Group("skinA", pre, 1024, 1024); G.add("trunk", F, 16000, skin(scale=.8), 1.)
    for i in range(3):   # links of the neck: thin, dry skin over a knobbly spine behind (+Z), a windpipe in front and four hard cords. The cords stand at the same places in every link, so they run through
        N = Field((-.56, -.40, -.56), (.56, .40, .62), .0155); r = np.random.RandomState(i); N.cap((0, -.24, 0), (0, .24, 0), .235, .235, 0)
        for s in (-1, 1): N.path([(s * .200, -.27, -.17), (s * .225, 0, -.17), (s * .200, .27, -.17)], [.060, .050, .060], .025); N.path([(s * .275, -.27, .05), (s * .290, 0, .05), (s * .275, .27, .05)], [.050, .042, .050], .025)
        for y in (-.17, -.02, .13): a = np.linspace(-.8, .8, 9); N.path(np.c_[np.sin(a) * .155, y + 0 * a, -.13 - np.cos(a) * .125], .036, .025)   # rings of the windpipe
        N.ell((0, .02, .27), (.120, .125, .115), .045); N.ell((0, -.02, .37), (.050, .085, .085), .045); [N.cap((s * .08, .02, .24), (s * .25, -.02, .17), .055, .040, .04) for s in (-1, 1)]   # one bone of the spine
        for k in range(3): b = r.uniform(0, 6.28); N.path([(np.cos(b) * .245, -.2, np.sin(b) * .245), (np.cos(b + .3) * .255, 0, np.sin(b + .3) * .255), (np.cos(b + .5) * .245, .2, np.sin(b + .5) * .245)], .016, .02)
        G.add(f"neck{i}", N, 2200, skin((150, 130, 112), (26, 20, 18), 1.5, .75), 1.3)
    G.finish()
# ------------------------------------------------ arms, legs, hands, feet
if WHAT == "skinB":
    G = Group("skinB", pre, 1024, 1024); sk = skin(scale=1.3); PT = lambda F: np.stack(np.meshgrid(*F.ax, indexing="ij"), -1)
    def bone(L, r0, rm, r1, bow, seed, kn=.05):
        F = Field((-.42, -L - .36, -.42), (.42, .36, .42), .0145); F.path([(0, 0, 0), (bow, -L * .33, .01), (-bow * .6, -L * .7, 0), (0, -L, 0)], [r0 * .86, rm, rm, r1 * .82], 0, 14); r = np.random.RandomState(seed)
        for y, R in ((0, r0), (-L, r1)): F.ell((0, y, 0), (R * .74, R * 1.0, R * .74), .08); [F.ell((s * R * .52, y + (-.02 if y else .02) * s, .03), (R * .40, R * .62, R * .50), .045) for s in (-1, 1)]; F.ell((0, y, R * .55), (R * .36, R * .80, R * .38), .05)
        F.path([(rm * .75, -.18, -.02), (rm * .95 + bow, -L * .4, -.03), (rm * .7, -L + .15, -.02)], [.045, .052, .045], .035); F.path([(-rm * .7, -.15, .03), (-rm * .75, -L * .5, .05), (-rm * .7, -L + .15, .02)], [.04, .045, .045], .035); F.path([(.02, -.2, -rm * .8), (.0, -L * .5, -rm * 1.0), (-.02, -L + .2, -rm * .7)], [.028, .034, .028], .03); return F
    G.add("upper", bone(1.5, .215, .125, .20, .035, 1), 3200, sk); G.add("fore1", bone(1.5, .20, .115, .195, -.04, 2), 3200, sk); G.add("fore2", bone(1.5, .195, .108, .150, .03, 3), 3200, sk); G.add("thigh", bone(2.25, .26, .17, .235, .04, 4), 3000, sk, .7); G.add("shin", bone(2.35, .225, .135, .165, -.03, 5), 3600, sk)
    # right hand, palm looks to -Z, fingers hang down. Same knuckle points in Lullaby.luau (KN)
    KN = [(-.225, -.66, 0), (-.075, -.72, -.01), (.080, -.70, -.01), (.225, -.62, 0), (.20, -.22, -.06)]; H = Field((-.42, -.95, -.32), (.42, .28, .32), .012); H.ell((0, 0, 0), (.145, .15, .12), 0); H.ell((0, -.36, .0), (.23, .30, .085), .10)
    for i, k in enumerate(KN[:4]): H.path([(k[0] * .35, -.05, .03), (k[0] * .72, -.36, .055), k], [.055, .050, .075], .035); H.ell(k, (.085, .085, .085), .03)
    H.path([(.06, -.06, -.02), (.15, -.14, -.05), KN[4]], [.07, .085, .08], .05); G.add("palmR", H, 3000, skin(scale=2.4, wr=.55), 1.3, "palmL")
    for n, L, r0, r1, nail in (("f1", .50, .078, .062, 0), ("f2", .42, .068, .054, 0), ("f3", .40, .058, .034, 1)):
        q = Field((-.15, -L - .16, -.17), (.15, .15, .15), .0085); q.path([(0, 0, 0), (0, -L * .5, .008), (0, -L, 0)], [r0 * .72, r0 * .62, r1 * .75], 0); q.ell((0, 0, .008), (r0, r0 * .95, r0), .03); q.ell((0, -L, .004), (r1, r1, r1), .03); q.path([(0, -.02, .05), (0, -L * .5, .048), (0, -L + .02, .04)], .017, .02)
        if nail: q.path([(0, -L + .10, .030), (0, -L - .02, .036), (0, -L - .12, .012)], [.034, .032, .008], .012)
        G.add(n, q, 1000, skin(scale=3.2, wr=.45), 1.3)
    # right foot: sole at y = -.42, joint in the ankle, toes to the front. Big toe on the inside (-X)
    f = Field((-.62, -.46, -1.42), (.62, .36, .62), .0155); s0 = -.42; f.ell((0, 0, 0), (.165, .17, .17), 0); f.ell((-.13, .0, .0), (.07, .085, .085), .04); f.ell((.13, -.04, .02), (.07, .085, .085), .04); f.ell((0, -.27, .26), (.155, .17, .20), .10); f.cap((0, -.05, .04), (0, -.28, .22), .12, .12, .10); f.ell((0, -.25, -.30), (.20, .15, .48), .12)
    for i, (x, z, r, L) in enumerate(((-.235, -.72, .092, .40), (-.095, -.80, .068, .40), (.030, -.79, .063, .37), (.145, -.73, .060, .33), (.250, -.64, .058, .28))):
        f.path([(x * .30, -.06, -.12), (x * .72, -.17, -.42), (x, s0 + .115, z)], [.045, .048, .065], .035); f.ell((x, s0 + .11, z), (r * 1.0, .095, r * 1.1), .04); dx = x * .28; f.path([(x, s0 + .10, z), (x + dx * .5, s0 + .145, z - L * .45), (x + dx, s0 + r * .78, z - L)], [r * .75, r * .80, r * .82], .025); f.ell((x + dx * .5, s0 + .15, z - L * .45), (r * .95, r * .85, r * .85), .02); f.ell((x + dx * 1.02, s0 + r * 1.25, z - L * 1.10), (r * .62, r * .28, r * .62), .010)
    f.fn(lambda X, Y, Z: Y - s0 + 0 * X + 0 * Z, .03); G.add("footR", f, 7000, skin(scale=1.9, wr=.6), 1.15, "footL"); G.finish()
save_manifest(WHAT); print("seconds", round(time.time() - T0))
