"""Music bed + sound effects for Short #2 ("The Ice Cream Truck Only Comes At Midnight"),
synthesised in code (no downloads, no licences needed), then mixed under the voiceover.

Usage:  python3 tools/make_short02_audio.py <voiceover.wav> <out_dir> [voice_offset_s=3.0]
Writes: <out_dir>/music.wav, sfx.wav (stems) and mix.wav (voice + music + sfx, 48 kHz stereo).
Every cue time below is video time and matches world()/SHOTS in web/short02.html.
Reuses the instruments from make_short01_audio.py.
"""
import sys
import numpy as np
import make_short01_audio as A
from make_truck_theme import segment
from make_short01_audio import (SR, t_axis, lp, hp, bp, env, reverb, bell, music_box, pad, boom, sting, whoosh,
                                thump, footstep, tick, beep, heartbeat, riser, read_wav, write_wav)

DUR = 145.4
N = int(SR * DUR)
A.N = N                      # put() in the shared module clips to this length
rng = np.random.default_rng(12)
# v4: the voice (voiceover_adam_robloxkid_v4.wav) starts at 0; its hook line ends at 3.13 s. Cue times below are
# "story time" (the old v2 timeline); new_t() is the inverse of oldT() in web/short02.html.
HOOK_NEW, HOOK_OLD0, HOOK_OLD = 3.13, 3.0, 6.43


def new_t(old):
    return (old - HOOK_OLD0) * HOOK_NEW / (HOOK_OLD - HOOK_OLD0) if old < HOOK_OLD else old - (HOOK_OLD - HOOK_NEW)


def put(bus, x, at, gain=1.0, pan=0.0):
    n = new_t(at)
    if n < -0.05:            # cold-open cues before the hook are no longer in the video
        return
    A.put(bus, x, max(0.0, n), gain, pan)


TRUCK_DB = -19.0             # truck song level vs the voice (v15, Harish: 'way too loud', keep it very low; was -12)
BED_TRIM_DB = -3.0           # v15: background music bed is also 3 dB lower while the truck song plays
VOICE_DB = -16.2             # speaking level of the voice in the mix (= v4 Adam peak-normalised to 0.8)
NEAR_TRIM = 0.25             # Harish v8 review: the song is 25 % quieter when the truck is near / on screen
CUT = 148.25                 # story time of the hard cut to black (video 144.95, right after the last word)


def noise(d):
    return rng.standard_normal(int(SR * d))


# ------------------------------------------------------------------ new instruments
JINGLE = [(0.00, 784.0), (0.25, 659.3), (0.50, 784.0), (0.75, 1046.5), (1.00, 987.8), (1.25, 784.0), (1.50, 880.0),
          (1.75, 698.5), (2.00, 659.3), (2.25, 784.0), (2.50, 587.3), (2.75, 698.5), (3.00, 659.3), (3.25, 523.3),
          (3.50, 587.3), (3.75, 523.3)]   # an original 4-second chime tune (not any real truck song)


def jingle_track(level):
    """the truck's music-box song on loop, slightly out of tune and warbling like an old tape.
    level: per-sample gain envelope (len N)."""
    y = np.zeros(N)
    T = np.arange(N) / SR
    active = np.where(level > 0.002)[0]
    if not len(active):
        return y
    start, end = active[0] / SR, active[-1] / SR
    loop = 4.2
    k = int(start // loop)
    while k * loop < end:
        for st, f in JINGLE:
            at = k * loop + st
            i = int(at * SR)
            if i >= N or level[min(i, N - 1)] < 0.002:
                continue
            detune = 1 + 0.012 * np.sin(at * 0.9) - 0.006            # sour tuning that drifts
            n = music_box(f * detune, 1.4)
            n = n + 0.25 * music_box(f * detune * 0.5, 1.4)
            y[i:i + len(n)] += n[: N - i]
        k += 1
    # tape warble: tiny wow (pitch wobble) via a varying delay line
    d = (0.0025 + 0.0018 * np.sin(2 * np.pi * 0.6 * T)) * SR
    idx = np.clip(np.arange(N) - d, 0, N - 1)
    y = np.interp(idx, np.arange(N), y)
    return lp(y, 5200) * level


def engine(level):
    """idling diesel rumble with a slow throb; level per sample."""
    T = np.arange(N) / SR
    f = 31 + 3 * np.sin(2 * np.pi * 0.3 * T)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sign(np.sin(3 * ph)) * 0.3
    y = lp(y, 180) + lp(rng.standard_normal(N), 260) * 0.4
    return y * level * (0.85 + 0.15 * np.sin(2 * np.pi * 7.5 * T))


def lamp_click(d=0.4, on=False):
    t = t_axis(d)
    y = hp(noise(d), 1800) * np.exp(-t / 0.006) * 0.9 + np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.03) * 0.4
    if on:   # sodium lamp buzzing up
        y += 0.25 * np.sign(np.sin(2 * np.pi * 120 * t)) * np.minimum(1, t / 0.05) * np.exp(-t / 0.25)
    return y


def creak(d=1.4, f0=180, f1=120):
    """hinge creak: a scraped, gritty tone sliding in pitch."""
    t = t_axis(d)
    f = f0 + (f1 - f0) * t / d + 15 * np.sin(2 * np.pi * 3.1 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    grit = (rng.random(len(t)) > 0.985).astype(float)
    y = np.sign(np.sin(ph)) * 0.3 * (0.5 + 0.5 * lp(grit, 400) * 8)
    y = bp(y, 300, 3500)
    return y * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.6


def freezer_hiss(d=2.2):
    """cold air pouring out: soft hiss + low whoomp."""
    t = t_axis(d)
    y = bp(noise(d), 1500, 9000) * np.minimum(1, t / 0.08) * np.exp(-t / 0.9) * 0.6
    y += np.sin(2 * np.pi * 45 * t) * np.exp(-t / 0.25) * 0.6
    return y


def slam(d=1.2):
    t = t_axis(d)
    y = np.sin(2 * np.pi * 60 * t * (1 - 0.3 * t)) * np.exp(-t / 0.18)
    y += lp(noise(d), 1500) * np.exp(-t / 0.03)
    y += 0.3 * sum(np.sin(2 * np.pi * g * t) for g in (412, 633, 951)) * np.exp(-t / 0.2)   # metal ring
    return y


def giggle(n=5, f0=520, gap=0.12):
    """a too-high 'hee-hee' made of formant-filtered pulses, pitched down a little each time."""
    out = np.zeros(int(SR * (n * gap + 0.3)))
    for k in range(n):
        d = 0.085
        t = t_axis(d)
        f = f0 * (1 - 0.04 * k) * (1 + 0.08 * t / d)
        ph = 2 * np.pi * np.cumsum(f) / SR
        src = sum(np.sin(h * ph) / h for h in range(1, 12))
        v = bp(src, 2300, 3200) * 1.4 + bp(src, 350, 600) * 0.6          # 'ee' formants
        v += bp(noise(d), 3000, 8000) * 0.12
        v *= np.sin(np.pi * t / d) ** 1.5 * (1 - 0.12 * k)
        i = int(k * gap * SR)
        out[i:i + len(v)] += v
    return out


def coin_ting(d=0.9):
    t = t_axis(d)
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / dd)
               for f, a, dd in [(3150, 0.6, 0.35), (4870, 0.4, 0.2), (6720, 0.25, 0.12), (2210, 0.3, 0.5)]) * np.minimum(1, t / 0.001)


def tape_rip(d=0.35):
    t = t_axis(d)
    x = noise(d) * (0.5 + 0.5 * (rng.random(len(t)) > 0.6))
    return bp(x, 1200, 7000) * np.sin(np.pi * t / d) * 0.7


def pop(d=0.15):
    t = t_axis(d)
    return (np.sin(2 * np.pi * 900 * t * (1 - 2 * t)) * np.exp(-t / 0.012) + hp(noise(d), 2000) * np.exp(-t / 0.008)) * 0.8


def bubble_stretch(d=0.9):
    """chewing-gum bubble inflating: rubbery squeak rising in pitch"""
    t = t_axis(d)
    f = 180 + 520 * (t / d) ** 1.6
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t))
    return lp(x, 1800) * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.05) * 0.5


def tyre_roll(d=2.0):
    """slow tyres rolling over asphalt"""
    t = t_axis(d)
    return lp(noise(d), 420) * (0.7 + 0.3 * np.sin(2 * np.pi * 3.1 * t)) * np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.5)


def brakes(d=1.3):
    """old truck stopping: brake squeal, then an air hiss"""
    t = t_axis(d)
    sq = np.sin(2 * np.pi * (2300 + 140 * np.sin(2 * np.pi * 7 * t)) * t) * np.exp(-t / 0.35) * 0.35
    hiss = bp(noise(d), 2500, 9000) * np.exp(-np.maximum(0, t - 0.45) / 0.3) * (t > 0.45) * 0.6
    return sq + hiss


def tube_buzz(t0, t1):
    """fluorescent tube buzzing, cutting out in the same pattern as the truck's flickering light"""
    d = t1 - t0
    t = t_axis(d)
    on = (np.sin((t + t0) * 61) * np.sin((t + t0) * 23) > 0.3)
    hum = sum(a * np.sin(2 * np.pi * f * t) for f, a in [(120, 0.5), (240, 0.3), (360, 0.2), (1200, 0.05)])
    clicks = np.abs(np.diff(on.astype(float), prepend=0)) * 1.0
    return (hum * on * 0.35 + lp(clicks, 3000) * 4) * np.minimum(1, (d - t) / 0.1)


def shimmer(d=1.4):
    """magic sparkle: quick rising bell arpeggio"""
    out = np.zeros(int(SR * d))
    for k, f in enumerate([1046.5, 1318.5, 1568, 2093, 2637, 3136]):
        b = bell(f, 1.0)[: len(out) - int(SR * 0.05 * k)]
        out[int(SR * 0.05 * k): int(SR * 0.05 * k) + len(b)] += b * 0.25
    return out


def box_winddown(d=1.6):
    """the music box running out of spring: last notes slowing and drooping"""
    out = np.zeros(int(SR * d)); at = 0.0
    for k, f in enumerate([784, 659.3, 587.3, 523.3, 440]):
        n = music_box(f * (1 - 0.03 * k), 0.8)
        i = int(SR * at)
        if i >= len(out): break
        out[i: i + len(n)] += n[: len(out) - i]
        at += 0.16 + 0.1 * k
    return out


def run_steps(t0, t1, rate=0.3):
    return list(np.arange(t0, t1, rate))


def bird(d=0.35):
    t = t_axis(d)
    f = 3200 + 900 * np.sin(2 * np.pi * 14 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2 * 0.4


def wind(d):
    x = np.cumsum(noise(d)); x = hp(x, 30); x /= np.max(np.abs(x)) + 1e-9
    t = t_axis(d)
    return bp(noise(d), 300, 1400) * 0.3 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.08 * t)) + lp(x, 200) * 0.3


def shrink(d=1.2):
    """the man shrinking into a kid: a descending, rubbery whoop."""
    t = t_axis(d)
    f = 400 * (0.35 ** (t / d))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + bp(noise(d), 500, 3000) * 0.2
    return y * np.sin(np.pi * t / d)


# ------------------------------------------------------------------ build stems
def curve(points):
    T = np.arange(N) / SR
    xs, ys = zip(*points)
    return np.interp(T, [new_t(x) for x in xs], ys)


def build():
    music = np.zeros((2, N)); sfx = np.zeros((2, N))
    T = np.arange(N) / SR

    # --- the truck's song (diegetic): hook, night 1 arrival + serving, leaving, night 2, the final drive
    jl = curve([(0, 0.25), (1.7, 0.6), (3, 0.75), (11.6, 0.75), (11.9, 0), (18.2, 0), (18.3, 0.2), (19.2, 0.2), (19.3, 0),
                (34.2, 0), (34.3, 0.15), (41.2, 0.9), (53.8, 0.6), (54.4, 0), (67.6, 0), (67.8, 0.35), (71.5, 0),
                (81.1, 0), (81.3, 0.45), (92.3, 0.45), (92.6, 0), (99.0, 0), (99.4, 0.4), (104.8, 0.45), (104.85, 0), (137.5, 0), (137.7, 0.7), (146.4, 1.0), (CUT, 1.0), (CUT + 0.01, 0), (DUR + 3, 0)])
    # v8: the old chime jingle is replaced by the truck's own creepy music-box song (make_truck_theme.py), on its own bus.
    # It is still built (not mixed) so the music bus keeps v7's normalisation and the drone/pads keep their approved level.
    jt = jingle_track(jl)
    jref = np.zeros((2, N)); put(jref, jt, 0, 0.55, -0.15); put(jref, np.roll(jt, 900), 0, 0.45, 0.2)
    jref = np.stack([reverb(jref[0], 2.5, 0.35, 1), reverb(jref[1], 2.5, 0.35, 2)])

    # --- engine rumble whenever the truck is on the street
    el = curve([(0, 0.6), (11.9, 0.6), (11.95, 0), (18.2, 0), (18.3, 0.4), (19.3, 0.4), (19.35, 0), (34.2, 0), (35, 0.3),
                (41.2, 0.8), (42, 0.45), (67.4, 0.45), (68, 0.9), (72, 0), (81.1, 0), (81.3, 0.4), (137.4, 0.4), (138.5, 0.9),
                (CUT, 0.6), (CUT + 0.01, 0), (DUR + 3, 0)])
    e = engine(el)
    put(sfx, e, 0, 0.5); put(sfx, np.roll(e, 600), 0, 0.0)

    # --- dark drone bed: under everything, swells at the scary beats, dips at dawn
    drone = (np.sin(2 * np.pi * 49 * T) + 0.6 * np.sin(2 * np.pi * 49.35 * T) + 0.4 * np.sin(2 * np.pi * 73.4 * T)
             + 0.25 * np.sin(2 * np.pi * 98.2 * T + np.sin(2 * np.pi * 0.17 * T)))
    drone += lp(rng.standard_normal(N), 380) * 0.35 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * T))
    dl = curve([(0, 0.4), (12, 0.55), (19.3, 0.5), (23, 0.3), (30.6, 0.6), (44.4, 0.8), (55, 1.0), (67.6, 1.0), (69.4, 0.2),
                (73.6, 0.5), (77.7, 0.7), (92.5, 0.9), (105.7, 0.7), (113.2, 1.0), (125.8, 0.5), (128.8, 0.3), (137.4, 0.8),
                (CUT, 1.0), (CUT + 0.01, 0), (DUR + 3, 0)])
    music += np.stack([drone * dl, np.roll(drone, 300) * dl]) * 0.16

    # --- minor pads that move the story along (G minor-ish)
    chords = [(12.0, 7.3, [196, 233.1, 293.7]), (19.3, 4.0, [174.6, 207.6, 261.6]), (23.2, 7.4, [207.6, 261.6, 311.1]),
              (30.6, 6.0, [185, 220, 277.2]), (44.4, 10.8, [196, 233.1, 277.2]), (55.2, 12.2, [174.6, 220, 246.9]),
              (77.7, 8.4, [196, 233.1, 293.7]), (86.0, 8.0, [185, 220, 277.2]), (94.0, 11.7, [207.6, 246.9, 311.1]),
              (105.7, 7.5, [196, 233.1, 293.7]), (113.2, 7.0, [174.6, 207.6, 246.9]), (137.4, 10.7, [185, 220, 261.6])]
    for at, d, ch in chords:
        p = pad(ch, d)
        put(music, p, at, 0.2, -0.2); put(music, np.roll(p, 500), at, 0.2, 0.2)
    # dawn: a thin, sad major chord; kids walk free: warm relief chord
    put(music, pad([261.6, 329.6, 392, 493.9], 8.2, bright=2400), 69.4, 0.28)
    put(music, pad([220, 277.2, 329.6, 493.9], 8.8, bright=2600), 128.6, 0.32)

    # ---------------- sound effects
    put(sfx, wind(12.0) * np.minimum(1, t_axis(12.0) / 1.0), 0, 0.35)                    # cold open: night wind
    put(sfx, sting(2.0, 392), 8.2, 0.3); put(sfx, boom(1.8), 8.2, 0.4)                    # "become the new flavors"
    put(sfx, lp(noise(5.0), 160) * 0.5, 11.9, 0.35)                                         # fridge hum (kitchen)
    put(sfx, whoosh(0.4), 18.1, 0.5); put(sfx, creak(1.0, 140, 110), 18.35, 0.25)         # "never look inside the freezer"
    for a in (14.05, 15.45, 17.35):                                                          # red marker strikes on the rules
        put(sfx, bp(noise(0.75), 1500, 6000) * np.sin(np.pi * np.clip(t_axis(0.75) / 0.75, 0, 1)) * 0.5, a, 0.3)
    put(sfx, tape_rip(), 19.5, 0.5, -0.1); put(sfx, tape_rip(), 19.85, 0.5, 0.1)         # coin taped to the window
    put(sfx, coin_ting(), 20.1, 0.25)
    put(sfx, coin_ting() * 0.7, 23.0, 0.2)                                                  # Mia's sock coin
    for k in range(2):
        put(sfx, bird(), 24.6 + k * 0.9, 0.12, 0.5)                                         # dusk
    put(sfx, coin_ting(), 28.72, 0.35); put(sfx, coin_ting(0.4), 29.38, 0.25)            # Leo flips + catches
    put(sfx, pop(), 30.52, 0.5)                                                             # gum bubble pops on the cut

    # night 1
    for k in range(4):
        put(sfx, tick(), 30.7 + k * 0.9, 0.22)                                              # bedroom clock
    lamp_x = np.arange(-60, 61, 10)
    for x in lamp_x:                                                                        # lamps go off, far to near
        at = 31.0 + (33.9 - 31.0) * np.clip((60 - x) / 120, 0, 1)
        put(sfx, lamp_click(), at, 0.35 * (0.5 + 0.5 * (1 - abs(x) / 60)), float(np.clip(x / 60, -1, 1)) * 0.6)
    put(sfx, lp(noise(0.5), 1200) * env(int(SR * 0.5), 0.05, 0.15), 34.4, 0.25)           # Sam sits up
    put(sfx, creak(0.8, 260, 200), 39.6, 0.15)                                              # steering wheel turns itself
    put(sfx, whoosh(0.3), 44.3, 0.6); put(sfx, boom(2.0, 85, 28), 44.4, 0.6)              # snap zoom on the grin
    put(sfx, sting(2.2, 415), 44.4, 0.4)
    put(sfx, giggle(5), 49.25, 0.45, 0.1)                                                   # "Got a coin, Leo?"
    put(sfx, giggle(4, 560), 52.1, 0.4, 0.1)
    put(sfx, riser(1.4, 150, 900), 53.6, 0.3)                                               # the stare
    put(sfx, creak(1.8, 170, 110), 55.3, 0.45, -0.2); put(sfx, freezer_hiss(2.6), 55.6, 0.5, -0.2)   # doors open
    for k in range(3):
        put(sfx, footstep(0.25, wood=False), 55.7 + k * 0.75, 0.22, -0.1)                 # Leo walks to the rear
    for k in range(4):
        put(sfx, heartbeat(), 58.4 + k * 0.85, 0.5)
    put(sfx, riser(1.7, 120, 1100), 62.9, 0.35)                                            # the arm reaches out
    put(sfx, whoosh(0.35), 64.25, 0.6); put(sfx, sting(2.4, 466), 64.4, 0.5); put(sfx, boom(2.0), 64.4, 0.6)   # grab
    put(sfx, whoosh(0.9, up=False), 65.0, 0.45)                                             # dragged in
    put(sfx, slam(), 66.9, 0.8); put(sfx, boom(1.5, 70, 25), 66.9, 0.5)                    # doors slam
    for k in range(6):
        put(sfx, bird(), 69.8 + k * 1.1 + 0.3 * (k % 2), 0.1, 0.6 * (-1) ** k)              # morning birds
    put(sfx, sting(2.6, 370), 75.0, 0.35); put(sfx, boom(1.8, 70, 25), 75.0, 0.35)        # LEO LIME on the menu

    # night 2
    for k in range(3):
        put(sfx, tick(), 77.8 + k * 0.9, 0.22)
    put(sfx, beep(), 78.85, 0.18)                                                           # 11:58
    put(sfx, boom(1.6, 60, 25), 80.4, 0.4)                                                  # "my coin was gone"
    put(sfx, lp(noise(0.5), 1200) * env(int(SR * 0.5), 0.05, 0.15), 81.2, 0.25)
    put(sfx, giggle(6, 500), 88.0, 0.5, 0.1)                                                # "Leo costs three coins"
    put(sfx, coin_ting(0.6), 91.6, 0.2)
    put(sfx, creak(1.4, 190, 130), 92.5, 0.4, -0.2); put(sfx, freezer_hiss(2.0), 92.7, 0.4, -0.2)   # freezer starts to open
    for at in run_steps(94.2, 99.1, 0.28):                                                  # Sam runs out (and jumps the fence)
        put(sfx, footstep(0.2, wood=at < 95.0), at, 0.28, 0.15)
    put(sfx, whoosh(0.35), 97.75, 0.3); put(sfx, thump(0.3, 100), 98.25, 0.4)
    for k in range(5):
        put(sfx, heartbeat(), 99.2 + k * 0.62, 0.45)
    put(sfx, whoosh(0.3), 103.15, 0.4)                                                      # Sam points
    for x in lamp_x:                                                                        # lamps pop back on
        d = 1 - np.clip(abs(x + 2) / 60, 0, 1)
        at = 105.9 + (107.7 - 105.9) * d
        put(sfx, lamp_click(0.5, on=True), at, 0.3 * (0.4 + 0.6 * d), float(np.clip(x / 60, -1, 1)) * 0.6)
    put(sfx, riser(3.0, 100, 700), 110.2, 0.25)                                             # "he whispered"
    put(sfx, sting(2.8, 349), 113.2, 0.5); put(sfx, boom(2.2, 80, 25), 113.2, 0.65)       # "a new driver"
    put(sfx, creak(1.2, 200, 150), 114.8, 0.35, -0.2)
    put(sfx, boom(1.6, 60, 22), 117.1, 0.5)                                                  # "yes"
    put(sfx, whoosh(0.9), 117.85, 0.5)                                                       # the hat flies
    put(sfx, shrink(1.3), 119.3, 0.45)                                                       # the man shrinks
    for at in run_steps(121.1, 122.2, 0.4):
        put(sfx, footstep(0.22, wood=True), at, 0.16, 0.3)                                  # Toby walks to the rear doors
    put(sfx, thump(0.3, 110), 122.85, 0.35, 0.3)                                            # hops down to the road
    for at in run_steps(123.2, 129.0, 0.42):
        put(sfx, footstep(0.22, wood=False), at, 0.14 * (1 - (at - 123.2) / 7), 0.4)        # and walks away
    put(sfx, freezer_hiss(2.6), 126.0, 0.5, -0.1)                                            # everyone comes home
    for at in run_steps(127.2, 129.0, 0.4):
        put(sfx, footstep(0.22, wood=False), at, 0.2)
    for k in range(9):
        put(sfx, footstep(0.2, wood=False), 129.4 + k * 0.5, 0.15, 0.5 * (-1) ** k)
    put(sfx, slam(), 134.45, 0.6)                                                            # doors shut
    put(sfx, whoosh(0.5), 146.35, 0.35)                                                      # angle change
    put(sfx, riser(1.8, 140, 900), 146.2, 0.35)
    # ---- v7 sound pass (Harish 2026-12-11): fill the quiet stretches, sync to the new shots, hits on the reveal words
    for at in [19.3, 24.4, 30.6, 31.8, 34.2, 35.8, 56.7, 58.3, 69.4, 77.7, 82.0]:
        put(sfx, whoosh(0.45), at - 0.18, 0.18)                                              # soft swish on every change of place
    put(sfx, bubble_stretch(0.9), 29.62, 0.35)                                               # gum bubble grows from his mouth
    put(sfx, tyre_roll(2.2), 37.8, 0.4, 0.2)                                                 # "the truck rolled down our street"
    put(sfx, whoosh(0.4, up=False), 39.3, 0.3); put(sfx, sting(1.6, 349), 39.6, 0.2)       # cut into the empty cab: "nobody"
    put(sfx, brakes(), 41.3, 0.35, 0.1)                                                      # "it stopped at Leo's house"
    put(sfx, sting(1.8, 415), 47.75, 0.3); put(sfx, thump(0.3, 85), 48.55, 0.35)           # name tag: "TOBY" ... "age 10"
    put(sfx, tube_buzz(53.8, 55.0), 53.8, 0.3, -0.1)                                         # the truck light flickers with the stare
    put(sfx, creak(0.9, 300, 230), 82.0, 0.25)                                               # looking down from the window
    put(sfx, coin_ting(0.5), 84.65, 0.16, -0.2); put(sfx, coin_ting(0.5) * 0.8, 85.5, 0.16, 0.2)   # Mia's two coins clink
    put(sfx, boom(1.4, 70, 30), 102.7, 0.35)                                                 # "...with MONEY" (on the menu)
    put(sfx, box_winddown(1.6), 104.82, 0.55, -0.1)                                          # "the music stopped": the song winds down
    put(sfx, shimmer(1.4), 120.05, 0.4); put(sfx, whoosh(0.5), 119.95, 0.3)                # grey to pink flash
    for k, at in enumerate([134.45, 135.0, 135.45, 135.8]):
        put(sfx, heartbeat(), at, 0.35 + 0.08 * k)                                           # "now my name tag says..."
    put(sfx, riser(1.5, 120, 1000), 134.65, 0.3)
    put(sfx, sting(2.6, 311.1), 136.15, 0.65); put(sfx, boom(2.2, 75, 24), 136.15, 0.8)    # twist: "SAM"
    put(sfx, thump(0.3, 90), 136.8, 0.35)                                                    # "age 12"
    put(sfx, tyre_roll(2.0), 137.5, 0.35, -0.2); put(sfx, brakes()[:int(SR * 0.4)] * 0.4, 137.45, 0.2)   # "the truck drives itself"
    put(sfx, creak(0.8, 260, 200), 139.55, 0.2)                                              # the wheel turns by itself again
    put(sfx, bell(196, 4.0) * 0.5, 141.0, 0.3)                                               # "every MIDNIGHT": distant bell
    put(sfx, whoosh(0.8), 143.2, 0.35)                                                       # the truck rushes the lens
    put(sfx, coin_ting(0.6), 144.6, 0.22)                                                    # "have a COIN ready"
    put(sfx, sting(2.0, 392), 148.0, 0.7); put(sfx, boom(1.8, 80, 25), 148.0, 0.85)        # flash, cut to black

    music = np.stack([reverb(music[0], 2.5, 0.35, 1), reverb(music[1], 2.5, 0.35, 2)])
    sfx = np.stack([reverb(sfx[0], 1.6, 0.22, 3), reverb(sfx[1], 1.6, 0.22, 4)])
    cut = int(new_t(CUT) * SR)
    tail = np.exp(-np.arange(N - cut) / (SR * 0.35))
    music[:, cut:] *= tail; sfx[:, cut:] *= tail
    truck = truck_song()
    truck[:, cut:] *= tail; jref[:, cut:] *= tail
    return music, sfx, truck, jref


def truck_song(trim=NEAR_TRIM):
    """v8: the truck's music-box song, placed in VIDEO time on the shots/words where the truck is there.
    Arrivals come from far + muffled to near; departures slow down (spring running out) and drift away."""
    bus = np.zeros((2, N))
    def place(x, at):
        i = int(at * SR); bus[:, i: i + x.shape[1]] += x[:, : N - i]
    # hook (0-8.6): the truck cruising toward the lens in the fog; cut with the hard cut to the kitchen
    place(segment(8.7, [(0, 0.55), (7.0, 1.0)], [(0, 0), (0.04, 1), (8.56, 1), (8.66, 0)], near_trim=trim), 0.0)
    # rules insert k4 (15.0-16.0, the freezer's rear doors): the song eases in just before the cut, plays right through the
    # freezer shot and fades slowly into the bedroom (Harish v8 review: don't cut the music off on the freezer)
    place(segment(4.4, [(0, 0.85)], [(0, 0), (0.3, 0.7), (1.35, 0.7), (4.3, 0)], near_trim=trim), 14.7)
    # night 1 (31.0-66.7): "then I HEARD it" -> far, muffled from Sam's bedroom; rolls in, near when it stops at
    # Leo's (38.1). Dips low (still playing) from "the smile DISAPPEARED" (51.06) through the freezer; back up at
    # "the door SLAMMED" (63.96); "the song kept playing" as it drives off (64.3), slowing + fading at the morning cut (66.1)
    place(segment(35.7, [(0, 0.0), (7.1, 1.0), (33.3, 1.0), (35.7, 0.35)],
                  [(0, 0), (0.3, 1), (20.06, 1), (20.7, 0.35), (32.9, 0.35), (33.3, 0.9), (34.6, 0.8), (35.6, 0)],
                  rate=[(0, 1), (33.3, 1), (35.7, 0.78)], near_trim=trim), 31.0)
    # night 2 (74.6-101.6): "the NEXT night" -> heard through the bedroom window (q1-q3), clear once we're on the
    # street (78.7); dips as "the freezer started to open" (89.4); winds down and stops on "the music STOPPED" (101.58)
    place(segment(27.0, [(0, 0.18), (4.0, 0.3), (4.2, 1.0)],
                  [(0, 0), (0.6, 1), (14.8, 1), (15.2, 0.65), (17.4, 0.9), (26.3, 0.9), (27.0, 0)],
                  rate=[(0, 1), (26.3, 1), (27.0, 0.55)], near_trim=trim), 74.6)
    # ending (134.1-cut): "the TRUCK DRIVES itself and the song still plays": the lens rides with it, swelling to the cut
    place(segment(11.3, [(0, 0.9), (1.5, 1.0)], [(0, 0), (0.35, 0.85), (10.85, 1.0)], near_trim=trim), 134.1)
    return bus


if __name__ == '__main__':
    voice_path, out = sys.argv[1], sys.argv[2]
    off = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
    music, sfx, truck, jref = build()
    v = read_wav(voice_path)
    voice = np.zeros(N); i0 = int(off * SR)
    voice[i0: i0 + len(v)] = v[: N - i0]
    e = lp(np.abs(voice), 8, 1)                     # duck music + engine under the voice (~-7 dB)
    duck = 1 - 0.55 * np.clip(e / (np.percentile(e[e > 0], 95) + 1e-9), 0, 1)
    music *= duck
    tplay = lp((np.abs(truck).max(0) > 1e-4).astype(float), 2, 1)   # where the truck song plays (smoothed)
    music_t = music * (1 - (1 - 10 ** (BED_TRIM_DB / 20)) * np.clip(tplay, 0, 1))
    mpk = np.max(np.abs(music + jref * duck)) + 1e-9   # v7's music-bus peak (with the old jingle)
    write_wav(f'{out}/music.wav', music / (np.max(np.abs(music)) + 1e-9) * 0.9)
    write_wav(f'{out}/sfx.wav', sfx / (np.max(np.abs(sfx)) + 1e-9) * 0.9)
    # voice gain by its speaking level (not its peak), so a different voice lands at the approved balance:
    # VOICE_DB = the v4 Adam voice's level in the approved mix
    act = voice[e > np.percentile(e, 40)]
    vpk = 0.8 * np.sqrt(np.mean(act ** 2)) / 10 ** (VOICE_DB / 20)
    # truck song: its near/full level sits TRUCK_DB under the speaking voice (RMS), ducked a little more while he talks
    vr = np.sqrt(np.mean((voice[e > np.percentile(e, 40)] / vpk * 0.8) ** 2))
    full = np.abs(truck).max(0) > 1e-4
    ref = truck_song(0.0)                           # level reference = the untrimmed song, so NEAR_TRIM really lowers it
    tr = np.sqrt(np.mean(ref[:, np.abs(ref).max(0) > 1e-4] ** 2))
    tduck = 1 - 0.4 * np.clip(e / (np.percentile(e[e > 0], 95) + 1e-9), 0, 1)
    truck = truck / (tr + 1e-12) * vr * 10 ** (TRUCK_DB / 20) * tduck
    write_wav(f'{out}/truck.wav', truck / (np.max(np.abs(truck)) + 1e-9) * 0.9)
    mix = truck + np.stack([voice, voice]) / vpk * 0.8 + music_t / mpk * 0.27 + sfx / (np.max(np.abs(sfx)) + 1e-9) * 0.34
    mix /= max(1.0, np.max(np.abs(mix)) / 0.97)
    write_wav(f'{out}/mix_raw.wav', mix)
    rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
    print(f'voice {rms(voice[e > np.percentile(e, 40)] / vpk * 0.8):.1f} dB | truck song (where playing) '
          f'{rms(truck[:, full]):.1f} dB')
    print('wrote', out)
