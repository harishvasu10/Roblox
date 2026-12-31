"""Mr. Typo, final design: paper dragon body + book-jaws head. blender -b --factory-startup -P s10_dragon.py -- <version> [tex,body,head]
Ring: radius 1, height 1 along y. Head: half width 1, looks to -z, middle at 0; the two halves turn round the top middle (0, .84), like a beak."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_lib import *
import s10_lib
# rich colours (the owner, 26 Dec 03:16 IST): aged gold to burnt amber paper, crimson leather, blue-black ink with a violet sheen, warm brass
s10_lib.CREAM, s10_lib.OLD, s10_lib.BROWN, s10_lib.INK = CREAM, OLD, BROWN, INK = A3(214, 197, 168), A3(176, 151, 118), A3(92, 66, 44), A3(11, 10, 12)
a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WHAT = a[1].split(",") if len(a) > 1 else ["tex", "body", "head"]; pre = f"s10_{V}_"; I3 = np.eye(3)
EDGE, TOOTH, HOLE = .78, .86, .95   # strips in the picture "paper"
if "tex" in WHAT:
    # rings: three rows (cream, ink splashes, ink black). v 0 = deep in the fold, 1 = the crease
    W, H = 2048, 1536; c, h = paper(W, H, 121, 46); r = np.full((H, W), .85); n1, n2, n3 = fbm(W, H, 6, 6, 131), fbm(W, H, 44, 4, 133), fbm(W, H, 16, 5, 135); y = np.arange(H)[:, None] / H * 3; row = y.astype(int); v = y - row
    c = mix(c, BROWN * .9, np.clip(n1 * .7 + n3 * .3 - .38, 0, .30)); black = mix(A3(11, 10, 14), A3(40, 38, 44), np.clip(.12 + n2 * .6 + n3 * .6, 0, 1)); worn = sm(n1 + n2 * .5 + n3 * .3, .62, .70) * .8; blk = mix(black, OLD * .8, worn); mid = c.copy(); rm = r.copy(); splat(mid, rm, 18, 420, W, H, .016, .96); mid = mix(mid, black, sm(n1 + n3 * .55 + n2 * .2, .06, .14)); sp = c.copy(); splat(sp, r.copy(), 8, 60, W, H, .005, .8)
    c = np.where((row == 0)[..., None], sp, np.where((row == 1)[..., None], mid, blk)); pap = row < 2; st = np.clip(fbm(W, H, 9, 4, 137) * 1.3 - .42, 0, .5); c = np.where(pap[..., None], mix(c, BROWN, st), c)
    run = sm(n3 * .8 + noise(W, H, 90, 139, 6) * .9 + (.10 - v) * 1.5, .62, .78) * pap; c = mix(c, INK, run * .92); ao = .34 + .66 * sm(v, .03, .45); c = c * ao[..., None]; burnt = sm(v + n2 * .10 + n3 * .06, .80, .97) * pap; c = mix(c, A3(70, 42, 22), burnt * .12); edge = sm(v + n2 * .03, .972, .992); c = mix(c, np.where((row == 2)[..., None], A3(150, 134, 112), A3(236, 214, 176)), edge * .80); wet = np.maximum(run, (row == 2) * (1 - worn)); pics(pre, "ring", c, h + n3 * .2, .80 - .50 * wet, 0, 1.8)
    W = H = 1024; c, h = paper(W, H, 3, 34); r = np.full((H, W), .86); hh = 768; splat(c, r, 5, 60, W, hh, .010, .93); y = np.arange(H)[:, None] / H; n = noise(W, H, 200, 9, 6); x = np.broadcast_to(np.arange(W)[None] / W, (H, W)); e = (y > .75) & (y <= .83); sx = fbm(W, H, 7, 4, 77); pg = ((y - .75) / .0066).astype(int); tone = np.random.RandomState(12).uniform(.72, 1.12, 16)[np.clip(pg, 0, 15)]; ec = mix(OLD * .56, A3(172, 148, 112), np.clip(.55 + sx * .5, 0, 1)) * tone[..., None]; ec = mix(ec, BROWN * .8, np.clip(sx * 1.6 - .25, 0, .7)); ec = mix(ec, INK, sm(np.roll(sx, 300, 1), .62, .72)); c = np.where(e[..., None], ec, c)
    ln = (np.abs((x * 46) % 1 - .5) < .16) & (y < .70); wd = noise(W, H, 46, 15, 120) > -.35; c = mix(c, INK * 2.2, (ln & wd) * .16); dp = np.where(y < .745, .03 + .97 * sm(y, .16, .72), 1.); c = c * dp[..., None]; k = y > .90; c = np.where(k[..., None], INK * .3, c); r = np.where(k, 1., r); h = np.where(k | e, 0, h); pics(pre, "paper", c, h, r, 0, 1.5)
    W = H = 512; n1, n2 = fbm(W, H, 6, 5, 61), fbm(W, H, 50, 3, 63); y, x = np.mgrid[0:H, 0:W] / H; c = mix(A3(122, 96, 68), A3(52, 38, 28), np.clip(.42 + n1 * .9 + n2 * .2, 0, 1)); col = y < .175; c = np.where(col[..., None], mix(A3(52, 50, 60), A3(86, 82, 94), np.clip(.5 + n2, 0, 1)), c); slit = (np.abs(x - .5) < .010) & (y > .36); hole = np.hypot((x - .5) * 1.5, y - .36) < .05; k = (slit | hole).astype(float); wet = sm(y + n1 * .12, .82, .92); c = mix(c, INK, np.maximum(k, wet)); r = np.where(wet > .5, .16, .36 + n2 * .06 + .1 * np.clip(n1, 0, 1)); pics(pre, "nib", c, n2 * .12 - k * 2, r, np.where(np.maximum(k, wet) > .5, .1, .92), 1.5)
    c = mix(A3(104, 80, 54), A3(38, 29, 23), np.clip(.45 + n1 * 1.0 + n2 * .25, 0, 1)); c = np.where(col[..., None], A3(20, 19, 23), c); wet = np.maximum(sm(y + n1 * .20, .60, .72), sm(n1 + n2 * .4, .30, .36)); c = mix(c, INK, np.maximum(k, wet * .96)); r = np.where(wet > .5, .10, .26); pics(pre, "tnib", c, n2 * .12 - k * 2, r, np.where(np.maximum(k, wet) > .5, .1, .92), 1.5)
    # head covers: u 0-.68 = the cover seen from the front (outer edge at u 0), .70-1 = plain cracked leather
    W = H = 1024; pc, h = paper(W, H, 141, 40); n1, n2, n3 = fbm(W, H, 6, 6, 143), fbm(W, H, 60, 3, 145), fbm(W, H, 22, 4, 147); y, x = np.mgrid[0:H, 0:W] / H; cr = np.clip(1 - np.abs(n3) * 11, 0, 1); lea = mix(A3(17, 13, 13), A3(34, 25, 23), np.clip(.45 + n1 * .8 + n2 * .4, 0, 1)); lea = mix(lea, A3(58, 14, 15), np.clip(n2 * .9 + n1 * .9 - .4, 0, .25)); lea *= (1 - cr * .5)[..., None]
    k = sm((x / .68 - .10) * .0 + .42 - np.abs(y - .50 + (x / .68 - .5) * .30) + n1 * .13 + n2 * .05, .04, .07) * (x < .69) * (1 - sm(np.abs(x - .34), .31, .34)); c = mix(lea, pc * .97, k); rim = np.exp(-((k - .5) / .30) ** 2); c = mix(c, A3(38, 18, 9), rim * .9); e = np.minimum(np.minimum(x, np.abs(.68 - x)), np.minimum(y, 1 - y)); c = mix(c, A3(206, 132, 62), np.clip(1 - e / .018 + n2 * .6, 0, 1) * .8); r = np.where(k > .5, .84, .50); rs = np.random.RandomState(6)
    im = bpy.data.images.load(os.path.join(R0, "source", "head_1_book_jaws.png")); iw, ih = im.size; ph = np.empty(iw * ih * im.channels, np.float32); im.pixels.foreach_get(ph); ph = ph.reshape(ih, iw, im.channels)[::-1, :, :3] * 255.
    q0, q1, q2, q3 = [A3(*p) * iw / 1024 for p in ((121, 99), (231, 21), (226, 430), (107, 382))]; S_, T_ = np.clip(x / .68, 0, 1), y; at = ((1 - S_) * (1 - T_))[..., None] * q0 + (S_ * (1 - T_))[..., None] * q1 + (S_ * T_)[..., None] * q2 + ((1 - S_) * T_)[..., None] * q3; fx, fy = np.clip(at[..., 0], 0, iw - 2), np.clip(at[..., 1], 0, ih - 2); ix, iy = fx.astype(int), fy.astype(int); a_, b_ = (fx - ix)[..., None], (fy - iy)[..., None]; pt = ph[iy, ix] * (1 - a_) * (1 - b_) + ph[iy, ix + 1] * a_ * (1 - b_) + ph[iy + 1, ix] * (1 - a_) * b_ + ph[iy + 1, ix + 1] * a_ * b_
    lum = pt.mean(-1); pa = sm(lum, 84, 128); warm = np.clip((pt - 112) * 1.0 + 74, 0, 255) * [.92, .92, .86]; dk = np.clip(lum, 0, 90)[..., None] * [.44, .37, .35]; dk = mix(dk, A3(58, 14, 15), np.clip(n2 * .9 + n1 * .8 - .30, 0, .22) * (lum > 26)); pt = mix(dk, warm, pa) * (1 + .10 * n2 - .10 * cr * (1 - pa))[..., None]; fr_ = x < .68; k = np.where(fr_, pa, 0); rim = rim * 0; c = np.where(fr_[..., None], pt, lea); c = mix(c, A3(134, 108, 80), np.clip(1 - e / .012 + n2 * .7, 0, 1) * .6); r = np.where(fr_ & (lum < 24), .14, np.where(k > .5, .84, .46)); h = np.where(fr_, lum / 90, h)
    for ex, ey in [(.24, .33), (.45, .316), (.375, .45), (.20, .50), (.31, .58), (.38, .19)]:   # ink that ran down from every eye
        for _ in range(2):
            xx = ex + rs.uniform(-.03, .03); L = rs.uniform(.16, .52); w = rs.uniform(.004, .011); q = (y - ey) / L; m = (q > 0) & (q < 1); d = np.abs(x - xx - .006 * np.sin(y * 40 + xx * 90)) / (w * (1 - .45 * np.clip(q, 0, 1)) + 1e-6); g = m * (1 - sm(d, .8, 1.2)); g = np.maximum(g, (np.hypot(x - xx, (y - ey - L)) < w * 1.5)); c = mix(c, INK * .7, g * .97); r = np.where(g > .5, .12, r)
    c = np.where(((x > .985) & (y > .985))[..., None], INK * .3, c); pics(pre, "hcover", c, h * (k > .5) + n3 * .6 - cr * 1.4 * (k < .5) - rim, r, 0, 2.)
def ringmesh(row, sd, n=12):
    """one fold of the accordion: a sharp crease all the way round, long folded faces that drop to a deep valley on both sides"""
    F = FM(); rs = np.random.RandomState(sd); a0 = np.arange(n) / n * 2 * np.pi; a1 = a0 + np.pi / n; j = np.roll(np.arange(n), -1); v = lambda q: (row + .03 + .94 * q) / 3; P = lambda a, r, y: np.c_[np.sin(a) * r, np.broadcast_to(y, (n,)), -np.cos(a) * r]; tw = lambda x: 1 - abs((x * 2.5 + sd * .37) % 2 - 1)
    zz = np.where(np.arange(n) % 2 == 0, 1., -1.); mid = P(a0, 1.03 + .115 * zz + rs.uniform(-.025, .025, n), .20 * zz + rs.uniform(-.05, .05, n))
    for s in (-1, 1):
        lo = P(a0, .78 - .05 * zz, .52 * s + .10 * zz)
        for i in range(n):
            k = j[i]; u0, u1 = [.03 + .94 * tw(x) for x in (i / n, (i + 1) / n)]; am = a1[i]; o = A3(np.sin(am), .7 * s, -np.cos(am))
            if (i % 2 == 0) == (s > 0): F.tris([[mid[i], mid[k], lo[i]], [lo[i], mid[k], lo[k]]], [[[u0, v(1)], [u1, v(1)], [u0, v(.05)]], [[u0, v(.05)], [u1, v(1)], [u1, v(.05)]]], [o, o])
            else: F.tris([[mid[i], mid[k], lo[k]], [mid[i], lo[k], lo[i]]], [[[u0, v(1)], [u1, v(1)], [u1, v(.05)]], [[u0, v(1)], [u1, v(.05)], [u0, v(.05)]]], [o, o])
    C = [(np.sin(t) * .69, np.cos(t) * .69) for t in np.linspace(0, 2 * np.pi, 13)]
    for i in range(12): A, B = C[i], C[i + 1]; F.quad(A3(A[0], -.95, A[1]), A3(B[0], -.95, B[1]), A3(B[0], .95, B[1]), A3(A[0], .95, A[1]), [[.5, v(.01)]] * 4, A3(A[0] + B[0], 0, A[1] + B[1]))
    return F
fuv = lambda row, sd: (lambda T, n: np.dstack([(T[..., 0] * .21 + T[..., 2] * .17 + sd * .137) % 1 * .9 + .05, (row + .62 + .26 * np.sin(T[..., 1] * 2.1 + T[..., 0] * 1.3 + sd)) / 3]))
if "body" in WHAT:
    for r, nm in enumerate(("ringC", "ringM", "ringK")):
        for s in range(3 if r else 4): ringmesh(r, 40 + r * 10 + s).save(pre + f"{nm}{s}", "ring")
    # leg joint with a torn paper cuff (row 0 or 1) and a black tube; hangs down from 0, length 1
    for r, nm in ((0, "legA"), (1, "legB")):
        F = FM(); rs = np.random.RandomState(70 + r); an = np.linspace(0, 2 * np.pi, 8)[:-1]
        for row, q in ((r, ((.10, .19), (-.34, .17))), (r, ((-.30, .20), (-.42, .205))), (2, ((-.36, .135), (-.90, .115))), (2, ((-.84, .12), (-.90, .165), (-1., .16), (-1.03, .10)))): hull(F, [(np.cos(t) * w * rs.uniform(.94, 1.06), y, np.sin(t) * w) for t in an for y, w in q], fuv(row, 3 + r))
        for t in an[::2]: c, s = np.cos(t), np.sin(t); hull(F, [(c * .20 - s * .07, -.36, s * .20 + c * .07), (c * .20 + s * .07, -.36, s * .20 - c * .07), (c * .17, -.36, s * .17), (c * .19, -.36 - rs.uniform(.12, .30), s * .19)], fuv(r, t))
        F.save(pre + nm, "ring")
    F = FM(); rs = np.random.RandomState(3)   # hand: strong folded palm, cream back with torn cuffs over black knuckles
    hull(F, [(-.24, .12, -.20), (.24, .12, -.20), (.24, .12, .20), (-.24, .12, .20), (-.50, -.42, -.12), (.50, -.44, -.12), (.46, -.44, .14), (-.46, -.42, .14), (0, -.20, -.30), (0, -.30, .24)], fuv(0, 3)); hull(F, [(-.46, -.38, -.13), (.46, -.38, -.13), (.42, -.38, .13), (-.42, -.38, .13), (-.38, -.70, -.09), (.38, -.72, -.09), (0, -.76, -.11), (.36, -.70, .09), (-.36, -.68, .09)], fuv(1, 5))
    for x in (-.30, 0, .30):
        for z in (-.13, .13): hull(F, [(x - .13, -.40, z), (x + .13, -.40, z), (x, -.40, z * .5), (x + rs.uniform(-.05, .05), -.72 - rs.uniform(0, .14), z * 1.05), (x, -.42, z * 1.35)], fuv(0, 9 + x))
    F.save(pre + "hand", "ring")
if "head" in WHAT:
    TOPY = .84
    def arch(i, n, t, bot):   # page i of n hangs like a curtain: from the top middle out and down to its own torn end
        k = i / (n - 1); return spline(np.array([(.010, .64 + .36 * k), (.20, .75 + .28 * k), (.42, .69 + .33 * k), (.585 + .07 * k, .47 + .46 * k), (.665 + .19 * k, .06 + .46 * k), (.685 + .19 * k, -.46), (.675 + .20 * k, bot)]), len(t))
    def half(sd, eyes=True):
        rs = np.random.RandomState(sd); C, B, BL = FM(), FM(), FM(); n = 13; t = np.linspace(0, 1, 46); blk = lambda T, n_: np.full((len(T), 3, 2), .95)
        for i in range(n):
            bot = rs.uniform(-1.10, -.78) if i % 3 else rs.uniform(-1.14, -1.0); q = arch(i, n, t, bot); zf = -.03 + .034 * ((i * 7) % 3) - .04 * np.sin(np.pi * i / (n - 1)) + .014 * np.sin(t * 19 + i * 2.1) + (rs.rand(len(t)) < .12) * rs.uniform(.02, .07, len(t)); zf = zf + sm(t, .90, 1.) * rs.uniform(.04, .30); zb = .56; g = nrm(np.gradient(q, axis=0)); N = np.c_[-g[:, 1], g[:, 0]]; N *= np.sign((N * (q - [.0, -.05])).sum(1))[:, None]; th = rs.uniform(.004, .009); u = np.linspace(.03, .97, len(t)); q = q + N * (.010 * np.sin(t * 13 + i * 1.7) * sm(t, .2, .6))[:, None]
            for s in (-1, 1):
                w = q + N * th * s
                for k in range(len(t) - 1): a_, b_, c_, d_ = A3(*w[k], zf[k]), A3(*w[k + 1], zf[k + 1]), A3(*w[k + 1], zb), A3(*w[k], zb); C.quad(a_, b_, c_, d_, [[u[k], .70], [u[k + 1], .70], [u[k + 1], .10], [u[k], .10]], A3(*(N[k] * s), 0))
            for k in range(len(t) - 1): C.quad(A3(*(q[k] - N[k] * th), zf[k]), A3(*(q[k + 1] - N[k + 1] * th), zf[k + 1]), A3(*(q[k + 1] + N[k + 1] * th), zf[k + 1]), A3(*(q[k] + N[k] * th), zf[k]), [[u[k], .7525 + .0056 * i], [u[k + 1], .7525 + .0056 * i], [u[k + 1], .7550 + .0056 * i], [u[k], .7550 + .0056 * i]], (0, 0, -1))
            for _ in range(rs.randint(0, 3)):      # ink that runs off the torn end: a thread and a drop
                x, y, z = q[-1][0], q[-1][1], zf[-1] + rs.uniform(0, .25); L = rs.uniform(.08, .30); r_ = rs.uniform(.007, .012); ring = lambda rr, yy: [(x + rr * np.cos(w), yy, z + rr * np.sin(w)) for w in np.linspace(0, 6.28, 7)[:-1]]; hull(C, ring(r_ * 1.8, y + .03) + ring(r_ * .5, y - L), blk); hull(C, ring(r_ * .4, y - L + .03) + ring(r_ * 1.9, y - L - .02) + ring(r_ * 1.5, y - L - .04) + [(x, y - L - .055, z)], blk)
        for i in range(10):   # the straight pages behind: they fill the book when it is shut
            x0, x1 = .003 + i * .028, .003 + i * .028 + .021; ys = np.linspace(rs.uniform(-1.08, -.92), 1.0, 15); w = .006 * np.sin(ys * 5 + i) * (i > 0); zf = .09 + .012 * (i * 5 % 4) + .008 * np.sin(np.arange(15) * .8 + i * 2); ty = rs.uniform(-.03, .02)
            for k in range(14):
                a, b = ys[k] + ty, ys[k + 1] + ty; U = lambda z, y: [.05 + (y + 1.2) * .40, .72 - .60 * min(1, max(0, z - .09) / .87)]; e = [[.03 + .94 * k / 14, .7525 + .0066 * i], [.03 + .94 * (k + 1) / 14, .7525 + .0066 * i]]
                BL.quad(A3(x0 + w[k], a, zf[k]), A3(x1 + w[k], a, zf[k]), A3(x1 + w[k + 1], b, zf[k + 1]), A3(x0 + w[k + 1], b, zf[k + 1]), [e[0], [e[0][0], e[0][1] + .003], [e[1][0], e[1][1] + .003], e[1]], (0, 0, -1))
                for x, sg in ((x0, -1), (x1, 1)): BL.quad(A3(x + w[k], a, zf[k]), A3(x + w[k + 1], b, zf[k + 1]), A3(x + w[k + 1], b, .96), A3(x + w[k], a, .96), [U(zf[k], a), U(zf[k], b), U(.96, b), U(.96, a)], (sg, 0, 0))
            for y, sg in ((ys[0] + ty, -1), (ys[-1] + ty, 1)): BL.quad(A3(x0, y, .12), A3(x1, y, .12), A3(x1, y, .96), A3(x0, y, .96), [[.1, .3], [.12, .3], [.12, .6], [.1, .6]], (0, sg, 0))
        # leather: thick board made of folded panels round the pages. plan (x, z)
        PL = [(.86, -.07), (.90, -.12), (1.36, .20), (1.28, .86), (.62, 1.14), (.0, 1.18)]; TH = .05; top, bot = [1.07, 1.10, 1.02, .98, .94, .92], [-1.10, -1.14, -1.04, -.98, -.90, -.88]; UU = [(.72, .78), (.68, .0), (.72, .98), (.72, .98), (.72, .98)]
        for k in range(5):
            (x0, z0), (x1, z1) = PL[k], PL[k + 1]; m = 9; Y0, Y1 = np.linspace(bot[k], top[k], m), np.linspace(bot[k + 1], top[k + 1], m); nn = nrm(A3(z1 - z0, 0, -(x1 - x0))); nn = nn if nn @ A3((x0 + x1) / 2, 0, (z0 + z1) / 2 - .5) > 0 else -nn; cols = 7 if k == 1 else 3; f = np.linspace(0, 1, cols); G = np.array([[A3(x0 + (x1 - x0) * s, Y0[j] + (Y1[j] - Y0[j]) * s, z0 + (z1 - z0) * s) + nn * ((.018 * wob(s * 1.3 + k, j * .5, 3.) - .02 * np.sin(np.pi * s)) if 0 < s < 1 else 0) for s in f] for j in range(m)]); G[0, :, 1] += rs.uniform(-.06, .02, cols); G[-1, :, 1] += rs.uniform(-.02, .06, cols); uu = lambda s, j: [UU[k][0] + (UU[k][1] - UU[k][0]) * s, 1 - j / (m - 1)]
            for j in range(m - 1):
                for i in range(cols - 1):
                    q = [G[j, i], G[j, i + 1], G[j + 1, i + 1], G[j + 1, i]]; U = [uu(f[i], j), uu(f[i + 1], j), uu(f[i + 1], j + 1), uu(f[i], j + 1)]; B.quad(*q, U, nn); B.quad(*[p - nn * TH for p in q], [[.8 + .1 * z[0] % .1, z[1]] for z in U], -nn)
            for j, o in ((0, -1), (m - 1, 1)):
                for i in range(cols - 1): B.quad(G[j, i], G[j, i + 1], G[j, i + 1] - nn * TH, G[j, i] - nn * TH, [[.66, .01], [.67, .01], [.67, .02], [.66, .02]], (0, o, 0))
            if k == 0:
                for j in range(m - 1): B.quad(G[j, 0], G[j + 1, 0], G[j + 1, 0] - nn * TH, G[j, 0] - nn * TH, [[.675, .3], [.675, .32], [.678, .32], [.678, .3]], (-1, 0, -.4))
        for y, o in ((.95, 1), (-.95, -1)):   # lid and floor inside the covers, so nobody looks through; the floor leaves the mouth free
            P = [(.0, .30), (.70, .10), (.90, .0), (1.29, .28), (1.21, .82), (.58, 1.08), (.0, 1.12)] if o > 0 else [(.90, .0), (1.29, .28), (1.21, .82), (.58, 1.08), (.86, .56)]; P = np.array(P); m = P.mean(0)
            for i in range(len(P)): p, q = P[i], P[(i + 1) % len(P)]; [B.tris([[A3(m[0], y + e, m[1]), A3(p[0], y + e, p[1]), A3(q[0], y + e, q[1])]], [[[.8, .3], [.85, .3], [.85, .35]]], [(0, s, 0)]) for e, s in ((.02, 1), (-.02, -1))]
        return C, B, BL
    def nibs(L):
        """pen nibs as teeth: (x, y, z, length, tilt sideways, tilt forward)"""
        N = FM(); K = 12; pr = [(0, .062, .060), (.09, .072, .068), (.10, .095, .09), (.16, .095, .09), (.17, .074, .07), (.24, .085, .07), (.36, .130, .066), (.46, .126, .058), (.62, .080, .046), (.80, .040, .028), (1., .003, .003)]
        for x, y, z, l, tz, tx in L:
            R = rot("z", tz) @ rot("x", tx)
            for (y0, a0, b0), (y1, a1, b1) in zip(pr[:-1], pr[1:]):
                for j in range(K):
                    t0, t1 = [(-np.pi + 2 * np.pi * q / K) for q in (j, j + 1)]; f = lambda yy, aa, bb, t: R @ (A3(np.sin(t) * aa, -yy, -np.cos(t) * bb) * l * [1.15, 1, 1.15]) + A3(x, y, z); tm = (t0 + t1) / 2; N.quad(f(y0, a0, b0, t0), f(y0, a0, b0, t1), f(y1, a1, b1, t1), f(y1, a1, b1, t0), [[j / K, y0], [(j + 1) / K, y0], [(j + 1) / K, y1], [j / K, y1]], R @ A3(np.sin(tm), .15, -np.cos(tm)))
        return N
    C, B, BL = half(5)
    for s, R in (("R", False), ("L", True)):
        for n, m, st in (("hloop", C, "paper"), ("hblock", BL, "paper"), ("hcase", B, "hcover")): (m.mirror() if R else m).save(pre + n + s, st)
    print("half head", C.n(), B.n(), BL.n()); K = FM(); void = lambda P: np.c_[P[:, 0] * 0 + .5, P[:, 0] * 0 + HOLE]; sheet(K, np.array([(-1.0, -1.0), (1.0, -1.0), (1.0, .97), (-1.0, .97)]), [], lambda x, y: .55 + 0 * x, .02, void, None, 3, .4); K.save(pre + "hdark", "paper")
if MAN: manifest("dragon_" + "_".join(w for w in WHAT if w != "tex"))
if "body" in WHAT:
    it = [];
    for i in range(16): t = np.radians(i * 9); r = 1.9; it.append((("ringC%d" % (i % 4)) if i < 7 else ("ringM%d" % (i % 3)) if i < 11 else "ringK%d" % (i % 3), rot("z", 90 - i * 9) , (np.sin(t) * 7.4 , np.cos(t) * 7.4, 0), (r, 1.25, r)))
    it += [("legA", I3, (0, 2, -1), 1.2), ("legB", I3, (1.5, 2, -1), 1.2), ("hand", I3, (3, 2.4, -1), 1.6)]; look(os.path.join(R0, "peek", "rings.png"), it, (0, 40), 800)
