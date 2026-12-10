"""Music bed + sound effects for Short #1, synthesised in code (no downloads, no licences needed),
then mixed under the voiceover.

Usage:  python3 tools/make_short01_audio.py <voiceover.wav> <out_dir>
Writes: <out_dir>/music.wav, sfx.wav (stems) and mix.wav (voice + music + sfx, 48 kHz stereo).
Every cue time below matches the shot list in web/short01.html.
"""
import sys, wave
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt, resample_poly

SR = 48000
DUR = 35.2
N = int(SR * DUR)
rng = np.random.default_rng(7)


def t_axis(d):
    return np.arange(int(SR * d)) / SR


def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'band', fs=SR, output='sos'), x)


def env(n, a, d, shape=1.0):
    """attack a seconds, then exponential decay with time constant d."""
    t = np.arange(n) / SR
    e = np.where(t < a, t / max(a, 1e-4), np.exp(-(t - a) / d))
    return e ** shape


def put(bus, x, at, gain=1.0, pan=0.0):
    """add mono x into stereo bus at time `at` (s) with equal-power pan (-1..1)."""
    i = int(at * SR)
    if i >= N:
        return
    x = x[: N - i] * gain
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    bus[0, i:i + len(x)] += x * l * 1.41
    bus[1, i:i + len(x)] += x * r * 1.41


def reverb(x, secs=2.2, wet=0.3, seed=1):
    r = np.random.default_rng(seed)
    n = int(SR * secs)
    ir = r.standard_normal(n) * np.exp(-np.arange(n) / (SR * secs / 6))
    ir = lp(ir, 6000)
    ir /= np.sqrt(np.sum(ir ** 2))
    y = fftconvolve(x, ir)[: len(x)]
    return x * (1 - wet) + y * wet


def noise(d):
    return rng.standard_normal(int(SR * d))


# ------------------------------------------------------------------ instruments
def bell(f0, d=6.0):
    """church bell: inharmonic partials with different decays."""
    t = t_axis(d)
    parts = [(0.5, 1.0, 4.0), (1.0, 0.8, 3.0), (1.19, 0.6, 2.2), (1.56, 0.5, 1.8), (2.0, 0.45, 1.6),
             (2.51, 0.3, 1.1), (2.66, 0.3, 1.0), (3.01, 0.2, 0.8), (4.1, 0.15, 0.5)]
    y = sum(a * np.sin(2 * np.pi * f0 * m * t + m) * np.exp(-t / dd) for m, a, dd in parts)
    y += 0.3 * noise(d) * np.exp(-t / 0.02)                       # strike
    return y / 3


def music_box(f, d=1.8):
    t = t_axis(d)
    y = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / 0.3)
         + 0.2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / 0.08))
    return y * np.exp(-t / 0.7) * np.minimum(1, t / 0.002)


def pad(freqs, d, detune=0.004, bright=1200):
    t = t_axis(d)
    y = np.zeros_like(t)
    for f in freqs:
        for k in (-1, 0, 1):
            ff = f * (1 + k * detune)
            ph = rng.uniform(0, 6.28)
            y += np.sign(np.sin(2 * np.pi * ff * t + ph)) * 0.25 + np.sin(2 * np.pi * ff * t + ph)
    y = lp(y, bright)
    fade = np.minimum(1, np.minimum(t / 0.6, (d - t) / 0.8))
    return y * fade / (len(freqs) * 3)


def boom(d=2.5, f0=70, f1=28):
    t = t_axis(d)
    f = f1 + (f0 - f1) * np.exp(-t / 0.25)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.7)
    y += lp(noise(d), 300) * np.exp(-t / 0.08) * 0.8
    return y


def sting(d=3.0, base=440):
    """dissonant string cluster with tremolo and a hard attack (horror stinger)."""
    t = t_axis(d)
    y = np.zeros_like(t)
    for m in (1.0, 1.0595, 1.1225, 1.4983, 2.0, 2.1189):
        f = base * m * (1 + 0.003 * np.sin(2 * np.pi * 5.5 * t + m))
        y += (2 * ((f * t) % 1) - 1)                              # saw
    y = bp(y, 300, 5000) * (0.75 + 0.25 * np.sin(2 * np.pi * 13 * t))
    y *= np.minimum(1, t / 0.01) * np.exp(-t / 1.1)
    return y / 4


def whoosh(d=0.6, up=True):
    t = t_axis(d)
    x = noise(d)
    k = t / d if up else 1 - t / d
    y = np.zeros_like(x)
    for i, (lo, hi) in enumerate([(200, 600), (600, 1500), (1500, 4000)]):
        w = np.clip(k * 3 - i, 0, 1) if up else np.clip((1 - k) * 3 - i, 0, 1)
        y += bp(x, lo, hi) * (0.4 + w)
    shape = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    return y * shape * 0.5


def glass_ripple(d=1.6):
    """shimmering, watery glass: detuned high sines with wobble + airy noise."""
    t = t_axis(d)
    y = np.zeros_like(t)
    for f in (1318, 1567, 1975, 2637, 3135):
        y += np.sin(2 * np.pi * f * t + 3 * np.sin(2 * np.pi * (7 + f / 900) * t))
    y = y / 5 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    y += bp(noise(d), 2000, 7000) * 0.25 * np.sin(np.pi * np.clip(t / d, 0, 1))
    y += 0.5 * np.sin(2 * np.pi * (90 - 40 * t / d) * t) * np.sin(np.pi * np.clip(t / d, 0, 1))
    return y * 0.6


def thump(d=0.35, f=95, glassy=False):
    t = t_axis(d)
    y = np.sin(2 * np.pi * f * t * (1 - 0.3 * t / d)) * np.exp(-t / 0.06)
    y += lp(noise(d), 900) * np.exp(-t / 0.015) * 0.6
    if glassy:
        y += 0.25 * sum(np.sin(2 * np.pi * g * t) for g in (2210, 3170, 4430)) * np.exp(-t / 0.12)
    return y


def footstep(d=0.25, wood=True):
    t = t_axis(d)
    y = lp(noise(d), 1400 if wood else 3000) * np.exp(-t / 0.03)
    y += 0.6 * np.sin(2 * np.pi * 120 * t) * np.exp(-t / 0.04)
    y += 0.15 * np.sin(2 * np.pi * 340 * t) * np.exp(-t / 0.08)       # creak of the board
    return y


def tick(d=0.05):
    t = t_axis(d)
    return hp(noise(d), 2500) * np.exp(-t / 0.004) * 0.6 + np.sin(2 * np.pi * 3200 * t) * np.exp(-t / 0.006) * 0.3


def beep(f=2100, d=0.09):
    t = t_axis(d)
    y = np.sign(np.sin(2 * np.pi * f * t)) * 0.3
    return lp(y, 6000) * np.minimum(1, np.minimum(t / 0.003, (d - t) / 0.003))


def heartbeat():
    def h(f, d):
        t = t_axis(d)
        return np.sin(2 * np.pi * f * t * (1 - 0.4 * t / d)) * np.exp(-t / 0.07) * np.minimum(1, t / 0.004)
    lub, dub = h(55, 0.35), h(48, 0.3) * 0.7
    y = np.zeros(int(SR * 0.6))
    y[: len(lub)] += lub
    i = int(0.18 * SR); y[i:i + len(dub)] += dub[: len(y) - i]
    return lp(y, 200)


def thunder(d=4.5, crack=True):
    t = t_axis(d)
    brown = np.cumsum(noise(d)); brown = hp(brown, 20); brown /= np.max(np.abs(brown)) + 1e-9
    rumble = lp(brown, 180) * np.exp(-t / 1.4) * np.minimum(1, t / 0.05) * (0.7 + 0.3 * np.sin(2 * np.pi * 1.7 * t))
    y = rumble * 2.2
    if crack:
        c = hp(noise(d), 800) * np.exp(-t / 0.05)
        c2 = hp(noise(d), 500) * np.exp(-np.maximum(t - 0.09, 0) / 0.07) * (t > 0.09)
        y += (c + 0.7 * c2) * 0.8
    return y


def rain(d):
    x = noise(d)
    y = bp(x, 900, 9000) * 0.25 + lp(x, 500) * 0.15
    drops = (rng.random(len(x)) > 0.9993) * rng.uniform(0.3, 1, len(x))
    y += fftconvolve(drops, np.exp(-np.arange(400) / 60) * np.sin(np.arange(400) * 0.6))[: len(x)] * 0.3
    return y


def crack(d=0.12):
    """bone crack for the head jerk: a few sharp clicks."""
    y = np.zeros(int(SR * d))
    for at in (0.0, 0.018, 0.041, 0.06):
        c = hp(noise(0.012), 1500) * np.exp(-np.arange(int(SR * 0.012)) / 70)
        i = int(at * SR); y[i:i + len(c)] += c[: len(y) - i]
    return y


def riser(d, f0=200, f1=1400):
    t = t_axis(d)
    f = f0 * (f1 / f0) ** (t / d)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3 + bp(noise(d), 1500, 6000) * 0.4 * (t / d)
    return y * (t / d) ** 2


# ------------------------------------------------------------------ build stems
def build():
    music = np.zeros((2, N)); sfx = np.zeros((2, N))
    T = np.arange(N) / SR

    # dark drone bed (A minor), drops out at the clock (13.42) and during the held breath (16-18)
    drone = (np.sin(2 * np.pi * 55 * T) + 0.6 * np.sin(2 * np.pi * 55.4 * T) + 0.4 * np.sin(2 * np.pi * 82.4 * T)
             + 0.25 * np.sin(2 * np.pi * 110.3 * T + np.sin(2 * np.pi * 0.2 * T)))
    drone += lp(noise(DUR), 400) * 0.35 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * T))
    lvl = np.interp(T, [0, 0.3, 13.3, 13.5, 16.0, 18.0, 18.4, 29.8, 30.2, 31.4, 31.6, 34.5, 34.56, DUR],
                         [0.5, 0.75, 0.75, 0.25, 0.2, 0.12, 0.85, 0.95, 0.15, 0.15, 0.8, 1.0, 0.0, 0.0])
    music += np.stack([drone * lvl, np.roll(drone, 300) * lvl]) * 0.18

    # minor pad chords through the story
    for at, d, ch in [(0.0, 2.6, [220, 261.6, 329.6]), (2.4, 5.2, [207.6, 246.9, 311.1]), (7.5, 2.3, [174.6, 220, 261.6]),
                      (18.0, 3.8, [196, 233.1, 293.7]), (21.75, 4.0, [185, 220, 277.2]), (25.4, 4.5, [174.6, 207.6, 261.6]),
                      (31.45, 3.1, [220, 261.6, 311.1])]:
        p = pad(ch, d)
        put(music, p, at, 0.22, -0.2); put(music, np.roll(p, 500), at, 0.22, 0.2)
    # relief chord (A major add9) when he hugs her
    put(music, pad([220, 277.2, 329.6, 493.9], 1.7, bright=2500), 29.95, 0.35)

    # music-box lullaby: hook (detuned) and while Mia sleeps
    melody = [(0, 659.3), (0.3, 587.3), (0.6, 523.3), (0.9, 493.9), (1.2, 440), (1.65, 523.3), (1.95, 493.9)]
    for st, f in melody:
        put(music, music_box(f * 0.995), 0.05 + st, 0.12, 0.3)
    for st, f in melody + [(2.4, 440), (2.7, 415.3), (3.0, 440)]:
        put(music, music_box(f), 9.85 + st, 0.16, -0.25)
    for st, f in [(0, 523.3), (0.25, 659.3), (0.5, 784), (0.75, 987.8)]:
        put(music, music_box(f), 29.98 + st, 0.12, 0.2)

    # ---- sound effects
    put(sfx, bell(196) , 1.22, 0.55)                                            # clock tower strikes 3
    put(sfx, whoosh(0.45), 2.1, 0.5)                                            # cut into the bathroom
    put(sfx, glass_ripple(1.9), 3.05, 0.55, -0.2)                               # hand pushes through the glass
    put(sfx, boom(2.0), 5.55, 0.5)                                              # reflection grins
    put(sfx, sting(2.2, 415), 6.28, 0.45); put(sfx, boom(2.2), 6.28, 0.6)      # "takes your place"
    for n in range(6):                                                          # trapped man pounds the glass
        tt = (np.pi / 2 + n * np.pi) / 9
        if 6.32 < tt < 7.5:
            put(sfx, thump(0.4, 90, True), tt, 0.5, -0.1)
    put(sfx, whoosh(0.55), 7.72, 0.6, 0.3)                                     # sheet thrown
    put(sfx, lp(noise(0.5), 2500) * env(int(SR * 0.5), 0.02, 0.12), 8.3, 0.15)  # sheet lands
    for k in range(3):
        put(sfx, footstep(), 8.8 + k * 0.59, 0.35, 0.1 * (-1) ** k)
    for k in range(4):                                                          # bedroom clock ticks
        put(sfx, tick(), 9.9 + k, 0.25)
    put(sfx, rain(1.2) * np.minimum(1, t_axis(1.2) / 0.1), 12.4, 0.45)         # outside in the storm
    put(sfx, thunder(4.5), 12.62, 0.7)
    put(sfx, beep(), 13.54, 0.18)                                               # 2:59
    put(sfx, lp(rain(2.6), 900), 13.42, 0.35)                                   # rain heard from inside
    put(sfx, thunder(4.8), 14.42, 0.85)
    put(sfx, lp(noise(0.5), 1200) * env(int(SR * 0.5), 0.05, 0.15), 15.45, 0.25)  # blanket rustle, sits up
    for k in range(3):
        put(sfx, heartbeat(), 16.05 + k * 0.85, 0.55)
    put(sfx, beep(), 17.2, 0.2); put(sfx, beep(), 17.32, 0.2)                   # 3:00
    put(sfx, glass_ripple(1.6), 18.15, 0.6, 0.15)                               # something steps out
    for k in range(3):
        put(sfx, footstep(0.25), 18.55 + k * 0.38, 0.3, 0.15)
    put(sfx, riser(2.1, 120, 900), 19.6, 0.35)
    put(sfx, whoosh(0.35), 21.45, 0.6); put(sfx, boom(1.8, 90, 30), 21.75, 0.6)
    put(sfx, sting(2.6, 466), 21.75, 0.5)                                       # "too wide"
    put(sfx, crack(), 22.05, 0.6)                                               # head jerk
    for k in range(4):
        put(sfx, heartbeat(), 22.9 + k * 0.52, 0.55)
    put(sfx, thump(0.2, 300, True), 24.72, 0.25)                               # picks up the mirror
    put(sfx, riser(1.25, 200, 1600), 25.4, 0.35)
    put(sfx, sting(2.0, 554), 26.62, 0.42); put(sfx, boom(1.6), 26.62, 0.45)   # it sees itself
    put(sfx, glass_ripple(1.4)[::-1].copy(), 28.95, 0.6, 0.15)                  # goes back in (reversed)
    put(sfx, whoosh(0.7, up=False), 29.2, 0.4)
    put(sfx, beep(), 30.67, 0.2)                                                # 3:01
    for k in range(2):
        put(sfx, footstep(), 31.55 + k * 0.62, 0.35, 0.1)
    for at in np.cumsum([0, 0.8, 0.65, 0.5]):                                   # speeding up
        put(sfx, heartbeat(), 32.95 + at, 0.55)
    put(sfx, thunder(3.0, crack=False), 33.62, 0.6)
    put(sfx, whoosh(0.3), 33.78, 0.55)
    put(sfx, sting(1.8, 392), 34.05, 0.6); put(sfx, boom(1.6, 80, 25), 34.05, 0.75)

    music = np.stack([reverb(music[0], 2.5, 0.35, 1), reverb(music[1], 2.5, 0.35, 2)])
    sfx = np.stack([reverb(sfx[0], 1.6, 0.22, 3), reverb(sfx[1], 1.6, 0.22, 4)])
    # hard cut to black at 34.55: everything but the reverb tail of the final hit stops
    cut = int(34.55 * SR)
    tail = np.exp(-np.arange(N - cut) / (SR * 0.25))
    music[:, cut:] *= tail; sfx[:, cut:] *= tail
    return music, sfx


def read_wav(path):
    with wave.open(path) as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768
    x = x.reshape(-1, ch).mean(axis=1)
    if sr != SR:
        x = resample_poly(x, SR, sr)
    return x


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(path, 'w') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x.T * 32767).astype(np.int16).tobytes())


if __name__ == '__main__':
    voice_path, out = sys.argv[1], sys.argv[2]
    music, sfx = build()
    v = read_wav(voice_path)
    voice = np.zeros(N); voice[: min(N, len(v))] = v[:N]
    # duck the music under the voice (envelope follower, ~-7 dB)
    e = lp(np.abs(voice), 8, 1)
    duck = 1 - 0.55 * np.clip(e / (np.percentile(e, 95) + 1e-9), 0, 1)
    music *= duck
    write_wav(f'{out}/music.wav', music / (np.max(np.abs(music)) + 1e-9) * 0.9)
    write_wav(f'{out}/sfx.wav', sfx / (np.max(np.abs(sfx)) + 1e-9) * 0.9)
    vpk = np.max(np.abs(voice)) + 1e-9
    mix = np.stack([voice, voice]) / vpk * 0.8 + music * 0.3 + sfx * 0.34
    mix /= max(1.0, np.max(np.abs(mix)) / 0.97)
    write_wav(f'{out}/mix.wav', mix)
    print('wrote', out)
