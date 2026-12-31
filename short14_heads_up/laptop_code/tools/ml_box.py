"""The key, the plate in his back, the music box and the dancer. blender -b --factory-startup -P ml_box.py -- <version>
Box: origin = middle of its underside, front = -Z, 2.0 wide, 1.75 deep. Lid: origin = hinge line (back edge), lid runs to -Z, its inner face looks down when shut."""
import sys, time; sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from ml_sdf import *
VER = sys.argv[sys.argv.index("--") + 1]; pre = f"ml{VER}_"; T0 = time.time()
# ------------------------------------------------ tiles: steel for teeth and wires, brass, old wood
def g2(w, h): y, x = np.mgrid[0:h, 0:w]; return x / w, y / h
def tile(name, w, h, col, H, R, M, k=5.):
    gx, gy = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * k, (np.roll(H, -1, 0) - np.roll(H, 1, 0)) * k; N = nrm(np.dstack([-gx, gy, np.ones_like(gx)])); g = lambda a: np.repeat(np.clip(np.broadcast_to(a, H.shape), 0, 1)[::4, ::4, None] * 255, 3, 2); png(col, f"{pre}{name}_c"); png((N * .5 + .5) * 255, f"{pre}{name}_n"); png(g(R), f"{pre}{name}_r"); png(g(M), f"{pre}{name}_m")
def ring3(u, v, f, fv): return np.stack([np.cos(u * 6.2832) * f / 6.28, v * fv, np.sin(u * 6.2832) * f / 6.28], -1)   # noise that closes round u
u, v = g2(128, 512); P = ring3(u, v, 3, 6); a, b, f = fbm(P, 1, 3, 1), noise(ring3(u, v, 9, 1.5), 1, 5), noise(ring3(u, v, 30, 60), 1, 6); q = sm(v + .10 * a, .0, .28); c = mix(np.array((84, 62, 46), float) * (1 + .2 * a)[..., None], np.array((178, 176, 168), float) * (1 + .08 * b + .05 * f)[..., None], q); c = mix(c, (96, 68, 46), sm(a + .4 * b, .35, .9) * .6); c = c * (.55 + .45 * (.5 + .5 * np.cos(2 * np.pi * u)))[..., None]; tile("steel", 128, 512, c, a * .05 + b * .05, .30 + .35 * (1 - q) + .12 * a, .85 * q + .1, 3)
u, v = g2(512, 512); T3 = lambda f: np.stack([np.cos(u * 6.2832) * f / 6.28 + 3, np.sin(u * 6.2832) * f / 6.28 + np.cos(v * 6.2832) * f / 6.28, np.sin(v * 6.2832) * f / 6.28], -1); a, b, f = fbm(T3(4), 1, 4, 11), fbm(T3(11), 1, 3, 12), noise(T3(90), 1, 13); c = np.array((198, 152, 74), float) * (1 + .10 * b + .05 * f)[..., None]; c = mix(c, (92, 64, 32), sm(a + .3 * b, .0, .75) * .72); c = mix(c, (70, 82, 60), sm(b - a, .55, 1.1) * .4); c = mix(c, (246, 214, 142), sm(ridge(T3(7), 1, 2, 15), .74, .95) * .45); tile("brass", 512, 512, c, a * .06 + f * .012, .34 + .25 * sm(a, 0, .8), .80, 3)
gr = noise(np.stack([v * 40 + 1.4 * fbm(T3(3), 1, 2, 22), 1.2 * np.cos(u * 6.2832), 1.2 * np.sin(u * 6.2832)], -1), 1, 21); fi = noise(np.stack([v * 150, 3 * np.cos(u * 6.2832), 3 * np.sin(u * 6.2832)], -1), 1, 23); c = np.array((86, 52, 31), float) * (1 + .26 * gr + .16 * fi + .14 * a)[..., None]; c = mix(c, (30, 18, 12), sm(-gr, .35, .9) * .6); c = mix(c, (132, 90, 56), sm(ridge(T3(9), (1, 1, 1), 2, 25), .80, 1.) * .5); tile("wood", 512, 512, c, gr * .10 + fi * .05, .46 + .12 * a, 0., 4)
# ------------------------------------------------ key and plate
def brass(P, N, F, bump=False):
    a, b, f = fbm(P, 2.2, 4, 31), fbm(P, 8, 3, 32), noise(P, 60, 33); H = .006 * b + .0014 * f
    if bump: return H
    ao = F.ao(P, N, (.03, .08, .18)); c = np.array((206, 158, 78), float) * (1 + .10 * b + .05 * f)[..., None]; c = mix(c, (104, 72, 34), sm(a + .4 * b, .0, .75) * .70); c = mix(c, (60, 44, 28), sm(b, .3, .8) * .5); c = mix(c, (248, 216, 146), sm(ridge(P, 7, 2, 35), .72, .95) * .35); return c * (.25 + .75 * ao ** 1.4)[..., None], H, .36 + .25 * sm(a, 0, .7)
def disc(F, c, R, t, rnd=.02, k=.012, op="add", ax=2):
    def f(X, Y, Z): V = [X - c[0], Y - c[1], Z - c[2]]; h = V.pop(ax); d = np.sqrt(V[0] ** 2 + V[1] ** 2) - R + rnd; e = np.abs(h) - t + rnd; return np.sqrt(np.maximum(d, 0) ** 2 + np.maximum(e, 0) ** 2) + np.minimum(np.maximum(d, e), 0) - rnd
    return F.fn(f, k, op)
G = Group("key", pre, 1024, 1024)
K = Field((-1.08, -.56, -.98), (1.08, .56, .78), .0135); K.cap((0, 0, -.86), (0, 0, .62), .092, .092, 0); K.rbox((.17, 0, -.70), (.13, .040, .10), .012, .01); K.rbox((-.13, 0, -.76), (.10, .040, .05), .012, .01); disc(K, (0, 0, .15), .115, .035); disc(K, (0, 0, .27), .095, .03); K.ell((0, 0, .56), (.15, .15, .17), .04); Z0 = .54   # shaft with teeth, then the two big loops
for s in (-1, 1): R, w = .315, .085; K.fn(lambda X, Y, Z, s=s: (lambda d, e: np.sqrt(np.maximum(d, 0) ** 2 + np.maximum(e, 0) ** 2) + np.minimum(np.maximum(d, e), 0) - .035)(np.abs(np.sqrt((X - s * .60) ** 2 + (Y * .92) ** 2) - R) - w + .035, np.abs(Z - Z0) - .075 + .035), .05, "add"); K.rbox((s * .20, 0, Z0), (.12, .095, .07), .03, .06)
G.add("key", K, 6500, brass, 1.)
B = Field((-.50, -.50, -.22), (.50, .50, .22), .0115); disc(B, (0, 0, 0), .42, .05); disc(B, (0, 0, .05), .30, .035); disc(B, (0, 0, .08), .17, .06); [B.ell((np.cos(q) * .355, np.sin(q) * .355, .055), (.038, .038, .030), .008) for q in np.arange(6) * np.pi / 3 + .3]; disc(B, (0, 0, .12), .085, .16, .01, .008, "cut"); B.rbox((0, 0, .1), (.145, .042, .14), .01, .008, op="cut"); G.add("plate", B, 4500, brass, 1.)
# the comb: seven broad teeth, number six is snapped off
C = Field((-.98, -.14, -.62), (.98, .16, .34), .0115); C.rbox((0, 0, .15), (.88, .055, .13), .025, .0); [disc(C, (x, .055, .17), .055, .03, .012, .006, ax=1) for x in (-.70, 0, .70)]; [C.rbox((x, .085, .17), (.045, .012, .010), .003, 0, op="cut") for x in (-.70, 0, .70)]
for i in range(7):
    x = (3 - i) * .235; L = .50 - .022 * i   # tooth 1 is on the left of the picture (+X)
    if i == 5: C.rbox((x, 0, -.02), (.080, .026, .065), .006, .01); [C.ell((x + d, 0, -.080), (.030, .03, z), .006) for d, z in ((-.05, .03), (.0, .055), (.055, .02))]
    else: C.rbox((x, 0, -L / 2 + .04), (.080, .026, L / 2 + .02), .010, .01)
G.add("comb", C, 6000, brass, 1.); G.finish(metal=.80)
# ------------------------------------------------ the dancer: carved wood, a hole for the peg in the foot plate
def carved(P, N, F, bump=False):
    g = noise(P, (14, 3, 14), 41); f = noise(P, (60, 12, 60), 42); cut = ridge(P, 9, 2, 43); H = .0022 * g + .0010 * f + .0022 * cut
    if bump: return H
    ao = F.ao(P, N, (.012, .03, .07)); c = np.array((178, 126, 78), float) * (1 + .16 * g + .10 * f)[..., None]; y = P[..., 1]; c = mix(c, (150, 58, 44), ((y > .135) & (y < .255)) * (.75 + .2 * f)); c = mix(c, (52, 32, 22), sm(y, .455, .475));
    for s in (-1, 1): c = mix(c, (24, 16, 12), sm(np.hypot(P[..., 0] - s * .020, y - .432), .010, .006) * (P[..., 2] < 0))
    c = mix(c, (70, 40, 26), sm(np.hypot(P[..., 0], y - .405) , .012, .008) * (P[..., 2] < 0)); return c * (.35 + .65 * ao)[..., None], H, .55 + .05 * f
D = Field((-.24, -.02, -.24), (.24, .56, .24), .0052); disc(D, (0, .020, 0), .085, .018, .008, 0, ax=1); D.cap((.010, .03, 0), (.012, .18, 0), .020, .026, .01); D.path([(-.02, .19, 0), (-.085, .135, -.015), (-.010, .105, -.01)], [.026, .022, .018], .008); disc(D, (0, .165, 0), .135, .012, .008, .01, ax=1); D.cap((0, .165, 0), (0, .235, 0), .115, .042, .02); D.cap((0, .235, 0), (0, .335, 0), .042, .055, .012); D.cap((0, .34, 0), (0, .38, 0), .02, .02, .01); D.ell((0, .428, 0), (.060, .066, .060), .006); D.ell((0, .505, .012), (.030, .028, .030), .008)
for s in (-1, 1): D.path([(s * .050, .325, 0), (s * .125, .375, -.015), (s * .115, .465, -.015), (s * .035, .515, -.01)], [.020, .017, .016, .015], .006)
D.cap((0, -.03, 0), (0, .05, 0), .030, .030, .004, "cut"); G = Group("dancer", pre, 512, 512); G.add("dancer", D, 5000, carved); G.finish(rough_k=4)
# ------------------------------------------------ the box
W, DP, H, t = 2.0, 1.75, .80, .10; w, b, dk = Mesh(), Mesh(), Mesh(); UV = 1.1
for s in (-1, 1): rbox(w, (t, H - .10, DP), .015, .4, t=(s * (W / 2 - t / 2), H / 2 + .05, 0), uv=UV, seed=1 + s); rbox(w, (W - 2 * t + .02, H - .10, t), .015, .4, t=(0, H / 2 + .05, s * (DP / 2 - t / 2)), uv=UV, seed=4 + s)
rbox(w, (W + .12, .10, DP + .12), .03, .4, t=(0, .10, 0), uv=UV, seed=8); rbox(w, (W - .15, .06, DP - .15), .01, .5, t=(0, .20, 0), uv=UV, seed=9); w.save(pre + "box", "wood")
e = .045
for sx in (-1, 1):
    for sz in (-1, 1):
        x, z = sx * W / 2, sz * DP / 2; rbox(b, (.13, H - .16, .035), .012, .3, t=(x - sx * .055, H / 2 + .07, z), uv=.8, seed=1); rbox(b, (.035, H - .16, .13), .012, .3, t=(x, H / 2 + .07, z - sz * .055), uv=.8, seed=2)
        for y in (.24, .66): rivet(b, (x - sx * .065, y, z + sz * .018), (0, 0, sz), .022); rivet(b, (x + sx * .018, y, z - sz * .065), (sx, 0, 0), .022)
        th, ph = np.meshgrid(np.linspace(0, 2 * np.pi, 15), np.linspace(0, np.pi, 9)); N = np.c_[(np.sin(ph) * np.cos(th)).ravel(), np.cos(ph).ravel(), (np.sin(ph) * np.sin(th)).ravel()]; b.add(N * [.10, .075, .10] + [x - sx * .06, .055, z - sz * .06], N, np.c_[th.ravel(), ph.ravel()] / 6, grid(15, 9))
for s in (-1, 1): rbox(b, (W + .02, .035, .115), .012, .4, t=(0, H - .002, s * (DP / 2 - .05)), uv=.8, seed=5); rbox(b, (.115, .035, DP - .20), .012, .4, t=(s * (W / 2 - .05), H - .002, 0), uv=.8, seed=6)
P = [(np.cos(q) * .16, .47 + np.sin(q) * .13, 0) for q in np.linspace(0, 2 * np.pi, 25)]; tube(b, np.array(P) + [0, 0, -DP / 2 - .012], .016, 7, None, .8); tube(b, np.array([(np.cos(q) * .035, .49 + np.sin(q) * .035, 0) for q in np.linspace(0, 6.2832, 13)]) + [0, 0, -DP / 2 - .012], .014, 6, None, .8)
rbox(b, (W - .22, .03, DP - .22), .008, .4, t=(0, .36, 0), uv=.9, seed=7); [rivet(b, (x, .377, z), (0, 1, 0), .035) for x in (-.80, .80) for z in (-.68, .68)]
for s in (-1, 1): rbox(b, (.05, .26, .26), .015, .3, t=(s * .845, .48, -.42), uv=.8, seed=8)
for s in (-1, 1): tube(b, [(s * .62 - .14, H + .03, DP / 2 + .02), (s * .62, H + .03, DP / 2 + .02), (s * .62 + .14, H + .03, DP / 2 + .02)], .038, 11, None, .8)
b.save(pre + "boxbrass", "brass")
dr = Mesh(); r = np.random.RandomState(5); tube(dr, [(-.815, 0, 0), (-.80, 0, 0), (-.4, 0, 0), (.4, 0, 0), (.80, 0, 0), (.815, 0, 0)], [.02, .155, .155, .155, .155, .02], 28, None, .9)   # the turning drum with its pins
for i in range(7):
    for q in r.uniform(0, 6.28, 7): x = (3 - i) * .235 + r.choice([-.03, .03]); rivet(dr, (x, np.cos(q) * .153, np.sin(q) * .153), (0, np.cos(q), np.sin(q)), .020)
dr.save(pre + "drum", "brass")
# lid
w, b = Mesh(), Mesh(); zc = -DP / 2; rbox(w, (W, .13, DP), .02, .4, t=(0, .065, zc), uv=UV, seed=11); rbox(w, (W - .5, .05, DP - .5), .02, .4, t=(0, .15, zc), uv=UV, seed=12); w.save(pre + "lid", "wood")
for s in (-1, 1): rbox(b, (W + .025, .15, .05), .015, .4, t=(0, .065, zc + s * DP / 2), uv=.8, seed=13); rbox(b, (.05, .15, DP), .015, .4, t=(s * W / 2, .065, zc), uv=.8, seed=14); rbox(b, (W - .02, .02, .06), .006, .4, t=(0, -.002, zc + s * (DP / 2 - .04)), uv=.8, seed=15); rbox(b, (.06, .02, DP - .1), .006, .4, t=(s * (W / 2 - .04), -.002, zc), uv=.8, seed=16)
[rivet(b, (sx * (W / 2 - .04), -.010, zc + sz * (DP / 2 - .04)), (0, -1, 0), .028) for sx in (-1, 1) for sz in (-1, 1)]; b.save(pre + "lidbrass", "brass")
# the turning disc inside the lid with its twelve pegs (faces -Y). The pegs are at radius .50, number 12 at the far edge (-Z)
d, p = Mesh(), Mesh(); a = np.linspace(0, 2 * np.pi, 65); prof = [(0, -.045), (.600, -.045), (.622, -.030), (.622, 0)]
for (r0, y0), (r1, y1) in zip(prof, prof[1:]): Q = np.vstack([np.c_[np.sin(a) * r0, 0 * a + y0, -np.cos(a) * r0], np.c_[np.sin(a) * r1, 0 * a + y1, -np.cos(a) * r1]]); nn = nrm(np.c_[np.sin(a) * (y1 - y0), 0 * a - (r1 - r0), -np.cos(a) * (y1 - y0)]); d.add(Q, np.vstack([nn, nn]), np.c_[Q[:, 0], Q[:, 2]] / UV + .5, grid(65, 2))
d.save(pre + "disc", "wood"); tube(p, np.c_[np.sin(a) * .612, 0 * a - .046, -np.cos(a) * .612], .014, 7, None, .8); tube(p, np.c_[np.sin(a) * .300, 0 * a - .046, -np.cos(a) * .300], .009, 6, None, .8); rivet(p, (0, -.045, 0), (0, -1, 0), .07)
for i in range(12): q = (i + 1) * np.pi / 6; c = np.array([np.sin(q) * .46, 0, -np.cos(q) * .46]); tube(p, [c + [0, y, 0] for y in (-.040, -.06, -.12, -.150, -.160)], [.026, .024, .024, .021, .006], 11, None, .8); tube(p, [c + [0, y, 0] for y in (-.040, -.052, -.056)], [.048, .046, .024], 13, None, .8)
p.save(pre + "pegs", "brass"); m = Mesh(); rbox(m, (.52, .030, .20), .010, .3, uv=.8, seed=20); [rivet(m, (s * .225, -.014, 0), (0, -1, 0), .018) for s in (-1, 1)]; m.save(pre + "nameplate", "brass")
save_manifest("box"); print("seconds", round(time.time() - T0))
