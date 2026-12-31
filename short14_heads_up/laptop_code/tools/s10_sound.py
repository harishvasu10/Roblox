"""(python of Blender) s10_sound.py -> source/s10_voice.wav, s10_sfx.wav, s10_music.wav, s10_mix.wav (48 kHz, 166.433 s), s10_cues.txt
Voice untouched; effects 12-20 dB under it, hits up to 8 dB under it; the horror piano 15 dB under it, never ducked. Made from bf_sound.py."""
import numpy as np, wave, json, subprocess, os
R = r"SHORT14_FOLDER" + "\\"; KIT = r"HOME_FOLDER\Downloads\roblox_studio_butterfingers\kit\sfx" + "\\"; AW = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\source\sfx" + "\\"; FD = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"
FS = R + "source\\film\\sfx\\"; SR = 48000; N = int(SR * 4993 / 30); rng = np.random.default_rng(10); C = json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8")); CUT = [c["startFrame"] / 30 for c in C] + [4993 / 30]
def dec(p, ch=1):
    q = os.environ["TEMP"] + "\\s10_dec.wav"; subprocess.run([FD + "\\ffmpeg.exe", "-y", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(SR), "-c:a", "pcm_s16le", q], cwd=FD, check=True); w = wave.open(q); a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32768; w.close(); return a if ch == 1 else a.reshape(-1, ch)
V = dec(R + "source\\backwards_voice_inkjaw_1.35x.flac"); print("voice", len(V) / SR); V = np.pad(V, (0, max(0, N - len(V))))[:N]
def env(x, w=4800): n = len(x) // w; return np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) if n else np.array([np.sqrt((x ** 2).mean())])
e = env(V); VR = np.sqrt((e[e > e.max() * .1] ** 2).mean()); print("voice level", round(20 * np.log10(VR), 1), "dB")
def norm(x): return x / (env(x, 2400).max() + 1e-9)
def fade(x, a=.004, b=.05): x = x.copy(); i, j = max(1, int(a * SR)), max(1, int(b * SR)); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
_c = {}
def load(n):
    if n not in _c:
        if n.startswith("~"): x = dec(AW + next(q for q in os.listdir(AW) if n[1:] in q)); s = int(np.argmax(np.abs(x) > .02 * np.abs(x).max())); x = x[s:]
        else: x = dec((FS if os.path.exists(FS + n + ".wav") else KIT) + n + ".wav")
        _c[n] = x
    return _c[n]
def S_(n, a=0, b=None, sp=1, f=.05):
    x = load(n)[int(a * SR):None if b is None else int(b * SR)]
    if sp != 1: x = np.interp(np.arange(0, len(x) - 1, sp), np.arange(len(x)), x)
    return fade(x, .004, min(f, len(x) / SR * .4))
def filt(x, lo, hi): F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (lo / np.maximum(q, 1)) ** 4) / (1 + (q / hi) ** 4), len(x))
def nz(d): return rng.normal(0, 1, int(d * SR))
def step(hard=1): t = np.arange(int(.14 * SR)) / SR; return norm(filt(nz(.14), 120, 900 + 900 * hard) * np.exp(-t * 48) + .6 * np.sin(2 * np.pi * 92 * t) * np.exp(-t * 40))
def clap(): return norm(sum(np.pad(filt(nz(.05), 900, 5200) * np.exp(-np.arange(int(.05 * SR)) / SR * 90), (int(k * .007 * SR), int((3 - k) * .007 * SR))) for k in range(4)))
def thud(): t = np.arange(int(.35 * SR)) / SR; return norm(np.sin(2 * np.pi * (70 * t + 14 * (1 - np.exp(-t * 20)) / 6)) * np.exp(-t * 13) + .3 * filt(nz(.35), 80, 500) * np.exp(-t * 30))
def whoosh(d=.35, lo=250, hi=2600): t = np.linspace(0, 1, int(d * SR)); return norm(filt(nz(d)[:len(t)], lo, hi) * np.sin(np.pi * t) ** 2)
def paper(d=.3): t = np.linspace(0, 1, int(d * SR)); return norm(filt(nz(d)[:len(t)], 1800, 8000) * (np.abs(np.sin(9 * np.pi * t)) ** 3) * (1 - t))
def birds(d):
    o = np.zeros(int(d * SR))
    for _ in range(int(d * 2.2)):
        f0 = rng.uniform(2600, 4300); L = rng.uniform(.05, .11); t = np.arange(int(L * SR)) / SR; s = np.sin(2 * np.pi * (f0 * t + rng.uniform(-5000, 6000) * t * t)) * np.sin(np.pi * t / L) ** 2 * rng.uniform(.3, 1); a = int(rng.uniform(0, d - .15) * SR); o[a:a + len(s)] += s
    return fade(o, .1, .2)
def wind(d):
    n = int(d * SR); L, x = 12 * SR, SR; o = np.zeros(n + L + x); p = filt(nz(13), 120, 520); r = np.linspace(0, 1, x); p[:x] = p[:x] * np.sqrt(r); p[-x:] = p[-x:] * np.sqrt(1 - r)
    for a in range(0, n, L): o[a:a + len(p)] += p
    t = np.arange(n) / SR; return fade(o[:n] * (.6 + .4 * np.sin(t * 1.1) * np.sin(t * .37 + 1)), .2, .3)
def nib(): t = np.arange(int(.045 * SR)) / SR; f = rng.uniform(2600, 4200); return (np.sin(2 * np.pi * f * t) * .5 + filt(nz(.045)[:len(t)], 2000, 9000) * .3) * np.exp(-t * 150)
def slide(d, rate=26): # his body: dry paper folds and a wave of small steel nib clicks on stone
    o = np.zeros(int((d + .3) * SR)); t = 0
    while t < d:
        s = nib() * rng.uniform(.4, 1); a = int(t * SR); o[a:a + len(s)] += s; t += rng.uniform(.5, 1.5) / rate * (1 + .6 * np.sin(t * 7))
    o = norm(o); p = paper(d); o[:len(p)] += .35 * p; return fade(o, .02, .15)
def mix(*q):
    L = max(int(a * SR) + len(x) for a, x, g in q); o = np.zeros(L)
    for a, x, g in q: a = int(a * SR); o[a:a + len(x)] += norm(x) * g
    return o
E = []; NOTE = []
def t_(t, x, db, note):
    x = norm(x) * VR * 10 ** (db / 20); p_ = np.abs(x).max(); x = np.tanh(x / .34) * .34 if p_ > .34 else x; a = int(max(t, 0) * SR); x = x[:N - a]; E.append((a, x)); NOTE.append((round(t, 2), db, note))
def at(n, x, s, db, note): t_(CUT[n - 1] + x, s, db, f"clip {n}: {note}")
def pk(t, s, db, note, back=1.2): # the loudest point of the sound lands on t
    k = env(s, 480); j = int(np.argmax(k)) * 480; b = int(min(back, t) * SR); s = fade(s[max(0, j - b):], .02 if j > b else .003, .05); t_(t - min(j, b) / SR, s, db, note)
def pa(n, x, s, db, note, back=1.2): pk(CUT[n - 1] + x, s, db, f"clip {n}: {note}", back)
stamp = lambda sp=1: S_("letter_stamp", sp=sp)
# --- air of every place
t_(0, wind(CUT[10]), -26, "library at night"); t_(CUT[10], birds(CUT[12] - CUT[10]), -27, "evening birds"); t_(CUT[13], birds(CUT[21] - CUT[13]), -30, "morning, far birds"); t_(CUT[32], wind(CUT[169] - CUT[32]), -27, "big hall"); t_(CUT[170], birds(CUT[179] - CUT[170]), -24, "sunrise birds")
# --- opening
at(1, 0, slide(.75, 46), -11, "he gallops in"); [at(1, .02 + i * .11, thud(), -15, "six legs") for i in range(6)]; at(1, .30, whoosh(.5, 150, 1500), -12, "past the lens"); at(2, .0, mix((0, S_("paper_unfold", 0, 1.4, 1), 1), (0, whoosh(.6, 120, 1100), .6)), -12, "he rises over her"); at(2, .1, S_("breath"), -14, "breath")
for i in range(4): at(2, .52 + i * .1, stamp(1.15), -12, "a letter drops")
at(3, .05, S_("mouths_snap_shut"), -11, "mouths open"); pa(4, .12, S_("shark_burst", sp=.8), -9, "black wave"); at(6, .3, stamp(), -9, "the A falls"); pa(7, .1, S_("shark_burst"), -8, "the shark bursts out", .4); at(8, .1, whoosh(.6), -13, "it swims past"); at(9, .1, S_("star_lights", 0, 1), -17, "spelled right"); pa(10, 1.45, S_("suck_into_book"), -8, "sucked in, slam", 1.4)
at(12, .05, S_("~heavy_sliding_door", 0, 1.6, .85, .4), -12, "the old doors"); at(13, .1, S_("~loud_children", 3, 5.2, .85, .4), -25, "families"); at(14, .2, step(), -19, "one step out")
at(16, .1, S_("~loud_children", 9, 10.4, 1, .3), -27, "class"); at(17, .35, S_("~laughing_children", 0, 2.6, 1, .5), -16, "the class laughs"); at(20, .1, S_("~laughing_children", 3, 5, 1, .5), -22, "laughing")
for i in range(8): at(22, .1 + i * .62, np.sin(2 * np.pi * 980 * np.arange(int(.08 * SR)) / SR) * np.hanning(int(.08 * SR)), -29, "hospital beep")
at(25, .1, paper(), -15, "the card opens"); at(26, .1, S_("~hard_pop", 0, .3), -16, "SLAP"); pa(27, .55, clap(), -7, "one slap")
# --- the contest begins
at(32, .0, S_("~huge_crowd", 1, 2.2, 1, .4), -23, "the hall"); at(33, .3, step(), -18, "steps up"); at(34, .0, S_("ink_drip_crawl", 0, 1.6, .7, .4), -15, "ink with teeth")
for i in range(6): at(39, .05 + i * .14, mix((0, S_("~light_switch", 0, .14), 1), (0, thud(), .35)), -14 + i * .5, "a lamp dies")
at(40, .02, S_("ink_drip_crawl", 0, CUT[41] - CUT[39], 1, .2), -12, "ink runs up"); at(42, .1, wind(1.0), -20, "the big book"); at(43, .05, mix((0, S_("turn_to_wood", 0, 1.0), .8), (.2, paper(.7), .8)), -13, "it opens"); pa(44, .32, S_("paper_unfold"), -7, "HE UNFOLDS", .3); at(45, .1, slide(1.2), -13, "body")
at(46, .1, paper(.5), -15, "paper skin")
for i in range(4): at(47, .1 + i * .16, mix((0, nib(), 1), (0, S_("clink_2"), .35)), -13, "nib")
for n in (48, 49, 50): at(n, .08, S_("mouths_snap_shut", 0, .5), -9, "one mouth more")
at(51, .1, S_("chains_strain"), -11, "chains"); at(53, .3, paper(.6), -17, "loose pages"); at(55, .05, S_("breath"), -13, "breath"); at(55, .2, slide(.7, 14), -19, "he leans in"); at(57, .1, S_("ink_drip_crawl", 0, .35), -13, "one drop")
at(58, .1, S_("~huge_crowd", 6, 7, 1, .3), -22, "Jake goes first"); at(59, .05, S_("~huge_crowd", 1, 2.7, 1, .5), -16, "cheer")
for i in range(3): at(60, .1 + i * .2, stamp(1.2), -14, "letters")
at(60, .0, mix((0, slide(.7, 34), 1), (0, whoosh(.6, 120, 1100), .6)), -13, "he rises over Jake"); at(61, .05, S_("breath"), -13, "face to face"); at(61, .7, whoosh(.3), -16, "water rises"); pa(62, .35, S_("suck_into_book"), -8, "Jake is gone", .35); at(63, .12, S_("clink_1"), -9, "glasses"); at(63, .28, S_("clink_2"), -14, "glasses"); at(64, .0, mix((0, slide(.55, 36), 1), (0, whoosh(.45), .5)), -13, "he leans over them"); at(65, .0, slide(.7, 42), -13, "he runs round them"); at(65, .1, S_("crowd_gasp"), -17, "gasp"); at(66, .3, clap(), -19, "hand on the shoulder")
pa(67, .1, stamp(.8), -8, "WOLF"); at(67, .2, S_("wolf_growl", 0, CUT[70] - CUT[66] - .2, 1, .3), -11, "growl"); at(69, .05, S_("ink_drip_crawl", 0, .35), -17, "dripping"); [at(69, .04 + i * .11, thud(), -12, "wolf runs") for i in range(4)]; at(70, .02, thud(), -9, "it jumps off"); at(70, .10, S_("wolf_growl", .2, .9), -9, "over them"); at(70, .15, whoosh(.7, 120, 1600), -10, "over them"); pa(70, .80, thud(), -8, "it lands", .1); t_(CUT[70], wind(CUT[73] - CUT[70]), -19, "only a low hum")
for n in range(74, 78): pa(n, .06, stamp(), -8, "letter lands", .06)
at(78, .02, S_("~vocal_kids", 0, 1.3, 1, .3), -14, "scream"); at(79, .1, S_("wolf_growl", .2, .9), -10, "it jumps"); pa(80, .33, S_("water_burst"), -6, "SPLASH", .3); at(81, .1, S_("~water_bubble", 0, .5), -17, "water"); at(83, .1, S_("water_burst", .3, 1.2, .8, .4), -17, "water falls")
for i in range(4): at(84, .15 + i * .2, S_("~liquid_bubble", 0, .16, 1.2), -19, "drops jump")
at(86, .3, S_("star_lights", 0, 1), -17, "a small star"); [pa(87, x, S_("mouths_snap_shut", 0, .5), -8 - i, "one mouth shuts", .12) for i, x in enumerate((.17, .54, .90))]; at(88, .1, stamp(.85), -10, "RATS"); at(89, .0, S_("rats_swarm", 0, None, 1, .5), -10, "rats"); t_(CUT[91 - 1] - .1, S_("rats_swarm", .1, None, 1.1, .4), -10, "rats")
for n in range(91, 95): pa(n, .06, stamp(), -8, "letter lands", .06)
at(95, .0, S_("rats_swarm", 0, None, 1.15, .3), -12, "up the walls"); at(96, .2, whoosh(1.0, 100, 900), -13, "the ball rolls"); pa(97, .15, S_("star_lights"), -8, "it lights up", .15); at(98, .1, S_("~fairy_magic", 0, 1.2, 1, .4), -17, "star")
at(100, .0, S_("~huge_crowd", 0, CUT[102] - CUT[99], 1, .02), -14, "the hall yells, cut dead"); at(102, .75, S_("crowd_gasp"), -20, "they stop")
for i in range(4): at(103, .1 + i * .47, paper(.42), -13, "a page turns")
at(104, .3, mix((0, filt(nz(.7), 2500, 7000) * np.abs(np.sin(np.linspace(0, 20, int(.7 * SR)))), 1)), -22, "nib scratch"); at(105, .1, S_("breath"), -13, "he whispers"); [at(106, .1 + i * .13, mix((0, nib(), 1), (0, S_("clink_2"), .35)), -13, "three fingers") for i in range(3)]
pa(107, .1, stamp(.7), -7, "DAD, deep", .1); at(110, .1, whoosh(.5), -17, "the word turns"); at(111, .1, whoosh(.5), -17, "it turns again")
for n, sp in ((112, .9), (113, .8), (114, .65)): pa(n, .06, stamp(sp), -9, "letter", .06)
at(115, .3, whoosh(.45), -18, "it turns"); at(116, .0, slide(.87, 46), -12, "he hunts them"); [at(116, .04 + i * .15, step(1), -16, "they run") for i in range(6)]; at(117, .04, whoosh(.45, 120, 1500), -9, "his arm sweeps over them"); at(117, .3, S_("ink_drip_crawl", 0, .6, .8, .3), -13, "ring of ink"); at(118, .0, S_("chains_strain", 0, .8), -12, "he pulls Dad"); [at(118, .1 + i * .3, step(.6), -17, "feet slip") for i in range(3)]; at(119, .0, mix((0, whoosh(1.0, 150, 1200), 1), (.1, paper(.8), .5)), -11, "the page pulls")
for n in (122, 123, 124): pa(n, .07, stamp(.9), -11, "golden letter", .07)
at(125, .1, S_("star_lights", 0, 1.2), -21, "the word shines"); at(127, .02, S_("paper_falls_apart", 0, .7, 1, .1), -12, "Dad comes apart") # 128: nothing
at(129, .1, S_("breath"), -16, "breath"); at(130, .05, S_("fists_on_paper", 0, None, 1, .1), -9, "fists on the page"); at(131, .1, S_("fists_on_paper", .3, None, 1, .2), -13, "fists"); at(131, .75, S_("chains_strain", 0, .7), -15, "book pulled up"); at(132, .0, mix((0, slide(1.2, 34), 1), (0, whoosh(.6), .4)), -13, "he comes down")
for i in range(4): at(133, .02 + i * .10, stamp(.85), -10, "TRAP")
pa(134, .5, S_("iron_jaws"), -9, "the floor grows teeth", .5); at(135, .2, mix((0, S_("~stone_debris", 0, 1.3, 1, .4), 1), (0, thud(), .8)), -12, "stones"); at(136, .1, S_("iron_jaws", .2, None, .9, .3), -12, "iron"); at(137, .2, S_("chains_strain", 0, 1.0, .8), -13, "they close")
for n in range(138, 142): at(n, .02, mix((0, S_("crowd_gasp", 0, .3), .5), (0, stamp(1.0), 1)), -10, "the crowd shouts a letter")
at(142, .0, S_("~huge_crowd", 2, 3, 1, .3), -17, "all yell"); at(146, .15, paper(.5), -14, "a page folds over Dad"); at(147, .05, S_("chains_strain"), -9, "chains rattle"); at(148, .1, S_("turn_to_wood", 0, 1.1), -14, "he grips"); at(149, .2, S_("neck_cracks", 0, .9), -15, "nibs bend")
pa(152, .06, stamp(.8), -7, "P", .06); at(152, .15, S_("iron_jaws", .3, .95, 1, .02), -13, "jaws, cut dead"); pa(153, .06, mix((0, S_("clink_1"), .8), (0, thud(), 1)), -8, "clang, they stop", .05); pa(154, .06, stamp(.85), -8, "A", .06); at(154, .0, slide(.45, 40), -14, "he starts back"); at(155, .1, S_("breath"), -13, "Don't"); at(155, .1, slide(.7, 40), -15, "he backs away"); pa(156, .06, stamp(.9), -8, "R", .06); pa(157, .08, S_("chain_snap"), -6, "CHAIN SNAPS", .08); pa(158, .06, stamp(.7), -6, "T", .06)
at(159, .06, S_("star_lights", 0, .5, 1, .1), -15, "PART shines"); pa(160, .12, mix((0, S_("~stones_and_rocks", 0, 1.0, 1, .3), 1), (0, thud(), 1)), -8, "the crack", .1); at(161, .1, mix((0, S_("iron_jaws", .2, 1.2), 1), (.35, thud(), .8), (.38, S_("clink_1"), .6)), -9, "jaws fall")
for x in (.05, .36, .7): pa(162, x, S_("chain_snap"), -8, "chain", .05)
at(163, .1, S_("star_lights"), -13, "light in the book"); at(163, .1, S_("chains_strain", 0, .8), -14, "the book strains"); pa(164, .10, S_("book_rips"), -5, "RIPPED", .5); at(165, .0, mix((0, paper(1.2), 1), (.2, paper(1.0), .8), (.1, whoosh(1.2), .6)), -11, "storm of pages"); at(165, .1, S_("~huge_crowd", 1, 3.8, 1, .6), -17, "cheer"); at(166, .56, mix((0, thud(), 1), (0, paper(.2), .5)), -9, "Jake lands"); at(167, .4, mix((0, S_("water_burst", .2, .7), .5), (0, thud(), 1)), -13, "the shark flops")
at(168, .0, S_("paper_falls_apart", 0, None, 1, .2), -8, "he comes apart"); at(168, .1, slide(1.1, 40), -14, "last clicks"); pa(169, .5, S_("book_rips", .1), -9, "he bursts", .3)
for i in range(6): at(170, .5 + i * .12, S_("~light_switch", 0, .14), -17, "a lamp goes on")
at(172, .10, mix((0, thud(), .5), (0, step(.2), 1)), -13, "a hand");
for i in range(5): at(174, .1 + i * .13, S_("ink_drip_crawl", .05 + i * .1, .2 + i * .1), -14, "he shakes it off")
at(175, .1, paper(.35), -16, "the card"); at(177, .1, paper(1.0), -16, "letters slide"); at(177, .95, S_("star_lights", 0, .9), -19, "PALS"); at(178, .1, S_("~huge_crowd", 2, 4.4, 1, .8), -23, "happy hall")
at(180, .1, S_("clink_2"), -23, "home"); at(181, .15, paper(.35), -17, "a new card"); at(182, .1, whoosh(.25), -20, "he turns it"); at(182, .55, whoosh(.25), -20, "and back"); at(183, .05, paper(.3), -16, "it opens"); at(184, .5, whoosh(.4), -20, "it turns"); t_(166.0, paper(.14), -12, "one tiny paper crease")
for n in (3, 36, 52, 87, 106, 126, 143): at(n, .05, slide(min(1.4, CUT[n] - CUT[n - 1])), -19, "he moves")
S = np.zeros(N)
for a, x in E: S[a:a + len(x)] += x
a, b = int((CUT[127] + .02) * SR), int((CUT[127] + .55) * SR); g = np.ones(N); g[a:b] = 0; k = 480; g[a - k:a] = np.linspace(1, 0, k); g[b:b + k] = np.linspace(0, 1, k); S *= g
M = dec(r"HOME_FOLDER\Downloads\roblox_studio_butterfingers\kit\horror piano BG music.mp3", 2); print("song", len(M) / SR); reps = int(np.ceil(N / len(M)))
if reps > 1: M = np.concatenate([M] * reps)
M = M[:N]; m = env(M.mean(1)); mr = np.sqrt((m[m > m.max() * .05] ** 2).mean()); M = M * (VR * 10 ** (-15 / 20) / mr); fo = int(1.0 * SR); M[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.2
Q = M + (V + S)[:, None]; pk_ = np.abs(Q).max(); lim = 10 ** (-1 / 20); over = int((np.abs(Q) > lim).any(1).sum()); print("peak", round(20 * np.log10(pk_), 2), "samples over", over)
if over:
    need = np.minimum(1, lim / np.maximum(np.abs(Q).max(1), 1e-9)); w = 240; pad = np.pad(need, w, constant_values=1); mn = np.minimum.reduce([pad[i:i + N] for i in range(0, 2 * w + 1, 8)]); ker = np.ones(w) / w; gn = np.minimum(np.convolve(np.pad(mn, w, constant_values=1), ker, "same")[w:-w], need); Q *= gn[:, None]; print("held, most", round(20 * np.log10(gn.min()), 2), "dB")
def save(n, x): x = np.clip(x, -1, 1); x = np.stack([x, x], 1) if x.ndim == 1 else x; w = wave.open(R + "source/" + n, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).round().astype("<i2").tobytes()); w.close()
save("s10_voice.wav", V); save("s10_sfx.wav", S); save("s10_music.wav", M); save("s10_mix.wav", Q)
sel = np.repeat(e > e.max() * .1, 4800)[:N]; db = lambda x: round(20 * np.log10(np.sqrt((x[:len(sel)][sel] ** 2).mean()) + 1e-9), 1); print("while the voice speaks: voice", db(V), "effects", db(S), "song", db(M.mean(1)), "length", N / SR)
open(R + "source/s10_cues.txt", "w", encoding="utf-8").write("\n".join(f"{t:7.2f} s {d:5.1f} dB  {n}" for t, d, n in sorted(NOTE))); print(len(NOTE), "sounds")
