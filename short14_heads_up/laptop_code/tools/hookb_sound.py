"""(python of Blender) bf_sound.py -> source/bf_voice.wav, bf_sfx.wav, bf_music.wav, bf_mix.wav (all 48 kHz, 169 s), bf_cues.txt
Voice untouched; effects 12-20 dB under it, hits up to 8 dB under it; the horror piano 15 dB under it, never ducked."""
import numpy as np, wave, json, subprocess, os
R = r"SHORT14_FOLDER" + "\\"; KIT = R + "kit\\sfx\\"; AW = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\source\sfx" + "\\"; FD = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"
SR = 48000; N = int(SR * 30.6); rng = np.random.default_rng(5); C = json.load(open(R + "kit/studio_brief/butterfingers_full_clips.json", encoding="utf-8")); CUT = [c["startFrame"] / 30 for c in C] + [169.0]
def dec(p, ch=1):
    q = os.environ["TEMP"] + "\\bf_dec_hookb.wav"; subprocess.run([FD + "\\ffmpeg.exe", "-y", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(SR), "-c:a", "pcm_s16le", q], cwd=FD, check=True); w = wave.open(q); a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32768; w.close(); return a if ch == 1 else a.reshape(-1, ch)
V = dec(R + "kit\\voice\\voice.flac"); print("voice", len(V) / SR); 
def env(x, w=4800): n = len(x) // w; return np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) if n else np.array([np.sqrt((x ** 2).mean())])
e = env(V); VR = np.sqrt((e[e > e.max() * .1] ** 2).mean()); print("voice level", round(20 * np.log10(VR), 1), "dB")
def norm(x): return x / (env(x, 2400).max() + 1e-9)
def fade(x, a=.004, b=.05): x = x.copy(); i, j = int(a * SR), int(b * SR); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
V = fade(V[:N], .0001, .03); _c = {}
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

def zap(d=.3): t = np.arange(int(d * SR)) / SR; return norm(filt(nz(d)[:len(t)], 1500, 9000) * (np.sign(np.sin(2 * np.pi * 47 * t)) * .5 + .5) * np.exp(-t * 9))
crack = lambda a, b: kit("neck_cracks", a, b)
t_(0, wind(CUT[10] - .1), -27, "night wind"); t_(CUT[10], birds(30.6 - CUT[10]), -27, "birds, day")
at(1, 0, mix((0, kit("breath"), 1), (0, crack(0, .9), .8)), -8, "his breath and a creak, first picture"); t_(0, kit("box_tune_fast", 0, 2.13, .012), -15, "the box plays, cut dead on 'stops'"); t_(0, steps(9, .22), -14, "she runs"); t_(.05, mix(*[(i * .24, thud(), 1) for i in range(8)]), -13, "his long steps behind her"); t_(.2, kit("key_winding", 0, 1.85), -21, "something is being wound up"); t_(2.9, kit("key_winding", 0, 1.3), -21, "something is being wound up")
at(2, .05, crack(0, .3), -12, "his head follows her"); at(2, .40, crack(.3, .6), -12, "his head follows her"); at(2, .78, crack(.1, .4), -13, "his head follows her"); at(2, .05, kit("crowd_gasp"), -17, "they jump away from the box"); at(2, 1.1, whoosh(.5), -15, "round to her front"); at(2, 1.0, mix((0, crack(0, .5), 1), (0, tick, .9), (0, thud(), .7)), -6, "SNAP to her, all else silent")
at(3, .0, many(24, .7, .7), -18, "they fall back all round"); at(3, .1, mix((0, whoosh(.5, 120, 1400), 1), (.05, crack(0, .8), .8)), -9, "down to her past his head"); at(3, .7, kit("teeth_smile"), -12, "his smile opens")
at(4, .0, whoosh(.9), -15, "she shrinks"); at(4, .3, kit("turn_to_wood"), -11, "she turns to wood"); t_(CUT[3] + 1.05, mix((0, kit("pop"), 1), (0, step(), .6)), -7, "she lands on the lid"); t_(CUT[3] + 1.3, kit("box_tune_slow", 0, CUT[6] - CUT[3] - 1.3, .02), -15, "the lid turns"); at(6, .1, kit("breath"), -13, "his breath behind her")
at(7, .0, whoosh(.9, 150, 2200), -12, "between the legs"); at(7, .0, many(14, .9, .7), -19, "feet")
for i in range(4): t_(CUT[6] + .4 * i, crack(.15 * i, .15 * i + .3), -13, "his head turns to the next child")
at(7, .2, kit("crowd_gasp"), -16, "they duck"); at(9, .0, kit("box_tune_fast", 0, .86, .006), -14, "the box goes round"); at(9, 1.12, kit("box_tune_fast", 1.12, 1.72, .02), -14, "and on, one note is missing between")
for x in (.1, .53, 1.05, 1.58): at(9, x, clap(), -15, "hands on the box")
at(10, .22, whoosh(.35), -13, "the box slips"); at(10, .50, mix((0, whoosh(.3, 120, 1500), 1), (.12, crack(0, .6), 1), (.18, thud(), .7)), -7, "his head drops in"); at(10, .85, kit("teeth_smile"), -13, "his smile"); at(10, 1.0, whoosh(.4), -14, "the box comes at us")
at(11, .0, whoosh(.3), -17, "he spins round"); at(11, .34, whoosh(.25), -16, "the mug slips"); at(11, .82, smp("glass_break", 0, .6), -10, "the plate breaks"); at(12, .0, steps(2, .12), -16, "he stumbles"); at(12, .24, whoosh(.6), -13, "the cake slips"); at(12, .88, splat(), -8, "the cake lands"); at(13, .05, whoosh(.4), -15, "the phone falls"); at(13, .46, mix((0, kit("splash"), 1), (0, splat(), .6)), -7, "SPLASH, soup"); at(13, .5, zap(), -13, "sparks")
at(14, .0, smp("huge_crowd", 1, 2.9, 1, .3), -17, "the town cheers"); at(14, .4, kit("clink_1"), -15, "the trophy in his hands"); at(15, .04, whoosh(.2), -14, "it slips")
for x, d in ((.2, -9), (.42, -9), (.62, -10), (.86, -8)): at(15, x, mix((0, kit("clink_1"), .8), (0, thud(), 1), (.06, kit("clink_2"), .5)), d, "down the steps")
at(15, .3, kit("crowd_gasp"), -17, "gasp"); at(16, .0, steps(5, .125), -14, "they run"); at(17, .0, many(20, .6, .6), -21, "the crowd opens"); at(17, .3, kit("box_scrape", 0, .7), -13, "the lid opens by itself"); at(17, .8, mix((0, thud(), 1), (0, kit("clink_2"), .4)), -13, "the lid stops")
at(18, .0, whoosh(.4), -17, "over the edge"); at(18, .1, kit("key_winding", 0, 1.1), -16, "the ring turns by itself"); at(18, .5, kit("box_note_3"), -16, "one soft note"); at(19, .0, smp("loud_children", 3, 4.4, .85, .3), -24, "low crowd"); at(19, .72, steps(3, .1), -14, "the baker steps back")
for i in range(5): at(20, .08 + i * .18, tick, -14, "past the pegs")
at(21, .24, whoosh(.25), -14, "the plate turns over"); at(21, .5, kit("clink_1"), -11, "it lies down"); at(22, .0, mix((0, kit("box_note_7"), 1), (0, thud(), .5)), -8, "LILY"); at(23, .0, whoosh(.35), -15, "up to her face"); at(23, .12, kit("crowd_gasp"), -15, "gasp"); at(23, .15, steps(2, .16), -17, "she steps back"); at(24, .03, whoosh(.2), -14, "she grabs"); at(24, .22, clap(), -11, "hand in hand")
at(25, .1, smp("loud_children", 9, 10.6, .85, .3), -26, "far crowd"); at(25, .5, kit("breath"), -19, "a breath, and the statue comes into view"); at(26, 1.0, paper(.25), -20, "the ice cream slides"); at(27, .10, whoosh(.45), -14, "it falls"); at(27, .66, splat(), -7, "it lands")
S = np.zeros(N)
for a, x in E: S[a:a + len(x)] += x
M = dec(R + "kit\\horror piano BG music.mp3", 2); print("song", len(M) / SR); reps = int(np.ceil(N / len(M)))
if len(M) < SR * 169: M = np.concatenate([M] * 3)[:SR * 169]
m = env(M.mean(1)); m = m[:1690]; M = M[:N]; mr = np.sqrt((m[m > m.max() * .05] ** 2).mean()); M = M * (VR * 10 ** (-15 / 20) / mr); fo = int(.05 * SR); M[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.2
Q = M + (V + S)[:, None]; pk = np.abs(Q).max(); lim = 10 ** (-1 / 20); over = int((np.abs(Q) > lim).any(1).sum()); print("peak", round(20 * np.log10(pk), 2), "samples over", over)
if over: # look-ahead gain only around the few loud samples
    need = np.minimum(1, lim / np.maximum(np.abs(Q).max(1), 1e-9)); w = 240; pad = np.pad(need, w, constant_values=1); mn = np.lib.stride_tricks.sliding_window_view(pad, 2 * w + 1)[::1].min(1) if N < 1e6 else np.minimum.reduce([pad[i:i + N] for i in range(0, 2 * w + 1, 8)]); ker = np.ones(w) / w; gn = np.minimum(np.convolve(np.pad(mn, w, constant_values=1), ker, "same")[w:-w], need); Q *= gn[:, None]; print("held, most", round(20 * np.log10(gn.min()), 2), "dB")
def save(n, x): x = np.clip(x, -1, 1); x = np.stack([x, x], 1) if x.ndim == 1 else x; w = wave.open(R + "source/" + n, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).round().astype("<i2").tobytes()); w.close()
save("hookb_voice.wav", V); save("hookb_sfx.wav", S); save("hookb_music.wav", M); save("hookb_mix.wav", Q)
e = env(V); sel = np.repeat(e > e.max() * .1, 4800)[:N]; db = lambda x: round(20 * np.log10(np.sqrt((x[:len(sel)][sel] ** 2).mean()) + 1e-9), 1); print("under the voice: voice", db(V), "effects", db(S), "song", db(M.mean(1)), "length", N / SR)
open(R + "source/hookb_cues.txt", "w", encoding="utf-8").write("\n".join(f"{t:7.2f} s {d:4.0f} dB  {n}" for t, d, n in sorted(NOTE))); print(len(NOTE), "sounds")
