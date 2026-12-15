#!/usr/bin/env python3
"""Short #6 audio: the approved voice + sound effects placed on the on-screen events.
SFX are ElevenLabs sound-effects v3 generations (assets/sfx/short06/). Each spot = (id, file, event time s, gain dB, what happens).
The event time is when the sound's first audible moment should land; ONSET is the silence at the head of each file.
usage: make_short06_audio.py VOICE.wav OUT.wav [--only 1,2,5] [--skip 3,4]"""
import subprocess, sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.join(HERE, '..', 'assets', 'sfx', 'short06')
ONSET = {'bell_drop': 0.31, 'bells_steps': 0.47, 'box_shake': 0.28, 'chimney_pour': 0.6, 'climb_out': 0.43, 'distant_bells': 0.49, 'door_burst': 0.0,
         'door_in': 0.23, 'fire_ignite': 0.21, 'fire_out': 0.29, 'leap_land': 0.62, 'lid_hum': 0.45, 'lid_slam': 0.32, 'mercury_drips': 0.49,
         'muffled_bells': 0.51, 'paper_tear': 0.27, 'shimmer': 0.38, 'speed_skid': 0.3, 'vortex': 1.12}
PEAK = {'bell_drop': -6.1, 'bells_steps': -13.4, 'box_shake': -1.4, 'chimney_pour': -24.0, 'climb_out': -13.8, 'distant_bells': -24.3, 'door_burst': -4.3, 'door_in': -23.6,
        'fire_ignite': -7.4, 'fire_out': -26.2, 'leap_land': -8.1, 'lid_hum': -1.2, 'lid_slam': -0.7, 'mercury_drips': -3.7, 'muffled_bells': -12.0, 'paper_tear': -16.7,
        'shimmer': -27.7, 'speed_skid': -0.3, 'vortex': -11.4}
SPOTS = [
  (1, 'paper_tear', 0.95, -11, 'C1 the kid tears open his special gift'),
  (22, 'shimmer', 2.05, -13, 'C1 "open": the gold power bursts out of the box'),
  (2, 'fire_ignite', 7.00, -12, 'C3 "his hands caught fire": Sam\'s hands burst into flame'),
  (3, 'speed_skid', 8.20, -12, 'C4 "super speed": Tommy streaks in and skids in the snow'),
  (4, 'fire_out', 11.38, -13, 'C5 "nobody likes to talk about": Sam\'s fire goes out'),
  (5, 'mercury_drips', 16.05, -17, 'C7 "to take the powers back": drips fall into the fireplace'),
  (6, 'bells_steps', 29.52, -10, 'C12 "Bells. Slow, heavy bells": the Taker\'s heavy footsteps'),
  (7, 'paper_tear', 35.01, -10, 'P1 "I opened my first gift": the paper tears'),
  (8, 'box_shake', 38.06, -15, 'P2 "Nothing.": Jake shakes the empty box'),
  (9, 'leap_land', 46.80, -14, 'P4a "Jumping, flying": the Superman leap and landing'),
  (10, 'door_in', 53.75, -12, 'P6 "went to bed": the kid goes in and the door shuts'),
  (11, 'distant_bells', 61.20, -13, 'P8 "I heard the bells": far-off bells outside the window'),
  (12, 'door_burst', 62.20, -9, 'P9 "Then a scream": Tommy\'s door bursts open, he speeds off'),
  (13, 'bell_drop', 66.54, -9, 'P10 "the bells stopped": one bell thuds into the snow'),
  (14, 'bells_steps', 83.20, -15, 'Q2b "the bells came down his street": the Taker walks the road'),
  (15, 'chimney_pour', 85.45, -11, 'Q3 "Then the chimney": it pours itself down the flue'),
  (16, 'climb_out', 86.40, -12, 'Q4a "climbed out of the fireplace": scraping, bells'),
  (17, 'fire_ignite', 99.90, -12, 'Q5 "Sam\'s hands started to burn"'),
  (18, 'lid_hum', 109.64, -13, 'Q8a "my box wasn\'t empty": the lid lifts, gold light'),
  (19, 'vortex', 116.20, -10, 'Q9 "got pulled in, bells and all": the suction vortex'),
  (20, 'lid_slam', 119.06, -7, 'Q9 "I slammed the lid"'),
  (21, 'muffled_bells', 130.98, -14, 'Q11b "I can hear the bells": bells inside the taped box'),
]
if __name__ == '__main__':
    voice, out = sys.argv[1], sys.argv[2]; only = skip = None
    if '--only' in sys.argv: only = {int(x) for x in sys.argv[sys.argv.index('--only') + 1].split(',')}
    if '--skip' in sys.argv: skip = {int(x) for x in sys.argv[sys.argv.index('--skip') + 1].split(',')}
    spots = [s for s in SPOTS if (only is None or s[0] in only) and (skip is None or s[0] not in skip)]
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', voice]).decode())
    args = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', voice]; fl = []
    for k, (n, f, t, g, _) in enumerate(spots):
        args += ['-i', os.path.join(SFX, f + '.mp3')]; st = max(0.0, t - ONSET[f]); d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(SFX, f + '.mp3')]).decode())
        gain = g - PEAK[f] - 3   # normalise each file to a -3 dB peak, then the spot's level
        fl.append(f'[{k + 1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={gain}dB,afade=t=out:st={max(0, d - 0.35):.2f}:d=0.35,adelay={int(st * 1000)}|{int(st * 1000)}[s{k}]')
    fl.append('[0:a]aresample=48000,aformat=channel_layouts=stereo[v]')
    fl.append('[v]' + ''.join(f'[s{k}]' for k in range(len(spots))) + f'amix=inputs={len(spots) + 1}:duration=first:normalize=0,alimiter=limit=0.95[m]')
    args += ['-filter_complex', ';'.join(fl), '-map', '[m]', '-t', f'{dur:.3f}', '-c:a', 'pcm_s16le', out]
    subprocess.run(args, check=True); print('wrote', out, len(spots), 'spots')
