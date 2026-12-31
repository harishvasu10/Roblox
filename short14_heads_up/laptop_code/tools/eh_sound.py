"""(python of Blender) eh_sound.py 1039 -> source/eh_voice.wav, eh_sfx.wav, eh_music.wav, eh_mix.wav (48 kHz), eh_cues.txt
Voice untouched; effects 12-20 dB under it, hits up to 8 dB; own horror piano 15 dB under it, never ducked. Helpers come from s12_sound.py."""
import sys, os
sys.stdout.reconfigure(encoding="utf-8")
import guard; guard.start("eh_sound", minutes=4)
END = int(sys.argv[1]); H = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "s12_sound.py"), encoding="utf-8").read(); H = H[:H.index("# ---- air of every place")]
for a, b in (("int(SR * 5229 / 30)", "int(SR * END / 30)"), ("kit/winner_pays_full_clips.json", "kit/egg_hunt_full_clips.json"), ("[5229 / 30]", "[C[-1]['endFrame'] / 30]"), ("default_rng(10)", "default_rng(13)")): assert H.count(a) == 1, a; H = H.replace(a, b)
H = H.replace("C = json.load(open(R", "C = CLIPS(json.load(open(R").replace('egg_hunt_full_clips.json", encoding="utf-8"))', 'egg_hunt_full_clips.json", encoding="utf-8")))')
CLIPS = lambda d: d if isinstance(d, list) else d.get("clips") or list(d.values())[0]
exec(H)
# ---------------- own sounds of this film: old wood, straw, claws, egg shell, cloth. Nothing rubbery
def wood(f=170, d=.30, k=16): t = T_(d); return norm(sum(np.sin(2 * np.pi * f * m * t + m) * np.exp(-t * k * m ** .5) / m for m in (1, 1.58, 2.72, 4.1)) + .35 * filt(nz(d)[:len(t)], 200, 2500) * np.exp(-t * 60))
def knock(): x = filt(wood(150, .22, 26), 60, 950); return x # soft, inside cloth. THE sound of the film, always the same
KN = mix((0, knock(), 1), (.24, knock(), .9))
def foot(): return mix((0, slam(1.9, 1.1), 1), (.02, S_("~stones_and_rocks", 0, .6), .22), (.06, wood(70, .5, 9), .35))
def straw(d=.5): t = T_(d); return fade(norm(filt(nz(d)[:len(t)], 2200, 8500) * (.25 + np.abs(np.sin(2 * np.pi * 9 * t + 2 * np.sin(2 * np.pi * 3.3 * t))) ** 4)), .02, .1)
def shingles(d=.8): return mix(*[(x, wood(rng.uniform(420, 900), .08, 50), rng.uniform(.3, 1)) for x in np.sort(rng.uniform(0, d - .1, 14))])
def lid(i): return mix((0, wood(300 + 28 * i, .12, 34), 1), (0, claw(), .5))
def shell(): return mix(*[(x, filt(claw(), 1200, 9000), rng.uniform(.4, 1)) for x in np.sort(rng.uniform(0, .20, 16))], (0, S_("neck_cracks", 0, .35, 1.5), .9))
def eggclack(): return mix((0, wood(rng.uniform(700, 1100), .07, 60), 1), (0, claw(), .3))
def rolling(d, n=12): return mix(*[(x, eggclack(), rng.uniform(.2, 1)) for x in np.sort(rng.uniform(0, d - .1, n))])
SN_T = T_(1.0); _q = np.random.default_rng(21).normal(0, 1, len(SN_T)); SNIFF = fade(norm(filt(_q, 260, 2300) * (SN_T / 1.0) ** .8 * (1 + .35 * np.sin(2 * np.pi * 21 * SN_T)) + .5 * filt(_q, 60, 260) * SN_T), .05, .06) # one long deep sniff, always the same
def deepcreak(d=1.0, f=92): return filt(creak(d, f), 50, 1100)
def hinge(d=1.1): return filt(creak(d, 118), 60, 1500)
GULPW = mix((0, slam(1.7, .8), 1), (.05, wood(64, .55, 8), .8), (.16, filt(np.sin(2 * np.pi * np.cumsum(120 * np.exp(-T_(.4) * 5) + 40) / SR) * np.exp(-T_(.4) * 7), 40, 500), .9)) # doors and one deep wooden gulp, always the same
def grassfall(): return filt(thud(), 90, 700)
def tin(): t = T_(.35); return norm(sum(np.sin(2 * np.pi * f * t) * np.exp(-t * q) for f, q in ((620, 14), (1410, 20), (2230, 26))) + .3 * claw()[0] * 0)
def leaves(d): t = T_(d); return fade(filt(nz(d)[:len(t)], 900, 5200) * (.4 + .6 * np.abs(np.sin(t * 1.7))), .2, .3)
s0 = lambda f: f / 30
def T(f0, t, s, db, note): t_(s0(f0) + t, s, db, note) # shot start (frame) + time in the shot
def K(f0, t, s, db, note, back=.06): pk(s0(f0) + t, s, db, note, back)
def BED(a, b, x, db, note): t_(s0(a), x(s0(b) - s0(a)), db, note)
# air of the places
BED(0, 184, wind, -31, "square: evening wind"); BED(184, 279, birds, -27, "birds"); BED(184, 279, lambda d: filt(nz(d + .1), 500, 3200)[:int(d * SR)] * .5, -34, "brook"); BED(279, 357, birds, -33, "street: few birds"); BED(357, 425, birds, -27, "park at dawn"); BED(425, 477, wind, -31, "square"); BED(477, 565, birds, -26, "park: birds"); BED(565, 718, wind, -31, "square"); BED(718, 870, birds, -30, "schoolyard"); BED(870, 914, leaves, -33, "leaves"); BED(914, 959, lambda d: low(wind(d), 200), -22, "deep room tone, the wind stops"); BED(959, 1039, lambda d: low(wind(d), 240), -25, "deep air")
# 1 the square
T(0, 0, mix((0, S_("crowd_gasp"), 1), (0, rolling(1.5, 18), .5), (.1, deepcreak(1.2), .7)), -14, "gasp, eggs roll, wood creaks"); K(0, 1.90, mix((0, slam(1.4), 1), (0, wood(110, .5, 10), .6)), -6, "DOORS SLAM"); T(0, 2.05, rolling(.6, 5), -19, "last eggs")
T(83, .30, whoosh(.5, 90, 900), -16, "the claw comes"); T(83, .72, mix(*[(i * .05, claw(), 1) for i in range(4)]), -16, "claw closes"); K(83, 1.09, mix((0, wood(240, .25, 20), 1), (.05, straw(.3), .4)), -12, "basket drops"); T(83, 1.0, S_("breath"), -17, "gasp")
K(123, .53, KN, -8, "KNOCK KNOCK", .10); K(123, 1.67, knock(), -13, "one more knock")
# 4 bridge: feet touch down at .55, 1.09, 1.62 ... s
for i, t in enumerate((.554, 1.089, 1.623, 2.158, 2.692)): K(184, t, foot(), (-11, -10, -9, -8, -7.5)[i], "HEAVY FOOT")
T(184, 1.5, shingles(1.3), -17, "shingles rattle"); T(184, 1.9, deepcreak(1.1), -16, "the house sways")
# 5 shops, 6 lids
for t, g in ((.46, -9), (.78, -8), (1.12, -10), (1.34, -11)): K(279, t, mix((0, wood(190, .28, 18), 1), (0, slam(.8, .3), .6), (.09, wood(210, .2, 22), .6)), g, "SHUTTER")
K(279, .10, wood(180, .25, 20), -13, "shutter"); T(279, .42, S_("clink_1"), -21, "door sign"); T(279, .0, mix(*[(i * .24, step(.3), .8) for i in range(6)]), -20, "steps run home")
T(322, .0, deepcreak(.7), -15, "he lowers himself"); [K(322, .22 + i * .115, lid(i), -10, f"lid {i + 1}") for i in range(5)]
# 7 straw and eggs
[T(357, .15 + i * .42, straw(.45), -13, "straw shakes") for i in range(5)]; T(357, .3, rolling(1.4, 16), -17, "eggs pop out"); [K(357, t, grassfall(), -15, "egg in the grass") for t in (.95, 1.16, 1.5, 1.88, 2.1)]; K(357, 1.354, S_("splash", 0, .35), -15, "egg in the bird bath"); K(357, 1.534, tin(), -15, "egg in the mailbox"); K(357, 1.714, S_("splash", 0, .35), -16, "bird bath")
# 8 tick tick tick
[K(425, t, mix((0, claw(), 1), (0, wood(820, .06, 60), .7)), -8, "TICK") for t in (.74, 1.02, 1.30)]; T(425, .1, deepcreak(.6), -18, "wood")
# 9 park
T(477, .05, mix(*[(i * .27, filt(step(.2), 200, 2500), .8) for i in range(9)]), -21, "tiptoes"); T(477, .3, S_("~laughing_children", 0, 1.4, 1, .4), -23, "tiny giggles"); [K(477, t, eggclack(), -14, "egg in the basket") for t in (.50, 1.20, 1.40, 2.40)]; T(477, 1.7, sniff(.25), -19, "the dog sniffs")
# 10 sniff, 11 crunch
T(565, .35, deepcreak(1.1), -16, "low wood creak"); T(565, .1, mix(*[(i * .13, claw(), 1) for i in range(3)]), -18, "claw tips"); T(565, 2.02, SNIFF, -7.5, "THE LONG SNIFF"); T(565, 2.3, straw(.5), -19, "straw pulls in")
K(653, .14, shell(), -6, "CRUNCH", .03); [K(653, t, mix((0, eggclack(), 1), (.10, eggclack(), .5), (.22, eggclack(), .3)), -13, "shell half lands") for t in (.69, .76)]; T(653, 1.15, deepcreak(.95, 74), -14, "a sad low creak")
# 12 school
K(718, .10, bell(), -10, "SCHOOL BELL", .02); T(718, .2, kids(0, 2.6), -25, "children"); [T(718, .22 + i * .109, step(.6), -17, "running shoes") for i in range(8)]; T(718, .98, whoosh(.5), -15, "over the bench"); K(718, 1.48, step(1.2), -13, "she lands"); T(718, 1.58, whoosh(.6, 700, 5000), -15, "she slides"); K(718, 2.44, eggclack(), -13, "egg off the slide"); K(718, 2.70, eggclack(), -13, "into the basket")
# 13, 14 twins
[K(830, .60 + i * .062, eggclack(), -12, "eggs pour") for i in range(13)]; T(830, .45, straw(.4), -18, "baskets"); T(870, .15, kids(0, 1.3), -19, "the twins laugh, running away"); T(870, .0, mix(*[(i * .115, step(.5), .9 - i * .06) for i in range(11)]), -19, "running shoes")
# 15 thirty-one, the door
K(914, .48, eggclack(), -10, "the last egg", .02); T(914, .7, mix(*[(i * .09, claw(), 1) for i in range(4)]), -18, "the claw goes back"); K(914, 1.24, mix((0, claw(), 1), (.03, wood(260, .15, 30), 1)), -9, "LATCH"); T(914, 1.40, hinge(1.15), -11, "the long hinge")
# 16 teeth, tongue, gulp
T(990, .05, mix(*[(i * .045, wood(230 + 20 * i, .12, 30), 1) for i in range(8)]), -10, "wooden teeth"); T(990, .14, mix((0, wood(95, .5, 9), .6), (0, deepcreak(.5), 1)), -15, "the ramp rolls out"); T(990, .84, whoosh(.4, 120, 1500), -13, "in she goes"); K(990, 1.29, GULPW, -5.5, "DOORS SLAM, GULP")
if END > 1039: exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "eh_cues2.py"), encoding="utf-8").read())
S = np.zeros(N)
for a, x in E:
    x = x[:max(0, N - a)]; S[a:a + len(x)] += x
M = dec(r"HOME_FOLDER\Downloads\roblox_studio_butterfingers\kit\horror piano BG music.mp3", 2); reps = int(np.ceil(N / len(M))); M = np.concatenate([M] * reps) if reps > 1 else M
M = M[:N].copy(); m = env(M.mean(1)); mr = np.sqrt((m[m > m.max() * .05] ** 2).mean()); M = M * (VR * 10 ** (-15 / 20) / mr); fo = int(.25 * SR); M[-fo:] *= np.linspace(1, 0, fo)[:, None]
Q = M + (V + S)[:, None]; lim = 10 ** (-1 / 20); over = int((np.abs(Q) > lim).any(1).sum()); print("peak", round(20 * np.log10(np.abs(Q).max()), 2), "samples over", over)
if over:
    need = np.minimum(1, lim / np.maximum(np.abs(Q).max(1), 1e-9)); w = 240; pad = np.pad(need, w, constant_values=1); mn = pad[:N].copy(); [np.minimum(mn, pad[i:i + N], out=mn) for i in range(8, 2 * w + 1, 8)]; ker = np.ones(w) / w; gn = np.minimum(np.convolve(np.pad(mn, w, constant_values=1), ker, "same")[w:-w], need); Q *= gn[:, None]; print("held, most", round(20 * np.log10(gn.min()), 2), "dB")
fo = int(.03 * SR); Q[-fo:] *= np.linspace(1, 0, fo)[:, None]
def save(n, x): x = np.clip(x, -1, 1); x = np.stack([x, x], 1) if x.ndim == 1 else x; w = wave.open(R + "source/" + n, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).round().astype("<i2").tobytes()); w.close()
save("eh_voice.wav", V); save("eh_sfx.wav", S); save("eh_music.wav", M); save("eh_mix.wav", Q)
sel = np.repeat(e > e.max() * .1, 4800)[:N]; db = lambda x: round(20 * np.log10(np.sqrt((x[:len(sel)][sel] ** 2).mean()) + 1e-9), 1); print("while the voice speaks: voice", db(V), "effects", db(S), "song", db(M.mean(1)), "length", N / SR)
open(R + "source/eh_cues.txt", "w", encoding="utf-8").write("\n".join(f"{t:7.2f} s {d:5.1f} dB  {n}" for t, d, n in sorted(NOTE))); print(len(NOTE), "sounds"); guard.report()
