#!/usr/bin/env python3
"""Short #6 SFX layer 2 (Harish 2026-12-15 22:56 UTC: "add SFX for everything... professional"):
ambience beds per place, a whoosh on every whip cut, camera-rise swooshes, footsteps, small foley.
Mixed on top of make_short06_audio.py's output (voice + the 22 approved spots).
usage: make_short06_sfx_layer2.py BASE.wav OUT.wav"""
import subprocess, sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.join(HERE, '..', 'assets', 'sfx', 'short06'); SR = 48000
def load(path):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'])
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
def db(x): return 10 ** (x / 20)
_c = {}
def sfx(n):
    if n not in _c: _c[n] = load(os.path.join(SFX, n + '.mp3'))
    return _c[n]
def onset(a):
    m = np.abs(a).max(1); pk = m.max(); return int(np.argmax(m > pk * db(-30)))
def peak_at(a): return int(np.argmax(np.abs(a).max(1)))
def fade(a, fi, fo):
    a = a.copy(); n = len(a); i = min(int(fi * SR), n); o = min(int(fo * SR), n)
    if i: a[:i] *= np.linspace(0, 1, i)[:, None]
    if o: a[n - o:] *= np.linspace(1, 0, o)[:, None]
    return a
# one-shots: (file, time the sound lands, level dB after -3 dB peak normalise, max length s or None, what)
SHOTS_T = [(0, 'street-day'), (2.8667, 'street-day'), (4.60, 'room-day'), (8.12, 'street-day'), (10.10, 'room-day'), (13.12, 'street-night'),
           (16.00, 'room-night'), (17.34, 'street-night'), (19.16, 'room-night'), (21.26, 'room-night'), (22.50, 'room-day'), (23.44, 'room-night'),
           (27.64, 'bed'), (29.52, 'street-night'), (34.42, 'room-day'), (37.28, 'room-day'), (39.84, 'room-day'), (44.32, 'room-day'), (47.70, 'room-day'),
           (49.70, 'room-night'), (51.00, 'street-night'), (55.58, 'street-night'), (60.12, 'bed'), (61.94, 'street-night'), (65.96, 'street-night'),
           (67.22, 'street-day'), (70.58, 'street-day'), (74.22, 'bed'), (75.76, 'bed'), (78.64, 'bed'), (80.48, 'street-night'), (82.46, 'street-night'),
           (85.00, 'street-night'), (86.14, 'room-night'), (89.54, 'room-night'), (95.02, 'room-night'), (101.10, 'room-night'), (106.98, 'room-night'),
           (109.18, 'room-night'), (112.76, 'room-night'), (114.46, 'room-night'), (120.16, 'street-day'), (125.26, 'bed'), (128.54, 'bed')]
NO_WHIP = {2.8667, 22.50}   # C1->C2 clean cut, C9b night->day is one glide
AMB = {'street-day': ('amb_street_day', -37), 'street-night': ('amb_street_night', -36), 'room-day': ('amb_room', -39),
       'room-night': ('amb_room', -43), 'bed': ('amb_bedroom', -40)}   # target RMS dBFS
ONE = [
  ('fly_by', 3.15, -17, None, 'C2 the friend flies past in the drone'),
  ('hand_fire', 3.0, -24, 1.6, 'C2 Sam\'s fire hands crackle'),
  ('hand_fire', 7.25, -22, 2.8, 'C3 the flames on Sam\'s hands keep burning'),
  ('box_down', 19.95, -16, None, 'C9a Jake sets the box down by the tree'),
  ('steps_wood', 20.35, -22, 0.9, 'C9a Jake walks away'),
  ('sheets_sit', 22.62, -17, None, 'C9b the kid sits up in bed'),
  ('soot_whoosh', 26.55, -14, None, 'C10 "it takes you instead": gone in soot'),
  ('whoosh_rise', 33.3, -21, None, 'C12 camera rises to the street going dark'),
  ('whoosh_rise', 34.5, -23, None, 'P1 camera rise over the gift'),
  ('kids_laugh', 40.10, -15, 3.2, 'P3 "Everyone laughed"'),
  ('whoosh_rise', 46.20, -20, None, 'P4a camera rides the jump'),
  ('fly_by', 46.80, -19, None, 'P4a the Superman leap'),
  ('sofa_strain', 47.90, -13, 2.0, 'P4b Jake strains at the sofa'),
  ('tree_lights', 50.35, -14, None, 'P5 "night came": the tree lights come on'),
  ('whoosh_rise', 51.15, -22, None, 'P6 crane up to the drone'),
  ('steps_snow', 52.65, -18, 1.25, 'P6 the kid walks to his door'),
  ('lights_off', 54.20, -16, 3.5, 'P6 "turned off the lights": the houses go dark'),
  ('sheets_sit', 60.25, -19, None, 'P8 Jake sits up in bed'),
  ('scream_far', 62.10, -11, None, 'P9 "Then a scream"'),
  ('door_open', 67.40, -15, 2.5, 'P11 the kids come out in the morning'),
  ('steps_snow', 67.90, -16, 2.4, 'P11 footsteps down to the shoes'),
  ('steps_snow', 80.55, -13, 1.9, 'Q2a Jake trudges through the snow'),
  ('lights_off', 83.70, -18, 2.8, 'Q2b the houses go dark behind it'),
  ('bells_tremble', 90.70, -19, 2.0, 'Q4b "hundreds of little bells"'),
  ('taker_walk_wood', 95.10, -13, 3.8, 'Q5 "It walked right past me"'),
  ('box_grab', 101.22, -12, 1.2, 'Q6 "I grabbed my empty box"'),
  ('bells_tremble', 107.20, -11, 2.2, 'Q7 "it looked scared": bells trembling'),
  ('void_rumble', 112.80, -10, None, 'Q8b the bottomless dark inside the box'),
  ('whoosh_rise', 120.25, -19, None, 'Q10 fast drone rise over the street'),
  ('kids_cheer', 120.55, -19, 4.6, 'Q10 the kids use their powers'),
  ('hand_fire', 121.0, -23, 2.5, 'Q10 fire powers'),
  ('fly_by', 122.0, -20, None, 'Q10 a flyer passes'),
  ('box_twitch', 130.80, -12, None, 'Q11b the taped box twitches'),
]
def main(base, out):
    mix = load(base); N = len(mix); lay = np.zeros_like(mix)
    def put(a, at):
        s = int(at * SR); e = min(N, s + len(a))
        if s < N and e > s: lay[s:e] += a[:e - s]
    # ambience beds, 0.25 s crossfades at place changes (same bed continues through same-place cuts)
    segs = []
    for i, (t0, p) in enumerate(SHOTS_T):
        t1 = SHOTS_T[i + 1][0] if i + 1 < len(SHOTS_T) else N / SR
        if segs and segs[-1][2] == p: segs[-1][1] = t1
        else: segs.append([t0, t1, p])
    for t0, t1, p in segs:
        f, rms = AMB[p]; a = sfx(f); n = int((t1 - t0 + 0.5) * SR)
        off = int((t0 * 7.3 % 10) * SR) % max(1, len(a) - SR)   # start at a different point each time
        loop = np.concatenate([a[off:]] + [a] * (n // len(a) + 2))[:n]
        r = np.sqrt((loop ** 2).mean()) + 1e-9; loop = loop * (db(rms) / r)
        put(fade(loop, 0.25 if t0 > 0 else 0.05, 0.25), max(0, t0 - 0.12))
    # whoosh on each whip cut: whoosh peak lands on the cut
    w = sfx('whoosh_fast'); wpk = peak_at(w); wn = w * (db(-19) / np.abs(w).max())
    for t0, _ in SHOTS_T[1:]:
        if t0 in NO_WHIP: continue
        put(wn, t0 - wpk / SR)
    for f, t, g, mx, _ in ONE:
        a = sfx(f); a = a[onset(a):]
        if mx: a = fade(a[:int(mx * SR)], 0.01, min(0.35, mx / 3))
        else: a = fade(a, 0.005, 0.3)
        a = a * (db(g - 3) / (np.abs(a).max() + 1e-9)); put(a, t)
    m = mix + lay
    pk = np.abs(m).max()
    if pk > 0.98: m *= 0.98 / pk
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', out], input=m.astype(np.float32).tobytes(), check=True)
    print('wrote', out, len(ONE), 'one-shots,', sum(1 for t, _ in SHOTS_T[1:] if t not in NO_WHIP), 'cut whooshes,', len(segs), 'ambience segments')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
