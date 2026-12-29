#!/usr/bin/env python3
"""Colour grading for a finished picture or film. Never changes the input file.

  grade.py picture IN.jpg OUT.jpg --look fear
  grade.py film IN.mp4 OUT.mp4 --plan plan.json [--from 30 --to 45]
  grade.py cube fear.cube --look fear

plan.json = [{"start": 0, "end": 83, "look": "fear", "amount": 1, "fix": {...}}, ...]
start / end = picture numbers, end is not included. Pictures in no part stay as they are. Parts may not overlap.
One part = one fixed colour table, so the colour cannot flicker inside a part. Cut parts only where the film cuts.

fix (optional, the colourist's "qualifier"): change only one group of colours, everything else stays.
  {"hue": [20, 75], "strength": [10, 48], "light": [0, 100], "to_hue": 320, "times": 0.6, "lift": 0}
  hue / strength / light = which colours (Lab hue degrees, Lab chroma, lightness)
  to_hue = turn them to this hue, times = colour strength x this, lift = lighter (+) or darker (-)
A list of fixes is allowed. Colour tables cannot tell two things of the same colour apart: that is repaired in Studio.
"""
import argparse, json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image
from colorlib import lab, unlab, hue, chroma

HERE = os.path.dirname(os.path.abspath(__file__))
LOOKS = {k: v for k, v in json.load(open(os.path.join(HERE, 'looks.json'))).items() if not k.startswith('_')}


def inside(v, lo, hi, soft):
    """1 inside lo..hi, fading to 0 over soft."""
    return np.clip(np.minimum(v - lo, hi - v) / soft + 1, 0, 1)


def apply(rgb, look='clean', amount=1.0, fix=None):
    if look not in LOOKS:
        raise SystemExit(f'No look called "{look}". There are: {", ".join(LOOKS)}')
    p, x = LOOKS[look], lab(rgb)
    for f in ([fix] if isinstance(fix, dict) else fix or []):
        lo, hi = f.get('hue', [0, 360])
        mid, half = (lo + ((hi - lo) % 360 or 360) / 2) % 360, ((hi - lo) % 360 or 360) / 2
        far = np.abs((hue(x) - mid + 180) % 360 - 180)
        c = chroma(x)
        w = np.ones_like(c) if half >= 180 else np.clip((half - far) / 12 + 1, 0, 1)
        w = w * inside(c, *f.get('strength', [6, 200]), f.get('soft', 8)) * inside(x[..., 0], *f.get('light', [0, 100]), 10)
        a = x[..., 1:]
        if 'to_hue' in f:
            t = np.radians(f['to_hue'])
            a = c[..., None] * np.array([np.cos(t), np.sin(t)])
        a = a * f.get('times', 1)
        x[..., 1:] += w[..., None] * (a - x[..., 1:])
        x[..., 0] += w * f.get('lift', 0)
    L = x[..., 0].copy()
    # contrast round the middle, soft at both ends: black stays black, white is never pushed into burnt out
    s = np.clip(L / 100, 0, 1)
    bend = 4 * s * (1 - s)
    new = L + bend * (p['exposure'] + (p['contrast'] - 1) * (L - 45)) * amount
    x[..., 0] = np.clip(new, 0, 100)
    x[..., 1:] *= 1 + (p['strength'] - 1) * amount
    dark = np.clip(1 - L / 60, 0, 1) * np.clip(L / 8, 0, 1)
    light = np.clip((L - 40) / 30, 0, 1) * np.clip((100 - L) / 18, 0, 1)      # pure white (hero's skin) stays white
    x[..., 1:] += (dark[..., None] * np.array(p['shadows']) + light[..., None] * np.array(p['lights'])) * amount
    return unlab(x)


def cube(path, n=33, **k):
    g = np.linspace(0, 255, n)
    b, gr, r = np.meshgrid(g, g, g, indexing='ij')
    out = apply(np.stack([r, gr, b], -1), **k).reshape(-1, 3) / 255
    with open(path, 'w') as f:
        f.write(f'LUT_3D_SIZE {n}\n')
        np.savetxt(f, out, '%.6f')


def film(src, dst, plan, start=None, end=None, mbps=None):
    plan = sorted(plan, key=lambda p: p['start'])
    for p, q in zip(plan, plan[1:]):
        if q['start'] < p['end']:
            raise SystemExit(f"Two parts overlap at picture {q['start']}")
    if os.path.abspath(src) == os.path.abspath(dst):
        raise SystemExit('OUT must be a new file.')
    info = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate,height', '-of', 'json', src],
                                     capture_output=True, text=True, check=True).stdout)['streams'][0]
    a, b = info['r_frame_rate'].split('/')
    fps, big = int(a) / int(b), info['height'] >= 3000
    with tempfile.TemporaryDirectory() as d:
        made, chain = {}, ['scale=in_color_matrix=auto:out_color_matrix=auto,format=gbrp']
        for p in plan:
            k = dict(look=p.get('look', 'clean'), amount=p.get('amount', 1.0), fix=p.get('fix'))
            key = json.dumps(k, sort_keys=True)
            if key not in made:
                made[key] = os.path.join(d, f'{len(made)}.cube')
                cube(made[key], **k)
            chain.append(f"lut3d=file={made[key]}:enable='between(n,{p['start']},{p['end'] - 1})'")
        if start is not None or end is not None:
            s, e = start or 0, end if end is not None else 1e9
            chain.append(f"select='between(n,{round(s * fps)},{round(e * fps) - 1})'")
            audio = ['-ss', str(s), *(['-to', str(end)] if end is not None else []), '-i', src]
        else:
            audio = ['-i', src]
        # number the pictures again from 0: otherwise ffmpeg may double the first one and every cut is one picture late
        chain.append(f"setpts=N/({info['r_frame_rate']})/TB")
        chain.append('scale=out_color_matrix=bt709:out_range=tv,format=yuv420p')
        rate = f'{mbps or 48}M'
        q = ['-b:v', rate, '-maxrate', '55M', '-bufsize', '96M'] if big or mbps else ['-crf', '17']
        open(os.path.join(d, 'f'), 'w').write(','.join(chain))
        # upload format of the project: High profile, 2 B-frames, closed GOP 15, fast start, no edit list
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, *audio, '-map', '0:v:0', '-map', '1:a:0?', '-filter_script:v', os.path.join(d, 'f'),
                        '-fps_mode', 'passthrough', '-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', *q, '-bf', '2', '-g', '15', '-flags', '+cgop',
                        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000',
                        '-use_editlist', '0', '-movflags', '+faststart+negative_cts_offsets', dst], check=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('what', choices=['picture', 'film', 'cube'])
    ap.add_argument('files', nargs='+')
    ap.add_argument('--look', default='clean')
    ap.add_argument('--amount', type=float, default=1)
    ap.add_argument('--fix', help='JSON')
    ap.add_argument('--plan')
    ap.add_argument('--from', dest='start', type=float)
    ap.add_argument('--to', dest='end', type=float)
    ap.add_argument('--mbps', type=float)
    o = ap.parse_args()
    k = dict(look=o.look, amount=o.amount, fix=json.loads(o.fix) if o.fix else None)
    if o.what == 'cube':
        cube(o.files[0], **k)
    elif o.what == 'picture':
        if os.path.abspath(o.files[0]) == os.path.abspath(o.files[1]):
            sys.exit('OUT must be a new file.')
        a = np.asarray(Image.open(o.files[0]).convert('RGB'))
        out = np.concatenate([apply(r, **k) for r in np.array_split(a, max(1, len(a) // 400))])
        Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(o.files[1], quality=94, subsampling=0)
    else:
        film(o.files[0], o.files[1], json.load(open(o.plan)), o.start, o.end, o.mbps)
