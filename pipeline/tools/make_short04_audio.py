"""Code-made sound design for Short #4 "The Red Chalk" (zombie story), synthesised in code (no downloads, no licences).

Usage: python3 tools/make_short04_audio.py <voice.wav> <out_dir>
Writes <out_dir>/sfx.wav (spot effects), bed.wav (street air / night / storm / school / dawn) and mix.wav (voice + both, -14 LUFS).
Cue times come from the film's shot table (window.SHOTS / SHOTS2 of web/short04.html, voice clock).
Harish's rules (Short #3): effects for everything that happens, but SUBTLE and never louder than the voice; no screechy stings.
"""
import sys, json, wave, subprocess
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
rng = np.random.default_rng(4)
VOICE, OUT = sys.argv[1:3]
DUR = 139.62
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


# ---------------------------------------------------------------- v4.2 zombie voices: Harish's five picks, remade on ElevenLabs
# (assets/sfx/zombie: 3 short moan, 5 growl, 6 growling = single zombies; 7 horde (far) + 8 group rasp = crowds).
# Harish 2026-12-14: background level only, never loud; a group = three sounds mixed. Level = ZLEVEL env 1..4 (dB under the voice); Harish picked 4 (16 dB under) on 2026-12-14.
import os
ZDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'sfx', 'zombie')
ZB = np.zeros((2, N))
LEVEL_DB = {1: 32.0, 2: 26.0, 3: 21.0, 4: 16.0}[int(os.environ.get('ZLEVEL', '4'))]


def zload(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64); return x / (np.max(np.abs(x)) + 1e-9)


Z = {k: [zload(os.path.join(ZDIR, f'{k}_{v}.mp3')) for v in 'ab'] for k in ('z3_moan', 'z5_growl', 'z6_growling', 'z7_horde', 'z8_rasp')}
SINGLE = ('z3_moan', 'z5_growl', 'z6_growling')


def zone(kind, at, g=1.0, pan=0.0, far=0.0):
    """one zombie voice; far ones darker."""
    x = Z[kind][int(rng.integers(2))]
    if far: x = lp(x, 4200 - 2800 * far) * (1 - 0.45 * far)
    put(fade(x.copy(), 0.02, 0.25), at, g, pan, ZB)


def zgroup(at, g=1.0, far=0.0, spread=0.7):
    """a group = the three single sounds mixed (moan + growl + growling), a little apart in time and space."""
    for k, (kind, dt, pn) in enumerate((('z3_moan', 0.0, -spread), ('z5_growl', 0.22, spread), ('z6_growling', 0.45, 0.0))):
        zone(kind, at + dt + rng.uniform(0, 0.08), g * rng.uniform(0.8, 1.0), pn * rng.uniform(0.6, 1.0), far)


def zhorde(t0, t1, g=1.0, far=0.5, a=0.8, r=0.8):
    """a crowd bed: the horde (7) and the group rasp (8) looped together, crossfaded so it never repeats audibly."""
    d = t1 - t0; L = int(SR * d); out = np.zeros((2, L))
    for kind, pan, gg in (('z7_horde', -0.45, 1.0), ('z8_rasp', 0.45, 0.8)):
        y = np.zeros(L); i = 0; v = int(rng.integers(2)); off = int(rng.integers(0, SR * 8))
        while i < L:
            src = Z[kind][v][off:]; off = 0; v = 1 - v; n = min(len(src), L - i)
            seg = src[:n].copy(); xf = min(int(SR * 1.5), n // 3); seg[:xf] *= np.linspace(0, 1, xf); seg[n - xf:] *= np.linspace(1, 0, xf)
            y[i:i + n] += seg; i += n - xf
        y = lp(y, 5000 - 3000 * far) * gg
        out[0] += y * np.cos((pan + 1) * np.pi / 4) * 1.41; out[1] += y * np.sin((pan + 1) * np.pi / 4) * 1.41
    tt = np.arange(L) / SR; env = np.minimum(1, np.minimum(tt / a, (d - tt) / r))
    i0 = int(t0 * SR); n = min(L, N - i0); ZB[:, i0:i0 + n] += out[:, :n] * env[:n] * g


def zscatter(t0, t1, every=3.5, g=0.7, far=0.4, pan=0.8):
    """single moans/growls/growling here and there over a crowd (never the same one twice in a row)."""
    at = t0 + rng.uniform(0.2, every); last = None
    while at < t1 - 0.5:
        kind = rng.choice([k for k in SINGLE if k != last]); last = kind
        zone(kind, at, g * rng.uniform(0.55, 1.0), rng.uniform(-pan, pan), far * rng.uniform(0.6, 1.0))
        at += every * rng.uniform(0.6, 1.4)


# ---------------------------------------------------------------- v4.2 chalk that follows the hand (Harish F602: "exactly when she draws we should hear it")
# web/short04_chalk_track.json: per frame, every chalk tip near the ground and on screen (probe of web/short04.html sticks).
def chalk_track(path, g=1.0):
    tr = {int(k): v for k, v in json.load(open(path)).items()}
    F = int(DUR * 30) + 2; amp = np.zeros(F); prev = {}
    for f in range(F):
        best = 0.0; cur = {}
        for nm, x, y, z, h, onscr, dist in tr.get(f, []):
            cur[nm] = (x, z)
            if not onscr or nm not in prev: continue
            sp = np.hypot(x - prev[nm][0], z - prev[nm][1]) * 30
            contact = np.clip((0.15 - h) / 0.07, 0, 1)
            best = max(best, contact * np.clip(sp / 0.25, 0, 1) / (1 + dist / 6))
        prev = cur; amp[f] = best
    env = np.interp(np.arange(N) / SR, np.arange(F) / 30, amp); env = lp(env, 25)
    grit = (rng.random(N) > 0.93) * rng.uniform(-1, 1, N)
    tex = bp(noise(DUR)[:N] * 0.45 + fftconvolve(grit, np.exp(-np.arange(30) / 6))[:N], 2200, 7500)
    y = tex * np.clip(env, 0, 1) * 0.9 * g
    SFX[0] += y; SFX[1] += y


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


import os
WORDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', 'short04_words_raw.json')))


def W(word, after=0.0):
    """start time of the first spoken word starting with `word` at or after `after` s."""
    for a, b, w in WORDS:
        if a >= after - 0.05 and w.lower().strip('",.?!').startswith(word.lower()): return a
    raise KeyError(word)


# ---------------------------------------------------------------- beds (BED bus): place + mood
def bed(x, t0, t1, g=1.0, a=0.6, r=0.8):
    d = t1 - t0; x = x[:int(SR * d)]
    env = np.minimum(1, np.minimum(t_axis(d)[:len(x)] / a, (d - t_axis(d)[:len(x)]) / r))
    put(x * env, t0, g, 0, BED)


def air(d, g=1.0):
    """day street air: soft wind + far hum of the ruined city."""
    t = t_axis(d); y = lp(brown(d), 500) * 0.7 * (0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * t)) + bp(noise(d), 300, 1200) * 0.08
    return y * g


DAY, RAIN_IN, FLASH = (0.0, 14.10), (14.10, 18.52), (25.94, 28.56)
NIGHT = (49.92, 67.94); RADIO = (67.94, 69.86); STORM = (69.86, 93.78); ROOF = (93.78, 125.24); DAWN = (125.24, DUR)

bed(air(14.6), 0.0, 14.6, 1.0, 0.05, 0.8)
zhorde(0.0, 14.1, 1.0, 0.35, 0.05, 0.6); zscatter(0.8, 14.0, 2.6, 0.7, 0.3)   # the horde round our loop (Harish's 7+8, singles 3/5/6)
bed(rain(5.2, 0.5, seed=3), 13.9, 19.0, 0.9, 0.5, 1.6)                  # the shower that washes the lines
bed(air(31.6), 18.3, 49.9, 1.0, 0.8, 0.6)
zhorde(18.5, 25.9, 0.7, 0.55); zscatter(18.8, 25.6, 4.0, 0.55, 0.5); zhorde(28.6, 47.8, 0.7, 0.55, 0.5, 0.4); zscatter(29.0, 47.5, 4.2, 0.55, 0.5)   # none in the flashbacks (F819 / the lunch bag)
bed(lp(air(2.8), 300), FLASH[0], FLASH[1], 0.8, 0.3, 0.3)               # flashback: duller, emptier
bed(lp(brown(2.2), 220) * 0.6, 47.8, 50.0, 1.0, 0.2, 0.3)               # kitchen room tone (lunch bag)
bed(air(18.4) * 0.6 + crickets(18.4), NIGHT[0], NIGHT[1] + 0.3, 1.0, 0.4, 0.4)
zhorde(NIGHT[0], NIGHT[1], 0.6, 0.7, 0.6, 0.3)
bed(lp(brown(2.2), 220) * 0.6 + lp(rain(2.2, 0.6, seed=5), 900) * 0.5, RADIO[0], RADIO[1], 1.0, 0.1, 0.2)
bed(rain(24.4, 1.0, seed=8) * np.minimum(1, np.maximum(0, (t_axis(24.4) - 5.6) / 3.0)) + air(24.4) * 0.8, STORM[0], STORM[1] + 0.5, 1.0, 0.3, 0.4)
zhorde(73.0, 93.5, 0.9, 0.45); zscatter(73.5, 93.0, 2.8, 0.6, 0.4)
bed(rain(31.9, 1.0, True, seed=9), ROOF[0], ROOF[1] + 0.4, 1.7, 0.15, 0.4)
zhorde(ROOF[0], 105.0, 0.6, 0.7)
zhorde(105.6, ROOF[1], 1.0, 0.35, 0.3, 0.4); zscatter(108.5, ROOF[1] - 0.5, 2.2, 0.6, 0.35)   # hundreds of them at the circle
bed(air(14.6) * 0.8, DAWN[0], DUR, 1.0, 0.8, 0.05)
for k in range(26): put(chirp(), rng.uniform(DAWN[0] + 0.5, DUR - 0.6), rng.uniform(0.25, 0.55), rng.uniform(-0.7, 0.7), BED)
drips(DAWN[0], DAWN[0] + 6, 0.6, 0.25)

# ---------------------------------------------------------------- spot effects (SFX bus), in film order
# P1 the rule (A0-A9)
put(sub_hit(), 0.0, 0.55)
put(whoosh(2.0, True, 180), 0.05, 0.55)                                    # rocket pull-back
# v4.3 (Harish: zombies make only zombie voices, no other noise): put(step(1.0, soft=True), 2.55, 0.9, 0.1); put(shuffle(0.4), 2.45, 0.5)    # a zombie foot lands at the line
zone('z5_growl', 2.6, 1.0, 0.1)
put(whoosh(0.9, False), 2.94, 0.35)                                        # top-down ring
# v4.3 (Harish: zombies make only zombie voices, no other noise): for k in range(5): put(shuffle(rng.uniform(0.4, 0.6)), 3.95 + k * 0.42, 0.55, -0.2)   # backward track: he shuffles
# v4.3 (Harish: zombies make only zombie voices, no other noise): put(thud(0.6, 70), W('right', 4.0) + 0.15, 0.6)                             # he stops dead
# v4.3 (Harish: zombies make only zombie voices, no other noise): for k in range(4): put(pat(0.8), 5.85 + k * 0.23 + rng.uniform(0, 0.05), 0.6, rng.uniform(-0.4, 0.4))   # palms on the wall
zgroup(5.8, 1.0)
put(whoosh(1.4, True, 200), 6.84, 0.5)                                     # crane glide
chalk_track(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', 'short04_chalk_track.json'), 0.6)   # v4.3: chalk a little quieter   # every drawing hand, frame-synced
walk(11.6, 12.55, 0.42, 0.45)                                              # Dad checks the line
walk(12.6, 14.0, 0.5, 0.35, soft=True, pan=0.2); put(shuffle(0.6), 12.8, 0.4)

# P2 rain, Mia's pictures, Mom (B0-B11)
put(whoosh(1.0, True, 200), 14.1, 0.4)
for k in range(3): walk(15.1 + k * 0.15, 16.6, 0.2, 0.3, pan=-0.6 + 0.6 * k)    # kids sprint for their porches
put(lp(door(1.0), 1800), 16.3, 0.35, -0.5); put(lp(door(1.0), 1500), 16.8, 0.3, 0.5)
put(whoosh(0.8, True), 23.64, 0.25)
walk(26.0, 27.6, 0.48, 0.3, soft=True); put(lp(creak(0.7, 140, 110), 2500), 26.1, 0.4)     # Mom out through the gate

# P3 the red drawings (B12-B24)
walk(31.05, 31.9, 0.4, 0.4)
put(whoosh(0.7, True), 31.9, 0.25)
put(rustle(0.5), 36.7, 0.45); put(chalk(0.3, 6), 37.2, 0.3)                # Jake kneels, rubs the red dust
put(rustle(0.5), 40.65, 0.4); put(brush(1.45), 40.8, 0.6)                  # Dad scrubs
put(rustle(0.4), 42.1, 0.35); walk(43.1, 44.1, 0.45, 0.4)                  # stands, walks back
put(whoosh(1.4, True, 180), 44.14, 0.4)                                    # crane down from the roof
put(lp(rustle(0.5), 2500), 48.1, 0.25)                                    # the lunch bag: one soft paper rustle (Harish F1464: no crackle)

# P4 3 AM (B25-B38)
put(lp(creak(0.8, 110, 90), 2000), 50.0, 0.25)                             # Jake at the window
put(heartbeat(), 52.66, 0.5); put(heartbeat(), 53.5, 0.42); put(heartbeat(), 54.36, 0.34)
# v4.3 (Harish: zombies make only zombie voices, no other noise): walk(52.9, 55.6, 0.62, 0.32, soft=True)                                    # she walks up, calm
zgroup(55.75, 0.9, 0.2)                                                    # the others moan
# v4.3 (Harish: zombies make only zombie voices, no other noise): for k in range(5): put(pat(0.7), 56.7 + k * 0.12, 0.5, rng.uniform(-0.6, 0.6))  # they push the wall
put(rustle(0.6), 57.4, 0.45)                                               # kneels (her chalk: chalk_track)
# v4.3 (Harish: zombies make only zombie voices, no other noise): walk(62.6, 63.9, 0.62, 0.3, soft=True)

# P5 the storm (B39-B57)
put(radio(1.95), 67.94, 0.55)
put(thunder(5.5, 1.0, False), 69.9, 0.75); put(whoosh(1.6, True, 150), 69.86, 0.35)
put(thunder(4.0, 0.7, False), 73.3, 0.5)
put(siren(19.0), 74.58, 0.35)                                                 # the sirens, on until we reach the school
for k in range(22): put(drip(0.8, rng.uniform(700, 1300)), 75.8 + k * 0.07 + rng.uniform(0, 0.06), rng.uniform(0.3, 0.6), rng.uniform(-0.6, 0.6))   # first drops
put(scrape(1.6, 0.4), 77.4, 0.3)                                           # lines melt (a soft wash)
put(rustle(0.5), 79.1, 0.6); walk(79.15, 79.9, 0.3, 0.4, wet=True)         # Dad grabs Mia
put(clatter(0.35), 80.3, 0.5); put(rustle(0.3), 80.2, 0.4)                 # Jake grabs the chalk box
# v4.3 (Harish: zombies make only zombie voices, no other noise): for k in range(9): put(shuffle(rng.uniform(0.35, 0.5)), 81.5 + rng.uniform(0, 1.2), 0.45, rng.uniform(-0.6, 0.6))   # corner group turns
zgroup(81.9, 0.85, 0.3)
put(sub_hit(), 83.38, 0.45); zgroup(83.4, 1.0, 0.0, 0.8)                  # all at once
walk(84.1, 93.6, 0.27, 0.26, wet=True, jit=0.01)                            # the run: Jake
walk(84.2, 93.6, 0.31, 0.2, wet=True, pan=0.15)                            # Dad (carrying Mia)
put(whoosh(0.5, True), 85.2, 0.35); put(whoosh(0.5, True), 86.7, 0.4)       # past arrows, past cars
for k in range(5): put(glass(1.6, 1.0)[:int(SR * 0.4)] * 0.08, 87.8 + k * 0.28, 1.0, 0.4)   # glass underfoot by the stores
for k, (at, pn) in enumerate(((89.1, -0.7), (89.5, 0.6), (89.9, -0.4), (90.3, 0.7), (90.9, -0.6), (91.3, 0.5))):
    zone(SINGLE[k % 3], at, 0.8, pn, 0.2)                                   # arms from every alley
put(whoosh(1.0, False, 150), 90.94, 0.35)                                  # drone straight down
put(thunder(5.0, 1.0, True), 92.05, 0.85)                                  # lightning over the school

# P6 the red circle (B58-B81)
walk(93.8, 96.4, 0.29, 0.45); walk(93.85, 96.4, 0.33, 0.35, pan=0.15)      # dry floor: steps ring out
put(whoosh(1.5, True, 180), 96.54, 0.35)                                   # crane up over the circle
put(riser(3.6, 90, 380), 98.1, 0.12)                                       # a slow lift under "Perfect. No gaps."
walk(100.4, 101.6, 0.5, 0.25)
for k, at in enumerate((105.0, 105.12, 105.2)): put(whoosh(0.35, True), at, 0.3)   # the leap
put(thud(0.8, 60), 105.62, 0.75); put(thud(0.6, 70), 105.72, 0.6); put(step(1.0), 105.7, 0.5)   # they land inside
# v4.3 (Harish: zombies make only zombie voices, no other noise): for k in range(60): put(step(rng.uniform(0.6, 1.0)), 106.0 + rng.uniform(0, 0.78), 0.35, rng.uniform(-0.8, 0.8))   # horde rushes in
zgroup(106.0, 1.0, 0.0, 0.8); zgroup(106.35, 0.8, 0.3, 0.5)              # the rush
zgroup(107.0, 1.0, 0.0, 0.6)                                               # face to face: growling at the line (F3197)
# v4.3 (Harish: zombies make only zombie voices, no other noise): put(thud(1.0, 55), 106.8, 0.6)                                             # ...and stops dead at the line
put(whoosh(1.2, False, 150), 107.28, 0.3)                                  # drone pull-up
# v4.3 (Harish: zombies make only zombie voices, no other noise): for k in range(6): put(shuffle(0.5), 108.2 + k * 0.13, 0.35, rng.uniform(-0.7, 0.7))   # feet at the line
# v4.3 (Harish: zombies make only zombie voices, no other noise): for k in range(9): put(shuffle(rng.uniform(0.4, 0.6)), 109.1 + k * 0.32, 0.3, rng.uniform(-0.5, 0.5))   # the crowd parts
# v4.3 (Harish: zombies make only zombie voices, no other noise): walk(109.3, 114.3, 0.75, 0.42, soft=True)                                  # her slow steps
put(heartbeat(), 114.62, 0.45); put(heartbeat(), 115.45, 0.38); put(heartbeat(), 116.3, 0.3)
put(rustle(0.4), 115.75, 0.45)                                             # Dad's hands on her shoulders
put(rustle(0.6), 119.2, 0.45); put(click(0.4), 120.15, 1.0)                # she kneels, lays the chalk down
put(scrape(1.37, 0.55), 120.86, 1.0); put(tick(0.8), 122.2, 1.0)           # it slides over the line to Mia
put(rustle(0.4), 122.3, 0.3)
# v4.3 (Harish: zombies make only zombie voices, no other noise): walk(123.4, 125.1, 0.75, 0.32, soft=True, wet=True)                        # she walks back into the rain

# P7 the morning (B82-B90)
put(whoosh(1.4, True, 160), 125.24, 0.35)                                  # sunrise drone
put(thud(0.35, 140), 128.8, 0.25); walk(129.3, 130.6, 0.4, 0.4)            # out of the door (no creak: Harish F3869 heard it as a zombie)
put(whoosh(2.2, True, 150), 131.4, 0.3)                                    # rising into the drone
put(whoosh(1.4, False, 150), 133.1, 0.25)                                  # gliding down over the picture
put(chime(784, 0.5), 134.6, 0.35); put(chime(988, 0.5), 136.4, 0.3); put(chime(1175, 0.5), 138.05, 0.3)   # warm ending: soft bells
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
for name, bus, target in (('sfx', SFX, -27.5), ('bed', BED, -36.0), ('zomb', ZB, -16.0 - LEVEL_DB)):
    bus *= tail; bus /= np.max(np.abs(bus)) + 1e-9; bus *= 0.5
    wav_write(f'{OUT}/{name}_raw.wav', bus)
    g = 10 ** ((target - lufs(f'{OUT}/{name}_raw.wav')) / 20); bus *= g
    a_ = np.abs(bus); bus[:] = np.sign(bus) * np.where(a_ > 0.35, 0.35 + 0.4 * np.tanh((a_ - 0.35) / 0.4), a_)   # soft peak limiter
    wav_write(f'{OUT}/{name}.wav', bus); print(name, 'gain', round(20 * np.log10(g), 1), 'dB peak', round(float(np.max(np.abs(bus))), 3))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', VOICE, '-i', f'{OUT}/sfx.wav', '-i', f'{OUT}/bed.wav', '-i', f'{OUT}/zomb.wav', '-filter_complex',
                '[0:a]loudnorm=I=-16:TP=-2,aresample=48000,aformat=sample_rates=48000:channel_layouts=stereo,apad=pad_dur=1[v];[v][1:a][2:a][3:a]amix=inputs=4:normalize=0,'
                f'atrim=0:{DUR:.3f}', f'{OUT}/premix.wav'], check=True)
# static gain to -14 LUFS (a dynamic loudnorm here ducked the last line under the final boom)
g = -14.0 - lufs(f'{OUT}/premix.wav')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{OUT}/premix.wav', '-af',
                f'volume={g:.2f}dB,alimiter=limit=0.84:attack=2:release=60:level=false,aresample=48000', f'{OUT}/mix.wav'], check=True)
print('mix ->', f'{OUT}/mix.wav', round(lufs(f'{OUT}/mix.wav'), 1), 'LUFS')
