"""Roblox UGC-style hair (what Gneef/Volze characters wear), built from metaballs.

Study of their Shorts (Dec 2026): hair is ONE smooth, solid sculpted mass that sits tight on the block head,
soft shading (not faceted, not thin strands), a few big rounded clumps that taper to soft points, and shallow
groove lines carved along the clumps. Here: a cap blob + tapered clump chains (balls shrinking to a tip),
merged by the metaball field, a negative blob carves the face opening, then grooves are pressed into the mesh.

build(name, style, colour, head, coll) adds one mesh "UGCHair" to a character head (head-local coordinates).
Head-local: face looks to -Y, eyes at z~0.252, head top ~0.45.
"""
import math

import bpy
from mathutils import Vector

import build_characters as bc

C = Vector((0, 0.01, 0.24))
THR = 0.45
GROOVES = False
K = 0.626            # surface radius of a lone ball = K * radius (stiffness 2, threshold 0.45)


class Hair:
    def __init__(self):
        self.el = []          # (type, co, radius, size, negative, stiffness)
        self.axes = []        # (start, end) clump axes for grooves

    def ball(self, co, r, neg=False, s=2.0):
        self.el.append(("BALL", Vector(co), r / K, None, neg, s))

    def ell(self, co, r, size, neg=False, s=2.0):
        self.el.append(("ELLIPSOID", Vector(co), r / K, size, neg, s))

    def cube(self, co, half, offset, neg=False, s=2.0):
        """Rounded box: surface `offset` outside a box of half-sizes `half` (Blender CUBE element)."""
        self.el.append(("CUBE", Vector(co), offset / K, half, neg, s))

    def clump(self, pts, r0, r1, n=None, groove=True):
        """Tapered clump through `pts` (quadratic Bezier if 3 points): radius r0 at root -> r1 at tip."""
        pts = [Vector(p) for p in pts]
        def at(t):
            if len(pts) == 2:
                return pts[0].lerp(pts[1], t)
            a, b, c = pts
            return a * (1 - t) ** 2 + b * 2 * t * (1 - t) + c * t * t
        if n is None:
            ln = sum((at((i + 1) / 20) - at(i / 20)).length for i in range(20))
            n = max(6, int(ln / 0.007) + 2)
        for i in range(n):
            t = i / (n - 1)
            self.ball(at(t), r0 + (r1 - r0) * t ** 0.9)
        if groove:
            self.axes.append([at(i / 12) for i in range(13)])

    def cap(self, top=0.0, fwd=0.0, puff=1.0):
        """Main volume hugging the block head: rounded box over the top, sides and back."""
        o, w = 0.07, 0.237 * puff
        self.cube((0, 0.012 - fwd, 0.355 + top), (w - o, w - o, 0.015), o)
        self.cube((0, 0.08 - fwd, 0.27), (w - o, 0.165 - o, 0.06), o)
        for sx in (-1, 1):                    # cover the block head's front-top corners
            self.ball((sx * 0.19, -0.185, 0.395), 0.055)
            self.ball((sx * 0.19, 0.19, 0.39), 0.055)
        for i in range(5):                    # nape locks break up the flat back
            x = -0.16 + 0.08 * i
            self.clump([(x, 0.21, 0.30), (x * 1.05, 0.255, 0.20), (x * 1.08, 0.245, 0.12)], 0.05, 0.014, groove=False)

    def carve_face(self, hairline=0.345, side=0.205):
        """Negative blobs: open the face below the hairline and everything under the ears/jaw."""
        self.ell((0, -0.36, hairline - 0.20), 0.27, (0.86, 1.0, 0.75), neg=True, s=8.0)
        self.ell((0, 0.0, side - 0.33), 0.30, (1.0, 1.0, 0.6), neg=True, s=8.0)


STYLES = {}


def style(fn):
    STYLES[fn.__name__] = fn
    return fn


def front_tip(x, z, y=-0.245):
    return (x, y, z)


@style
def ref_flicks(h):
    """His reference: chunky pointed fringe clumps over the forehead, side flicks, two tufts on top."""
    h.cap()
    for i, x in enumerate((-0.15, -0.075, 0.0, 0.075, 0.15)):
        z = 0.33 + 0.02 * (i % 2)
        h.clump([(x * 0.6, -0.05, 0.43), (x * 0.95, -0.21, 0.42), front_tip(x * 1.05 + 0.02, z, -0.255)], 0.06, 0.012)
    for s in (-1, 1):
        h.clump([(s * 0.16, 0.0, 0.40), (s * 0.235, -0.05, 0.33), (s * 0.275, -0.07, 0.22)], 0.055, 0.012)
        h.clump([(s * 0.15, 0.09, 0.39), (s * 0.24, 0.10, 0.30), (s * 0.28, 0.12, 0.20)], 0.055, 0.012)
    for x in (-0.06, 0.05):
        h.clump([(x, 0.0, 0.42), (x * 1.3, 0.01, 0.49), (x * 1.8 + 0.03, -0.02, 0.54)], 0.05, 0.012)
    h.clump([(0, 0.12, 0.38), (0, 0.22, 0.30), (0, 0.23, 0.18)], 0.07, 0.02)
    h.carve_face(0.33)


@style
def big_wave(h):
    """Volze-style blonde swoop: tall rounded volume rolling forward, curl tip over the brow."""
    h.cap(top=0.02)
    h.clump([(0.10, 0.10, 0.44), (0.02, -0.12, 0.56), (-0.10, -0.25, 0.42)], 0.11, 0.03)
    h.clump([(-0.10, -0.25, 0.43), (-0.15, -0.27, 0.37), (-0.10, -0.25, 0.345)], 0.035, 0.018, n=6, groove=False)
    h.clump([(0.13, -0.02, 0.43), (0.16, -0.20, 0.45), (0.12, -0.25, 0.37)], 0.07, 0.02)
    for s in (-1, 1):
        h.clump([(s * 0.17, 0.05, 0.38), (s * 0.235, 0.0, 0.30), (s * 0.24, -0.03, 0.22)], 0.06, 0.02)
    h.clump([(0, 0.14, 0.40), (0, 0.23, 0.30), (0, 0.22, 0.18)], 0.08, 0.025)
    h.carve_face(0.34)


@style
def side_swoop(h):
    """Side part with the fringe swept across the forehead to one side."""
    h.cap()
    for i in range(4):
        x0 = 0.10 - 0.02 * i
        h.clump([(x0, -0.05 + 0.03 * i, 0.44), (x0 - 0.12, -0.22, 0.43 - 0.01 * i), (-0.17 + 0.02 * i, -0.25, 0.35 - 0.005 * i)],
                0.065, 0.015)
    for s in (-1, 1):
        h.clump([(s * 0.16, 0.05, 0.40), (s * 0.235, 0.0, 0.31), (s * 0.24, -0.04, 0.23)], 0.055, 0.015)
    h.clump([(0, 0.12, 0.40), (0, 0.23, 0.30), (0, 0.22, 0.17)], 0.08, 0.02)
    h.carve_face(0.335)


@style
def messy_top(h):
    """Tousled: many rounded clumps pointing every way on top, short sides."""
    h.cap(puff=0.98)
    tips = [(-0.16, -0.24, 0.37), (0.02, -0.26, 0.36), (0.16, -0.23, 0.38), (-0.12, -0.08, 0.53),
            (0.10, -0.05, 0.54), (-0.02, 0.08, 0.55), (0.20, 0.10, 0.45), (-0.21, 0.10, 0.44)]
    for t in tips:
        t = Vector(t)
        root = Vector((t.x * 0.4, t.y * 0.3 + 0.03, 0.43))
        mid = root.lerp(t, 0.55) + Vector((0, 0, 0.03))
        h.clump([root, mid, t], 0.065, 0.014)
    for s in (-1, 1):
        h.clump([(s * 0.18, 0.04, 0.38), (s * 0.24, 0.02, 0.30), (s * 0.26, 0.0, 0.24)], 0.05, 0.015)
    h.carve_face(0.34)


@style
def bowl_bob(h):
    """Smooth helmet bob with a straight fringe (the rounded 'helmet' look)."""
    h.cap(puff=1.04)
    h.ell((0, 0.0, 0.31), 0.26, (1.0, 1.0, 0.85))
    for i, x in enumerate((-0.14, -0.07, 0.0, 0.07, 0.14)):
        h.clump([(x * 0.7, -0.10, 0.45), (x, -0.24, 0.42), (x, -0.262, 0.345)], 0.05, 0.035, n=8)
    for s in (-1, 1):
        h.clump([(s * 0.20, -0.05, 0.38), (s * 0.255, -0.06, 0.26), (s * 0.255, -0.08, 0.17)], 0.06, 0.04)
    h.carve_face(0.34)


@style
def spiky_up(h):
    """Big soft spikes standing up and back (anime-ish), fringe tips on the brow."""
    h.cap()
    for x, y, lean in ((-0.12, -0.08, -0.05), (0.0, -0.11, 0.0), (0.12, -0.08, 0.05), (-0.08, 0.08, -0.04),
                       (0.08, 0.08, 0.04), (0.0, 0.16, 0.0)):
        h.clump([(x * 0.6, y * 0.6, 0.42), (x + lean, y + 0.04, 0.54), (x + 2 * lean, y + 0.10, 0.63)], 0.075, 0.012)
    for x in (-0.12, 0.0, 0.12):
        h.clump([(x * 0.7, -0.10, 0.44), (x, -0.23, 0.42), (x + 0.02, -0.255, 0.355)], 0.05, 0.012)
    for s in (-1, 1):
        h.clump([(s * 0.17, 0.02, 0.40), (s * 0.24, 0.0, 0.31), (s * 0.27, -0.02, 0.24)], 0.05, 0.012)
    h.carve_face(0.34)


@style
def curtains(h):
    """Middle part, two big curtains framing the face."""
    h.cap()
    for s in (-1, 1):
        h.clump([(s * 0.02, -0.08, 0.46), (s * 0.13, -0.24, 0.44), (s * 0.19, -0.25, 0.32)], 0.07, 0.016)
        h.clump([(s * 0.08, -0.04, 0.45), (s * 0.20, -0.18, 0.40), (s * 0.245, -0.16, 0.25)], 0.065, 0.016)
        h.clump([(s * 0.15, 0.08, 0.40), (s * 0.24, 0.08, 0.30), (s * 0.25, 0.06, 0.20)], 0.06, 0.016)
    h.clump([(0, 0.12, 0.40), (0, 0.23, 0.30), (0, 0.22, 0.16)], 0.08, 0.02)
    h.carve_face(0.37)


@style
def slick_back(h):
    """Slicked back: long rounded clumps from the brow to the back, deep grooves."""
    h.cap()
    for x in (-0.15, -0.075, 0.0, 0.075, 0.15):
        h.clump([(x, -0.20, 0.41), (x * 1.1, 0.0, 0.50), (x * 1.15, 0.22, 0.36)], 0.06, 0.03)
    for s in (-1, 1):
        h.clump([(s * 0.21, -0.12, 0.37), (s * 0.24, 0.05, 0.36), (s * 0.20, 0.21, 0.26)], 0.05, 0.03)
    h.carve_face(0.39)


@style
def curly_puffs(h):
    """Fluffy curls: round puffs all over (no grooves)."""
    h.cap(puff=0.97)
    pts = []
    for ring, (el, n, rr) in enumerate(((80, 1, 0.07), (55, 7, 0.07), (28, 10, 0.065), (5, 9, 0.06))):
        for i in range(n):
            az = math.radians(360 * i / n + ring * 17)
            e = math.radians(el)
            pts.append((Vector((math.sin(az) * math.cos(e) * 0.24, 0.01 + math.cos(az) * math.cos(e) * 0.24,
                                0.30 + math.sin(e) * 0.2)), rr))
    for p, rr in pts:
        if p.y < -0.12 and p.z < 0.36:
            continue
        h.ball(p, rr)
    for x in (-0.13, -0.045, 0.045, 0.13):
        h.ball((x, -0.235, 0.385), 0.05)
    h.carve_face(0.35)


@style
def long_fringe(h):
    """Emo-style side fringe: long clumps sweeping across to one eyebrow, shaggy sides."""
    h.cap()
    for i in range(5):
        h.clump([(0.12 - 0.03 * i, -0.04, 0.45), (0.04 - 0.05 * i, -0.24, 0.43), (-0.08 - 0.03 * i, -0.262, 0.31 + 0.012 * i)],
                0.065, 0.014)
    for s in (-1, 1):
        for k in range(2):
            y = -0.02 + 0.12 * k
            h.clump([(s * 0.16, y, 0.40), (s * 0.245, y, 0.30), (s * 0.27, y - 0.02, 0.17)], 0.055, 0.013)
    h.clump([(0, 0.12, 0.38), (0, 0.23, 0.28), (0, 0.23, 0.13)], 0.075, 0.015)
    h.carve_face(0.32, side=0.17)


def _grooves(me, axes, depth=0.0045, width=0.010, lanes=3):
    """Press shallow strand grooves along each clump axis (a few parallel lanes per clump)."""
    if not axes:
        return
    for v in me.vertices:
        p, best = v.co, None
        for ax in axes:
            for a, b in zip(ax, ax[1:]):
                ab = b - a
                t = max(0.0, min(1.0, (p - a).dot(ab) / max(ab.length_squared, 1e-9)))
                q = a + ab * t
                d = (p - q).length
                if best is None or d < best[0]:
                    best = (d, q, ab.normalized(), t)
        d, q, tang, t = best
        rel = p - q
        rel -= tang * rel.dot(tang)
        n = v.normal
        side = tang.cross(n)
        if side.length < 1e-4:
            continue
        side.normalize()
        u = rel.dot(side)                                  # across-clump coordinate
        spacing = 0.026
        m = abs((u / spacing) % 1.0 - 0.5) * 2              # 1 at lane centre, 0 between
        g = max(0.0, 1 - (1 - m) * spacing / width) if False else math.exp(-((1 - m) * spacing / width) ** 2 * 3)
        fade = min(1.0, t * 4) * min(1.0, (1 - t) * 3)
        v.co = p - n * depth * g * fade


def build(name, style_name, colour, head, coll, res=0.0075):
    h = Hair()
    STYLES[style_name](h)
    mb = bpy.data.metaballs.new(f"UGC_{name}")
    mb.resolution = mb.render_resolution = res
    mb.threshold = THR
    for typ, co, r, size, neg, s in h.el:
        e = mb.elements.new(type=typ)
        e.co, e.radius, e.stiffness, e.use_negative = co, r, s, neg
        if size and typ == "CUBE":
            e.size_x, e.size_y, e.size_z = size
        elif size:
            e.size_x, e.size_y, e.size_z = size
    ob = bpy.data.objects.new(f"UGC_{name}", mb)
    bpy.context.scene.collection.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    bpy.data.metaballs.remove(mb)
    # drop everything hidden inside the head block (keeps the mesh light)
    hp = bc.head_points(head)
    lo = Vector((min(p.x for p in hp), min(p.y for p in hp), min(p.z for p in hp)))
    hi = Vector((max(p.x for p in hp), max(p.y for p in hp), max(p.z for p in hp)))
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.index_update()
    inside = [v for v in bm.verts if all(lo[i] + 0.004 < v.co[i] < hi[i] - 0.004 for i in range(3))]
    bmesh.ops.delete(bm, geom=inside, context="VERTS")
    seen, islands = set(), []                 # drop small loose slivers left by the face carve
    for v in bm.verts:
        if v.index in seen:
            continue
        stack, isl = [v], []
        seen.add(v.index)
        while stack:
            a = stack.pop()
            isl.append(a)
            for e in a.link_edges:
                b = e.other_vert(a)
                if b.index not in seen:
                    seen.add(b.index)
                    stack.append(b)
        islands.append(isl)
    big = max(len(i) for i in islands)
    bmesh.ops.delete(bm, geom=[v for i in islands if len(i) < 0.08 * big for v in i], context="VERTS")
    bm.to_mesh(me)
    bm.free()
    me.update()
    if GROOVES:
        _grooves(me, h.axes)
    for p in me.polygons:
        p.use_smooth = True
    mat = bc.mat(f"{name}_ugchair", colour, 0.62)
    me.materials.append(mat)
    hair = bpy.data.objects.new("UGCHair", me)
    bpy.context.scene.collection.objects.link(hair)
    sm = hair.modifiers.new("Smooth", "SMOOTH")
    sm.factor, sm.iterations = 0.7, 10
    print(f"[ugchair] {name} {style_name}: {len(me.vertices)} verts, head box {tuple(round(x,3) for x in lo)} {tuple(round(x,3) for x in hi)}")
    return bc._parent_local(hair, head, coll)
