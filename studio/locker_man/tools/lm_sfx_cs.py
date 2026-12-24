# blender -b --factory-startup --python-exit-code 1 -P lm_sfx_cs.py -> source/cs_sfx_mix.wav, cs_voice_sfx.wav, cs_cues.txt. Sound of the camera sample.
# All of lm_sfx.py, but clips 1-5 and 29-46 get new cues: the creature uses only the recordings in source/creepy (no screech, moan, slither, growl).
Z = open(r"C:\Users\Admin\Downloads\roblox_studio_locker_man\tools\lm_sfx.py", encoding="utf-8").read(); a_, b_ = Z.split("\ntail = tail.replace(", 1); exec(a_)
def creepy(name, a=0, b=None, fi=.03, fo=.12):
    x = aud.Sound.file(B + "source\\creepy\\" + name + ".mp3").rechannel(1).resample(SR, 2).data()[:, 0].astype(float); x = x[int(a * SR):int(b * SR) if b else None]; return fade(norm(x), fi, fo)
def new(n): return n <= 5 or 29 <= n <= 46
keep = [i for i, q in enumerate(NOTE) if not new(q[1]) and not (q[1] == 30)]; E[:] = [E[i] for i in keep]; NOTE[:] = [NOTE[i] for i in keep]
def crack1(f, t, d=.22): return creepy(f, max(0, t - .02), t + d, .004, .12) # one single crack
L = lambda a, b: CUT[b] - CUT[a - 1]
# ---- 1 to 5
night(1, 5); at(1, .0, creepy("crawl_a", 1.2, 2.9, .02, .5), -8, "CREEPY crawl_a, he gallops"); at(1, .0, steps(8, .16), -19, "the kid runs"); at(1, .0, chain(1.3, 30), -20, "his chains swing"); [at(1, x, thud(), -17, "feet hit the floor") for x in (.21, .29, .89, .97)]; [at(1, x, thud(), -14, "claws hit the floor") for x in (.52, .62, 1.20, 1.30)]; [at(1, x, thud(), -13, "he steps up on two feet") for x in (1.92, 2.27)]
at(1, 1.10, whoosh(.5, 200, 1800), -15, "he swings round"); at(2, .05, creepy("rise_a", 1.2, 2.65, .15, .3), -8, "CREEPY rise_a, he rears up")
at(3, .0, creepy("arms_a", .8, 2.15, .08, .25), -8, "CREEPY arms_a, the arms take him"); at(3, .1, scratch(.6), -21, "heels on the floor"); at(3, .75 * D(3), cslam(), -4, "CHEST SLAM"); at(3, .5 * D(3) + .2, thud(), -16, "sneaker lands")
at(4, .1, creepy("breath_b", 1.0, 3.6, .3, .6), -17, "CREEPY breath_b, very low"); [at(5, x, cknock(i), -9 if i < 4 else -11, "knock from inside") for i, x in enumerate((.18, .52, 1.02, 1.30, 1.62))]; at(5, .2, crack1("bones_a", 1.94), -18, "CREEPY bones_a, head moves")
# ---- 29 to 34
at(29, .0, eerie(.62), -18, "night outside"); at(29, .1, whoosh(.9, 150, 1400), -17, "in through the doors"); night(30, 48); at(30, .0, smp("mk_448", 8, 9.7, .3, .92), -25, "low crowd")
[at(31, (.12 + r * .14) * D(31), mixl((0, click(), .8), (0, thud(), 1), (0, zap(.12), .3)), -11, "lamp row goes out") for r in range(1, 6)]; at(31, .75, gasp(), -16, "crowd gasp"); at(32, .0, cdrag(2.25), -9, "CHAINS dragging across the floor")
[at(33, x * D(33), mixl((0, click(), 1), (0, zap(.1), .4)), -14, "lamp flickers") for x in (.2, .38, .54)]; at(33, .62 * D(33), mixl((0, click(), 1), (0, low(), .7)), -11, "spotlight on")
at(34, .08, creepy("rise_b", .5, 2.35, .12, .5), -8, "CREEPY rise_b, he comes up behind them"); CH(34, .3, .8, -21); at(34, .62 * D(34), gasp(), -16, "they turn, gasp")
# ---- 35 to 46: one long breath under everything, single cracks on each movement
for c, f, a, b in ((34, "breath_b", .8, 4.6), (37, "breath_a", 1.4, 4.4), (39, "breath_b", 1.0, 4.4)): at(c, .5, creepy(f, a, b, .5, .8), -16, f"CREEPY {f}, low under the talk")
at(35, .0, creepy("rise_a", 1.5, 2.9, .1, .4), -11, "CREEPY rise_a, he stands up"); CH(35, .3, .7, -21); at(36, .0, crack1("bones_b", 1.52), -13, "CREEPY bones_b, he bends"); at(36, .3, scrape(.9), -16, "claws scrape the floor"); at(37, .15, creepy("arms_b", 1.4, 2.6, .1, .4), -16, "CREEPY arms_b, hands inside the chest"); CH(37, .2, 1.1, -22)
at(38, .12, crack1("bones_a", .9), -13, "CREEPY bones_a, head turns"); at(38, .55, crack1("bones_a", 1.35), -12, "CREEPY bones_a, head turns"); at(39, .02, crack1("bones_b", 1.08), -13, "CREEPY bones_b, head tips over"); at(39, .22, creepy("jaw_a", .3, 1.55, .05, .3), -10, "CREEPY jaw_a, JAW opens")
at(41, .0, crackle(1.05), -21, "LOUDSPEAKER crackle"); at(41, .1, crack1("bones_b", .62), -16, "CREEPY bones_b, he bows"); at(43, .12, crack1("bones_a", .77), -14, "CREEPY bones_a, one claw up"); at(43, .3, crackle(.8), -26, "loudspeaker"); [at(44, i / 9 * D(44), dial(), -13, "dial clicks round") for i in range(1, 6)]
at(45, .02, crack1("bones_b", 1.52, .3), -13, "CREEPY bones_b, he crouches"); [at(45, x, claw(), -18, "claw wags") for x in (.35, .7, 1.05)]; at(45, .2, party(.6, 8), -22, "kids step back"); at(46, .17, crack1("bones_a", 1.94, .3), -9, "CREEPY bones_a, HEAD SNAPS"); at(46, .4, gasp(), -19, "Lily gasps")
b_ = "\ntail = tail.replace(" + b_
for o in ("lm_sfx_mix.wav", "lm_voice_sfx.wav", "lm_cues.txt"): assert o in b_; b_ = b_.replace(o, o.replace("lm_", "cs_"))
# the limiter took short cracks down again and again (every overlapping 50 ms piece multiplied the last one): measure each step from a copy
for u, v_ in (("        for d, q, a, b in words(s * g):", "        g0 = g.copy()\n        for d, q, a, b in words(s * g):"), ("np.minimum(g[a2:b2], g[a:b].min()", "np.minimum(g[a2:b2], g0[a:b].min()"), ("        H = int(.05 * SR); sg = s * g", "        H = int(.05 * SR); sg = s * g; g0 = g.copy()"), ("np.minimum(g[i:i + H], g[i:i + H].min()", "np.minimum(g[i:i + H], g0[i:i + H].min()")): assert u in tail, u; tail = tail.replace(u, v_)
exec(b_)
