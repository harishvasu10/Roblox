"""Cut Short #2's full render into one MP4 per shot (for Harish's approval), plus a review reel with shot numbers.

Usage: python3 tools/cut_short02_clips.py <frames_dir> <mix.wav> <out_dir>
Shot boundaries come from the SHOTS array in web/short02.html (story time) mapped to video time like oldT() inverted.
"""
import re, subprocess, sys, json
from pathlib import Path

FPS, BLACK_AT, DUR = 30, 144.95, 145.4
import os
TAG = os.environ.get('TAG', 'v6')
HOOK_NEW, HOOK_OLD0, HOOK_OLD = 3.13, 3.0, 6.43


def new_t(old):
    return (old - HOOK_OLD0) * HOOK_NEW / (HOOK_OLD - HOOK_OLD0) if old < HOOK_OLD else old - (HOOK_OLD - HOOK_NEW)


def old_t(n):          # exactly oldT() in web/short02.html (same float ops), so cuts land on the page's own frames
    return HOOK_OLD0 + n * (HOOK_OLD - HOOK_OLD0) / HOOK_NEW if n < HOOK_NEW else n + (HOOK_OLD - HOOK_NEW)


def shots():
    src = (Path(__file__).parent.parent / 'web/short02.html').read_text()
    body = src[src.index('const SHOTS = ['):]
    body = body[:body.index('];')]
    table = [(float(a), float(b), st, fn) for a, b, st, fn in re.findall(r"\[\s*([\d.]+),\s*([\d.]+),\s*'(\w+)',\s*(\w+)\s*\]", body)]
    per = []
    for f in range(round(DUR * FPS)):
        T = old_t(f / FPS) + 1e-4                       # same nudge as update() in the page
        k = next((i for i, (a, b, _, _) in enumerate(table) if a <= T < b), len(table) - 1)
        per.append(k)
    out = []
    for f, k in enumerate(per):
        if not out or out[-1][4] != k:
            out.append([f, f + 1, table[k][2], table[k][3], k])
        else:
            out[-1][1] = f + 1
    return [tuple(o[:4]) for o in out]


def run(args):
    subprocess.run(args, check=True)


def review(frames, mix, out, font):
    """Full-length review reel with 'SHOT NN' burned in, and a contact sheet (middle frame of every shot)."""
    from PIL import Image, ImageDraw, ImageFont
    sh = shots()
    draws = []
    for i, (f0, f1, _, _) in enumerate(sh, 1):
        draws.append(f"drawtext=fontfile={font}:text='SHOT {i:02d}':x=40:y=60:fontsize=64:fontcolor=white:borderw=5:bordercolor=black"
                     f":enable='between(n,{f0},{f1 - 1})'")
    run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(frames / 'f_%04d.png'), '-i', mix,
         '-vf', ','.join(draws), '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p',
         '-c:a', 'aac', '-b:a', '192k', '-t', f'{DUR:.2f}', str(out / f'short02_{TAG}_review_reel.mp4')])
    W, H, cols = 216, 384, 10
    rows = (len(sh) + cols - 1) // cols
    sheet = Image.new('RGB', (W * cols, H * rows), 'black'); d = ImageDraw.Draw(sheet)
    fnt = ImageFont.truetype(font, 34)
    for i, (f0, f1, _, _) in enumerate(sh):
        im = Image.open(frames / f'f_{(f0 + f1) // 2:04d}.png').convert('RGB').resize((W, H))
        x, y = (i % cols) * W, (i // cols) * H
        sheet.paste(im, (x, y)); d.text((x + 8, y + 6), f'{i + 1:02d}', font=fnt, fill='white', stroke_width=3, stroke_fill='black')
    sheet.save(out / f'short02_{TAG}_contact_sheet.jpg', quality=88)


if __name__ == '__main__':
    frames, mix, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    clips = out / 'clips'; clips.mkdir(parents=True, exist_ok=True)
    table = []
    for i, (f0, f1, setname, fn) in enumerate(shots(), 1):
        n = f1 - f0
        ss = f0 / FPS
        name = f'shot{i:02d}_at_{int(ss // 60)}m{int(ss % 60):02d}s.mp4'
        run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-start_number', str(f0), '-i', str(frames / 'f_%04d.png'),
             '-ss', f'{ss:.3f}', '-t', f'{n / FPS:.3f}', '-i', mix, '-frames:v', str(n),
             '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
             str(clips / name)])
        table.append({'shot': i, 'file': name, 'start': round(ss, 2), 'end': round(f1 / FPS, 2), 'set': setname, 'fn': fn})
        print(name, n, 'frames')
    (out / 'clips.json').write_text(json.dumps(table, indent=1))
    review(frames, mix, out, str(Path(__file__).parent.parent / 'assets/fonts/LilitaOne-Regular.ttf'))
