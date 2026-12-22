# blender -b --factory-startup --python-exit-code 1 -P sfx.py      -> source/sfx_mix.wav (effects only) and source/voice_sfx.wav (voice + effects)
import numpy as np, json, wave, aud, os
R = r"C:\Users\Admin\Downloads\roblox_studio_sample\source" + "\\"; SR = 48000; CUT = json.load(open(R + "cuts.json")); END = 4073 / 30; N = int(END * SR); rng = np.random.default_rng(7)
T = lambda d: np.arange(int(d * SR)) / SR
def noise(d): return rng.standard_normal(int(d * SR))
def filt(x, lo=0, hi=24000, soft=.25): # band filter in the frequency domain with soft edges
    F = np.fft.rfft(x, len(x) + SR // 4); f = np.fft.rfftfreq(len(x) + SR // 4, 1 / SR); g = np.ones_like(f)
    if lo: g *= 1 / (1 + (lo / np.maximum(f, 1)) ** (2 / soft))
    if hi < 24000: g *= 1 / (1 + (f / hi) ** (2 / soft))
    return np.fft.irfft(F * g)[:len(x)]
def env(d, a=.005, k=6): t = T(d); return np.minimum(1, t / a) * np.exp(-t * k) * np.minimum(1, (d - t) / .01)
def sweep(d, f0, f1, curve=1): t = T(d); u = (t / d) ** curve; return np.sin(2 * np.pi * np.cumsum(f0 * (f1 / f0) ** u) / SR)
def norm(x, p=1): return x / (np.abs(x).max() + 1e-9) * p
def mixl(*parts): # (offset, sound, gain)
    n = max(int(o * SR) + len(s) for o, s, g in parts); o_ = np.zeros(n)
    for o, s, g in parts: i = int(o * SR); o_[i:i + len(s)] += s * g
    return norm(o_)
def room(x, d=.5, k=8, g=.25): h = noise(d) * np.exp(-T(d) * k); h = filt(h, 200, 6000); L = len(x) + len(h); w = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(h, L), L); y = np.zeros(L); y[:len(x)] = x; return norm(y + norm(w) * g)
def boom(d=1.6): return mixl((0, sweep(d, 120, 32, .35) * env(d, .003, 3), 1), (0, filt(noise(.5), 60, 900) * env(.5, .002, 10), .28))
def thud(): return mixl((0, sweep(.35, 160, 50, .5) * env(.35, .002, 12), 1), (0, filt(noise(.12), 200, 2500) * env(.12, .001, 40), .15))
def click(): c = lambda f: filt(noise(.03), f, 9000) * env(.03, .0005, 160); return mixl((0, c(1500), 1), (0, sweep(.03, 2600, 1400) * env(.03, .0005, 150), .6), (.075, c(2500), .55))
def static(d): x = filt(noise(d), 900, 9000); g = np.repeat(rng.uniform(.35, 1, int(d * 45) + 2), SR // 45 + 1)[:len(x)]; t = T(d); return norm(x * g + .15 * np.sign(np.sin(2 * np.pi * 120 * t)) * g) * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .08)
def dissolve(d=.8): x = static(d); t = T(d); return x * np.exp(-t * 2.2)
def pop(f=520): return mixl((0, sweep(.075, f, f * 2.6, .7) * env(.075, .002, 24), 1), (0, filt(noise(.012), 1500, 9000) * env(.012, .0005, 250), .3))
def bloop(f=230, d=.2): return norm(sweep(d, f, f * 2.3, 1.3) * np.sin(np.pi * np.minimum(1, T(d) / d)) ** .6)
def wobble(d=1.0, f=95): t = T(d); x = np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * t / d) * (1 + .12 * np.sin(2 * np.pi * 7 * t))) / SR); return norm((x + .35 * np.sin(2 * x)) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .2))
def hic(f=430): # little voice-like jerk: rising buzz through two mouth shapes, cut dead
    d = .13; t = T(d); ph = np.cumsum(f * (1 + 1.1 * (t / d) ** 1.6)) / SR; s = sum(np.sin(2 * np.pi * ph * k) / k for k in range(1, 12)); v = filt(s, 500, 1100) + .6 * filt(s, 1700, 2900); return room(mixl((0, filt(noise(.035), 900, 6000) * env(.035, .01, 40), .25), (.02, norm(v) * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .012), 1)), .18, 25, .12)
def whoosh(d=.45, lo=300, hi=3800):
    t = T(d); u = t / d; x = noise(d); a = filt(x, lo, lo * 3); b = filt(x, lo * 2, hi); return norm((a * (1 - u) + b * u * .9) * np.sin(np.pi * u) ** 2.2)
def bell(f=1318, d=1.1, k=4.5): t = T(d); return norm(sum(np.sin(2 * np.pi * f * m * t) * np.exp(-t * k * (1 + i * .8)) / (i + 1) for i, m in enumerate((1, 2.01, 3.02, 4.2))) * np.minimum(1, t / .002))
def shimmer(d=.9): return mixl(*[(i * .045, bell(f, .6, 7), .5) for i, f in enumerate((1568, 1976, 2349, 2637, 3136, 3951))])
def crack(): return mixl((0, filt(noise(.05), 2500, 14000) * env(.05, .0005, 80), 1), *[(rng.uniform(.01, .35), filt(noise(.02), 3000, 14000) * env(.02, .0005, 200), rng.uniform(.2, .6)) for _ in range(9)])
def shatter(): return room(mixl((0, boom(.8), .7), (0, filt(noise(.35), 2000, 15000) * env(.35, .001, 12), .8), *[(rng.uniform(.02, 1.1) ** 1.3, bell(rng.uniform(2600, 7500), .22, 22), rng.uniform(.08, .3)) for _ in range(60)]), .5, 9, .15)
def rocks(d=1.4): return mixl((0, boom(1.2), .7), *[(rng.uniform(0, 1) ** 1.2 * d * .8, filt(noise(.14), rng.uniform(90, 300), rng.uniform(700, 2400)) * env(.14, .002, 28), rng.uniform(.3, .9)) for _ in range(26)])
def slide(d=1.0): t = T(d); return norm(filt(noise(d), 70, 700) * (1 + .5 * np.sin(2 * np.pi * 23 * t + 3 * np.sin(9 * t))) * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .1))
def lava(d): t = T(d); x = norm(filt(noise(d), 35, 220)) * .6; out = [(0, x, 1)] + [(rng.uniform(0, max(.1, d - .4)), bloop(rng.uniform(70, 150), rng.uniform(.14, .3)), rng.uniform(.25, .6)) for _ in range(int(d * 5))]; y = mixl(*out)[:int(d * SR)]; t = T(d)[:len(y)]; return y * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .3)
def zap(d=.6): t = T(d); return norm((np.sign(np.sin(2 * np.pi * 95 * t + 5 * np.sin(2 * np.pi * 31 * t))) * .4 + filt(noise(d), 1200, 9000)) * np.repeat(rng.uniform(.2, 1, int(d * 70) + 2), SR // 70 + 1)[:len(t)] * np.minimum(1, t / .005) * np.minimum(1, (d - t) / .06))
def boing(): d = .55; t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(170 + 330 * t / d + 45 * np.sin(2 * np.pi * 17 * t) * np.exp(-t * 4)) / SR) * env(d, .004, 4.5))
def knock(): return mixl((0, sweep(.12, 240, 150) * env(.12, .001, 32), 1), (0, bell(910, .12, 40), .35))
def glasspound(n, gap): return mixl(*[(i * gap + rng.uniform(0, .03), knock(), rng.uniform(.6, 1)) for i in range(n)])
def powerdown(): d = .9; t = T(d); return norm(sum(np.sin(2 * np.pi * np.cumsum(f * np.exp(-t * 2.6)) / SR) for f in (330, 334, 660)) * np.minimum(1, (d - t) / .2))
def eerie(d=2.2): t = T(d); return norm((np.sin(2 * np.pi * 58 * t) + .7 * np.sin(2 * np.pi * 61.5 * t) + .3 * np.sin(2 * np.pi * 174 * t + 2 * np.sin(5 * t))) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .8))
def drop(d=.9): return norm(sweep(d, 1300, 260, 1) * np.minimum(1, T(d) / .04) * np.minimum(1, (d - T(d)) / .15))
def steps(n, gap): return mixl(*[(i * gap, thud(), .8 + .2 * (i % 2)) for i in range(n)])
def tick(): return bell(1900, .06, 60)

# ---- real recordings: Mixkit (Sound Effects Free License) + one MyInstants knock; these replace the code-made versions above
import glob
_c = {}
def smp(key, a=0, b=None, fade=.04, speed=1):
    if key not in _c:
        f = [p for p in glob.glob(R + "sfx\\*") if key in os.path.basename(p) and not p.endswith("json")]; assert len(f) == 1, (key, f); _c[key] = aud.Sound.file(f[0]).rechannel(1).resample(SR, 2).data()[:, 0].astype(float)
    x = _c[key][int(a * SR):int(b * SR) if b else None].copy()
    if speed != 1: x = np.interp(np.arange(0, len(x) - 1, speed), np.arange(len(x)), x)
    n = min(len(x) // 2, int(fade * SR)); x[-n:] *= np.linspace(1, 0, n); m = min(len(x) // 2, 96); x[:m] *= np.linspace(0, 1, m); return norm(x)
code_wobble, code_slide = wobble, slide
k_ = np.abs(smp('window_knock')); on_ = np.nonzero(k_ > .3)[0][0] / SR; print('knock at', on_, len(k_) / SR)
def _knock(i): return smp('window_knock', max(0, on_ - .005), on_ + .16, .06, speed=(1, .94, 1.05)[i % 3])
def fit(x, d): x = x[:int(d * SR)].copy(); n = min(len(x), int(.08 * SR)); x[-n:] *= np.linspace(1, 0, n); return x
def boom(d=1.6): return fit(smp("horror_impact") if d < 1.3 else smp("bomb_drop_impact", 1.85), max(d, 1.3))
def thud(): return smp("impact_of_a_blow", .1, .5)
def click(): return smp("quick_switch_click", 0, .25)
def static(d): x = smp("long_static_noise", .6, 9); return fit(x, d)
def dissolve(d=.8): return mixl((0, fit(smp("static_electric_glitch"), .5), 1), (.05, fit(smp("short_static_noise"), d), .7))
def pop(f=520): return smp("cartoon_bubble_pop", 0, .3, speed=(f / 520) ** .5)
def bloop(f=230, d=.2): return smp("liquid_bubble", 0, .45, speed=(f / 230) ** .5)
def wobble(d=1.0, f=95): return mixl((0, code_wobble(d, f), .55), (0, smp("water_bubble", .05, .3, speed=.7), .8), (d * .45, smp("soap_bubble", .02, .3), .5))
_h = [0]
def hic(f=430): _h[0] += 1; a, b = ((.2, .52), (.84, 1.17))[_h[0] % 2]; return smp("creature_hiccup", a, b, speed=(f / 430) ** .7)
def whoosh(d=.45, lo=300, hi=3800):
    if d <= .5: x = smp("air_woosh", .45, 1.15) if _h[0] % 2 else smp("short_wind_swoosh", .02, .5)
    else: x = smp("speeding_swoosh", .25, 1.7)
    return fit(x, max(d, .4))
def shimmer(d=.9): return smp("magic_wand_sparkle", .04, 1.4)
def crack(): return smp("sweeping_glass", .1, .6)
def shatter(): return mixl((0, smp("glass_break"), 1), (.05, smp("sweeping_glass", .1, 2.6), .5), (0, smp("horror_impact"), .6))
def rocks(d=1.4): return mixl((0, smp("rocks_debris", 0, 2.6, .5), 1), (.1, smp("stone_debris_falling", 2.3, 4.2, .4), .7))
def slide(d=1.0): return fit(mixl((0, smp("heavy_sliding_door", .15, 1.2, speed=.75), 1), (0, code_slide(d), .3)), d)
def lava(d): x = smp("bubbling_volcano_lava", 3, 3 + d, .4); return x
def zap(d=.6): return fit(mixl((0, smp("static_electric_glitch", 0, .6), .8), (.0, smp("electricity_lightning", 1.9, 4), .8)), d)
def boing(): return smp("mk_2894_boing_hit", 0, .8)
def glasspound(n, gap): return fit(mixl(*[(i * gap, _knock(i), .7 + .3 * (i % 2)) for i in range(n)]), n * gap + .2)
def drop(d=.9): return fit(smp("falling_whistle", .55, 2.2), d)
def steps(n, gap): x = smp("impact_of_a_blow", .1, .3); return mixl(*[(i * gap, x, .8 + .2 * (i % 2)) for i in range(n)])
E = []
def at(clip, off, s, db): E.append((CUT[clip - 1] + off, s, db))
# clip, seconds after its cut, sound, loudness (voice peaks near 0)
at(1, 0, whoosh(1.1, 200, 2200), -20); at(2, .0, whoosh(.45), -17); at(2, .47, boom(2), -7); at(2, .5, static(.9), -25); at(5, .05, shimmer(), -20); at(5, .0, thud(), -14)
at(7, .5, click(), -9); at(8, .02, dissolve(1.0), -13); at(9, .1, eerie(1.1), -21); at(11, .15, shimmer(), -18); at(11, .1, pop(), -14); at(12, .05, whoosh(.7), -13); at(12, .3, steps(9, .1), -20); at(12, CUT[12] - CUT[11] - .55, whoosh(.45), -17)
at(13, .5, boom(1), -10); at(15, .3, whoosh(.6, 500, 6000), -18); at(16, .5, pop(700), -14); at(18, .36, hic(), -9); at(19, .12, hic(400), -11); at(19, .6, hic(), -9); at(19, .66, bloop(), -11); at(20, .05, wobble(.7, 150), -19); at(22, .4, bloop(140, .3), -17)
at(23, .1, whoosh(.3), -20); at(24, .1, thud(), -20); at(26, .1, shimmer(), -21); at(27, .1, pop(380), -18); at(28, .25, bloop(320, .15), -19); at(28, 30.755 - CUT[27], pop(620), -6); at(28, 30.77 - CUT[27], shimmer(), -20); at(30, .1, shimmer(), -22); at(33, .15, bell(1760, .5, 9), -18); at(35, .14, pop(), -7); at(35, .17, shimmer(), -17)
at(36, 0, static(.75), -25); at(37, 0, whoosh(.9, 200, 1800), -16); at(37, .4, steps(3, .3), -14); at(38, .55, click(), -12); at(40, .12, bell(880, .7, 6), -19); at(41, .15, whoosh(.3), -14); at(41, .4, thud(), -13); at(42, 0, zap(.1), -24)
at(44, 0, boom(1.4), -11); at(44, .05, bell(1046, 1, 4), -20); at(45, .0, rocks(1.2), -8); at(46, 0, lava(CUT[56] - CUT[45]), -22); at(47, .0, whoosh(.5), -14); at(47, .1, steps(8, .11), -20); at(48, .1, whoosh(.5), -15); at(49, .02, thud(), -12)
at(50, .16, whoosh(.45), -15); at(50, .66, thud(), -13); at(51, .1, drop(.85), -20); at(52, .1, click(), -6); at(52, .6, dissolve(1.0), -11); at(54, .06, hic(), -7); at(55, .05, wobble(.9), -13); at(56, .0, boing(), -10); at(56, .9, thud(), -13); at(56, .9, pop(), -12)
at(57, .05, thud(), -13); [at(58, i * .05, tick(), -22) for i in range(10)]; at(58, .52, boom(1), -11)
at(59, .0, boom(1.2), -12); at(59, .5, powerdown(), -12); at(60, 0, eerie(2.2), -20); at(61, .05, slide(.9), -11); at(61, .85, thud(), -12); at(62, .25, whoosh(.55, 500, 6000), -18); at(63, 0, slide(.42), -12); at(63, .36, thud(), -7); at(64, 0, click(), -6); at(64, .1, dissolve(.5), -14)
at(65, .22, hic(), -8); at(65, .3, bloop(), -13); at(66, .12, hic(), -10); at(66, .78, hic(400), -11); [at(66, .15 + i * .3, bloop(200 + 40 * (i % 3), .18), -19) for i in range(5)]; at(67, .1, whoosh(.9, 200, 1600), -21); at(69, .1, whoosh(1.4, 200, 1800), -20); at(70, .1, steps(10, .17), -18); at(70, 1.5, whoosh(.5), -16)
at(71, .05, thud(), -13); at(72, 0, boom(1), -11); at(73, .4, eerie(1.4), -17); at(75, 0, static(1.5), -28); at(75, 0, boom(2), -11); at(77, 0, thud(), -13); at(77, .2, thud(), -13); at(78, .1, glasspound(5, .17), -14); at(79, .05, glasspound(11, .17), -11); at(81, .1, boom(1.4), -13); at(82, .6, click(), -13); at(82, .1, eerie(2.6), -20)
at(85, .0, static(1.3), -23); at(85, .3, boom(1.6), -11); at(86, 0, boom(1.4), -13); at(88, 0, static(1.15), -26); at(89, .05, bell(1046, .8, 5), -20); at(91, .98, whoosh(.3), -10); at(91, 1.05, thud(), -7); at(92, 0, drop(1.05), -17); at(92, 0, static(1.6), -25)
at(94, .3, hic(330), -4); at(94, .34, wobble(.9, 70), -10); at(94, .32, boom(1), -9); at(95, 0, wobble(.95, 90), -13); at(96, .5, shimmer(), -20); at(97, .05, whoosh(.7, 200, 2000), -18); at(98, .2, zap(.8), -23); at(99, .05, thud(), -12); at(101, .05, click(), -6); at(101, .12, zap(.35), -11)
at(102, 0, zap(1.2), -14); at(102, .34, boom(.9), -10); at(103, 0, zap(.9), -15); at(103, .1, boing(), -15); at(104, .05, shimmer(), -16); at(105, 0, zap(.55), -14); at(105, .55, shatter(), -5); at(106, .05, crack(), -9); at(106, .35, crack(), -10); at(106, .7, crack(), -11); at(107, .05, shatter(), -10); at(107, .6, steps(9, .13), -16)
at(108, .5, hic(), -6); at(108, .56, bloop(), -10); at(109, .0, whoosh(.75), -14); at(110, .0, wobble(.8, 80), -11); at(110, .5, pop(300), -13); at(111, .05, glasspound(5, .16), -12); at(112, .1, wobble(.5, 170), -18); at(114, .2, bell(1318, .8, 5), -20); at(116, .0, whoosh(1.0, 150, 1400), -21)
at(118, .3, thud(), -19); at(120, .55, bell(1568, .7, 6), -20); at(121, .4, wobble(.5, 190), -22); at(122, .12, bell(988, .55, 6), -18)
at(11, .1, smp("vocal_kids_playing", .45, 2.2), -21); at(24, 0, smp("laughing_children_indoors", 7.0, 8.7), -13); at(23, .7, smp("cartoon_giggle", .1, .6), -20); at(43, 0, smp("big_crowd_laughing", .25, 1.6), -9); at(43, .15, smp("mk_424_crowd_laugh", .3, 1.4), -14); at(44, 0, smp("achievement_bell", 0, .9), -19)
at(4, 0, smp("mk_448", 2, 3.2), -26); at(39, 0, smp("mk_448", 8, 9.36), -27); at(57, 0, smp("mk_448", 14, 15.26), -25); at(107, .1, smp("huge_crowd_cheering", .8, 2.7, .3), -13); at(113, 0, smp("huge_crowd_cheering", 3, 5.2, .5), -21)
at(73, .35, smp("suspense_swell", 2.2, 5.2, .6), -17); at(82, 0, smp("terror_transition", 7.2, 9.7, .4), -19); at(60, 0, smp("dark_cinematic_room", 20, 26.5, .6), -24)
mix = np.zeros(N)
for t, s, db in E:
    i = int(t * SR); s = s[:max(0, N - i)]; mix[i:i + len(s)] += s * 10 ** (db / 20)
v = aud.Sound.file(R + "bubble_boy_full_voice_adam_1.35x.mp3").rechannel(1).resample(SR, 2).data()[:, 0]; V = np.zeros(N); V[:min(N, len(v))] = v[:N]; print("voice peak", np.abs(V).max(), "rms", np.sqrt((V ** 2).mean()), "sfx peak", np.abs(mix).max(), "events", len(E))
w = int(.03 * SR); e = np.sqrt(np.convolve(V ** 2, np.ones(w) / w, "same")); g = 1 / (1 + 1.1 * np.minimum(1, e / .12)); sfx = mix * g * np.abs(V).max() # effects step back a little under speech
sfx[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR)); tot = V + sfx; pk = np.abs(tot).max(); tot = np.tanh(tot * 1.0 / max(1, pk / 1.15)) * .97 if pk > .97 else tot
def save(n, x):
    with wave.open(R + n, "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
save("sfx_mix.wav", sfx); save("voice_sfx.wav", tot); print("OK", len(tot) / SR, "peak", np.abs(tot).max(), "sfx/voice rms dB", 20 * np.log10(np.sqrt((sfx ** 2).mean()) / np.sqrt((V ** 2).mean())))
