"""Colour maths shared by color_check.py and grade.py. Needs only numpy and Pillow (and ffmpeg for films)."""
import json, subprocess
import numpy as np
from PIL import Image, ImageDraw

M = np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]])
WHITE = np.array([.9505, 1., 1.089])


def lab(rgb):
    """0-255 picture -> CIE Lab. L 0-100 lightness, hypot(a, b) = strength of colour."""
    v = np.asarray(rgb, np.float64) / 255
    v = np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4)
    t = v @ M.T / WHITE
    f = np.where(t > .008856, np.cbrt(t), 7.787 * t + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def unlab(x):
    fy = (x[..., 0] + 16) / 116
    f = np.stack([fy + x[..., 1] / 500, fy, fy - x[..., 2] / 200], -1)
    t = np.where(f ** 3 > .008856, f ** 3, (f - 16 / 116) / 7.787) * WHITE
    v = np.clip(t @ np.linalg.inv(M).T, 0, 1)
    return np.where(v <= .0031308, v * 12.92, 1.055 * v ** (1 / 2.4) - .055) * 255


def hue(x):
    return np.degrees(np.arctan2(x[..., 2], x[..., 1])) % 360


def chroma(x):
    return np.hypot(x[..., 1], x[..., 2])


# Lab hue angles in plain words
NAMES = [(15, 'pink-red'), (48, 'red'), (72, 'orange'), (100, 'yellow'), (125, 'lime'), (165, 'green'),
         (215, 'teal'), (270, 'sky blue'), (300, 'blue'), (325, 'purple'), (350, 'magenta'), (361, 'pink-red')]


def name(c):
    L, C, h = c[0], np.hypot(c[1], c[2]), np.degrees(np.arctan2(c[2], c[1])) % 360
    if C < 9:
        return 'black' if L < 18 else 'dark grey' if L < 40 else 'grey' if L < 72 else 'white'
    n = next(n for t, n in NAMES if h < t)
    if n in ('orange', 'yellow', 'red') and L < 45 and C < 40:
        n = 'brown'
    return ('dark ' if L < 32 else 'pale ' if L > 72 and C < 35 else '') + n


def palette(px, k=5, seed=1):
    """Main colours: list of (share, Lab), biggest first."""
    px = px.reshape(-1, 3)
    r = np.random.default_rng(seed)
    if len(px) > 6000:
        px = px[r.choice(len(px), 6000, replace=False)]
    c = [px[r.integers(len(px))]]
    for _ in range(k - 1):
        d = np.min([((px - q) ** 2).sum(1) for q in c], 0)
        c.append(px[np.argmax(d * r.random(len(px)) ** .3)])
    c = np.array(c)
    for _ in range(12):
        w = np.argmin(((px[:, None] - c[None]) ** 2).sum(2), 1)
        c = np.array([px[w == i].mean(0) if (w == i).any() else c[i] for i in range(k)])
    n = np.bincount(w, minlength=k) / len(w)
    return [(float(n[i]), c[i]) for i in np.argsort(-n) if n[i] > .01]


def load(path, w=360):
    im = Image.open(path).convert('RGB')
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)


def frames(video, numbers, w=270):
    """The pictures with these numbers. Reads the film once, keeps one picture in memory at a time."""
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'json', video],
                       capture_output=True, text=True, check=True).stdout
    s = json.loads(o)['streams'][0]
    h = round(s['height'] * w / s['width'] / 2) * 2
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', video, '-vf', f'scale={w}:{h}:flags=area', '-fps_mode', 'passthrough',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    want, out, i = set(numbers), {}, 0
    while len(out) < len(want):
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3:
            break
        if i in want:
            out[i] = np.frombuffer(b, np.uint8).reshape(h, w, 3).copy()
        i += 1
    p.stdout.close()
    p.kill()
    p.wait()
    missing = want - set(out)
    if missing:
        raise SystemExit(f'The film has only {i} pictures, but the clip list asks for picture {max(missing)}: wrong clip list?')
    return out


def mask(points, size):
    """points = [[x%, y%], ...] of the picture; two points = a box."""
    w, h = size
    p = [(x / 100 * w, y / 100 * h) for x, y in points]
    im = Image.new('L', size)
    d = ImageDraw.Draw(im)
    d.rectangle([*p[0], *p[1]], fill=255) if len(p) == 2 else d.polygon(p, fill=255)
    return np.asarray(im) > 0


def grow(m, r):
    """Mask made r pixels bigger on every side."""
    r = max(1, int(r))
    for ax in (0, 1):
        p = [(r + 1, r) if i == ax else (0, 0) for i in (0, 1)]
        c = np.cumsum(np.pad(m.astype(np.int32), p), ax)
        n = m.shape[ax]
        m = np.take(c, np.arange(n) + 2 * r + 1, ax) - np.take(c, np.arange(n), ax) > 0
    return m


def separation(x, m, skip=None):
    """How well one figure stands out. x = Lab picture, m = its mask, skip = areas that are not background (title, other people).
    shared  % of the figure's colour that the background has too (hues, weighted by strength)
    dL      lightness: figure minus the background right around it
    dE      how different the two average colours are"""
    h, w = m.shape
    not_bg = m if skip is None else m | skip
    bg = ~grow(not_bg, max(1, w // 120))
    ring = bg & grow(m, w * .10)
    if ring.sum() < 50:
        ring = bg
    fig = m

    def hist(px):
        c = chroma(px)
        c = np.where(c > 12, c, 0)                      # greys have no colour to share
        g = np.histogram(hue(px), 72, (0, 360), weights=c)[0] / len(px)
        k = np.array([.15, .5, 1, .5, .15])
        return sum(np.roll(g, i - 2) * k[i] for i in range(5)) / k.sum()
    # Background close to the figure counts, not a flower in the far corner
    near = bg & grow(m, w * .25)
    F, B = hist(x[fig]), hist(x[near if near.sum() > 50 else bg])
    shared = np.minimum(F, B).sum() / max(F.sum(), 1.5) * 100
    a, b = x[fig].mean(0), x[ring].mean(0)
    return dict(shared=round(float(shared)), dL=round(float(a[0] - b[0])), dE=round(float(np.linalg.norm(a - b))))


def numbers(rgb):
    """The colour of one whole picture."""
    x = lab(rgb)
    c, L = chroma(x), x[..., 0]
    g = np.histogram(hue(x), 72, (0, 360), weights=np.where(c > 8, c, 0))[0]
    win = np.array([np.roll(g, -i)[:12].sum() for i in range(72)]) / max(g.sum(), 1e-9)   # best 60 degree slice
    i = int(win.argmax())
    lo, mid, hi = np.percentile(L, [5, 50, 95])
    # how much of the picture is strongly coloured
    return dict(strength=round(float(c.mean()), 1), vivid=round(float((c > 55).mean() * 100)), one=round(float(win[i] * 100)),
                one_hue=round((i * 5 + 30) % 360), dark=round(float(lo)), mid=round(float(mid)), bright=round(float(hi)),
                mean=[round(float(v), 1) for v in x.reshape(-1, 3).mean(0)])
