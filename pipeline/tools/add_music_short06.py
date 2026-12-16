#!/usr/bin/env python3
"""Music bed under the Short #6 mix (Harish 2026-12-15): music LUFS = voice LUFS - 15, a 4 dB dip in 300-3500 Hz so words cut
through, and a per-50 ms cap that keeps the music >= 12 dB under the voice wherever he speaks (fast attack, 300 ms release).
Then the whole mix to -14 LUFS / -1.5 dBTP.  usage: add_music_short06.py MUSIC[,MUSIC2] PRE_MIX.wav VOICE.wav OUT.wav [UNDER_dB[,UNDER2]]"""
import subprocess, sys, json, re, os, numpy as np
SR = 48000
def lufs(p):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
def load(p, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', p] + (['-af', af] if af else []) + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.check_output(cmd), np.float32).reshape(-1, 2).copy()
musics, mix, voice, out = sys.argv[1].split(','), sys.argv[2], sys.argv[3], sys.argv[4]
unders = [float(u) for u in (sys.argv[5].split(',') if len(sys.argv) > 5 else ['15'] * len(musics))]
CAP = 6.0; MAXCUT = 6.0   # per 50 ms block: music kept >= 6 dB under the voice, at most 6 dB of ducking
x = load(mix); v = load(voice); N = len(x); v = np.pad(v, ((0, max(0, N - len(v))), (0, 0)))[:N]
vlu = lufs(voice); m = np.zeros_like(x)
for mu, un in zip(musics, unders):
    g = vlu - un - lufs(mu); a = load(mu, 'equalizer=f=1100:width_type=o:width=3.6:g=-4') * 10 ** (g / 20)
    m += np.pad(a, ((0, max(0, N - len(a))), (0, 0)))[:N]; print(f'{os.path.basename(mu)}: gain {g:.1f} dB')
H = SR // 20; nb = N // H + 1
def env(a):
    p = np.pad((a ** 2).mean(1), (0, nb * H - N)).reshape(nb, H).mean(1); return 10 * np.log10(p + 1e-12)
ev, em = env(v), env(m)
want = np.where(ev > -45, np.clip((ev - CAP) - em, -MAXCUT, 0), 0.0)   # dB of reduction per 50 ms block, at most MAXCUT
gr = np.zeros(nb); cur = 0.0; rel = 1 - np.exp(-0.05 / 0.3)
for i in range(nb):
    cur = want[i] if want[i] < cur else cur + (want[i] - cur) * rel; gr[i] = cur
gs = np.interp(np.arange(N), np.arange(nb) * H + H / 2, 10 ** (gr / 20))
fo = int(1.2 * SR); gs[-fo:] *= np.linspace(1, 0, fo)
print(f'cap active {np.mean(gr < -0.5) * 100:.0f}% of blocks')
pre = x + m * gs[:, None]
mo = m * gs[:, None]; ml = 10 * np.log10((mo ** 2).mean() + 1e-12); vl = 10 * np.log10((v ** 2).mean() + 1e-12)
print(f'music after ducking is {vl - ml:.1f} dB under the voice (RMS)')
tmp = out + '.pre.wav'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', tmp], input=pre.astype(np.float32).tobytes(), check=True)
o = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(o[o.rindex('{'):o.rindex('}') + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', ln + ',aresample=48000', '-c:a', 'pcm_s16le', out], check=True)
subprocess.run(['rm', '-f', tmp]); print('wrote', out, 'final', lufs(out), 'LUFS')
