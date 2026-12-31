"""(python of Blender) v2_sound.py -> source/v2_voice.wav, v2_sfx.wav, v2_music.wav, v2_mix.wav, v2_mix_nomusic.wav (48 kHz, 169 s), v2_cues.txt
The whole film in the style of B. Tools and opening come from bf_sound.py and hookb_sound.py; the cues of clips 28..155 follow the new moves.
Voice untouched; song 15 dB under it, never ducked; true peak (4 x oversampled) at most -1 dBTP."""
import os
D_ = os.path.dirname(os.path.abspath(__file__)); L1 = open(D_ + "\\bf_sound.py", encoding="utf-8").read().split("\n"); L2 = open(D_ + "\\hookb_sound.py", encoding="utf-8").read().split("\n")
import sys; LUL = sys.argv[1] if len(sys.argv) > 1 else "44" # 44 = the approved voice, unchanged
exec("\n".join(L1[2:50]).replace("bf_dec.wav", "bf_dec_v2.wav").replace("kit\\\\voice\\\\voice.flac", "source\\\\voice_" + LUL + ".wav")) # tools, voice, at(), t_()
for a, b in ((1, 11), (34, 91), (91, 136)): t_(CUT[a - 1], wind(CUT[b - 1] - CUT[a - 1] - (.1 if b != 91 else 0)), -27, "night wind")
t_(CUT[10], birds(CUT[27] - CUT[10]), -27, "birds, day"); t_(CUT[135], birds(CUT[145] - CUT[135]), -25, "birds, dawn"); t_(CUT[150], birds(CUT[154] - CUT[150]), -25, "birds, dawn"); t_(CUT[145], wind(CUT[150] - CUT[145]), -25, "wind, long ago")
exec("\n".join(L2[51:53])); exec("\n".join(L2[54:71])) # clips 1..27 of sample B
# --- dinner
at(28, .92, mix((0, kit("clink_1"), 1), (0, step(), .6)), -14, "plate on the table"); at(30, .1, step(.3), -20, "he leans in"); at(31, .2, mix((0, kit("clink_1"), .5), (.08, kit("clink_2"), .4)), -20, "her fork shakes"); at(31, .7, kit("clink_2"), -22, "fork")
for i in range(4): t_(CUT[31] - .1 + .5 * i, mix((0, tick, 1), (.02, kit("clink_2"), .25)), -17 + 2 * i, "TICK, the glasses shiver")
at(33, .0, mix((0, whoosh(.4, 120, 1400), 1), (.05, crack(0, .7), .9)), -11, "he goes past the window"); at(33, .55, kit("breath", 0, .5), -16, "breath")
# --- midnight
at(34, .0, whoosh(1.0, 150, 1800), -16, "down from the clock"); at(34, .1, kit("clink_2"), -20, "the clock"); at(35, .0, many(26, 1.0, .6), -24, "two hundred shuffle"); at(35, .3, kit("breath", 0, .8), -20, "something out there")
at(36, .1, kit("walk_jerks", 0, min(3.0, CUT[38] - CUT[35])), -12, "his jerky steps")
for i in range(6): at(36, i * .525, thud(), -13, "a long step"); at(36, .2 + i * .5, smp("light_switch", 0, .12), -18, "a lamp goes out")
at(37, .16, crack(0, .3), -11, "his head snaps over"); at(37, .45, crack(.3, .6), -12, "and back")
at(39, .1, whoosh(.8, 150, 1500), -15, "up from the shoes"); at(39, .7, crack(0, .9), -11, "the hook neck"); at(39, 1.2, kit("breath"), -13, "his breath"); at(41, .45, kit("teeth_smile"), -10, "metal teeth"); t_(48.4, kit("box_note_1"), -12, "his teeth play a note"); at(41, .92, kit("crowd_gasp"), -14, "they jump")
at(42, .0, steps(10, .26), -17, "the two run round him"); at(42, .3, crack(.1, .5), -14, "his head comes along"); at(42, 1.0, crack(.3, .7), -14, "his head comes along"); at(43, .40, mix((0, crack(0, .6), 1), (0, thud(), .7)), -9, "he bends at them"); at(43, .5, kit("crowd_gasp"), -16, "gasp")
at(44, .1, mix((0, whoosh(.7, 120, 1300), 1), (.1, crack(0, .8), .9)), -10, "his face comes down between them"); at(44, .85, kit("breath", 0, .7), -13, "breath"); at(45, .1, kit("breath", 0, 1.0), -15, "he whispers"); at(44, 2.42, mix((0, kit("box_scrape", 0, .3), .6), (.18, thud(), 1)), -12, "the lid flies open")
s0 = CUT[45]; e0 = CUT[54] + .05; tf = kit("box_tune_fast", 0, None, .02); L = np.concatenate([tf] * (int((e0 - s0) * SR / len(tf)) + 2))[:int((e0 - s0) * SR)]; t_(s0, fade(L, .01, .012), -15, "SONG ONE, cut dead")
for i in range(6): at(47, i * .4167, clap(), -15, "hands on the box")
at(47, .0, whoosh(.9), -17, "along with the box"); at(47, 2.1, whoosh(.8), -14, "the box flies to him")
for x, s in ((.30, clap()), (1.32, clap()), (2.0, thud())): at(50, x, s, -9, "bounce")
at(50, .4, whoosh(.7), -17, "over his head"); at(53, .05, whoosh(.45), -13, "she dives"); at(53, .46, mix((0, clap(), 1), (.04, thud(), 1)), -10, "she has it"); at(53, .5, kit("box_scrape", 0, .5), -17, "over the stones"); at(54, .2, whoosh(.3), -18, "past her")
at(55, .1, kit("crowd_gasp"), -15, "gasp"); at(55, .2, many(16, .8), -20, "they jump back"); at(55, .7, many(8, .6, .3), -20, "the box rattles"); at(55, 1.45, kit("pop"), -7, "POP, the baker"); at(55, 1.96, thud(), -14, "the box lands"); at(55, 2.4, mix((0, step(.2), 1), (0, thud(), .3)), -15, "the hat lands"); at(55, 2.5, steps(4, .19, .2), -21, "the hat rolls"); at(58, .1, kit("box_note_2"), -15, "one dancer more"); at(58, .1, kit("key_winding", 0, 1.1), -22, "the disc")
at(59, .0, steps(3, .12), -14, "Sam runs in"); at(59, .5, many(12, .6), -20, "they turn to him"); at(60, .05, kit("crowd_gasp"), -18, "all eyes on him"); at(61, .1, steps(4, .2, .4), -21, "ball on his finger"); at(61, .3, smp("huge_crowd", 6, 7.6, 1, .4), -25, "a few cheer")
for x in (1.60, 2.0, 2.40): at(61, x - .3, whoosh(.25), -19, "thrown"); at(61, x, clap(), -12, "caught")
at(63, .0, whoosh(.8), -18, "down to the curb"); at(63, .12, steps(6, .17), -17, "she runs over"); at(63, .45, thud(), -18, "he sits down"); at(63, 1.5, thud(), -20, "she sits down"); at(65, .0, step(.4), -20, "his head goes up"); at(65, .1, kit("box_tune_slow", 0, 1.4, .3), -20, "far box"); at(66, .72, crack(0, .4), -13, "the tall one stops"); t_(CUT[66], kit("box_tune_slow", 0, CUT[68] - CUT[66], .02), -13, "the song with the missing note"); t_(CUT[66] + 1.3, kit("box_note_6"), -8, "a click where the note should be"); at(68, .1, whoosh(.6, 150, 1400), -17, "he swings along"); at(68, .7, whoosh(.5, 150, 1400), -17, "he swings along")
for t in np.arange(CUT[62], CUT[69] - .05, .5): t_(t, tick, -21, "tick")
at(69, .0, mix((0, crack(0, .5), 1), (0, thud(), .6)), -9, "he freezes") # 70: nothing at all for one second
at(71, .57, mix((0, crack(0, .5), 1), (0, tick, .8)), -10, "he starts again")
at(72, .0, whoosh(.25), -16, "he throws his arms up"); at(72, .20, kit("pop"), -8, "POP, the mailman"); at(72, .3, paper(.7), -15, "letters"); at(72, .84, thud(), -17, "the bag lands"); at(72, 1.58, kit("pop"), -8, "POP, the teacher"); at(72, 2.05, mix((0, thud(), 1), (0, paper(.2), .6)), -14, "the book lands");
at(74, .0, whoosh(.9), -13, "the box flies"); at(74, 1.0, step(), -17, "Sam jumps"); at(74, 1.49, mix((0, clap(), 1), (0, step(), .6)), -8, "one hand"); at(75, .5, smp("huge_crowd", 6, 7.4, 1, .3), -21, "they clap"); at(76, .0, whoosh(.3), -19, "a bow"); at(77, .06, kit("pop"), -6, "POP, Sam"); at(77, .1, whoosh(.45, 200, 2000), -13, "the gloves fly at us"); at(77, .52, thud(), -16, "the box lands")
for x in (.39, .52): at(78, x, mix((0, splat(), .7), (0, thud(), .7)), -11, "a glove lands")
at(79, .28, mix((0, kit("pop"), .5), (0, kit("box_note_4"), 1)), -14, "ten"); at(79, .73, mix((0, kit("pop"), .5), (0, kit("box_note_5"), 1)), -13, "eleven"); at(80, .0, many(60, CUT[80] - CUT[79], 1), -13, "everybody runs"); at(80, .0, smp("vocal_kids", 1, 2.3, 1, .3), -19, "screams"); at(80, .0, whoosh(.9), -15, "up over them")
for i in range(6): at(80, .1 + i * .16, smp("light_switch", 0, .12), -19, "a window goes dark")
t_(CUT[80], kit("box_tune_slow", 0, CUT[83] - CUT[80], .1), -16, "eleven dancers"); at(81, 1.0, whoosh(.4), -20, "past them"); t_(CUT[82] + .05, mix((0, kit("box_note_7"), 1), (0, thud(), .4)), -10, "LILY")
# --- the last chase
at(84, .0, steps(int((CUT[85] - CUT[83]) / .24), .24), -13, "they run"); at(84, .1, kit("box_scrape"), -12, "the box slides after them"); at(85, .5, kit("box_scrape", .2), -10, "the box slides after them"); at(86, .0, kit("box_scrape", .1), -8, "round the fountain by itself"); at(86, .93, whoosh(.45), -11, "it jumps"); at(86, 1.36, mix((0, clap(), 1), (0, thud(), .7)), -7, "into her hand"); at(86, 1.5, kit("turn_to_wood", 0, .6), -17, "it holds her")
at(88, .02, whoosh(.35, 100, 1200), -13, "his leg over them"); at(88, .33, mix((0, thud(), 1), (.02, step(), .5)), -6, "his foot comes down"); at(88, .42, crack(0, .6), -11, "he bends"); at(88, .85, crack(.2, .7), -12, "his head tips"); at(89, .0, kit("breath"), -13, "breath"); at(90, .0, steps(5, .13), -14, "Grandma runs"); at(90, .64, clap(), -13, "she has the box"); at(91, .2, kit("turn_to_wood", 0, .7), -16, "it does not come off")
for x in (.0, .4, .74): at(92, x, mix((0, step(.5), 1), (0, kit("box_scrape", 0, .2), .5)), -13, "pull")
at(93, .1, kit("breath"), -15, "his breath over them"); at(94, .05, kit("turn_to_wood"), -9, "her fingers turn to wood"); at(95, .3, kit("turn_to_wood", .4), -15, "more wood")
for i in (0, 1, 2, 3, 4, 6): at(96, .06 + i * .2, kit(f"box_note_{i + 1}", 0, .5), -14, f"tooth {i + 1}")
at(96, 1.3, kit("key_winding", 0, 1.5), -21, "the drum"); at(97, .28, kit("box_note_6"), -9, "a dead click"); at(97, .0, whoosh(.9, 120, 1200), -17, "down to the gap")
for t, i in ((110.47, 1), (111.0, 2), (112.47, 3), (113.03, 4), (115.93, 5)): t_(t, kit(f"box_note_{i}"), -9, f"note {i}")
at(98, .54, mix((0, thud(), 1), (0, crack(0, .4), .8)), -9, "one jerky step"); at(100, .1, smp("small_sweep", 0, .3, .7), -17, "her hand slips"); at(100, .5, smp("small_sweep", 0, .3, .8), -18, "her hand slips"); at(101, .1, clap(), -8, "he grabs her hand"); at(102, .02, mix((0, crack(0, .5), 1), (0, thud(), .7)), -9, "he stoops"); at(103, .1, kit("breath"), -14, "breath"); at(103, .3, step(.5), -17, "they pull"); at(104, .0, steps(int((CUT[105] - CUT[103]) / .22), .22), -11, "they run at him"); at(104, .2, whoosh(1.3, 100, 1000), -14, "he grows"); t_(116.4, kit("box_note_6"), -8, "a dead click, then nothing"); at(106, .04, thud(), -10, "total stop")
at(107, .2, kit("breath", 0, .5), -17, "breath an inch over them"); at(108, .0, mix((0, whoosh(.9, 300, 3000), 1), (0, filt(nz(.9), 900, 5000) * np.linspace(1, 0, int(.9 * SR)), .5)), -11, "between his legs"); at(109, .0, steps(3, .12), -16, "up again"); at(109, .35, kit("crowd_gasp", 0, .5), -24, "they look back")
at(110, .3, crack(0, .9), -11, "bone"); t_(121.5, np.concatenate([kit("key_winding"), kit("key_winding", 0, min(3.7, CUT[114] - 121.5 - len(kit("key_winding")) / SR) if CUT[114] - 121.5 > len(kit("key_winding")) / SR + .3 else .3)]), -10, "his hands turn the key"); at(110, .0, whoosh(1.6, 100, 900), -14, "round his back"); at(112, .1, crack(0, .9), -12, "elbows the wrong way")
for i in range(int((CUT[114] - CUT[109]) / .56)): t_(CUT[109] + .10 + i * .56, kit("clink_1" if i % 2 else "clink_2"), -19, "key click")
at(115, .05, steps(3, .13), -13, "he climbs"); at(115, .48, mix((0, clap(), 1), (0, kit("clink_1"), .7)), -9, "hand on the key"); at(115, .8, kit("box_scrape", 0, .8), -16, "it gives a little"); at(116, .25, kit("key_out_winding_down"), -6, "THE KEY COMES OUT"); t_(CUT[116], kit("box_tune_dying"), -14, "his smile gets slow"); at(117, .0, crack(0, .9), -9, "his head turns right round"); at(118, .1, mix((0, crack(0, .8), 1), (0, whoosh(.6, 100, 1100), .6)), -9, "the face comes down"); at(119, .0, kit("turn_to_wood"), -14, "he creaks"); at(120, .1, step(.4), -19, "she pulls"); at(121, .1, mix((0, kit("clink_1"), .7), (.11, kit("clink_2"), .6), (.2, kit("clink_1"), .4)), -17, "the key shakes"); at(122, .2, kit("breath"), -17, "his breath")
at(124, .1, crack(0, .8), -14, "the neck reaches"); at(125, .1, kit("clink_2"), -19, "the key tips"); at(125, .68, whoosh(.3), -14, "he lets go"); at(126, .12, kit("clink_1"), -6, "CLINK"); at(127, .0, kit("clink_2"), -6, "CLINK"); at(128, .09, kit("splash"), -7, "SPLASH")
at(129, .1, crack(0, .9), -9, "his arms swing round"); at(129, .1, whoosh(1.2, 120, 900), -10, "arms"); at(129, 1.1, crack(.2, .9), -12, "more joints"); at(130, .0, kit("breath"), -14, "breath"); at(130, .4, crack(0, .5), -15, "one finger"); t_(144.03, tick, -7, "TICK"); t_(144.4, kit("turn_to_wood"), -16, "he goes stiff"); at(133, .0, whoosh(1.2, 100, 800), -20, "away round the statue")
at(135, .1, kit("box_note_7"), -18, "warm note"); at(135, .2, kit("turn_to_wood"), -21, "the wood fades")
# --- dawn
at(136, .70, whoosh(.2), -19, "the plate slips"); at(136, .93, kit("clink_1"), -13, "the plate falls")
for i in range(4): at(137, .17 * i, mix((0, kit("pop"), .6), (.36, step(.3), 1)), -15, "a dancer jumps off")
for i in range(4): at(137, .30 + i * .29, kit("pop"), -17, "they grow")
at(138, .5, smp("huge_crowd", 2, 3.6, 1, .4), -20, "happy"); at(139, .1, whoosh(.2), -19, "hat on"); at(139, .3, step(.2), -19, "hat on"); at(140, .05, paper(.4), -15, "a letter"); at(140, .28, clap(), -17, "he has it"); at(141, .3, step(.3), -19, "takes the glove"); at(141, .8, whoosh(.25), -18, "it slips"); at(141, 1.24, mix((0, splat(), 1), (0, thud(), .6)), -11, "the glove drops")
for i in range(4): at(142, .1 + i * .25, kit("pop"), -16, "the boy grows")
at(142, .0, many(18, .5, .6), -21, "a gap opens"); at(142, 1.18, mix((0, step(1), 1), (.09, step(1), .7), (.16, step(1), .4)), -11, "her stick falls"); at(142, .78, steps(5, .19), -15, "Grandma runs"); at(144, .1, smp("loud_children", 30, 31, .8, .3), -28, "far crowd"); at(145, .2, kit("box_note_7"), -19, "warm note")
# --- long ago
t_(CUT[145], kit("box_tune_slow", 0, CUT[148] - CUT[145], .1), -17, "the old song"); at(146, .5, crack(0, .9), -11, "he bends"); at(147, .7, kit("breath"), -13, "breath"); at(148, .02, whoosh(.3), -13, "hands slide apart"); at(148, .70, thud(), -12, "she falls"); at(149, .0, whoosh(.4), -14, "thrown"); at(149, .39, mix((0, thud(), 1), (0, step(), .7), (.02, kit("clink_1"), .4)), -6, "THE BOX HITS THE STONES"); at(149, .96, kit("pop"), -11, "pop"); t_(163.0, kit("box_note_6"), -8, "the tooth breaks off"); at(149, 1.2, kit("clink_1"), -12, "it lands"); at(149, 1.45, kit("clink_2"), -16, "it spins"); at(149, 1.65, kit("clink_1"), -19, "it spins")
at(151, .0, steps(int((CUT[152] - CUT[150]) / .42), .42, .5, .05), -19, "they walk home"); at(151, .2, steps(int((CUT[152] - CUT[150]) / .33), .33, .4, .05), -20, "small steps"); at(152, .1, kit("box_note_7"), -21, "warm note"); at(153, .0, steps(4, .15), -16, "he runs in"); at(153, .62, whoosh(.35), -17, "a jump"); at(153, 1.03, mix((0, step(.4), .6), (0, thud(), 1)), -13, "onto the chair"); at(153, 1.15, kit("box_scrape", 0, .45), -18, "the chair goes in"); at(155, .02, kit("clink_2"), -16, "he lifts it"); at(155, .26, whoosh(.25), -14, "it slips"); at(155, .50, kit("plate_smash"), -5, "THE PLATE BREAKS")
S = np.zeros(N)
for a, x in E: S[a:a + len(x)] += x
a, b = int((CUT[69] + .02) * SR), int((CUT[70] + .54) * SR); g = np.ones(N); g[a:b] = 0; k = 480; g[a - k:a] = np.linspace(1, 0, k); g[b:b + k] = np.linspace(0, 1, k); S *= g # one whole second of nothing (70-71)
exec("\n".join(L1[111:114])) # the song, 15 dB under the voice
def up4(x): # peaks between the samples
    F = np.fft.rfft(x); n = len(x); G = np.zeros(n * 2 + 1, complex); G[:len(F)] = F; return np.fft.irfft(G, n * 4) * 4
def tp(x):
    p = np.zeros(N); w = SR * 10; o = 2400
    for i in range(0, N, w):
        a, b = max(0, i - o), min(N, i + w + o); y = np.abs(up4(x[a:b])); y = y[:(b - a) * 4].reshape(-1, 4).max(1); e_ = min(N, i + w); p[i:e_] = y[i - a:e_ - a]
    return p
def hold(Q, name, lim=10 ** (-1.9 / 20)):
    for _ in range(3):
        pk = np.max([tp(Q[:, c]) for c in range(2)], 0); print(name, "true peak", round(20 * np.log10(pk.max()), 2), "dBTP, samples over", int((pk > lim).sum()))
        if pk.max() <= 10 ** (-1.7 / 20): break
        need = np.minimum(1, lim / np.maximum(pk, 1e-9)); w = 240; pad = np.pad(need, w, constant_values=1); mn = np.minimum.reduce([pad[i:i + N] for i in range(0, 2 * w + 1, 8)]); ker = np.ones(w) / w; gn = np.minimum(np.convolve(np.pad(mn, w, constant_values=1), ker, "same")[w:-w], need); Q = Q * gn[:, None]; print("   held, most", round(20 * np.log10(gn.min()), 2), "dB")
    return Q
exec(L1[117]) # save()
Q = hold(M + (V + S)[:, None], "mix"); Q0 = hold(np.stack([V + S] * 2, 1), "no music")
save("v2_voice_" + LUL + ".wav", V); save("v2_sfx_" + LUL + ".wav", S); save("v2_music_" + LUL + ".wav", M); save("v2_mix_" + LUL + ".wav", Q); save("v2_mix_nomusic_" + LUL + ".wav", Q0)
exec(L1[119]); open(R + "source/v2_cues.txt", "w", encoding="utf-8").write("\n".join(f"{t:7.2f} s {d:4.0f} dB  {n}" for t, d, n in sorted(NOTE))); print(len(NOTE), "sounds")
