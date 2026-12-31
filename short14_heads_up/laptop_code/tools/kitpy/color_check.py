#!/usr/bin/env python3
"""Colour check for thumbnails and films.

  color_check.py picture THUMB.jpg --figures thumb_figures.json --sheet out.jpg
  color_check.py film FILM.mp4 --clips clips.json [--figures film_figures.json] [--only 15-32] --sheet out.jpg --report out.json

figures.json for a picture: {"monster": [[x, y], ...], "hero": [...], "title": [[x1, y1], [x2, y2]]}
  x and y in percent of the picture (0-100, from the top left). Two points = a box, more = an outline. Later figures
  stand IN FRONT of earlier ones. "title" and names starting with "skip" are not judged and not counted as background.
figures.json for a film: {"22": {"monster": [...]}, ...}   clip number -> figures in the middle picture of that clip
clips.json: a list of {"startFrame", "endFrame"} (+ "n", "place") as our clip plans have it; endFrame is not included.
A flag means LOOK, not "wrong": the story can want it.
"""
import argparse, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from colorlib import lab, name, palette, load, frames, mask, separation, numbers, unlab


def font(s):
    return ImageFont.load_default(s)


def verdict(s):
    if s['shared'] >= 65 and abs(s['dL']) < 30:
        return 'BLENDS'
    if s['shared'] >= 65 or s['shared'] >= 50 and abs(s['dL']) < 25 or abs(s['dL']) < 8 and s['dE'] < 18:
        return 'WEAK'
    return 'STANDS OUT'


def judge(rgb, figures):
    x, size = lab(rgb), (rgb.shape[1], rgb.shape[0])
    m = {k: mask(v, size) for k, v in figures.items()}
    keys, out = list(m), {}
    for i, k in enumerate(keys):
        if k == 'title' or k.startswith('skip'):
            continue
        skip = np.zeros(x.shape[:2], bool)
        for j, o in enumerate(keys):
            if j > i or o == 'title' or o.startswith('skip'):
                skip |= m[o]
        s = separation(x, m[k] & ~skip, skip)
        out[k] = dict(s, verdict=verdict(s), colours=[f'{name(c)} {n * 100:.0f}%' for n, c in palette(x[m[k] & ~skip], 4)[:3]])
    return out


# Limits: SensBlox (61 pictures of Stairway) and Baseplate (16 best Shorts) both stay inside them in about 95 of 100 pictures
def flags(n):
    f = []
    if n['one'] >= 90 and n['strength'] >= 28:
        f.append('ONE COLOUR')
    if n['strength'] > 32:
        f.append('TOO COLOURFUL')
    if n['bright'] - n['dark'] < 42:
        f.append('FLAT')
    if n['mid'] < 16 or n['bright'] < 45:
        f.append('TOO DARK')
    return f


def bar(pal, w, h):
    im, x = Image.new('RGB', (w, h)), 0.
    d, tot = ImageDraw.Draw(im), sum(p for p, _ in pal)
    for p, c in pal:
        rgb = tuple(int(v + .5) for v in unlab(np.asarray(c)[None])[0])
        d.rectangle((round(x), 0, round(x + p / tot * w), h), fill=rgb)
        x += p / tot * w
    return im


def picture(path, figures, sheet):
    im = load(path, 540)
    a = np.asarray(im)
    small = np.asarray(im.resize((360, round(im.height * 360 / 540)), Image.LANCZOS))
    n, j = numbers(small), judge(small, figures)
    pal = palette(lab(small), 6)
    print(f"{os.path.basename(path)}: colour strength {n['strength']}, dark {n['dark']} / middle {n['mid']} / bright {n['bright']}")
    print('  main colours: ' + ', '.join(f'{name(c)} {p * 100:.0f}%' for p, c in pal))
    for k, s in j.items():
        print(f"  {k}: {s['verdict']} (background has {s['shared']}% of its colour, lightness {s['dL']:+d}) = {', '.join(s['colours'])}")
    if sheet:
        w, h = im.size
        S = Image.new('RGB', (w * 3 + 330, h + 110), (24, 24, 24))
        d = ImageDraw.Draw(S)
        for i, (t, v) in enumerate([('colour', im), ('only light and dark', im.convert('L').convert('RGB')), ('eyes half closed', im.filter(ImageFilter.GaussianBlur(14)))]):
            S.paste(v, (i * (w + 10), 40))
            d.text((i * (w + 10) + 8, 8), t, fill='white', font=font(22))
        d.text((w * 3 + 38, 8), 'phone size', fill='white', font=font(22))
        S.paste(im.resize((200, round(h * 200 / w)), Image.LANCZOS), (w * 3 + 60, 40))
        S.paste(im.resize((90, round(h * 90 / w)), Image.LANCZOS), (w * 3 + 115, 60 + round(h * 200 / w)))
        S.paste(bar(pal, S.width, 50), (0, h + 60))
        S.save(sheet, quality=90)
    return dict(n, figures=j)


def film(path, clips, figs, only, sheet, report):
    clips = [dict(c, n=c.get('n', i + 1)) for i, c in enumerate(clips)]
    if only:
        want = set()
        for p in only.split(','):
            a, _, b = p.partition('-')
            want |= set(range(int(a), int(b or a) + 1))
        clips = [c for c in clips if c['n'] in want]
    pic = {c['n']: (c['startFrame'] + c['endFrame'] - 1) // 2 for c in clips}
    F = frames(path, pic.values())
    out, last, dominant = [], None, []
    for c in clips:
        rgb = F[pic[c['n']]]
        n = numbers(rgb)
        f = flags(n)
        j = judge(rgb, figs.get(str(c['n']), {}))
        f += [f"{k} {s['verdict']}" for k, s in j.items() if s['verdict'] != 'STANDS OUT']
        if last and c.get('place') and c['place'] == last[0] and np.linalg.norm(np.subtract(n['mean'], last[1])) > 14:
            f.append('COLOUR JUMP')                       # same place, next clip, another colour
        last = (c.get('place'), n['mean'])
        dominant.append(palette(lab(rgb[::3, ::3]), 4))
        out.append(dict(n=c['n'], place=c.get('place'), numbers=n, figures=j, flags=f))
        if f:
            print(f"clip {c['n']:>3}  {', '.join(f)}   strength {n['strength']}, {n['one']}% one colour, dark/middle/bright {n['dark']}/{n['mid']}/{n['bright']}")
    print(f"{sum(bool(o['flags']) for o in out)} of {len(out)} clips to look at. Middle colour strength {np.median([o['numbers']['strength'] for o in out]):.0f} (SensBlox 18, Baseplate 16).")
    if report:
        json.dump(out, open(report, 'w'), indent=1)
    if sheet:
        base, ext = os.path.splitext(sheet)
        W, H, per = 165, 293, 48
        for s in range(0, len(clips), per):
            part = list(range(s, min(len(clips), s + per)))
            S = Image.new('RGB', (12 * (W + 4), -(-len(part) // 12) * (H + 34)), (24, 24, 24))
            d = ImageDraw.Draw(S)
            for i, k in enumerate(part):
                x, y = i % 12 * (W + 4), i // 12 * (H + 34)
                S.paste(Image.fromarray(F[pic[clips[k]['n']]]).resize((W, H), Image.LANCZOS), (x, y))
                S.paste(bar(dominant[k], W, 10), (x, y + H))
                fl = out[k]['flags']
                if fl:
                    d.rectangle((x, y, x + W - 1, y + H - 1), outline=(255, 40, 40), width=3)
                d.text((x + 2, y + H + 13), f"{clips[k]['n']} {', '.join(fl)}"[:27], fill=(255, 120, 120) if fl else (170, 170, 170), font=font(11))
            S.save(f'{base}_{s // per + 1}{ext}', quality=88)
        # colour script: the whole story as one strip, one column per clip, as wide as the clip is long
        tot = sum(c['endFrame'] - c['startFrame'] for c in clips)
        S, x = Image.new('RGB', (1920, 160)), 0.
        for c, p in zip(clips, dominant):
            w = (c['endFrame'] - c['startFrame']) / tot * 1920
            S.paste(bar(p, 160, max(1, round(x + w) - round(x))).rotate(-90, expand=True), (round(x), 0))
            x += w
        S.save(f'{base}_colour_script{ext}', quality=92)
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('what', choices=['picture', 'film'])
    ap.add_argument('file')
    for a in ('--figures', '--clips', '--only', '--sheet', '--report'):
        ap.add_argument(a)
    o = ap.parse_args()
    fig = json.load(open(o.figures)) if o.figures else {}
    if o.what == 'picture':
        r = picture(o.file, fig, o.sheet)
        if o.report:
            json.dump(r, open(o.report, 'w'), indent=1)
    else:
        if not o.clips:
            ap.error('film needs --clips')
        film(o.file, json.load(open(o.clips)), fig, o.only, o.sheet, o.report)
