"""Sound design for Short #5 "The Sky Shakes" (snow-globe world): ElevenLabs SFX (assets/sfx/short05) + code-made kit from Short #4.

Usage: python3 tools/make_short05_audio.py <voice.wav> <out_dir>
Writes <out_dir>/sfx.wav, bed.wav and mix.wav (voice + both, -14 LUFS). Cue times = word times (remotion/src/short05_words.json) and the clip PLAN in web/short05.html.
Rules: effects for everything that happens, never louder than the voice; no screechy stings; cut on the last word.
"""
import sys, json, wave, subprocess, os
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
rng = np.random.default_rng(5)
VOICE, OUT = sys.argv[1:3]
DUR = 141.1
N = int(SR * DUR)

t_axis = lambda d: np.arange(int(SR * d)) / SR
lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
bp = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
noise = lambda d: rng.standard_normal(int(SR * d))


def brown(d):
    x = np.cumsum(noise(d)); x = hp(x, 15); return x / (np.max(np.abs(x)) + 1e-9)


def fade(y, a=0.01, r=0.05):
    n = len(y); t = np.arange(n) / SR
    return y * np.minimum(1, t / max(a, 1e-4)) * np.minimum(1, (n / SR - t) / max(r, 1e-4))


def reverb(x, secs=1.6, wet=0.25, seed=1, bright=5000):
    r = np.random.default_rng(seed); n = int(SR * secs)
    ir = lp(r.standard_normal(n) * np.exp(-np.arange(n) / (SR * secs / 6)), bright); ir /= np.sqrt(np.sum(ir ** 2))
    y = np.concatenate([x, np.zeros(n)]); return y * (1 - wet) + fftconvolve(y, ir)[:len(y)] * wet


SFX = np.zeros((2, N)); BED = np.zeros((2, N))


def put(x, at, gain=1.0, pan=0.0, bus=None):
    bus = SFX if bus is None else bus
    i = int(at * SR)
    if i >= N or i + len(x) <= 0: return
    if i < 0: x = x[-i:]; i = 0
    x = x[:N - i] * gain
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    bus[0, i:i + len(x)] += x * l * 1.41; bus[1, i:i + len(x)] += x * r * 1.41


# ---------------------------------------------------------------- the sound kit
def whoosh(d=0.6, up=True, lo=250):
    t = t_axis(d); x = noise(d); k = t / d if up else 1 - t / d
    y = sum(bp(x, a, b) * (0.35 + np.clip(k * 3 - i, 0, 1)) for i, (a, b) in enumerate([(lo, 700), (700, 1800), (1800, 5000)]))
    return y * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2 * 0.45


def boom(d=2.8, f0=62, f1=26, g=1.0):
    t = t_axis(d); f = f1 + (f0 - f1) * np.exp(-t / 0.3)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.9) + lp(noise(d), 250) * np.exp(-t / 0.1) * 0.7
    return reverb(y, 2.5, 0.3)[:len(y)] * g


def sting(d=2.6, base=220):
    t = t_axis(d); y = np.zeros_like(t)
    for m in (1.0, 1.0595, 1.4983, 2.0, 2.1189):
        f = base * m * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t + m)); y += 2 * ((f * t) % 1) - 1
    y = bp(y, 250, 4500) * (0.8 + 0.2 * np.sin(2 * np.pi * 11 * t)) * np.minimum(1, t / 0.015) * np.exp(-t / 0.9)
    return reverb(y / 5, 2.0, 0.35)[:len(y)]


def riser(d, f0=120, f1=900):
    t = t_axis(d); f = f0 * (f1 / f0) ** (t / d)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 + bp(noise(d), 1200, 6000) * 0.35 * (t / d)
    return y * (t / d) ** 2


def crunch(d=0.22, bright=3500, g=1.0):
    """a boot (or a pat) in packed snow: granular crackle + low squash."""
    t = t_axis(d); grains = (rng.random(len(t)) > 0.985) * rng.uniform(-1, 1, len(t))
    y = bp(fftconvolve(grains, np.exp(-np.arange(90) / 18))[:len(t)], 700, bright) * 2.2
    y += lp(noise(d), 500) * 0.5; y += 0.4 * np.sin(2 * np.pi * 85 * t) * np.exp(-t / 0.03)
    return fade(y * np.exp(-t / (d / 3.5)), 0.004, 0.03) * g


def steps(t0, t1, rate=0.36, g=0.5, soft=False, pan=0.0):
    t = t0
    while t < t1:
        put(crunch(0.2, 1800 if soft else 3800, 0.55 if soft else 1.0), t + rng.uniform(-0.02, 0.02), g * rng.uniform(0.8, 1.1), pan); t += rate


def smash(g=1.0):
    """shovel into a snowman: metal clank + heavy snow burst + debris patter."""
    d = 1.4; t = t_axis(d)
    clank = sum(np.sin(2 * np.pi * f * t) * np.exp(-t / dd) for f, dd in ((410, 0.12), (1130, 0.07), (2470, 0.04))) * 0.35
    burst = bp(noise(d), 300, 6000) * np.exp(-t / 0.09) * 1.3 + lp(noise(d), 400) * np.exp(-t / 0.15)
    thud = np.sin(2 * np.pi * 70 * t * (1 - 0.3 * t)) * np.exp(-t / 0.12) * 1.2
    y = clank + burst + thud
    for k in range(14):
        a = 0.08 + rng.random() * 0.7; c = crunch(0.08, 3000, 0.25); i = int(a * SR); y[i:i + len(c)] += c[:len(y) - i]
    return reverb(y, 1.2, 0.18)[:len(y)] * g


def plop(g=1.0):
    d = 0.18; t = t_axis(d); return (lp(noise(d), 900) * np.exp(-t / 0.02) + 0.6 * np.sin(2 * np.pi * 140 * t) * np.exp(-t / 0.03)) * g


def creak(d=1.2, f0=95, f1=70, g=1.0):
    """slow strained creak (wood / packed snow twisting)."""
    t = t_axis(d); f = f0 + (f1 - f0) * t / d + 6 * np.sin(2 * np.pi * 3 * t)
    pulses = (np.sin(2 * np.pi * np.cumsum(f) / SR) > 0.97).astype(float)
    y = bp(fftconvolve(pulses, np.exp(-np.arange(300) / 40) * np.sin(np.arange(300) * 0.35))[:len(t)], 200, 2500)
    y += bp(noise(d), 300, 1200) * 0.12
    return fade(y * np.sin(np.pi * t / d) ** 0.5, 0.05, 0.1) * 0.6 * g


def snow_twist(d=1.0, g=1.0):
    """a snowman turning on the spot: grinding snow squeak."""
    t = t_axis(d); x = crunch(d, 2500) * 0.6
    return fade((x) * np.sin(np.pi * t / d) ** 0.6, 0.03, 0.1) * g


def click(g=1.0):
    d = 0.06; t = t_axis(d); return (hp(noise(d), 2500) * np.exp(-t / 0.004) * 0.7 + np.sin(2 * np.pi * 2900 * t) * np.exp(-t / 0.006) * 0.3) * g


def tick(g=1.0): return click(0.5 * g)


def beep(f=2200, d=0.1):
    t = t_axis(d); return lp(np.sign(np.sin(2 * np.pi * f * t)) * 0.25, 6000) * np.minimum(1, np.minimum(t / 0.003, (d - t) / 0.003))


def heartbeat(g=1.0):
    def h(f, d):
        t = t_axis(d); return np.sin(2 * np.pi * f * t * (1 - 0.4 * t / d)) * np.exp(-t / 0.07) * np.minimum(1, t / 0.004)
    y = np.zeros(int(SR * 0.6)); a, b = h(55, 0.35), h(48, 0.3) * 0.7; y[:len(a)] += a; i = int(0.18 * SR); y[i:i + len(b)] += b[:len(y) - i]
    return lp(y, 180) * g


def fire(d, g=1.0):
    """torch: crackle + soft roar."""
    t = t_axis(d); pops = (rng.random(len(t)) > 0.9985) * rng.uniform(0.3, 1, len(t))
    y = hp(fftconvolve(pops, np.exp(-np.arange(120) / 15))[:len(t)], 1500) * 1.5 + lp(noise(d), 600) * 0.35 * (0.8 + 0.2 * np.sin(2 * np.pi * 2 * t))
    return fade(y, 0.15, 0.2) * g


def sizzle(d=1.6, g=1.0):
    t = t_axis(d); y = bp(noise(d), 2500, 9000) * (0.6 + 0.4 * rng.random(len(t)) ** 8) * np.exp(-t / (d / 2))
    return fade(y + bp(noise(d), 600, 1800) * 0.2 * np.exp(-t / 0.4), 0.01, 0.3) * g


def drip(g=1.0, f=None):
    d = 0.16; t = t_axis(d); f = f or rng.uniform(900, 1600)
    return np.sin(2 * np.pi * (f + 1400 * np.exp(-t / 0.012)) * t) * np.exp(-t / 0.035) * g * 0.5


def drips(t0, t1, every=0.45, g=0.4):
    t = t0
    while t < t1: put(drip(g * rng.uniform(0.6, 1)), t, 1, rng.uniform(-0.4, 0.4)); t += every * rng.uniform(0.6, 1.4)


def bones(d=0.7, n=6, g=1.0):
    """joint cracks and wet clicks for the creature."""
    y = np.zeros(int(SR * d))
    for k in range(n):
        a = rng.random() * (d - 0.05); c = hp(noise(0.012), 1200) * np.exp(-np.arange(int(SR * 0.012)) / 60)
        i = int(a * SR); y[i:i + len(c)] += c[:len(y) - i] * rng.uniform(0.5, 1)
    return reverb(y + creak(d, 80, 60, 0.5)[:len(y)], 0.9, 0.2)[:len(y)] * g


def glass(d=1.6, g=1.0):
    """window burst: crack + bang + tinkling shards."""
    t = t_axis(d); y = hp(noise(d), 1500) * np.exp(-t / 0.05) * 1.2 + np.sin(2 * np.pi * 80 * t) * np.exp(-t / 0.1)
    for k in range(40):
        a = 0.05 + rng.random() * 1.2; f = rng.uniform(2500, 7000); c = np.sin(2 * np.pi * f * t_axis(0.15)) * np.exp(-t_axis(0.15) / 0.02)
        i = int(a * SR); y[i:i + len(c)] += c[:len(y) - i] * rng.uniform(0.1, 0.35)
    return reverb(y, 1.0, 0.2)[:len(y)] * g


def scrape(d, g=1.0):
    """a shovel blade dragged on ice."""
    t = t_axis(d); grit = (rng.random(len(t)) > 0.97) * rng.uniform(-1, 1, len(t))
    y = bp(noise(d) * 0.4 + fftconvolve(grit, np.exp(-np.arange(40) / 8))[:len(t)], 1800, 6500) * (0.7 + 0.3 * np.sin(2 * np.pi * 2.6 * t))
    y += bp(noise(d), 300, 900) * 0.15
    return fade(y, 0.1, 0.2) * g


def clatter(g=1.0):
    d = 1.0; t = t_axis(d); y = np.zeros_like(t)
    for a, gg in ((0.0, 1.0), (0.16, 0.6), (0.27, 0.35), (0.34, 0.2)):
        i = int(a * SR); tt = np.arange(len(y) - i) / SR
        y[i:] += gg * (sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt / dd) for f, dd in ((520, 0.1), (1390, 0.06), (3100, 0.03))) * 0.4 + hp(rng.standard_normal(len(tt)), 1500) * np.exp(-tt / 0.01))
    return y * g


def kettle(d, g=1.0):
    """'screamed like a kettle': a whistle that rises and wobbles + steam jet + low growl."""
    t = t_axis(d); f = 1150 + 900 * (1 - np.exp(-t / 0.35)) + 60 * np.sin(2 * np.pi * 7 * t)
    wh = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35 + np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR) * 0.1
    steam = bp(noise(d), 2000, 9000) * 0.6
    growl = lp(noise(d), 160) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)) * 0.8
    y = (wh * np.minimum(1, t / 0.25) + steam + growl) * np.minimum(1, (d - t) / 0.3)
    return reverb(y, 1.6, 0.3)[:len(y)] * g


def zap(g=1.0):
    """a light dying: electric pop + buzz cut."""
    d = 0.35; t = t_axis(d)
    y = hp(noise(d), 2000) * np.exp(-t / 0.01) + np.sign(np.sin(2 * np.pi * 120 * t)) * 0.15 * np.exp(-t / 0.08)
    y += np.sin(2 * np.pi * 3800 * t) * np.exp(-t / 0.02) * 0.2
    return y * g


def chime(f=1046, g=1.0):
    d = 2.2; t = t_axis(d)
    y = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / dd) for m, a, dd in ((1, 1, 0.9), (2.01, 0.35, 0.5), (3.0, 0.15, 0.3)))
    return reverb(y * np.minimum(1, t / 0.003), 2.0, 0.35)[:len(y)] * 0.4 * g


def pat(g=1.0): return crunch(0.12, 2200, 0.7) * g


def gust(d=2.2, g=1.0):
    t = t_axis(d); y = bp(noise(d), 300, 1400) * np.sin(np.pi * t / d) ** 2 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.9 * t))
    return y * 0.5 * g


def pad(freqs, d, bright=900):
    t = t_axis(d); y = np.zeros_like(t)
    for f in freqs:
        for k in (-1, 0, 1):
            ff = f * (1 + k * 0.004); ph = rng.uniform(0, 6.28); y += np.sin(2 * np.pi * ff * t + ph) + 0.2 * np.sign(np.sin(2 * np.pi * ff * t + ph))
    return lp(y, bright) * np.minimum(1, np.minimum(t / 1.2, (d - t) / 1.5)) / (len(freqs) * 3)




# ---------------------------------------------------------------- Short #4 sounds (zombies, chalk, rain, storm)
def step(g=1.0, wet=False, soft=False):
    """a shoe on asphalt: heel thump + short scuff; wet adds a small splash."""
    d = 0.2; t = t_axis(d)
    y = lp(noise(d), 260) * np.exp(-t / 0.018) * 1.4 + np.sin(2 * np.pi * 75 * t) * np.exp(-t / 0.025) * 0.6
    y += bp(noise(d), 900, 3200 if not soft else 1800) * np.exp(-t / 0.03) * (0.35 if not soft else 0.18)
    if wet: y += bp(noise(d), 1200, 6000) * np.exp(-np.maximum(t - 0.01, 0) / 0.05) * 0.8 * (t > 0.01)
    return fade(y, 0.002, 0.04) * g


def walk(t0, t1, rate=0.4, g=0.5, wet=False, soft=False, pan=0.0, jit=0.02):
    t = t0
    while t < t1:
        put(step(rng.uniform(0.75, 1.05), wet, soft), t + rng.uniform(-jit, jit), g, pan + rng.uniform(-0.05, 0.05)); t += rate * rng.uniform(0.92, 1.08)


def shuffle(d=0.5, g=1.0):
    """a zombie dragging a foot: low scuff that slides."""
    t = t_axis(d); y = bp(noise(d), 250, 1600) * np.sin(np.pi * t / d) ** 1.5 * (0.8 + 0.2 * np.sin(2 * np.pi * 9 * t))
    return fade(y * 0.7 + lp(noise(d), 180) * np.exp(-t / 0.05) * 0.6, 0.01, 0.05) * g


def groan(d=1.6, f0=90, g=1.0, seed=None):
    """a zombie moan: rough low voice through two vowel formants, pitch sagging and wobbling."""
    r = np.random.default_rng(seed); t = t_axis(d)
    f = f0 * (1.08 - 0.16 * t / d) * (1 + 0.035 * np.sin(2 * np.pi * r.uniform(4, 7) * t) + 0.05 * lp(r.standard_normal(len(t)), 6) * 20)
    ph = np.cumsum(f) / SR; src = 2 * (ph % 1) - 1 + 0.4 * np.sign(np.sin(2 * np.pi * ph * 0.5))
    src = src * (1 + 0.5 * lp(r.standard_normal(len(t)), 40) * 8)           # vocal-fry roughness
    a1, a2 = r.uniform(380, 560), r.uniform(800, 1150)
    y = bp(src, a1 * 0.8, a1 * 1.25) + 0.55 * bp(src, a2 * 0.85, a2 * 1.2) + 0.25 * bp(r.standard_normal(len(t)), 300, 1500)
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.8 * np.minimum(1, t / 0.12)
    return np.tanh(lp(y, 2600) * env * 2.0) * 0.5 * g


def crowd(t0, t1, per_s, g=0.4, lo=0.5, dist=1800, pan=0.8, bus=None, fmin=70, fmax=130):
    """scattered moans (a flock/horde), far ones darker and quieter."""
    n = int((t1 - t0) * per_s)
    for k in range(n):
        at = rng.uniform(t0 - 0.5, t1); d = rng.uniform(1.0, 2.6); near = rng.random()
        x = groan(d, rng.uniform(fmin, fmax), 1.0, int(rng.integers(1 << 30)))
        x = lp(x, dist + 1600 * near)
        put(fade(x, 0.1, 0.3), at, g * (lo + (1 - lo) * near) * rng.uniform(0.6, 1.0), rng.uniform(-pan, pan), bus)


def chalk(d, rate=3.2, g=1.0):
    """chalk on asphalt: gritty strokes, each a short bright rasp."""
    y = np.zeros(int(SR * d)); a = 0.0
    while a < d - 0.06:
        sd = rng.uniform(0.12, 0.26); st = t_axis(sd)
        grit = (rng.random(len(st)) > 0.9) * rng.uniform(-1, 1, len(st))
        s = bp(noise(sd) * 0.5 + fftconvolve(grit, np.exp(-np.arange(30) / 6))[:len(st)], 2200, 7500)
        s *= np.sin(np.pi * st / sd) ** 0.7 * rng.uniform(0.6, 1.0)
        i = int(a * SR); y[i:i + len(s)] += s[:len(y) - i]; a += 1 / rate * rng.uniform(0.75, 1.25)
    return fade(y, 0.01, 0.05) * 0.8 * g


def brush(d, g=1.0):
    """a scrubbing brush, back and forth."""
    t = t_axis(d); y = bp(noise(d), 1300, 5200) * np.abs(np.sin(2 * np.pi * 3.4 * t)) ** 1.4
    return fade(y + lp(noise(d), 500) * 0.15, 0.03, 0.1) * 0.7 * g





def rain(d, heavy=1.0, under_roof=False, seed=7):
    """rain: hiss + fine patter + random larger drops; under a roof the hiss is darker and drips fall nearby."""
    r = np.random.default_rng(seed); t = t_axis(d); n = len(t)
    w = r.standard_normal(n)
    hiss = bp(w, 500, 9000) * 0.45 + lp(w, 900) * 0.25
    drops = (r.random(n) > 1 - 0.0016 * heavy) * r.uniform(0.2, 1.0, n)
    patter = bp(fftconvolve(drops, np.exp(-np.arange(200) / 25))[:n], 1500, 7000) * 1.4
    y = hiss * (0.55 + 0.45 * heavy) + patter * (0.6 + 0.4 * heavy)
    y *= 1 + 0.12 * np.sin(2 * np.pi * 0.13 * t) + 0.08 * np.sin(2 * np.pi * 0.31 * t)
    if under_roof:
        y = lp(y, 1600) * 0.8 + lp(bp(w, 80, 400), 400) * 0.35     # muffled outside + roof drum
    return y


def thunder(d=5.0, g=1.0, crack=True):
    t = t_axis(d); rum = lp(brown(d), 160) * 2.2 * (1 - np.exp(-t / 0.35)) * np.exp(-t / 1.6)
    rum *= 0.7 + 0.3 * lp(rng.standard_normal(len(t)), 3) * 30
    y = rum
    if crack: y = y + hp(noise(d), 900) * np.exp(-t / 0.06) * 0.5 + lp(noise(d), 700) * np.exp(-t / 0.25) * 0.6
    return reverb(y, 3.0, 0.35)[:len(y)] * g


def siren(d, g=1.0):
    """a distant air-raid wail: slow rise and fall, darkened by distance."""
    t = t_axis(d); f = 560 + 300 * (0.5 - 0.5 * np.cos(2 * np.pi * t / 3.6))
    ph = np.cumsum(f) / SR; y = np.sin(2 * np.pi * ph) + 0.35 * np.sin(4 * np.pi * ph) + 0.12 * np.sin(6 * np.pi * ph)
    y = lp(y, 1500) * np.minimum(1, t / 1.5) * np.minimum(1, (d - t) / 2.0)
    return reverb(y, 3.0, 0.55)[:len(y)] * 0.35 * g


def radio(d, g=1.0):
    """an old radio: static + a muffled announcer murmur (no words)."""
    t = t_axis(d); st = bp(noise(d), 900, 4500) * 0.35 * (0.7 + 0.3 * (rng.random(len(t)) > 0.995))
    syl = np.clip(np.sin(2 * np.pi * 4.2 * t + 2 * np.sin(2 * np.pi * 0.7 * t)), 0, 1) ** 1.5
    vo = 2 * ((np.cumsum(120 * (1 + 0.1 * np.sin(2 * np.pi * 0.5 * t))) / SR) % 1) - 1
    vo = (bp(vo, 500, 900) + 0.6 * bp(vo, 1300, 2300)) * syl
    return fade(bp(st + vo * 0.9, 300, 3500), 0.05, 0.2) * g


def chirp(g=1.0):
    """a small bird call: 2-4 quick upward sweeps."""
    y = np.zeros(int(SR * 0.6)); f0 = rng.uniform(2800, 4200); a = 0.0
    for k in range(int(rng.integers(2, 5))):
        d = rng.uniform(0.05, 0.09); t = t_axis(d); f = f0 * (1 + 0.35 * t / d)
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d); i = int(a * SR); y[i:i + len(s)] += s[:len(y) - i]; a += d + rng.uniform(0.03, 0.08)
    return y * 0.25 * g


def crickets(d, g=1.0):
    t = t_axis(d); y = np.zeros_like(t)
    for f, rate, ph in ((4400, 2.1, 0.0), (4700, 1.7, 1.3), (4100, 2.6, 2.2)):
        gate = (np.sin(2 * np.pi * rate * t + ph) > 0.55) * (np.sin(2 * np.pi * 30 * t) > 0)
        y += np.sin(2 * np.pi * f * t) * lp(gate.astype(float), 300)
    return y * 0.06 * g


def thud(g=1.0, f=60):
    d = 0.35; t = t_axis(d)
    return (np.sin(2 * np.pi * f * t * (1 - 0.3 * t)) * np.exp(-t / 0.07) + lp(noise(d), 300) * np.exp(-t / 0.03) * 0.6) * g


def rustle(d=0.4, g=1.0):
    """clothes / grabbing someone: soft cloth swish."""
    t = t_axis(d); return fade(bp(noise(d), 600, 3500) * np.sin(np.pi * t / d) ** 2 * 0.5, 0.01, 0.05) * g


def crinkle(d=0.6, g=1.0):
    """a paper bag."""
    t = t_axis(d); c = (rng.random(len(t)) > 0.996) * rng.uniform(-1, 1, len(t))
    return fade(hp(fftconvolve(c, np.exp(-np.arange(60) / 10))[:len(t)], 1800) * 1.5, 0.01, 0.05) * g


def door(g=1.0):
    y = creak(0.9, 120, 90, 0.8); t = thud(0.5, 90); out = np.zeros(int(SR * 1.3)); out[:len(y)] += y; i = int(1.0 * SR); out[i:i + len(t)] += t[:len(out) - i]
    return out * g


def sub_hit(g=1.0):
    """a soft low impact for the hook and big beats (no screech)."""
    return boom(2.2, 55, 28, 1.0) * g


def wload(path):
    with wave.open(path) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return a.reshape(-1, w.getnchannels()).mean(1), w.getframerate()



# ---------------------------------------------------------------- Short #5 sounds
HERE = os.path.dirname(os.path.abspath(__file__))
EL = os.path.join(HERE, '..', 'assets', 'sfx', 'short05')
PAYOFF = '/mnt/project-files/music/horror/payoff/sfx'
_cache = {}


def ld(name, folder=EL):
    """an ElevenLabs / payoff file as mono 48 kHz float."""
    p = os.path.join(folder, name)
    if p not in _cache:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).astype(np.float64); _cache[p] = x / (np.max(np.abs(x)) + 1e-9)
    return _cache[p].copy()


def cut(x, d, r=0.25):
    """shorten a sound to d seconds with an r-second fade."""
    x = x[:int(SR * d)]; n = len(x); k = min(n, int(SR * r)); x[n - k:] *= np.linspace(1, 0, k); return x


words = json.load(open(os.path.join(HERE, '..', 'remotion', 'src', 'short05_words.json')))


def W(word, after=0.0):
    for e in words:
        if e[0] >= after - 0.05 and e[1].lower().strip('",.?!').startswith(word.lower()): return e[0]
    raise KeyError(word)


PLAN = [0.0, 2.5, 3.8, 7.0, 11.0, 13.4, 18.3, 23.8, 27.0, 30.2, 32.5, 36.0, 41.3, 43.8, 47.7, 53.2, 56.1, 59.9, 62.9, 66.3, 68.5, 70.9, 72.7, 75.8,
        79.1, 83.3, 88.2, 92.6, 95.4, 101.0, 103.8, 108.1, 112.2, 115.3, 118.8, 121.6, 125.1, 128.9, 132.6, 137.9]

def bed(x, t0, t1, g=1.0, a=0.6, r=0.8):
    d = t1 - t0; x = x[:int(SR * d)]
    env = np.minimum(1, np.minimum(t_axis(d)[:len(x)] / a, (d - t_axis(d)[:len(x)]) / r))
    put(x * env, t0, g, 0, BED)


# ---------------------------------------------------------------- beds (BED bus): place + a low horror drone
def winter(d, g=1.0, seed=3):
    """outdoor winter air: soft wind with slow gusts."""
    r = np.random.default_rng(seed); t = t_axis(d)
    y = lp(brown(d), 450) * 0.8 + bp(noise(d), 400, 1600) * 0.12 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t + r.uniform(0, 6)))
    return y * g


def room(d, g=1.0):
    return lp(brown(d), 200) * 0.55 * g


def drone(d, f=55.0, g=1.0):
    return pad([f, f * 1.5, f * 2.01], d, 500) * g


# ---------------------------------------------------------------- beds (BED bus): ElevenLabs winter wind / room tone loops + a low drone
def loop(x, d, xf=1.0):
    """tile a bed recording to d seconds with crossfades."""
    n, k = int(SR * d), int(SR * xf); out = x.copy()
    while len(out) < n:
        r = np.linspace(0, 1, k); out[-k:] = out[-k:] * (1 - r) + x[:k] * r; out = np.concatenate([out, x[k:]])
    return out[:n]


WIND, ROOM = ld('wind_bed.mp3'), ld('room_bed.mp3')
bed(loop(WIND, 23.9), 0.0, 23.8, 1.0, 0.05, 0.3)
bed(loop(ROOM, 20.1), 23.8, 43.8, 0.9, 0.2, 0.3)
bed(loop(WIND, 25.0) * np.linspace(0.9, 1.4, int(SR * 25.0)), 43.8, 68.5, 1.0, 0.3, 0.3)
bed(lp(loop(WIND, 7.4), 1400) * 0.8, 68.5, 75.8, 1.0, 0.2, 0.4)          # up on the glass: thin and cold
bed(lp(loop(ROOM, 16.9), 600) * 1.2, 75.8, 92.6, 1.0, 0.4, 0.3)          # the giant bedroom, heard through glass
bed(lp(loop(WIND, 15.6), 1400) * 0.8, 92.6, 108.1, 1.0, 0.2, 0.3)
bed(lp(loop(ROOM, 17.1), 600) * 1.2, 108.1, 125.1, 1.0, 0.3, 0.3)
bed(loop(ROOM, 12.9) * 0.9, 125.1, 137.9, 1.0, 0.3, 0.3)
bed(loop(WIND, 3.3) * 1.2, 137.9, DUR, 1.0, 0.1, 0.05)
DR = np.zeros(N)
for a, b, f, g in ((0.0, 23.8, 55, 0.5), (23.8, 43.8, 49, 0.35), (41.5, 68.5, 46, 0.7), (68.5, 125.1, 41, 0.85), (125.1, 137.9, 55, 0.35), (137.0, DUR, 41, 1.0)):
    x = drone(b - a + 0.01, f, g); i = int(a * SR); DR[i:i + len(x)] += x[:N - i]
put(DR, 0.0, 0.7, 0.0, BED)

# ---------------------------------------------------------------- spot effects (SFX bus), in film order: all ElevenLabs / payoff recordings
WH, GRAB, IMP = ld('whoosh.mp3'), ld('grab.mp3'), ld('impact.mp3')
HB = cut(ld('05_heartbeat_speeding_up.mp3', PAYOFF), 2.6, 0.6)
for c in PLAN[1:]:                                                       # quick whips on cuts, kept subtle
    put(WH, c - 0.35, 0.2, rng.uniform(-0.3, 0.3))

# clip 1 + 101: the sky shakes, he grabs on
put(IMP, 0.0, 0.3)
put(ld('rumble.mp3'), 1.55, 0.95)
put(cut(ld('glass_crack.mp3'), 2.4), 1.8, 0.35, 0.2)
put(GRAB, W('grab') - 0.05, 0.8)
# clips 2-4: houses tip, the car rolls and flies up into the clouds, snow falls up
put(cut(ld('rumble.mp3'), 3.0), W('houses') - 0.3, 0.55); put(ld('house_creak.mp3'), W('houses') + 0.05, 0.7)
put(ld('car_tip.mp3'), W('roll') - 0.3, 0.85)
put(ld('car_up.mp3'), W('clouds', 8) - 0.6, 0.85)
put(cut(WH, 1.0), W('falls') - 0.2, 0.25)
put(cut(ld('rumble.mp3'), 2.0), W('shake', 12) - 0.1, 0.3)
# clip 5: handles on every wall, Mia walks handle to handle
put(cut(ld('steps_snow.mp3'), 2.8, 0.4), 13.75, 0.45)
for k in range(4): put(GRAB, 13.7 + k * 0.66, 0.5, -0.2)
# clip 6: Dad slips and falls up
put(cut(ld('rumble.mp3'), 3.0), W('hold', 19) - 0.2, 0.45); put(GRAB, W('enough') - 0.1, 0.6)
put(ld('fall_wind.mp3'), W('fell') - 0.3, 0.65); put(WH, W('fell'), 0.3)
# clips 10-12: Mia shakes her globe
put(ld('globe_shake.mp3'), W('shakes', 37) - 0.05, 1.0)
# clips 13-16: the shakes get worse, the biggest one hits
put(cut(ld('rumble.mp3'), 2.4), W('shakes', 44) - 0.15, 0.5)
put(cut(ld('rumble.mp3'), 1.8), W('every', 45.5) - 0.1, 0.35)
put(cut(ld('rumble.mp3'), 1.8), W('twice') - 0.1, 0.4)
put(ld('rumble.mp3'), W('shake', 54) - 0.2, 1.0); put(IMP, W('shake', 54), 0.5); put(cut(ld('glass_crack.mp3'), 2.6), W('shake', 54) + 0.3, 0.4, -0.3)
put(ld('rumble.mp3'), W('shake', 54) + 3.0, 0.75)
put(ld('house_creak.mp3'), W('tilted') - 0.1, 0.75)
put(GRAB, W('grabbed') - 0.05, 0.8)
put(GRAB, W('grabbed', 58.5) - 0.05, 0.8)
# clips 17-19: Mia lets go, he jumps, catches her ankle, both fall into the sky
put(WH, W('let', 62) + 0.05, 0.35)
put(cut(ld('steps_snow.mp3'), 0.6, 0.15), W('jumped') - 0.25, 0.5); put(WH, W('jumped'), 0.45); put(GRAB, W('caught'), 0.8)
put(ld('fall_wind.mp3'), W('both', 64.5) - 0.2, 0.85); put(ld('fall_wind.mp3'), 66.3, 0.8)
put(WH, W('clouds', 67) - 0.2, 0.45)
# clips 20-22: they hit the glass sky
put(ld('glass_hit.mp3'), W('hit', 68.5) - 0.05, 1.0); put(IMP, W('hit', 68.5), 0.45)
put(cut(ld('glass_crack.mp3'), 1.6), W('glass', 71.5) + 0.2, 0.2)
# clips 22-25: the giant bedroom, the shelves of globes, the giant kid shakes our town
put(ld('01_riser_3s_ends_on_hit.mp3', PAYOFF), W('giant', 74.5) - 3.0, 0.3); put(IMP, W('giant', 74.5), 0.35)
put(cut(ld('glass_crack.mp3'), 1.8), W('cracked') + 0.05, 0.35, 0.3)
put(ld('globe_shake.mp3'), W('shaking') - 0.1, 1.0); put(cut(ld('rumble.mp3'), W('stopped', 88) - W('shaking') + 0.05, 0.15), W('shaking') - 0.15, 0.75)
put(cut(ld('07_dark_braam_monster_reveal.mp3', PAYOFF), 2.6, 0.6), W('smiling') + 0.05, 0.3)
# clips 26-31: the eye, Dad, the frost warnings
put(ld('giant_breath.mp3'), W('eye', 89) - 0.2, 0.75); put(IMP, W('eye', 89), 0.35)
put(cut(ld('giant_breath.mp3'), 2.0), W('looking') + 0.2, 0.45)
put(ld('frost_write.mp3'), W('frost') - 0.3, 0.9, 0.2)
put(cut(ld('frost_write.mp3'), 2.4), W('warnings') - 0.1, 0.7, -0.2)
put(ld('giant_breath.mp3'), W('eye', 108) - 0.1, 0.6); put(HB, W('eye', 108) + 0.4, 0.45)
# clips 32/322: Mia breathes on the glass and writes PLEASE STOP
put(ld('breath_glass.mp3'), W('breathed') - 0.05, 0.75)
put(ld('frost_write.mp3'), W('wrote', 115) + 0.1, 1.0)
# clips 33/332: he reads it, smiles wider, puts our world back on the shelf
put(cut(ld('giant_breath.mp3'), 2.2), W('read') - 0.1, 0.45)
put(cut(ld('07_dark_braam_monster_reveal.mp3', PAYOFF), 2.2, 0.6), W('wider') - 0.05, 0.25)
put(WH, W('back', 122) - 0.3, 0.45); put(cut(ld('rumble.mp3'), 1.6), W('back', 122) - 0.2, 0.4)
put(ld('globe_place.mp3'), W('shelf', 123) + 0.1, 1.0)
# clips 34-36: Dad home, Mia picks up her globe, the tiny letters
put(cut(ld('steps_wood.mp3'), 2.4, 0.4), W('came', 126) - 0.2, 0.45)
put(cut(ld('steps_wood.mp3'), 1.0, 0.3), 128.95, 0.35); put(GRAB, W('picked'), 0.45)
put(cut(ld('globe_shake.mp3'), W('stopped', 132) - W('shake', 131) + 0.05, 0.12), W('shake', 131) - 0.05, 0.9)
put(cut(ld('08_broken_music_box_winding_down.mp3', PAYOFF), 4.2, 1.0), 133.0, 0.22)
put(IMP, W('please', 136.5), 0.3)
# clip 37: the sky starts to shake again
put(ld('rumble.mp3'), W('sky', 139) - 0.3, 1.0); put(cut(ld('glass_crack.mp3'), 2.0), W('sky', 139) + 0.3, 0.5, 0.2)


# ---------------------------------------------------------------- mix: under the voice, cut on the last word
def wav_write(p, x):
    x = np.clip(x, -1, 1); y = (x.T * 32767).astype(np.int16)
    with wave.open(p, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())


def lufs(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1])


os.makedirs(OUT, exist_ok=True)
tail = np.minimum(1, (DUR - t_axis(DUR)) / 0.04)
for name, bus, target in (('sfx', SFX, float(os.environ.get('SFX_LUFS', -21.0))), ('bed', BED, float(os.environ.get('BED_LUFS', -31.0)))):
    bus *= tail; bus /= np.max(np.abs(bus)) + 1e-9; bus *= 0.5
    wav_write(f'{OUT}/{name}_raw.wav', bus)
    g = 10 ** ((target - lufs(f'{OUT}/{name}_raw.wav')) / 20); bus *= g
    a_ = np.abs(bus); bus[:] = np.sign(bus) * np.where(a_ > 0.4, 0.4 + 0.4 * np.tanh((a_ - 0.4) / 0.4), a_)
    wav_write(f'{OUT}/{name}.wav', bus); print(name, 'gain', round(20 * np.log10(g), 1), 'dB peak', round(float(np.max(np.abs(bus))), 3))
# keep every effect at least 3 dB under the voice wherever he speaks (smooth duck, 60 ms attack / 350 ms release)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', VOICE, '-af', 'loudnorm=I=-16:TP=-2,aresample=48000', '-ac', '1', f'{OUT}/voice_n.wav'], check=True)
vv, _ = wload(f'{OUT}/voice_n.wav'); vv = np.pad(vv, (0, max(0, N - len(vv))))[:N]
hop = int(SR * 0.05); nb = N // hop
env = lambda x: 20 * np.log10(np.sqrt(np.mean(x[:nb * hop].reshape(nb, hop) ** 2, 1)) + 1e-9)
ev, ef = env(vv), env(SFX.mean(0) + BED.mean(0))
need = np.where(ev > -38, np.minimum(0, ev - 3 - ef), 0)
need = np.minimum(need, np.minimum(np.r_[need[1:], 0], np.r_[0, need[:-1]]))           # look a step ahead/behind
gdb = np.zeros(nb); cur = 0.0
for i in range(nb): cur = need[i] if need[i] < cur else cur + (need[i] - cur) * 0.14; gdb[i] = cur
gain = np.interp(np.arange(N), np.arange(nb) * hop + hop / 2, 10 ** (gdb / 20))
for name, bus in (('sfx', SFX), ('bed', BED)): bus *= gain; wav_write(f'{OUT}/{name}.wav', bus)
print('duck max', round(float(gdb.min()), 1), 'dB')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', VOICE, '-i', f'{OUT}/sfx.wav', '-i', f'{OUT}/bed.wav', '-filter_complex',
                '[0:a]loudnorm=I=-16:TP=-2,aresample=48000,aformat=sample_rates=48000:channel_layouts=stereo,apad=pad_dur=1[v];[v][1:a][2:a]amix=inputs=3:normalize=0,'
                f'atrim=0:{DUR:.3f}', f'{OUT}/premix.wav'], check=True)
g = -14.0 - lufs(f'{OUT}/premix.wav')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{OUT}/premix.wav', '-af',
                f'volume={g:.2f}dB,alimiter=limit=0.84:attack=2:release=60:level=false,aresample=48000', f'{OUT}/mix.wav'], check=True)
print('mix ->', f'{OUT}/mix.wav', round(lufs(f'{OUT}/mix.wav'), 1), 'LUFS')
