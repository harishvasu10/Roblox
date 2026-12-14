"""Creepy ice cream truck music, made in code (original tune, no samples, no licences).

Writes to <out_dir>:
  truck_theme_loop.wav  the truck's song from its old speaker, ~21 s, loops seamlessly
  truck_arrives.wav     ~11 s: far away and muffled, rolling closer, slows a touch as the truck stops
  truck_leaves.wav      ~11 s: drives off, the music box runs out of spring (slows, pitch sinks) into the distance
  truck_music_preview.mp3  arrives + loop + leaves, for listening
Usage: python3 tools/make_truck_theme.py <out_dir>
"""
import subprocess, sys
import numpy as np
from make_short01_audio import SR, t_axis, lp, hp, bp, reverb, music_box, write_wav

rng = np.random.default_rng(7)
BEAT = 60 / 92 / 2            # eighth notes at 92 bpm

def midi(n): return 440.0 * 2 ** ((n - 69) / 12)

# original melody in A minor with chromatic "wrong" turns (MIDI numbers, 0 = rest, durations in eighths)
A5, B5, C6, D6, Ds6, E6, F6, Gs6, A6 = 81, 83, 84, 86, 87, 88, 89, 92, 93
E5, F5, Gs5 = 76, 77, 80
MEL = [(A5, 1), (C6, 1), (E6, 1), (C6, 1), (B5, 1), (Gs5, 1), (E5, 1), (Gs5, 1),
       (A5, 1), (C6, 1), (E6, 1), (A6, 1), (Gs6, 1), (F6, 1), (Ds6, 1), (E6, 1),
       (F5, 1), (A5, 1), (C6, 1), (A5, 1), (E5, 1), (Gs5, 1), (B5, 1), (D6, 1),
       (C6, 1), (B5, 1), (A5, 1), (Gs5, 1), (A5, 3), (0, 1)]
LOOP = sum(d for _, d in MEL) * BEAT          # one pass of the tune

def phrase(passes=2):
    """dry music-box performance: melody + a quieter, slightly sour octave above + soft low drone"""
    n = int(SR * (LOOP * passes + 2.0)); y = np.zeros(n); at = 0.0
    for p in range(passes):
        for note, d in MEL:
            if note:
                i = max(0, int(SR * (at + rng.normal(0, 0.006))))          # tiny human/mechanical unevenness
                m = music_box(midi(note), 2.0) * (0.9 + 0.2 * rng.random())
                o = music_box(midi(note + 12) * 1.007, 1.2) * 0.22      # octave up, 12 cents sharp: just wrong
                seg = m + np.pad(o, (0, len(m) - len(o)))
                y[i: i + len(seg)] += seg[: n - i]
            at += d * BEAT
    t = np.arange(n) / SR
    drone = (np.sin(2 * np.pi * midi(45) * t) + 0.5 * np.sin(2 * np.pi * midi(51) * t)) * 0.06   # A2 + D#3 tritone
    drone *= 0.7 + 0.3 * np.sin(2 * np.pi * 0.23 * t)
    return y + lp(drone, 300)

def tape(x, depth=0.0035, rate=None):
    """old speaker / tape: wow and flutter, optional slowdown curve (rate: playback speed per output sample)"""
    n = len(x); t = np.arange(n) / SR
    if rate is None: rate = np.ones(n)
    pos = np.cumsum(rate) - rate[0]
    pos = pos - SR * (depth * np.sin(2 * np.pi * 0.55 * t) + 0.0006 * np.sin(2 * np.pi * 6.3 * t))
    pos = np.clip(pos, 0, n - 2)
    i = pos.astype(int); f = pos - i
    return x[i] * (1 - f) + x[i + 1] * f

def speaker(x):
    y = bp(x, 320, 5200)
    y = np.tanh(y * 2.2) / 2.2                     # cheap horn speaker crunch
    return y + hp(rng.standard_normal(len(y)), 3000) * 0.004   # hiss

def stereo(x, wet):
    return np.stack([reverb(x, 2.4, wet, 11), reverb(x, 2.4, wet, 12)])

def norm(st, peak=0.89): return st / (np.max(np.abs(st)) + 1e-9) * peak

def distance_mix(x, k):
    """k: 0 = far away (muffled, wet, quiet) .. 1 = right here"""
    near, far = stereo(speaker(x), 0.25), stereo(lp(speaker(x), 650), 0.75)
    g = 0.08 + 0.92 * k ** 1.5
    return (near * k + far * (1 - k)) * g

def curve(points, n):
    """piecewise-linear envelope over n samples; points are (seconds, value)"""
    xs, ys = zip(*points)
    return np.interp(np.arange(n) / SR, xs, ys)

def segment(d, k, level, rate=None, depth=0.0035, near_trim=0.0):
    """one stretch of the truck's song for the video: d seconds, k = distance curve (0 far .. 1 near),
    level = volume curve, rate = playback-speed curve (spring running down). Curves are (seconds, value) lists.
    near_trim: extra cut (0.25 = 25 %) that grows as the truck gets near, leaving the far/muffled parts as they are."""
    n = int(SR * d)
    dry = phrase(int(d / LOOP) + 1)
    r = np.ones(len(dry))
    if rate is not None: r[:n] = curve(rate, n)
    x = tape(dry, depth, r)[:n]
    kc = curve(k, n)
    return distance_mix(x, kc) * curve(level, n) * (1 - near_trim * kc)

def main(out):
    base = speaker(tape(phrase(2)))
    n_loop = int(SR * LOOP * 2)
    loop = stereo(base, 0.3)[:, :n_loop]
    tail = stereo(base, 0.3)[:, n_loop: n_loop + int(SR * 1.5)]      # wrap the reverb tail into the start: seamless loop
    loop[:, : tail.shape[1]] += tail
    write_wav(f'{out}/truck_theme_loop.wav', norm(loop))

    # arrives: 11 s, approaches, eases to a stop (music slows ~4% for the last second)
    d = 11.0; n = int(SR * d); t = np.arange(n) / SR
    rate = 1.0 - 0.04 * np.clip((t - 9.6) / 1.4, 0, 1)
    dry = tape(phrase(2)[: n + SR], rate=np.concatenate([rate, np.ones(SR)]))[:n]
    k = np.clip(t / 9.5, 0, 1) ** 1.2
    arr = distance_mix(dry, k) * np.minimum(1, (d - t) / 0.4)
    write_wav(f'{out}/truck_arrives.wav', norm(arr))

    # leaves: 11 s, starts close, the spring runs down (speed 1 -> 0.6, pitch sinks), drifts away
    t = np.arange(n) / SR
    rate = 1.0 - 0.4 * np.clip(t / d, 0, 1) ** 1.6
    dry = tape(phrase(2)[: n + SR], rate=np.concatenate([rate, np.ones(SR)]), depth=0.005)[:n]
    k = np.clip(1 - t / 10.5, 0, 1) ** 1.3
    lea = distance_mix(dry, k) * np.minimum(1, (d - t) / 1.5)
    write_wav(f'{out}/truck_leaves.wav', norm(lea))

    gap = np.zeros((2, int(SR * 0.6)))
    prev = np.concatenate([norm(arr), gap, norm(loop), gap, norm(lea)], axis=1)
    write_wav(f'{out}/_preview.wav', prev)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{out}/_preview.wav', '-af', 'loudnorm=I=-16:TP=-1.5',
                    '-ar', '48000', '-b:a', '256k', f'{out}/truck_music_preview.mp3'], check=True)

if __name__ == '__main__':
    main(sys.argv[1])
