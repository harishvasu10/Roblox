"""(python of Blender) s12_sound.py -> source/s12_voice.wav, s12_sfx.wav, s12_music.wav, s12_mix.wav (48 kHz, 174.3 s), s12_cues_v2.txt
Voice untouched; effects 12-20 dB under it, hits up to 8 dB (booms 5); the horror piano 15 dB under it, never ducked."""
import numpy as np, wave, json, subprocess, os, sys
VN = "" if "crookfinger" in sys.argv else "_water_wuggy"
R = r"SHORT14_FOLDER" + "\\"; KIT = r"HOME_FOLDER\Downloads\roblox_studio_butterfingers\kit\sfx" + "\\"; AW = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\source\sfx" + "\\"; FD = r"HOME_FOLDER\Downloads\roblox_studio_always_wrong\captions_kit\node_modules\@remotion\compositor-win32-x64-msvc"
FS = r"HOME_FOLDER\Downloads\roblox_studio_short10\source\film\sfx" + "\\"; SR = 48000; N = int(SR * 5229 / 30); rng = np.random.default_rng(10); C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); CUT = [c["startFrame"] / 30 for c in C] + [5229 / 30]
def dec(p, ch=1):
    q = os.environ["TEMP"] + "\\s12_dec.wav"; subprocess.run([FD + "\\ffmpeg.exe", "-y", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(SR), "-c:a", "pcm_s16le", q], cwd=FD, check=True); w = wave.open(q); a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32768; w.close(); return a if ch == 1 else a.reshape(-1, ch)
V = np.concatenate([dec(R + f"kit\\water_wuggy\\water_wuggy_{k}.flac") for k in "ABC"] if VN else [dec(R + f"kit\\voice_part{k}of5.flac") for k in range(1, 6)]); print("voice", len(V) / SR); V = np.pad(V, (0, max(0, N - len(V))))[:N]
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
# ---------------- own sounds of this film: water, stone, pipes, breath (nothing rubbery)
def T_(d): return np.arange(int(d * SR)) / SR
def drop(f=900, d=.22): t = T_(d); return norm(np.sin(2 * np.pi * (f * t + f * .9 * t * t / d)) * np.exp(-t * 26) + .12 * filt(nz(d)[:len(t)], 2000, 7000) * np.exp(-t * 120))
def pipe(d=1.3, f=58): t = T_(d); w = 1 + .05 * np.sin(2 * np.pi * 2.1 * t) + .03 * np.sin(2 * np.pi * 5.3 * t); p = 2 * np.pi * np.cumsum(f * w) / SR; return fade(norm(sum(np.sin(p * k + k) / k ** .8 for k in (1, 2, 3, 5, 7)) * np.sin(np.pi * t / d) ** .7 + .25 * filt(nz(d)[:len(t)], 200, 900) * np.sin(np.pi * t / d)), .03, .2)
def gulp(k=1.0): # throat: a low falling water note with two wet clicks. The same every time
    t = T_(.62); f = 150 * np.exp(-t * 5.5) + 46; a = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-((t - .16) / .13) ** 2); b = np.sin(2 * np.pi * np.cumsum(f * .8) / SR) * np.exp(-((t - .36) / .09) ** 2) * .7; o = a + b
    for x, g, fr in ((.05, .30, 520), (.27, .22, 400), (.44, .14, 330)): d = drop(fr, .16); i = int(x * SR); o[i:i + len(d)] += d * g
    o = o + .16 * filt(rng0(len(t)), 90, 700) * np.exp(-((t - .2) / .16) ** 2); return norm(np.interp(np.arange(0, len(o) - 1, k), np.arange(len(o)), o))
def rng0(n): return np.random.default_rng(3).normal(0, 1, n)
def ripple(d=.85, fast=1.0): # the deal sound: drops that climb. The same every time the ring runs
    o = np.zeros(int((d + .3) * SR)); n = 11
    for i in range(n): s = drop(360 * 2 ** (i * 2 / 12 * 1.1), .20); a = int(d * (i / n) ** (1 / fast) * SR); o[a:a + len(s)] += s * (.5 + .5 * i / n)
    q = filt(nz(d + .3)[:len(o)], 500, 2600); t = np.linspace(0, 1, len(o)); return fade(norm(o + .10 * q * np.sin(np.pi * t)), .003, .1)
def slam(deep=1.0, d=.9): # stone on stone; deep > 1 = bigger
    t = T_(d); f = 64 / deep; a = np.sin(2 * np.pi * (f * t + 9 / deep * (1 - np.exp(-t * 22)))) * np.exp(-t * (8 / deep ** .8)); b = filt(nz(d)[:len(t)], 60, 700 / deep ** .4) * np.exp(-t * 16); c = filt(nz(d)[:len(t)], 900, 5000) * np.exp(-t * 60) * .5; return norm(a + .7 * b + c)
def boom(deep): return mix((0, slam(deep, 1.5), 1), (.05, S_("~stone_debris", 0, 1.3, 1 / deep ** .3, .5), .40), (0, S_("~stones_and_rocks", 0, .8, 1 / deep ** .3, .4), .25))
def waves(d): # beach: two slow waves over each other
    n = int(d * SR); L = 8 * SR; p = filt(nz(9), 180, 2600); x = SR; r = np.linspace(0, 1, x); p[:x] *= np.sqrt(r); p[-x:] *= np.sqrt(1 - r); o = np.zeros(n + L + 2 * x)
    for a in range(0, n, L): o[a:a + len(p)] += p
    t = np.arange(n) / SR; return fade(o[:n] * (.35 + .65 * (np.sin(t * 1.25) * .5 + .5) ** 2), .15, .25)
def gulls(d, k=.7):
    o = np.zeros(int(d * SR) + SR)
    for _ in range(max(1, int(d * k))):
        a = rng.uniform(0, max(.1, d - .6));
        for j in range(rng.integers(2, 4)): t = T_(.20); f = rng.uniform(1100, 1500); s = np.sin(2 * np.pi * (f * t - 900 * t * t) + 2.5 * np.sin(2 * np.pi * f * .5 * t)) * np.sin(np.pi * t / .20); i = int((a + j * .24) * SR); o[i:i + len(s)] += s * rng.uniform(.3, .8)
    return o[:int(d * SR)]
def crickets(d): t = T_(d); return fade(np.sin(2 * np.pi * 4200 * t) * (np.sin(2 * np.pi * 27 * t) > 0) * (np.sin(2 * np.pi * 1.7 * t) > .1) * .5 + np.sin(2 * np.pi * 3650 * t) * (np.sin(2 * np.pi * 23 * t + 1) > 0) * (np.sin(2 * np.pi * 1.3 * t + 2) > .2) * .3, .1, .2)
def bell(): t = T_(2.2); return norm(sum(np.sin(2 * np.pi * f * t) * np.exp(-t * q) * g for f, q, g in ((196, 1.3, 1), (392, 1.8, .7), (470, 2.4, .5), (588, 2.8, .4), (784, 3.6, .3), (1176, 6, .15))))
def whistle(d=.45, muf=False): t = T_(d); f = 2350 + 110 * np.sign(np.sin(2 * np.pi * 34 * t)); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * (.65 + .35 * np.sin(2 * np.pi * 34 * t)) + .12 * nz(d)[:len(t)]; s = fade(s, .02, .06); return norm(filt(s, 200, 700) if muf else s)
def claw(): t = T_(.05); return (np.sin(2 * np.pi * 1900 * t) * .6 + filt(nz(.05)[:len(t)], 1500, 7000) * .5) * np.exp(-t * 130)
def pencil(d=.5): t = T_(d); return fade(norm(filt(nz(d)[:len(t)], 1500, 6500) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 6 * t)))), .02, .08)
def brush(d=.8): t = T_(d); return fade(norm(filt(nz(d)[:len(t)], 2500, 9000) * np.abs(np.sin(2 * np.pi * 3.6 * t)) ** 1.5), .02, .05)
def gurgle(d=.9): return mix(*[(x, drop(rng.uniform(140, 420), .18), rng.uniform(.3, 1)) for x in np.sort(rng.uniform(0, d - .2, 16))])
def creak(d=.8, f=230): t = T_(d); r = 18 + 30 * np.sin(np.pi * t / d); p = np.cumsum(r) / SR; k = (p % 1); return fade(norm(filt(np.exp(-k * 9) * np.sin(2 * np.pi * f * (1 + .3 * t / d) * t) , 150, 2600)), .02, .1)
def gallop(d, r=5): return mix(*[(i / r + (.06 if i % 2 else 0), filt(step(.3), 80, 900), .8) for i in range(int(d * r))])
def squeak(d=.8, r=5): return mix(*[(i / r, np.sin(2 * np.pi * (1900 * T_(.08) + 3500 * T_(.08) ** 2)) * np.hanning(len(T_(.08))), .6) for i in range(int(d * r))])
def peanut(d=.8): return mix(*[(x, filt(claw(), 700, 3500), .5 + .5 * np.sin(np.pi * x / d)) for x in np.arange(0, d, .055)])
def sniff(d=.42): t = T_(d); return fade(norm(filt(nz(d)[:len(t)], 500, 3200) * np.sin(np.pi * t / d) ** .6 * (1 + .5 * np.sin(2 * np.pi * 26 * t))), .02, .05)
def low(x, hi): return filt(x, 40, hi)
D_ = lambda n: CUT[n] - CUT[n - 1]
def bed(a, b, x, db, note): t_(CUT[a - 1], x(CUT[b] - CUT[a - 1]), db, f"clips {a}-{b}: {note}")
crowd = lambda a, b, sp=1, f=.35: S_("~huge_crowd", a, b, sp, f); kids = lambda a, b: S_("~laughing_children", a, b, 1, .4)
# ---- air of every place, by the place of each clip
i = 0; P = [c["place"].upper() for c in C]
def kind(p): return "beach" if any(k in p for k in ("BEACH", "SEA", "TABLE", "LIGHTHOUSE")) and "BED" not in p else "street" if any(k in p for k in ("STREET", "TOWN", "PLAYGROUND", "YARD")) else "mouth" if "MOUTH" in p else "night" if "NIGHT" in p or "BED" in p or "DOLL" in p else "in"
while i < 153:
    j = i
    while j + 1 < 153 and kind(P[j + 1]) == kind(P[i]): j += 1
    k = kind(P[i]); a, b = i + 1, j + 1
    if k == "beach":
        if b >= 115 and a <= 129: # Saturday: the gulls stop, cold wind, silence at the tap
            bed(a, 122, waves, -27, "waves"); bed(115, 122, wind, -21, "cold wind"); bed(126, b, waves, -26, "waves")
        else: bed(a, b, waves, -25, "waves"); bed(a, b, gulls, -29, "gulls")
    elif k == "street": bed(a, b, birds, -28, "birds")
    elif k == "mouth": bed(a, b, lambda d: low(wind(d), 260), -19, "deep hollow air")
    elif k == "night": bed(a, b, crickets, -35, "crickets")
    else: bed(a, b, lambda d: low(wind(d), 400), -31, "room")
    i = j + 1
# ---- Sunday
at(1, .0, whoosh(1.1, 120, 1400), -13, "the drone comes down"); pa(1, 1.10, mix((0, slam(1.0), 1), (.02, S_("crowd_gasp"), .35)), -8, "stone slam, gasp", .06); at(1, 1.45, whoosh(.4, 150, 1500), -16, "he leans over"); at(2, .1, S_("breath"), -14, "his breath"); at(2, .5, creak(.6, 120), -18, "teeth"); at(3, .1, whoosh(.5, 100, 1000), -14, "up he goes"); pa(3, D_(3) - .45, gulp(), -8, "THE GULP", .3)
for i in range(5): x = i * D_(4) / 5; pa(4, x + .10, slam(1.0 + i * .22, .5), -11, f"small hit {i + 1}", .06)
at(5, .1, drop(700), -17, "little finger up"); pa(6, .2, slam(1.1), -10, "slam", .1); at(7, .15, ripple(), -10, "THE DEAL SOUND"); at(7, 1.0, whoosh(.5, 100, 1200), -15, "he grows")
at(8, .2, mix((0, S_("splash"), .7), (.1, S_("water_burst", 0, 1.2), 1)), -11, "the wave breaks"); [at(8, 1.0 + i * .12, drop(rng.uniform(500, 1100)), -19, "drips") for i in range(5)]; at(9, .1, mix((0, slam(1.4, .6), 1), (0, S_("splash", 0, .5), .4)), -11, "wet step"); at(9, .8, slam(1.2, .5), -15, "he sits"); at(10, .1, crowd(1, 2), -25, "people")
at(11, .1, whoosh(.5), -21, "doors pass"); [at(12, .2 + i * .42, drop(620 - i * 60), -14, "slow drop") for i in range(3)]; at(13, .02, creak(.6), -15, "the door opens"); pa(14, .55, bell(), -11, "bell, once", .02); at(15, .1, S_("chains_strain", 0, .9, .8), -20, "arms strain"); pa(16, .18, slam(1.1), -7, "SLAM", .1); pa(17, .98, slam(1.1), -10, "slam", .1); at(17, .98, paper(.9), -13, "letters flutter"); at(18, .05, whistle(.35), -17, "whistle"); pa(18, 1.05, slam(1.1, .6), -11, "slam", .1)
pa(19, .16, gulp(), -7, "THE GULP", .16); at(19, .30, whistle(.25, True), -17, "whistle inside"); at(20, .1, S_("~short_wind", 0, .4), -22, "past the photos"); at(21, .1, crowd(3, 4.2), -18, "cheer for Walt"); pa(22, .2, slam(1.25), -7, "SLAM", .1); [at(23, .05 + i * .2, paper(.12), -17, "photo") for i in range(5)]; at(24, .05, creak(1.0), -14, "door creaks"); [at(25, .1 + i * .15, drop(400), -14, "ice cream splat") for i in range(1)]
at(26, .3, S_("~crowd_laugh", 0, 1.0), -28, "far laugh"); at(27, .1, kids(0, .9), -16, "kids laugh"); at(27, .5, thud(), -14, "he falls"); at(28, .05, crowd(1, 2), -17, "the hall cheers"); at(29, .1, gurgle(.8), -19, "bubbles"); at(30, .1, gurgle(.8), -16, "bubbles"); at(31, .05, kids(2, 2.8), -19, "laughing"); at(32, .2, S_("clink_1"), -19, "medal")
at(33, .35, pencil(.5), -14, "pencil"); at(34, .8, pencil(.6), -14, "pencil"); at(36, .1, step(.3), -20, "step")
# ---- night
at(37, .0, brush(.9), -17, "toothbrush"); pa(37, D_(37) - .15, drop(800), -13, "one drop", .02); at(38, .1, pipe(D_(38) + .3), -11, "the pipe groans"); at(39, .1, mix(*[(x, claw(), 1) for x in (0, .12, .36, .48)]), -14, "claw on tiles"); at(40, .05, gurgle(.9), -12, "the drain gurgles"); at(41, .1, pipe(.9, 46), -17, "from the pipe"); at(42, .1, S_("breath", sp=.8), -16, "breath in the pipe"); at(43, .1, whoosh(.5, 120, 900), -19, "the finger swings"); at(43, .7, drop(500), -17, "drip")
at(45, .1, ripple(.7), -17, "a ring in the water"); at(46, .3, drop(1000), -16, "one drop"); [at(47, .08 + sum(.10 * 2 ** q for q in range(g)) * .9 + i * .035, drop(520 * 2 ** (g / 6), .14), -14, f"{2 ** g} drops") for g in range(4) for i in range(2 ** g)]; at(48, .1, gurgle(.6), -17, "down the drain"); at(49, .1, pipe(.8, 52), -17, "pipe"); at(51, .1, drop(700), -18, "drop"); at(52, .05, ripple(), -9, "THE DEAL SOUND"); at(52, .8, S_("~water_bubble", 0, .4), -15, "bubbles pop")
# ---- Monday
at(53, .1, crowd(0, 1.2), -23, "full beach"); at(55, .1, S_("~big_crowd", 0, D_(55), 1, .3), -14, "the beach laughs"); at(56, .15, mix((0, S_("neck_cracks", 0, .5), .5), (.3, thud(), 1)), -12, "coconuts drop"); [at(57, .12 + i * .2, S_("clink_1", sp=.8 + i * .1), -13, "claw on teeth") for i in range(3)]; pa(58, .06, boom(1.0), -5, "BOOM Monday", .04); at(59, .1, ripple(.8), -12, "THE DEAL SOUND"); at(60, .0, crowd(1, 1 + D_(60) + D_(61)), -14, "they carry him"); at(63, .1, step(.2), -20, "jump")
at(64, .1, pencil(.45), -14, "pencil"); t_(CUT[64], low(crowd(4, 5.4), 420), -21, "the party goes far away"); pa(66, .25, drop(420, .3), -13, "shorter", .02); at(67, .05, crowd(2, 3), -20, "crowd")
pa(68, .42, boom(1.3), -5, "BOOM Tuesday", .04); at(68, .75, ripple(.7), -13, "THE DEAL SOUND"); at(69, .1, step(.2), -19, "step"); [at(71, .1 + i * .3, pencil(.08), -19, "twist") for i in range(2)]; at(72, .1, S_("chains_strain", 0, .9, 1.3), -19, "lid strain"); pa(72, D_(72) - .25, S_("~long_pop"), -12, "pop", .05); pa(73, .42, mix((0, boom(1.6), 1), (.1, wind(1.0), .3)), -5, "BOOM Wednesday", .04); at(74, .0, squeak(D_(74), 6), -20, "tiny wheels"); at(75, .0, squeak(D_(75), 6), -19, "tiny wheels"); at(77, .1, S_("star_lights", 0, .7), -22, "a small light"); pa(79, D_(79) - .3, S_("~light_switch", 0, .14), -12, "click, off", .03)
pa(80, .42, mix((0, boom(2.0), 1), (.2, filt(nz(1.2), 2500, 8000) * np.exp(-T_(1.2) * 3), .25)), -5, "BOOM Thursday, sand rain", .04); at(81, .0, gallop(D_(81)), -13, "dog gallop"); at(82, .1, whoosh(.8, 60, 500), -15, "tall"); at(84, .1, S_("breath", sp=.62), -12, "deep breath"); at(85, .1, pipe(.9, 40), -20, "his low hum"); pa(86, .42, mix((0, boom(2.6), 1), (.15, S_("water_burst", 0, 1.4, .8), .5)), -4.5, "BOOM Friday, the sea splashes", .04)
# ---- Friday night
at(88, .1, creak(.9, 170), -18, "door"); at(90, .1, whoosh(.2, 900, 4000), -25, "thin"); pa(93, .5, S_("~light_switch", 0, .14), -10, "switch, then silence", .03); at(94, .3, S_("star_lights", 0, .5), -25, "tiny voice"); [at(96, .1 + i * .55, filt(thud(), 60, 400), -13, "push-ups") for i in range(int(D_(96) / .55))]; [at(97, D_(97) - .7 + i * .26, filt(claw(), 300, 2600), -11, "tiny knock") for i in range(2)]; at(98, .05, creak(.4, 330), -17, "small door"); pa(100, D_(100) * .5, np.sin(2 * np.pi * (1250 * T_(.18) - 1500 * T_(.18) ** 2)) * np.hanning(len(T_(.18))), -17, "plastic floor", .1)
at(101, .3, ripple(.6), -19, "he remembers"); pa(104, .3, low(boom(1.8), 500), -11, "slam, echo", .06); at(105, .1, ripple(.8), -14, "THE DEAL SOUND"); at(106, .1, mix(*[(i * .09, claw(), .8) for i in range(7)]), -14, "sugar cubes fall"); at(106, .8, whoosh(.5, 80, 700), -15, "his mouth comes down"); pa(108, D_(108) * .6, mix((0, drop(300, .3), 1), (.03, S_("splash", 0, .4), .3)), -10, "plop", .02); at(110, .1, ripple(.5), -22, "the ring turns"); pa(111, .3, drop(880, .3), -12, "one light drop", .02); at(113, .1, S_("clink_1"), -21, "medal")
# ---- Saturday
at(114, .1, slam(1.6, .7), -14, "he steps out"); at(115, .1, whoosh(1.0, 50, 420), -12, "the shadow"); at(117, .1, peanut(.8), -14, "the peanut rolls"); at(118, .1, S_("breath", sp=.6), -14, "breath")
t_(CUT[118], np.concatenate([norm(filt(nz(CUT[122] - CUT[118] - .06), 60, 1400)) * np.linspace(.12, 1, int((CUT[122] - CUT[118] - .06) * SR)) ** 1.6]), -10, "the huge arm falls through the air, cut dead before the tap"); at(121, .1, S_("breath", sp=.7), -19, "strain")
pa(123, .08, filt(claw(), 500, 4200), -8, "TAP. everything else silent", .02)
for i in range(3): pa(126, .12 + i * D_(126) / 3.1, mix((0, slam(2.0, .8), .8), (0, S_("water_burst", 0, .9, .8), 1)), -7, "giant water hit", .1)
at(127, .1, S_("~stones_and_rocks", 0, .8), -17, "stones"); at(128, .1, whoosh(.6, 60, 700), -13, "his mouth opens"); pa(129, D_(129) - .5, low(gulp(), 420) + .4 * gulp(), -7, "THE GULP, from inside", .3)
at(130, .1, ripple(.8), -11, "THE DEAL SOUND"); at(131, .1, ripple(1.2, 1.8), -11, "faster and faster"); pa(132, 1.1, filt(thud(), 60, 420), -11, "soft bump", .05); at(133, .1, S_("crowd_gasp"), -20, "gasp outside"); at(134, .1, ripple(.6), -17, "he shrinks"); at(135, .1, gurgle(.7), -18, "his cheeks"); [at(136, .1 + i * .2, step(.8), -14, "shoe on a tooth") for i in range(2)]; at(137, .1, creak(.7, 110), -14, "straining"); at(138, .1, creak(1.5, 90), -11, "the jaw creaks"); at(138, .5, wind(1.3), -20, "wind comes in")
pa(139, .12, mix((0, S_("~long_pop", 0, .4, .8), 1), (.04, S_("splash"), .6)), -6, "POP, splash", .06); at(139, .35, crowd(1, 3.0), -15, "cheer"); at(140, .1, paper(.9), -13, "letters"); at(141, .1, mix((0, filt(nz(.8), 800, 4000) * np.linspace(1, 0, int(.8 * SR)), 1)), -14, "slides over the sand"); at(142, .05, whistle(1.0), -15, "long proud whistle"); at(143, .1, mix(*[(i * .11, filt(claw(), 300, 2500), 1) for i in range(9)]), -14, "the little house shakes"); pa(144, .12, mix((0, S_("~hard_pop", 0, .3), .7), (.02, S_("neck_cracks", 0, .6), .8)), -8, "plastic crack", .05); pa(144, D_(144) - .15, thud(), -13, "the roof lands", .05)
at(145, .05, mix((0, S_("suck_into_book", 0, 1.3), .5), (0, gurgle(1.3), 1)), -10, "he runs out like water"); at(146, .1, peanut(.5), -17, "peanut"); [at(147, .1 + i * .5, sniff(), -9, "giant sniff") for i in range(2)]; pa(148, .10, gulp(1.5), -8, "THE GULP, small", .10); at(150, .05, pencil(.6), -13, "pencil"); at(151, .3, S_("star_lights", 0, 1.0), -22, "the new line")
pa(153, D_(153) - .22, filt(np.sin(2 * np.pi * np.cumsum(170 - 220 * T_(.16)) / SR) * (1 + .7 * np.sin(2 * np.pi * 38 * T_(.16))) * np.hanning(len(T_(.16))), 90, 1200), -15, "tiny dog burp", .08)
S = np.zeros(N)
for a, x in E: S[a:a + len(x)] += x
a, b = int((CUT[122] - .05) * SR), int((CUT[122] + .02) * SR) # just before the tap: silence
S[a:b] *= np.linspace(1, 0, b - a) ** 2
M = dec(r"HOME_FOLDER\Downloads\roblox_studio_butterfingers\kit\horror piano BG music.mp3", 2); print("song", len(M) / SR); reps = int(np.ceil(N / len(M)))
if reps > 1: M = np.concatenate([M] * reps)
M = M[:N]; m = env(M.mean(1)); mr = np.sqrt((m[m > m.max() * .05] ** 2).mean()); M = M * (VR * 10 ** (-15 / 20) / mr); fo = int(1.0 * SR); M[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.2
Q = M + (V + S)[:, None]; pk_ = np.abs(Q).max(); lim = 10 ** (-1 / 20); over = int((np.abs(Q) > lim).any(1).sum()); print("peak", round(20 * np.log10(pk_), 2), "samples over", over)
if over:
    need = np.minimum(1, lim / np.maximum(np.abs(Q).max(1), 1e-9)); w = 240; pad = np.pad(need, w, constant_values=1); mn = np.minimum.reduce([pad[i:i + N] for i in range(0, 2 * w + 1, 8)]); ker = np.ones(w) / w; gn = np.minimum(np.convolve(np.pad(mn, w, constant_values=1), ker, "same")[w:-w], need); Q *= gn[:, None]; print("held, most", round(20 * np.log10(gn.min()), 2), "dB")
def save(n, x): x = np.clip(x, -1, 1); x = np.stack([x, x], 1) if x.ndim == 1 else x; w = wave.open(R + "source/" + n, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).round().astype("<i2").tobytes()); w.close()
save(f"s12_voice_v2{VN}.wav", V); save(f"s12_mix_v2{VN}.wav", Q)
sel = np.repeat(e > e.max() * .1, 4800)[:N]; db = lambda x: round(20 * np.log10(np.sqrt((x[:len(sel)][sel] ** 2).mean()) + 1e-9), 1); print("while the voice speaks: voice", db(V), "effects", db(S), "song", db(M.mean(1)), "length", N / SR)
open(R + "source/s12_cues_v2.txt", "w", encoding="utf-8").write("\n".join(f"{t:7.2f} s {d:5.1f} dB  {n}" for t, d, n in sorted(NOTE))); print(len(NOTE), "sounds")
