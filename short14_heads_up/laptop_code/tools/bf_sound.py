"""(python of Blender) bf_sound.py -> source/bf_voice.wav, bf_sfx.wav, bf_music.wav, bf_mix.wav (all 48 kHz, 169 s), bf_cues.txt
Voice untouched; effects 12-20 dB under it, hits up to 8 dB under it; the horror piano 15 dB under it, never ducked."""
import numpy as np, wave, json, subprocess, os
R = r"SHORT14_FOLDER" + "\\"; KIT = R + "kit\\sfx\\"; AW = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\source\sfx" + "\\"; FD = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"
SR = 48000; N = SR * 169; rng = np.random.default_rng(5); C = json.load(open(R + "kit/studio_brief/butterfingers_full_clips.json", encoding="utf-8")); CUT = [c["startFrame"] / 30 for c in C] + [169.0]
def dec(p, ch=1):
    q = os.environ["TEMP"] + "\\bf_dec.wav"; subprocess.run([FD + "\\ffmpeg.exe", "-y", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(SR), "-c:a", "pcm_s16le", q], cwd=FD, check=True); w = wave.open(q); a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32768; w.close(); return a if ch == 1 else a.reshape(-1, ch)
V = dec(R + "kit\\voice\\voice.flac"); print("voice", len(V) / SR); V = np.pad(V, (0, max(0, N - len(V))))[:N]
def env(x, w=4800): n = len(x) // w; return np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) if n else np.array([np.sqrt((x ** 2).mean())])
e = env(V); VR = np.sqrt((e[e > e.max() * .1] ** 2).mean()); print("voice level", round(20 * np.log10(VR), 1), "dB")
def norm(x): return x / (env(x, 2400).max() + 1e-9)
def fade(x, a=.004, b=.05): x = x.copy(); i, j = int(a * SR), int(b * SR); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
_c = {}
def kit(n, a=0, b=None, f=.05): x = _c.setdefault(n, dec(KIT + n + ".wav")); return fade(x[int(a * SR):None if b is None else int(b * SR)], .003, min(f, .4 * ((b or len(x) / SR) - a)))
def smp(n, a=0, b=None, sp=1, f=.05):
    if n not in _c: _c[n] = dec(AW + next(q for q in os.listdir(AW) if n in q))
    x = _c[n]; s = int(np.argmax(np.abs(x) > .02 * np.abs(x).max())); x = x[s + int(a * SR):None if b is None else s + int(b * SR)]
    if sp != 1: x = np.interp(np.arange(0, len(x) - 1, sp), np.arange(len(x)), x)
    return fade(x, .004, min(f, len(x) / SR * .4))
def filt(x, lo, hi): F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (lo / np.maximum(q, 1)) ** 4) / (1 + (q / hi) ** 4), len(x))
def nz(d): return rng.normal(0, 1, int(d * SR))
def step(hard=1): t = np.arange(int(.14 * SR)) / SR; return norm(filt(nz(.14), 120, 900 + 900 * hard) * np.exp(-t * 48) + .6 * np.sin(2 * np.pi * 92 * t) * np.exp(-t * 40))
def steps(n, gap, hard=1, jit=.02):
    o = np.zeros(int((n * gap + .3) * SR))
    for i in range(n): s = step(hard) * rng.uniform(.7, 1); a = int((i * gap + rng.uniform(0, jit)) * SR); o[a:a + len(s)] += s
    return o
def many(n, d, hard=1):
    o = np.zeros(int((d + .3) * SR))
    for _ in range(n): s = step(hard) * rng.uniform(.3, 1); a = int(rng.uniform(0, d) * SR); o[a:a + len(s)] += s
    return fade(o, .05, .2)
def clap(): return norm(sum(np.pad(filt(nz(.05), 900, 5200) * np.exp(-np.arange(int(.05 * SR)) / SR * 90), (int(k * .007 * SR), int((3 - k) * .007 * SR))) for k in range(4)))
def thud(): t = np.arange(int(.35 * SR)) / SR; return norm(np.sin(2 * np.pi * (70 * t + 14 * (1 - np.exp(-t * 20)) / 6)) * np.exp(-t * 13) + .3 * filt(nz(.35), 80, 500) * np.exp(-t * 30))
def whoosh(d=.35, lo=250, hi=2600): t = np.linspace(0, 1, int(d * SR)); return norm(filt(nz(d)[:len(t)], lo, hi) * np.sin(np.pi * t) ** 2)
def splat(): t = np.arange(int(.4 * SR)) / SR; return norm(filt(nz(.4), 90, 1500) * np.exp(-t * 16) + .5 * filt(nz(.4), 60, 240) * np.exp(-t * 20))
def paper(d=.3): t = np.linspace(0, 1, int(d * SR)); return norm(filt(nz(d)[:len(t)], 1800, 8000) * (np.abs(np.sin(9 * np.pi * t)) ** 3) * (1 - t))
def birds(d):
    o = np.zeros(int(d * SR))
    for _ in range(int(d * 2.2)):
        f0 = rng.uniform(2600, 4300); L = rng.uniform(.05, .11); t = np.arange(int(L * SR)) / SR; s = np.sin(2 * np.pi * (f0 * t + rng.uniform(-5000, 6000) * t * t)) * np.sin(np.pi * t / L) ** 2 * rng.uniform(.3, 1); a = int(rng.uniform(0, d - .15) * SR); o[a:a + len(s)] += s
    return fade(o, .1, .2)
def wind(d): t = np.arange(int(d * SR)) / SR; return fade(filt(nz(d), 120, 520) * (.6 + .4 * np.sin(t * 1.1) * np.sin(t * .37 + 1)), .5, .6)
def mix(*q):
    L = max(int(a * SR) + len(x) for a, x, g in q); o = np.zeros(L)
    for a, x, g in q: a = int(a * SR); o[a:a + len(x)] += norm(x) * g
    return o
E = []; NOTE = []
def t_(t, x, db, note):
    x = norm(x) * VR * 10 ** (db / 20); p_ = np.abs(x).max(); x = np.tanh(x / .34) * .34 if p_ > .34 else x; a = int(max(t, 0) * SR); x = x[:N - a]; E.append((a, x)); NOTE.append((round(t, 2), db, note))
def at(n, x, s, db, note): t_(CUT[n - 1] + x, s, db, f"clip {n}: {note}")
tick = kit("ticking_loop_4s", 0, .24, .06)
# --- the air of every place, far down
for a, b in ((1, 11), (34, 91), (91, 136)): t_(CUT[a - 1], wind(CUT[b - 1] - CUT[a - 1] - (.1 if b != 91 else 0)), -27, "night wind")
t_(CUT[10], birds(CUT[27] - CUT[10]), -27, "birds, day"); t_(CUT[135], birds(CUT[145] - CUT[135]), -25, "birds, dawn"); t_(CUT[150], birds(CUT[154] - CUT[150]), -25, "birds, dawn"); t_(CUT[145], wind(CUT[150] - CUT[145]), -25, "wind, long ago")
# --- opening
t_(0, kit("box_tune_fast", 0, 2.6, .012), -13, "the box plays, cut dead"); at(3, .0, kit("neck_cracks"), -13, "he bends"); at(3, .35, kit("breath"), -16, "breath"); at(4, .3, kit("turn_to_wood"), -12, "she turns to wood"); at(4, .84, kit("pop"), -9, "POP"); t_(6.2, kit("box_tune_slow", 0, 1.9, .3), -17, "lid turns"); t_(8.1, kit("box_tune_fast", 0, 2.3, .02), -14, "fast passing")
for x in (.12, .46, .8): at(9, x, clap(), -18, "hands on the box")
at(10, .84, whoosh(.3), -18, "the box slips"); at(10, 1.37, mix((0, thud(), 1), (.02, step(), .6)), -10, "the box falls"); at(10, 1.0, kit("pop"), -15, "POP")
at(11, .55, whoosh(.25), -18, "mug slips"); at(11, .82, mix((0, smp("glass_break", 0, .6), 1)), -13, "mug breaks"); at(12, .28, whoosh(.3), -17, "cake slides"); at(12, .74, splat(), -9, "cake lands"); at(13, .62, mix((0, smp("water_bubble", 0, .5), 1), (0, splat(), .4)), -10, "phone in the soup")
at(14, .0, smp("huge_crowd", 1, 2.4, 1, .3), -19, "the town cheers"); at(15, .42, whoosh(.25), -18, "trophy slips"); at(15, .78, mix((0, kit("clink_1"), .8), (0, thud(), 1), (.16, kit("clink_2"), .5)), -9, "trophy lands")
at(16, .0, steps(4, .28), -19, "steps"); at(17, .0, smp("loud_children", 3, 4.6, .85, .3), -25, "low crowd"); at(18, .1, kit("box_note_3"), -19, "one soft note"); at(19, .1, kit("key_winding", 0, 1.0), -21, "disc turns"); t_(CUT[20], kit("box_note_7"), -16, "her name"); at(22, .0, kit("breath"), -18, "breath"); at(24, .1, whoosh(.18), -18, "she grabs"); at(24, .22, clap(), -17, "hand in hand"); at(25, .1, smp("loud_children", 9, 10.6, .85, .3), -28, "far crowd")
at(27, .35, kit("clink_2"), -17, "something drops")
# --- dinner
at(28, 1.05, mix((0, kit("clink_1"), 1), (0, step(), .6)), -15, "plate on the table"); at(30, .5, kit("clink_2"), -22, "spoon"); at(31, .3, mix((0, kit("clink_1"), .5), (.08, kit("clink_2"), .4)), -21, "her fork shakes")
T0 = 36.9
for i in range(5): t_(T0 + i * .5, mix((0, tick, 1), (.02, kit("clink_2"), .25)), -19 + 2 * i, "TICK, the glasses shiver")
# --- midnight
at(34, .0, many(26, 1.0, .6), -24, "two hundred shuffle"); at(34, .1, smp("loud_children", 20, 22, .8, .4), -27, "low crowd")
at(36, .1, kit("walk_jerks", 0, min(3.2, CUT[38] - CUT[35])), -11, "his jerky steps")
for n in (36, 37, 38): at(n, .05, tick, -14, "tick")
at(39, .1, kit("breath"), -15, "breath"); at(40, .1, kit("neck_cracks"), -11, "the hook neck"); at(41, .5, kit("teeth_smile"), -11, "metal teeth"); t_(48.4, kit("box_note_1"), -12, "his teeth play a note"); t_(48.8, kit("crowd_gasp"), -14, "gasp"); at(42, .1, many(14, .8, .5), -24, "they lean back"); at(43, .1, kit("breath"), -13, "breath over the hands"); at(45, .0, kit("breath", 0, 1.0), -16, "he whispers")
s0 = CUT[45]; e0 = CUT[54] + .05; tf = kit("box_tune_fast", 0, None, .02); L = np.concatenate([tf] * (int((e0 - s0) * SR / len(tf)) + 2))[:int((e0 - s0) * SR)]; t_(s0, fade(L, .01, .012), -15, "SONG ONE, cut dead")
for n, x in ((47, .3), (48, .02), (48, .32), (48, .62), (48, .92), (49, .4)): at(n, x, clap(), -17, "hands on the box")
at(49, .1, whoosh(.4), -16, "the box flies"); t0 = CUT[49]
for x, s in ((.36, clap()), (1.40, clap()), (2.02, thud())): t_(t0 + x, s, -11, "bounce")
at(53, .05, whoosh(.45), -14, "she dives"); at(53, .5, thud(), -13, "she lands"); at(53, .52, clap(), -13, "she has it"); at(54, .5, whoosh(.3), -17, "the box flies on")
at(55, .1, kit("crowd_gasp"), -15, "gasp"); at(55, .2, many(16, .8), -21, "they jump back"); t_(CUT[55] + .06, kit("pop"), -7, "POP, the baker"); at(56, .5, thud(), -15, "the box lands"); at(57, .2, steps(3, .22, .2), -22, "the hat rolls"); at(58, .1, kit("box_note_2"), -16, "one dancer more"); at(59, .0, many(5, .5), -20, "Sam points"); at(61, .1, steps(3, .2, .4), -21, "ball on his finger")
for x in (.28, .56, .84): at(62, x, clap(), -15, "caught")
at(63, .2, thud(), -19, "sits down"); at(65, .1, kit("box_tune_slow", 0, 1.4, .3), -21, "far box"); t_(CUT[66], kit("box_tune_slow", 0, CUT[68] - CUT[66], .02), -14, "the song with the missing note"); t_(CUT[66] + 1.0, kit("box_note_6"), -8, "a click where the note should be")
for t in np.arange(CUT[62], CUT[69] - .05, .5): t_(t, tick, -21, "tick")
at(69, .05, kit("neck_cracks", 0, .5), -13, "he freezes") # 70: nothing at all for one second
at(71, .66, mix((0, kit("neck_cracks", 0, .5), 1), (0, tick, .8)), -13, "he starts again")
for n in (72, 73): at(n, .10, kit("pop"), -9, "POP"); at(n, .3, paper(.5), -17, "paper" if n == 72 else "book")
at(73, .62, kit("clink_2"), -17, "glasses land"); at(74, .0, whoosh(.5), -16, "the box flies"); at(75, .55, clap(), -10, "one hand"); at(76, .0, smp("huge_crowd", 6, 7, 1, .3), -24, "a few clap"); t_(CUT[76] + .03, kit("pop"), -7, "POP, Sam"); at(77, .45, thud(), -15, "the box lands")
for x in (.55, .69): at(78, x, splat(), -14, "a glove lands")
at(79, .52, mix((0, kit("box_note_4"), 1), (0, step(), .6)), -15, "eleven"); at(80, .0, many(60, CUT[80] - CUT[79], 1), -13, "everybody runs"); at(80, .0, smp("vocal_kids", 1, 2.3, 1, .3), -20, "screams")
for i in range(6): at(80, .1 + i * .16, smp("light_switch", 0, .12), -19, "a window goes dark")
t_(CUT[80], kit("box_tune_slow", 0, CUT[83] - CUT[80], .1), -17, "eleven dancers"); t_(CUT[82] + .1, kit("box_note_7"), -13, "LILY")
at(84, .0, steps(int((CUT[85] - CUT[83]) / .13), .13), -14, "they run"); at(85, .0, kit("box_scrape"), -12, "the box slides after them"); at(86, .3, kit("box_scrape", .2), -10, "it slides by itself"); at(87, .0, whoosh(.45), -14, "it jumps"); at(87, .5, clap(), -8, "into her hand")
at(88, .1, kit("neck_cracks"), -12, "neck"); at(89, .0, kit("breath"), -13, "breath"); at(90, .0, steps(4, .14), -16, "Grandma runs"); at(92, .0, kit("turn_to_wood", 0, .8), -17, "it does not come off")
for x in (.1, .47, .84): at(92, x, step(.3), -17, "pull")
t_(CUT[93], kit("turn_to_wood"), -10, "her fingers turn to wood"); at(95, .3, kit("turn_to_wood", .4), -14, "more wood"); t_(CUT[95], kit("key_winding", 0, CUT[97] - CUT[95]), -18, "the comb"); at(97, .3, kit("box_note_6"), -12, "a dead click")
for t, i in ((110.47, 1), (111.0, 2), (112.47, 3), (113.03, 4), (115.93, 5)): t_(t, kit(f"box_note_{i}"), -9, f"note {i}")
at(99, .12, mix((0, step(), 1), (0, kit("neck_cracks", 0, .4), .7)), -13, "one jerky step"); at(100, .1, smp("small_sweep", 0, .3, .7), -20, "her hand slips"); at(101, .1, clap(), -11, "he grabs her wrist"); at(102, .0, kit("breath"), -13, "he stoops"); at(104, .0, steps(int((CUT[105] - CUT[103]) / .12), .12), -12, "they run at him"); t_(116.4, kit("box_note_6"), -8, "a dead click, then nothing")
at(108, .0, mix((0, whoosh(.9, 300, 3000), 1), (0, filt(nz(.9), 900, 5000) * np.linspace(1, 0, int(.9 * SR)), .5)), -13, "they slide"); at(109, .05, steps(3, .12), -18, "up again"); at(109, .5, kit("breath"), -20, "breath")
t_(CUT[109], kit("neck_cracks"), -14, "bone"); t_(121.5, np.concatenate([kit("key_winding"), kit("key_winding", 0, min(3.7, CUT[114] - 121.5 - len(kit("key_winding")) / SR) if CUT[114] - 121.5 > len(kit("key_winding")) / SR + .3 else .3)]), -10, "his hands turn the key")
for i in range(int((CUT[114] - CUT[109]) / .56)): t_(CUT[109] + .10 + i * .56, kit("clink_1" if i % 2 else "clink_2"), -21, "key click")
at(115, .05, steps(3, .12), -14, "he climbs"); at(115, .4, mix((0, clap(), 1), (0, kit("clink_1"), .7)), -11, "hand on the key"); t_(CUT[115] + .34, kit("key_out_winding_down"), -7, "THE KEY POPS OUT"); t_(CUT[116], kit("box_tune_dying"), -14, "his smile gets slow"); t_(131.2, kit("neck_cracks"), -9, "his jaw drops"); at(119, .0, kit("turn_to_wood"), -15, "he creaks"); at(121, .1, mix((0, kit("clink_1"), .7), (.11, kit("clink_2"), .6), (.2, kit("clink_1"), .4)), -19, "the key shakes")
at(124, .3, kit("neck_cracks", 0, .8), -17, "the neck reaches"); at(125, .72, whoosh(.3), -18, "he lets go"); t_(CUT[125] + .06, kit("clink_1"), -7, "CLINK"); t_(CUT[126] + .02, kit("clink_2"), -7, "CLINK"); t_(CUT[127] + .12, kit("splash"), -8, "SPLASH")
at(129, .1, kit("neck_cracks"), -9, "his arms swing round"); at(129, .3, whoosh(.8, 120, 900), -11, "arms"); at(130, .0, kit("breath"), -14, "breath"); at(130, .5, kit("neck_cracks", 0, .7), -16, "one finger"); t_(144.03, tick, -7, "TICK"); t_(144.4, kit("turn_to_wood"), -17, "he goes stiff")
at(135, .1, kit("box_note_7"), -19, "warm note"); at(135, .2, kit("turn_to_wood"), -21, "the wood fades")
# --- dawn
at(136, .66, kit("clink_1"), -16, "the plate falls")
for i in range(4): at(137, .1 + i * .16, mix((0, kit("pop"), .6), (.25, step(.3), 1)), -17, "a dancer hops")
at(138, .1, kit("pop"), -15, "they grow"); at(138, .3, smp("huge_crowd", 2, 3.4, 1, .4), -21, "happy"); at(140, .3, paper(), -17, "a letter"); at(141, .5, steps(1, .1), -20, "he kneels"); at(141, 1.1, splat(), -14, "the glove drops"); at(142, .0, many(18, .5, .6), -22, "a gap opens"); at(144, .1, smp("loud_children", 30, 31, .8, .3), -29, "far crowd")
# --- long ago
t_(CUT[145], kit("box_tune_slow", 0, CUT[148] - CUT[145], .1), -18, "the old song"); at(147, .2, kit("neck_cracks"), -15, "he bends"); at(148, .05, whoosh(.3), -15, "hands slide apart"); at(148, .6, thud(), -14, "she falls"); at(149, .0, whoosh(.45), -17, "thrown"); at(149, .52, mix((0, thud(), 1), (0, step(), .7)), -7, "THE BOX HITS THE STONES"); at(149, 1.05, kit("pop"), -13, "pop"); t_(163.0, kit("box_note_6"), -8, "the tooth breaks off"); t_(163.05, kit("clink_1"), -13, "it spins"); at(150, .7, kit("clink_2"), -18, "it spins")
at(151, .0, steps(int((CUT[152] - CUT[150]) / .42), .42, .5, .05), -20, "they walk home"); at(151, .2, steps(int((CUT[152] - CUT[150]) / .36), .36, .4, .05), -22, "small steps"); at(153, .1, kit("box_note_7"), -21, "warm note"); at(154, .35, mix((0, step(.2), 1), (0, thud(), .5)), -17, "he sits down"); at(155, .02, kit("clink_2"), -18, "he lifts it"); t_(CUT[154] + .52, kit("plate_smash"), -5, "THE PLATE BREAKS")
S = np.zeros(N)
for a, x in E: S[a:a + len(x)] += x
# silence for the one whole second (70-71)
a, b = int((CUT[69] + .02) * SR), int((CUT[70] + .60) * SR); g = np.ones(N); g[a:b] = 0; k = 480; g[a - k:a] = np.linspace(1, 0, k); g[b:b + k] = np.linspace(0, 1, k); S *= g
M = dec(R + "kit\\horror piano BG music.mp3", 2); print("song", len(M) / SR); reps = int(np.ceil(N / len(M)))
if reps > 1: M = np.concatenate([M] * reps)
M = M[:N]; m = env(M.mean(1)); mr = np.sqrt((m[m > m.max() * .05] ** 2).mean()); M = M * (VR * 10 ** (-15 / 20) / mr); fo = int(1.0 * SR); M[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.2
Q = M + (V + S)[:, None]; pk = np.abs(Q).max(); lim = 10 ** (-1 / 20); over = int((np.abs(Q) > lim).any(1).sum()); print("peak", round(20 * np.log10(pk), 2), "samples over", over)
if over: # look-ahead gain only around the few loud samples
    need = np.minimum(1, lim / np.maximum(np.abs(Q).max(1), 1e-9)); w = 240; pad = np.pad(need, w, constant_values=1); mn = np.lib.stride_tricks.sliding_window_view(pad, 2 * w + 1)[::1].min(1) if N < 1e6 else np.minimum.reduce([pad[i:i + N] for i in range(0, 2 * w + 1, 8)]); ker = np.ones(w) / w; gn = np.minimum(np.convolve(np.pad(mn, w, constant_values=1), ker, "same")[w:-w], need); Q *= gn[:, None]; print("held, most", round(20 * np.log10(gn.min()), 2), "dB")
def save(n, x): x = np.clip(x, -1, 1); x = np.stack([x, x], 1) if x.ndim == 1 else x; w = wave.open(R + "source/" + n, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).round().astype("<i2").tobytes()); w.close()
save("bf_voice.wav", V); save("bf_sfx.wav", S); save("bf_music.wav", M); save("bf_mix.wav", Q)
sel = np.repeat(e > e.max() * .1, 4800)[:N]; db = lambda x: round(20 * np.log10(np.sqrt((x[:len(sel)][sel] ** 2).mean()) + 1e-9), 1); print("under the voice: voice", db(V), "effects", db(S), "song", db(M.mean(1)), "length", N / SR)
open(R + "source/bf_cues.txt", "w", encoding="utf-8").write("\n".join(f"{t:7.2f} s {d:4.0f} dB  {n}" for t, d, n in sorted(NOTE))); print(len(NOTE), "sounds")
