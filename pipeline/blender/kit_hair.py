"""Our own sculpts of the 7 Roblox-catalog hair looks Harish picked (2026-12-20): #56 Crazy Game Dev, #52 Black Spiked,
#62 Blonde Popstar, #108 Midnight Flash Anime, #104 Great Hair Day, #102 Aqua Dream, #23 Dreamy Black.
Faceted ones register into s3_meshhair.STYLES (spec mesh_hair=...), smooth ones into s3_ugchair.STYLES (ugc_hair=...)."""
from mathutils import Vector
import s3_meshhair as mh
import s3_ugchair as uh

surf, blade, out, base_cap, C = mh.surf, mh.blade, mh.out, mh.base_cap, mh.C


@mh.style
def rbx_gamedev(bm, rnd):
    """#56: big chunky slabs going every way, covers the ears, boxy and wild."""
    base_cap(bm, low_front=0.62, low=-0.1, puff=0.1)
    for i in range(16):
        az, el = rnd.uniform(-180, 180), rnd.uniform(20, 80)
        if abs(az) > 135 and el < 40:
            continue
        b = surf(az, el, 1.02)
        n = (b - C).normalized()
        j = Vector((rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), rnd.uniform(0.0, 0.5)))
        blade(bm, b, b + (n + j).normalized() * rnd.uniform(0.08, 0.12), 0.085, 0.04)
    for i in range(5):                                       # blocky fringe
        az = 180 - 48 + 96 * i / 4
        b = surf(az, 52, 1.03)
        blade(bm, b, Vector((b.x * 1.02, -0.28, 0.38 + 0.02 * (i % 2))), 0.08, 0.036)
    for s in (-1, 1):                                        # slabs down over the ears
        for k in range(3):
            az = s * (95 + 18 * k)
            blade(bm, surf(az, 30), out(surf(az, -12), 1.1), 0.08, 0.036)


@mh.style
def rbx_popstar(bm, rnd):
    """#62: tall golden pompadour, a crown of sharp spikes rising up and forward over the brow."""
    base_cap(bm, low_front=0.66, low=-0.05, puff=0.05)
    for i in range(7):                                       # front crown: separate tall spikes
        az = 180 - 54 + 108 * i / 6
        b = surf(az, 62, 1.0)
        h = 0.17 + 0.05 * (1 - abs(i - 3) / 3)
        blade(bm, b, b + Vector((0, -0.07, h)), 0.045, 0.024, bend=(0, -0.035, 0.0))
    for i in range(6):                                       # second row behind, a bit shorter
        az = 180 - 50 + 100 * i / 5
        b = surf(az, 80, 1.0)
        blade(bm, b, b + Vector((0, -0.02, 0.15)), 0.045, 0.024)
    for i in range(7):                                       # swept-back sides/back
        az = -70 + 140 * i / 6
        b = surf(az, 40)
        blade(bm, b, out(surf(az, 5), 1.1), 0.065, 0.028)


@mh.style
def rbx_midnight(bm, rnd):
    """#108: a full head of tall sharp spikes standing up (anime power-up hair)."""
    base_cap(bm, low_front=0.62, low=-0.12)
    for i in range(34):
        az, el = rnd.uniform(-180, 180), rnd.uniform(15, 88)
        if abs(az) > 140 and el < 50:
            continue
        b = surf(az, el, 0.99)
        n = (b - C).normalized()
        d = (n * 0.55 + Vector((0, 0, 0.75))).normalized()
        blade(bm, b, b + d * rnd.uniform(0.15, 0.25), 0.055, 0.03)
    for i in range(6):
        az = 180 - 50 + 100 * i / 5
        b = surf(az, 55, 1.02)
        blade(bm, b, b + Vector((0, -0.09, 0.05)), 0.05, 0.025)


def _strands(bm, rnd, fringe_low, side_low, sweep=0.0, n_f=9):
    """Layered bowl: many long strands over the forehead and down the sides (Aqua Dream / Dreamy Black)."""
    base_cap(bm, low_front=0.6, low=-0.25, puff=0.06)
    for i in range(n_f):
        az = 180 - 62 + 124 * i / (n_f - 1)
        b = surf(az, 62, 1.03)
        tip = Vector((b.x * 1.05 + sweep, -0.285, fringe_low + 0.03 * (i % 2) + abs(i - n_f / 2) * 0.006))
        blade(bm, b, tip, 0.05, 0.022, bend=(sweep * 0.5, -0.04, 0.05))
    for s in (-1, 1):
        for k in range(4):
            az = s * (88 + 12 * k)
            blade(bm, surf(az, 45), out(surf(az + s * 4, side_low), 1.14), 0.055, 0.025, bend=(s * 0.02, 0, 0))
    for i in range(7):
        az = -54 + 18 * i
        blade(bm, surf(az, 40), out(surf(az, side_low + 5), 1.12), 0.06, 0.026)
    for i in range(6):                                       # layered top strands
        az = rnd.uniform(-150, 150)
        b = surf(az, 82, 1.0)
        blade(bm, b, out(surf(az, 40), 1.12), 0.06, 0.026)


@mh.style
def rbx_aqua(bm, rnd):
    """#102: teal layered bowl, strands covering the forehead to the brows."""
    _strands(bm, rnd, fringe_low=0.345, side_low=-22)


@mh.style
def rbx_dreamy(bm, rnd):
    """#23: black layered cut, fringe swept to one side, longer sides."""
    _strands(bm, rnd, fringe_low=0.33, side_low=-30, sweep=-0.05, n_f=8)


@uh.style
def rbx_spiked(h):
    """#52: smooth swept-back helmet, rounded front volume, short flicks at the back."""
    h.cap(top=0.01, puff=1.02)
    h.ell((0, -0.04, 0.44), 0.16, (1.25, 1.2, 0.7))
    for x in (-0.12, 0.0, 0.12):
        h.clump([(x, -0.2, 0.42), (x * 1.1, 0.02, 0.5), (x * 1.15, 0.22, 0.38)], 0.07, 0.035, groove=False)
    for x in (-0.12, 0.04, 0.16):
        h.clump([(x, 0.2, 0.32), (x + 0.03, 0.29, 0.24), (x + 0.07, 0.33, 0.2)], 0.05, 0.015, groove=False)
    for s in (-1, 1):
        h.clump([(s * 0.2, -0.1, 0.38), (s * 0.245, 0.04, 0.34), (s * 0.22, 0.2, 0.26)], 0.05, 0.03, groove=False)
    h.carve_face(0.37)


@uh.style
def rbx_greathair(h):
    """#104: smooth tall side quiff rolling up from one side and over the front, grooved strands."""
    h.cap(top=0.02)
    h.ell((0.0, -0.06, 0.50), 0.13, (1.4, 1.2, 0.9))
    for i in range(4):
        x0 = 0.16 - 0.045 * i
        h.clump([(x0, 0.06, 0.45), (x0 - 0.05, -0.12, 0.63 - 0.025 * i), (x0 - 0.17, -0.25, 0.50 - 0.02 * i)], 0.085, 0.03)
    for s in (-1, 1):
        h.clump([(s * 0.17, 0.06, 0.40), (s * 0.235, 0.02, 0.31), (s * 0.24, -0.02, 0.24)], 0.055, 0.02)
    h.clump([(0, 0.14, 0.42), (0, 0.23, 0.30), (0, 0.22, 0.15)], 0.08, 0.02)
    h.carve_face(0.35)
