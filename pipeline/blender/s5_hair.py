"""Short #5 hair upgrade (Harish 2026-12-15: "try to improve all of their hairstyle", SensBlox-like definition).

New sculpted UGC styles for the family, registered into s3_ugchair.STYLES, built with s3_ugchair.build:
  jake_curls   : Jake's curly puffs kept, but more, smaller, layered curls (better curl definition)
  mia_pigtails : soft side-swept fringe + two high round pigtails (bobbles drawn by the look's `bobbles`)
  mom_long     : shoulder-length layered hair, side-swept fringe, locks falling over the shoulders and back
  dad_neat     : full tidy side part with a soft quiff, short sides and back
  giant_bedhead: messy pillow hair standing up in clumps (the giant kid in pyjamas)
Head-local: face looks to -Y, eyes at z~0.252, head top ~0.45, block half-width ~0.2.
"""
import math

from mathutils import Vector

import s3_ugchair as U

U.GROOVES = True          # strand grooves on (Short #5 hair needs the definition)
_g = U._grooves
U._grooves = lambda me, axes: _g(me, axes, depth=0.008, width=0.010, lanes=3)

style = U.style


def cap2(h, top=0.0, puff=1.0, low=0.13):
    """Like s3_ugchair cap() but with a smooth rounded back down to the nape (no dangling nape locks, which
    read as drips from behind). `low` = where the back ends (head-local z)."""
    o, w = 0.07, 0.237 * puff
    h.cube((0, 0.012, 0.355 + top), (w - o, w - o, 0.015), o)
    h.cube((0, 0.08, 0.27), (w - o, 0.165 - o, 0.06), o)
    for sx in (-1, 1):
        h.ball((sx * 0.19, -0.185, 0.395), 0.055)
        h.ball((sx * 0.19, 0.19, 0.39), 0.055)
    h.ell((0, 0.13, (0.33 + low) / 2), 0.13, (1.65, 0.75, (0.33 - low) / 0.26 + 0.3))
    # hug layer (Harish 10:33 UTC: hair looked like it was flying off the head side at 10/11): a rounded box just
    # outside the head block, so side curls/locks always sit ON the head, never with sky showing between
    h.cube((0, 0.0, 0.335), (0.2, 0.19, 0.085), 0.03)
    for x in (-0.16, -0.08, 0.0, 0.08, 0.16):                       # fat soft back locks with blunt rounded ends
        h.clump([(x * 0.7, 0.18, 0.43), (x, 0.252, 0.31), (x * 1.02, 0.24, low + 0.025)], 0.058, 0.042)


def back_grooves(h, low, y=0.235, xs=(-0.18, -0.12, -0.06, 0.0, 0.06, 0.12, 0.18)):
    """Strand-groove guide lines (no geometry) from the crown down the back, so the back gets hair definition."""
    for x in xs:
        a, b, c = Vector((x * 0.5, 0.05, 0.47)), Vector((x * 0.95, y - 0.01, 0.40)), Vector((x * 1.05, y, low + 0.02))
        h.axes.append([a * (1 - t) ** 2 + b * 2 * t * (1 - t) + c * t * t for t in (i / 12 for i in range(13))])


@style
def jake_curls(h):
    cap2(h, puff=0.95)
    for ring, (el, n, rr) in enumerate(((84, 1, 0.065), (62, 8, 0.058), (40, 12, 0.056), (18, 14, 0.052), (0, 12, 0.048))):
        for i in range(n):
            az = math.radians(360 * i / n + ring * 13)
            e = math.radians(el)
            r = 0.245 + 0.012 * math.sin(i * 2.3 + ring)
            p = Vector((math.sin(az) * math.cos(e) * r, 0.01 + math.cos(az) * math.cos(e) * r, 0.30 + math.sin(e) * 0.21))
            if p.y < -0.12 and p.z < 0.37:
                continue
            h.ball(p, rr)
            h.ball(p + Vector((0, 0, 0.018)), rr * 0.62)           # second, smaller curl on top = layered look
    for x in (-0.15, -0.075, 0.0, 0.075, 0.15):                    # curls over the forehead
        h.ball((x, -0.238, 0.39 + 0.01 * (abs(x) < 0.01)), 0.045)
    h.carve_face(0.355)


@style
def mia_pigtails(h):
    cap2(h, low=0.15)
    for i in range(5):                                              # soft side-swept fringe
        x0 = 0.12 - 0.05 * i
        h.clump([(x0, -0.06, 0.45), (x0 - 0.05, -0.23, 0.43), (x0 - 0.08, -0.255, 0.355)], 0.055, 0.016)
    for s in (-1, 1):
        h.clump([(s * 0.16, 0.03, 0.43), (s * 0.24, 0.05, 0.45)], 0.05, 0.045, groove=False)   # stem into the tie
        h.ell((s * 0.335, 0.07, 0.42), 0.085, (1.0, 0.9, 1.15))      # big round pigtail puff
        h.ell((s * 0.35, 0.08, 0.34), 0.06, (0.9, 0.85, 1.1))        # short soft tail under it
        h.clump([(s * 0.17, 0.0, 0.40), (s * 0.235, -0.04, 0.31), (s * 0.24, -0.05, 0.25)], 0.05, 0.016)
    h.carve_face(0.34)


@style
def mom_long(h):
    cap2(h, puff=1.02, low=0.05)
    for i in range(5):                                              # side-swept fringe, parted on her right
        x0 = 0.09 - 0.045 * i
        h.clump([(x0 + 0.05, -0.05, 0.46), (x0 - 0.06, -0.235, 0.44), (x0 - 0.10, -0.262, 0.345 + 0.01 * i)], 0.06, 0.016)
    h.ell((0, 0.15, 0.21), 0.2, (1.25, 0.6, 1.15))                 # rounded back mass to the shoulders
    for x in (-0.15, -0.05, 0.05, 0.15):                            # soft vertical locks on the back
        h.clump([(x * 0.7, 0.2, 0.42), (x, 0.27, 0.24), (x * 1.05, 0.25, 0.03)], 0.06, 0.035)
    for s in (-1, 1):
        h.ell((s * 0.235, 0.04, 0.22), 0.07, (0.7, 2.0, 2.4))          # rounded side curtains over the ears
        h.clump([(s * 0.20, -0.16, 0.38), (s * 0.255, -0.20, 0.22), (s * 0.26, -0.17, 0.06)], 0.055, 0.03)  # front lock
        for k in range(4):                                          # soft rounded ends that flick out
            y = -0.10 + 0.09 * k
            h.ball((s * 0.27, y, 0.035), 0.045)
        for y in (-0.08, -0.02, 0.04, 0.10, 0.16):                  # groove guides down the side curtains
            h.axes.append([Vector((s * (0.2 + 0.08 * t), y, 0.44 - 0.42 * t)) for t in (i / 12 for i in range(13))])
    for x in (-0.14, -0.05, 0.05, 0.14):
        h.ball((x, 0.235, 0.0), 0.05)
    h.carve_face(0.33, side=-0.25)


@style
def dad_neat(h):
    cap2(h, puff=0.98, low=0.12)
    for i in range(5):                                              # side part at x +0.09, swept to his right
        x0 = 0.07 - 0.045 * i
        h.clump([(x0 + 0.02, -0.02 + 0.03 * i, 0.455), (x0 - 0.05, -0.20, 0.47 - 0.006 * i), (x0 - 0.10, -0.25, 0.40)], 0.06, 0.02)
    h.clump([(0.13, -0.02, 0.44), (0.17, -0.18, 0.43), (0.18, -0.24, 0.38)], 0.05, 0.016)
    for s in (-1, 1):
        h.clump([(s * 0.17, 0.04, 0.40), (s * 0.235, 0.0, 0.32), (s * 0.24, -0.03, 0.25)], 0.05, 0.014)
    h.clump([(0, 0.12, 0.41), (0, 0.23, 0.31), (0, 0.22, 0.20)], 0.08, 0.02)
    h.carve_face(0.35)


@style
def giant_bedhead(h):
    cap2(h, puff=1.0, low=0.11)
    tips = [(-0.18, -0.24, 0.36), (-0.05, -0.27, 0.35), (0.09, -0.26, 0.37), (0.19, -0.22, 0.40),
            (-0.14, -0.10, 0.58), (0.07, -0.08, 0.60), (-0.02, 0.06, 0.62), (0.18, 0.06, 0.55),
            (-0.22, 0.08, 0.52), (0.0, 0.22, 0.52), (0.26, -0.05, 0.47), (-0.27, -0.04, 0.45)]
    for k, t in enumerate(tips):
        t = Vector(t)
        root = Vector((t.x * 0.35, t.y * 0.3 + 0.03, 0.43))
        mid = root.lerp(t, 0.5) + Vector((0.02 * math.sin(k * 1.7), 0, 0.04))
        h.clump([root, mid, t], 0.07, 0.016)
    for s in (-1, 1):
        h.clump([(s * 0.18, 0.04, 0.38), (s * 0.245, 0.02, 0.30), (s * 0.27, 0.0, 0.22)], 0.055, 0.015)
    h.carve_face(0.34)
