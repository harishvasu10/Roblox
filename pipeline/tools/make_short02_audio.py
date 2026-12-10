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
from make_short01_audio import (SR, t_axis, lp, hp, bp, env, reverb, bell, music_box, pad, boom, sting, whoosh,
                                thump, footstep, tick, beep, heartbeat, riser, read_wav, write_wav)

DUR = 150.2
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


CUT = 152.9                  # story time of the hard cut to black (video 149.6)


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
                (81.1, 0), (81.3, 0.45), (92.3, 0.45), (92.6, 0), (137.5, 0), (137.7, 0.7), (146.4, 1.0), (CUT, 1.0), (CUT + 0.01, 0), (DUR + 3, 0)])
    jt = jingle_track(jl)
    put(music, jt, 0, 0.55, -0.15); put(music, np.roll(jt, 900), 0, 0.45, 0.2)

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
    put(sfx, whoosh(0.5), 146.35, 0.35); put(sfx, whoosh(0.5), 148.05, 0.35); put(sfx, whoosh(0.4), 149.75, 0.4)   # angle changes
    put(sfx, riser(2.2, 140, 900), 150.2, 0.35)
    put(sfx, whoosh(0.4), 151.15, 0.5); put(sfx, whoosh(0.4), 152.05, 0.6)
    put(sfx, sting(2.0, 392), 152.4, 0.7); put(sfx, boom(1.8, 80, 25), 152.4, 0.85)        # headlights flash, cut

    music = np.stack([reverb(music[0], 2.5, 0.35, 1), reverb(music[1], 2.5, 0.35, 2)])
    sfx = np.stack([reverb(sfx[0], 1.6, 0.22, 3), reverb(sfx[1], 1.6, 0.22, 4)])
    cut = int(new_t(CUT) * SR)
    tail = np.exp(-np.arange(N - cut) / (SR * 0.35))
    music[:, cut:] *= tail; sfx[:, cut:] *= tail
    return music, sfx


if __name__ == '__main__':
    voice_path, out = sys.argv[1], sys.argv[2]
    off = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
    music, sfx = build()
    v = read_wav(voice_path)
    voice = np.zeros(N); i0 = int(off * SR)
    voice[i0: i0 + len(v)] = v[: N - i0]
    e = lp(np.abs(voice), 8, 1)                     # duck music + engine under the voice (~-7 dB)
    duck = 1 - 0.55 * np.clip(e / (np.percentile(e[e > 0], 95) + 1e-9), 0, 1)
    music *= duck
    write_wav(f'{out}/music.wav', music / (np.max(np.abs(music)) + 1e-9) * 0.9)
    write_wav(f'{out}/sfx.wav', sfx / (np.max(np.abs(sfx)) + 1e-9) * 0.9)
    vpk = np.max(np.abs(voice)) + 1e-9
    mix = np.stack([voice, voice]) / vpk * 0.8 + music / (np.max(np.abs(music)) + 1e-9) * 0.27 + sfx / (np.max(np.abs(sfx)) + 1e-9) * 0.34
    mix /= max(1.0, np.max(np.abs(mix)) / 0.97)
    write_wav(f'{out}/mix_raw.wav', mix)
    print('wrote', out)
