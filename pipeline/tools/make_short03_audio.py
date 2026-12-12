"""Cinematic sound design for Short #3 "Never Smash A Snowman", synthesised in code (no downloads, no licences).

Usage: python3 tools/make_short03_audio.py <voice.wav> <beats.json> <out_dir>
Writes <out_dir>/sfx.wav (spot effects), bed.wav (wind / room tone / dread drone) and mix.wav (voice + both, -14 LUFS).
Cue times come from the beat table (voice/short03_beats.json) + the in-beat timings used in web/short03.html.
Harish's rule: proper, relatable effects for everything, but SUBTLE: never louder than the voice.
"""
import sys, json, wave, subprocess
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
rng = np.random.default_rng(3)
VOICE, BEATS_F, OUT = sys.argv[1:4]
BEATS = json.load(open(BEATS_F))['beats']
END = BEATS[-1][1]
DUR = END + 0.05
N = int(SR * DUR)


def B(i, frac=None, s=None):
    """time of beat i (1-based): its start, + frac of its length, or + s seconds."""
    a, b = BEATS[i - 1]
    return a + (frac * (b - a) if frac is not None else 0) + (s or 0)


def BL(i): a, b = BEATS[i - 1]; return b - a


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
    sq = bp(noise(d), 900, 1600) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t)) * 0.35
    return fade((x + sq) * np.sin(np.pi * t / d) ** 0.6, 0.03, 0.1) * g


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


# ---------------------------------------------------------------- beds: outdoor wind, room tone, dread drone
ROOM = {13, 27, 28, 35, 36, 37, 38, 39, 43, 44, 45, 46, 60, 68, 70}
WOODS = set(range(71, 85))
wind = bp(brown(DUR), 120, 1600) * 0.6 + bp(noise(DUR), 900, 3500) * 0.05
wmod = lp(rng.standard_normal(N), 0.4, 1); wmod = 0.55 + 0.45 * (wmod - wmod.min()) / (np.ptp(wmod) + 1e-9)
wind *= wmod
room = lp(brown(DUR), 220) * 0.35 + np.sin(2 * np.pi * 60 * t_axis(DUR)) * 0.004
sel = np.zeros(N)                                    # 1 = outdoors, 0 = in Mia's room (crossfades 80 ms)
for i, (a, b) in enumerate(BEATS, 1):
    sel[int(a * SR):int(b * SR)] = 0 if i in ROOM else 1
sel = np.convolve(sel, np.ones(int(0.08 * SR)) / int(0.08 * SR), mode='same')
bedm = wind * sel * 0.9 + room * (1 - sel)
BED += np.vstack([bedm, np.roll(bedm, 900)])
# dread drone from the night of 3 AM to the rescue, and a warm swell for the army reveal
put(pad([55, 82.4, 116.5], B(69, 1.0) - B(39)), B(39), 0.5, 0, BED)
put(pad([55, 65.4, 98], 6.0), B(75), 0.55, 0, BED)
put(pad([49, 73.4, 110, 146.8], B(84, 1.0) - B(77) + 0.5), B(77), 0.4, 0, BED)

# ---------------------------------------------------------------- spot effects, beat by beat
# hook: swoop down out of the sky onto the turned snowman
put(whoosh(1.3, up=False, lo=120), B(1, s=0.15), 0.8); put(boom(2.4, 55, 24), B(1, s=1.35), 0.45)
put(snow_twist(0.9), B(2, 0.12), 0.8); put(sting(2.4, 196), B(2, 0.3), 0.5)
put(click(), B(3, 0.55), 0.7, -0.3); put(boom(2.0, 48, 22), B(3, 0.56), 0.3)
put(whoosh(0.35), B(4, s=0.7), 0.7); put(smash(), B(4, s=1.0), 0.8)
put(plop(), B(5, s=0.05), 0.6, 0.2); put(plop(), B(5, s=0.3), 0.45, -0.2)
for k in range(6): put(crunch(0.3, 2600, 0.6), B(6, s=0.15 + k * 0.38), 0.5)
put(gust(2.4), B(7), 0.8)
put(snow_twist(1.4), B(8, 0.15), 0.7); put(sting(2.0, 233), B(8, 0.3), 0.35)
put(whoosh(0.3), B(8, s=2.68), 0.6); put(smash(), B(8, s=2.95), 0.75)
put(gust(2.6), B(9), 0.55); put(boom(2.0, 45, 22), B(9, s=0.2), 0.25)
put(riser(0.6, 300, 2000), B(10, s=-0.55), 0.35); put(whoosh(0.5, up=False), B(10), 0.5)
put(whoosh(0.3), B(11, s=0.45), 0.6); put(smash(), B(11, s=0.7), 0.7)
put(sting(2.8, 174.6), B(12, s=0.25), 0.45); put(gust(2.0), B(12, s=0.3), 0.5)
put(whoosh(0.4), B(13, s=-0.2), 0.4)                                # cut into the room
for k in range(4): put(crunch(0.35, 2600, 0.6), B(14, s=0.1 + k * 0.7), 0.45)
for k in range(8): put(pat(), B(15, s=0.2 + k * 0.5), 0.45, 0.15)
put(chime(1046), B(16), 0.6); put(chime(1568, 0.5), B(16, s=0.12), 0.5)
put(pat(), B(17, s=0.3), 0.5); put(pat(), B(17, s=0.9), 0.4)
steps(B(18), B(18, 1.0), 0.4, 0.4, pan=0.3); put(plop(0.6), B(18, s=1.0), 0.4, 0.3)
put(creak(0.9, 140, 110), B(19), 0.55, 0.3); put(sting(2.6, 207.7), B(19, s=0.15), 0.5)
put(boom(2.2, 60, 26), B(20, s=0.12), 0.45)
steps(B(21), B(21, 1.0), 0.3, 0.5); put(scrape(BL(21) * 0.9, 0.15), B(21), 1)
steps(B(22), B(22, 0.5), 0.17, 0.45, pan=-0.3)
put(gust(1.8), B(23), 0.35)
put(whoosh(0.7, lo=180), B(24, s=0.1), 0.7)
put(smash(1.2), B(25, s=0.12), 0.9); put(boom(2.2, 70, 28), B(25, s=0.12), 0.45)
put(plop(0.7), B(26, 0.4), 0.5); put(click(0.4), B(26, 0.41), 0.5)
put(whoosh(0.4), B(27, s=-0.2), 0.4)
for k in range(9): put(click(0.6), B(27, 0.1 + k * 0.08), 0.5, 0.4)
put(lp(noise(BL(27) + BL(28)), 140) * 0.3 * np.linspace(0.2, 1, int(SR * (BL(27) + BL(28)))), B(27), 1)   # heater hum rising
drips(B(28, 0.2), B(28, 1.0), 0.5, 0.35)
put(whoosh(0.4), B(29, s=-0.2), 0.4); put(sting(2.6, 220), B(29, s=0.05), 0.5)
put(riser(1.2, 90, 600), B(30), 0.35)
steps(B(31), B(31, 0.7), 0.42, 0.45, pan=0.4); put(fire(BL(31) + BL(32) + 0.3), B(31), 0.35, 0.3)
put(whoosh(0.5, lo=150), B(32, s=0.1), 0.5); put(fire(1.0, 1.5), B(32, s=0.1), 0.5, 0.2)
put(fire(BL(33) * 0.45), B(33), 0.4, 0.2); put(sizzle(1.4), B(33, 0.45), 0.6)
put(sizzle(1.2, 0.8), B(34), 0.5); put(lp(noise(0.5), 300) * np.exp(-t_axis(0.5) / 0.1), B(34, s=0.05), 0.4)
put(whoosh(0.4), B(35, s=-0.2), 0.4); drips(B(35, 0.1), B(37), 0.28, 0.45)
put(creak(BL(35), 260, 200, 0.6), B(35), 0.4)                       # ice letting go of the glass
for k in range(5): put(crunch(0.18, 1200, 0.5), B(37, s=0.2 + k * 0.42), 0.35, 0.3)   # wet squelch prints
put(drip(0.7, 900), B(38, s=0.3), 0.6); put(boom(1.8, 45, 22), B(38, s=0.2), 0.2)
for k in range(5): put(tick(), B(39, s=k * 0.25), 0.6, -0.2)
put(beep(), B(39, 0.3), 0.35, -0.2); put(beep(), B(39, 0.3, 0.14), 0.35, -0.2)
put(whoosh(0.4), B(40, s=-0.2), 0.35); put(gust(BL(40)), B(40), 0.5); put(creak(0.5, 320, 300, 0.5), B(40, 0.6), 0.5)   # coal on glass
steps(B(41, 0.05), B(41, 1.0), 0.33, 0.35, soft=True)
put(heartbeat(), B(42), 0.6); put(heartbeat(), B(42, s=0.75), 0.6)
put(whoosh(0.4), B(43, s=-0.2), 0.35); put(heartbeat(), B(43), 0.55); put(heartbeat(), B(43, s=0.7), 0.55)
put(sting(3.0, 155.6), B(44, s=0.05), 0.55); put(boom(2.8, 50, 22), B(44, s=0.05), 0.4); put(bones(1.2, 5, 0.6), B(44, 0.5), 0.5)
put(bones(0.9, 8), B(45, s=0.05), 0.7)
put(sizzle(BL(46) + 0.3, 0.6), B(46), 0.55); put(bones(0.3, 3), B(46, s=0.15), 0.6)
put(boom(3.0, 58, 22), B(47, s=0.02), 0.6); put(sting(2.6, 146.8), B(47, s=0.02), 0.45)
put(gust(BL(48)), B(48), 0.5)
for i in range(10): put(snow_twist(0.9, 0.45), B(49, 0.05 + abs(i - 4) * 0.08), 0.5, (i - 4) / 6)
put(whoosh(0.5, up=False), B(50), 0.35); put(riser(BL(50), 80, 400), B(50), 0.25)
put(heartbeat(0.8), B(51), 0.5); put(heartbeat(0.8), B(51, s=0.8), 0.5)
put(whoosh(0.3), B(52, s=0.35), 0.5); put(smash(), B(52, s=0.6), 0.7)
for k in range(8): put(plop(0.5) if k % 3 else click(0.4), B(53, s=0.15 + k * 0.08), 0.5, rng.uniform(-0.3, 0.3))
put(scrape(BL(54) * 0.85, 0.7), B(54), 0.7, 0.3); steps(B(54), B(54, 0.85), 0.45, 0.35, pan=0.3)
put(sting(2.2, 185), B(55), 0.45)
put(boom(2.2, 66, 26), B(56, s=0.05), 0.4)
put(whoosh(0.35), B(57, s=0.12), 0.6); put(smash(1.1), B(57, s=0.35), 0.8)
put(plop(1.2), B(58, s=0.25), 0.7); put(boom(1.6, 60, 30), B(58, s=0.25), 0.25)
for k in range(6): put(click(0.5), B(59, s=0.1 + k * 0.13), 0.4, -0.1)
put(bones(BL(60) * 0.9, 14, 0.8), B(60, s=0.05), 0.55); put(riser(BL(60), 60, 300), B(60), 0.35)
put(sting(2.4, 164.8), B(61, s=0.05), 0.5)
put(clatter(), B(62, 0.6), 0.6)
for k in range(5): put(pat(), B(63, s=0.15 + k * 0.4), 0.5)
put(pat(0.8), B(64, 0.56), 0.55); put(click(0.3), B(64, 0.58), 0.5)
put(snow_twist(1.5, 0.8), B(65, 0.08), 0.6); put(sting(2.2, 207.7), B(65, 0.55), 0.45)
put(glass(1.8), B(66, s=0.12), 0.75); put(boom(2.0, 62, 26), B(66, s=0.12), 0.4); put(gust(1.4), B(66, s=0.12), 0.5)
put(whoosh(0.8, lo=150), B(67, s=0.1), 0.7); put(smash(0.8), B(67, 0.7), 0.5)
put(kettle(BL(68) + 0.15), B(68), 0.5); put(sizzle(BL(68), 0.8), B(68), 0.4)
for i in range(12): put(zap(), B(69, 0.1 + 0.07 * i), 0.4 * (1 - i / 16), rng.uniform(-0.7, 0.7))
put(boom(2.6, 40, 20), B(69, 0.92), 0.4)
put(whoosh(0.5), B(70, s=-0.25), 0.4); put(chime(784, 0.5), B(70, s=0.3), 0.4)
put(gust(BL(71) + BL(72)), B(71), 0.5)
steps(B(73), B(73, 1.0), 0.42, 0.4, pan=-0.15); steps(B(73, s=0.2), B(73, 1.0), 0.42, 0.35, pan=0.15)
steps(B(74), B(74, 0.85), 0.42, 0.4); put(riser(BL(74), 80, 500), B(74), 0.3)
put(boom(3.5, 55, 24), B(75, s=0.05), 0.55); put(chime(523, 0.7), B(75, s=0.1), 0.5)
put(chime(659, 0.7), B(76, s=0.05), 0.5)
put(crunch(0.3, 1500, 1.2), B(77, s=0.25), 0.6); put(crunch(0.3, 1500, 1.0), B(77, s=0.4), 0.5)
put(gust(BL(78) + BL(79)), B(78), 0.35)
put(whoosh(0.6, up=False), B(80), 0.3)
steps(B(82), B(82, 1.0), 0.42, 0.4)
put(snow_twist(0.7, 0.9), B(83, s=0.12), 0.6); put(sting(2.4, 155.6), B(83, s=0.2), 0.55); put(boom(3.0, 58, 22), B(83, s=0.2), 0.5)
put(whoosh(0.25), B(84, s=-0.05), 0.5)


# ---------------------------------------------------------------- mix: subtle under the voice, cut on the last word
def wav_write(p, x):
    x = np.clip(x, -1, 1); y = (x.T * 32767).astype(np.int16)
    with wave.open(p, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())


def lufs(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1])


import os
os.makedirs(OUT, exist_ok=True)
tail = np.minimum(1, (DUR - t_axis(DUR)) / 0.04)
for name, bus, target in (('sfx', SFX, -27.5), ('bed', BED, -36.0)):
    bus *= tail; bus /= np.max(np.abs(bus)) + 1e-9; bus *= 0.5
    wav_write(f'{OUT}/{name}_raw.wav', bus)
    g = 10 ** ((target - lufs(f'{OUT}/{name}_raw.wav')) / 20); bus *= g
    a_ = np.abs(bus); bus[:] = np.sign(bus) * np.where(a_ > 0.35, 0.35 + 0.4 * np.tanh((a_ - 0.35) / 0.4), a_)   # soft peak limiter
    wav_write(f'{OUT}/{name}.wav', bus); print(name, 'gain', round(20 * np.log10(g), 1), 'dB peak', round(float(np.max(np.abs(bus))), 3))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', VOICE, '-i', f'{OUT}/sfx.wav', '-i', f'{OUT}/bed.wav', '-filter_complex',
                '[0:a]aresample=48000,loudnorm=I=-16:TP=-2,aformat=channel_layouts=stereo[v];[v][1:a][2:a]amix=inputs=3:normalize=0,'
                f'atrim=0:{DUR:.3f},loudnorm=I=-14:TP=-1.5,aresample=48000', f'{OUT}/mix.wav'], check=True)
print('mix ->', f'{OUT}/mix.wav', round(lufs(f'{OUT}/mix.wav'), 1), 'LUFS')
