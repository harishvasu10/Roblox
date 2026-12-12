"""Roblox "mesh hair" accessories: a chunky low-poly base plus flat-shaded blade-shaped clumps.

Harish's reference (2026-12-12): solid faceted hair that sits low on the forehead, big pointed clumps flaring
over the ears, a couple of tufts on top. Flat shading + low poly is what makes it read as Roblox mesh hair.
build(name, style, colour, head, coll) adds the pieces to a character head (head-local coordinates).
"""
import math
import random

import bpy
import bmesh
from mathutils import Vector

import build_characters as bc

C = Vector((0, 0.01, 0.24))
R = Vector((0.245, 0.24, 0.215))        # hair surface a little outside the head block


def surf(az, el, k=1.0):
    """az: 0 = back (+Y), +-90 = sides, 180 = front; el: degrees up."""
    a, e = math.radians(az), math.radians(el)
    return Vector((C.x + math.sin(a) * math.cos(e) * R.x * k, C.y + math.cos(a) * math.cos(e) * R.y * k,
                   C.z + math.sin(e) * R.z * k))


def _mesh(name, bm, material, head, coll):
    for f in bm.faces:                       # every face points away from the head centre
        if f.normal.dot(f.calc_center_median() - C) < 0:
            f.normal_flip()
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = False
    me.materials.append(material)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    sol = ob.modifiers.new("Thickness", "SOLIDIFY")
    sol.thickness = 0.012
    bc._parent_local(ob, head, coll)
    return ob


def base_cap(bm, low_front=0.62, low=-0.15, segs=14, rings=9, k=1.0, puff=0.0):
    """Faceted cap: keeps the top of the head, opens the face below the hairline."""
    g = bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=1.0)
    verts = g["verts"]
    drop = [v for v in verts if v.co.z < low or (v.co.y < -0.3 and v.co.z < low_front)]
    bmesh.ops.delete(bm, geom=drop, context="VERTS")
    for v in bm.verts:
        n = v.co.copy()
        f = 1 + puff * max(0.0, n.z)
        v.co = Vector((C.x + n.x * R.x * k * f, C.y + n.y * R.y * k * f, C.z + n.z * R.z * k * f))


def blade(bm, base, tip, w, d, bend=None):
    """A pointed clump from `base` to `tip`: quad root, optional bent middle, single tip vertex."""
    base, tip = Vector(base), Vector(tip)
    mid = base.lerp(tip, 0.5) + (Vector(bend) if bend else Vector())
    def ring(p, nxt, ww, dd):
        axis = (nxt - p).normalized()
        side = axis.cross(Vector((0, 0, 1)))
        if side.length < 1e-3:
            side = Vector((1, 0, 0))
        side.normalize()
        up = side.cross(axis).normalized()
        return [bm.verts.new(p + side * sx * ww + up * sy * dd) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    w, d = w * 1.7, d * 1.9
    r0 = ring(base, mid, w, d)
    r1 = ring(mid, tip, w * 0.62, d * 0.7)
    t = bm.verts.new(tip)
    bm.faces.new(r0[::-1])
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((r0[i], r0[j], r1[j], r1[i]))
        bm.faces.new((r1[i], r1[j], t))


def out(p, k):
    """Push a surface point outward from the head centre."""
    return C + (p - C) * k


STYLES = {}


def style(fn):
    STYLES[fn.__name__] = fn
    return fn


@style
def ref_shaggy(bm, rnd):
    """The reference: low fringe of big clumps, flared side clumps over the ears, two tufts on top."""
    base_cap(bm, low_front=0.55)
    for i in range(6):                                     # fringe
        az = 180 - 50 + 100 * i / 5
        b = surf(az, 55, 1.02)
        tip = Vector((b.x * 0.95 + 0.03, -0.27, 0.345 + 0.02 * (i % 2)))
        blade(bm, b, tip, 0.065, 0.03, bend=(0, -0.04, 0.02))
    for side in (-1, 1):                                   # side flares
        for i in range(4):
            az = side * (92 + 12 * i)
            b = surf(az, 35, 1.0)
            tip = out(surf(az + side * 6, -12 - 6 * (i % 2), 1.0), 1.22)
            blade(bm, b, tip, 0.06, 0.03)
    for i in range(6):                                     # back
        az = -60 + 120 * i / 5
        b = surf(az, 30, 1.0)
        blade(bm, b, out(surf(az, -20, 1.0), 1.12), 0.07, 0.03)
    for az in (150, -150):                                 # tufts on top
        b = surf(az, 75, 0.98)
        blade(bm, b, out(surf(az * 0.9, 88, 1.0), 1.35), 0.05, 0.025)


@style
def spiky_up(bm, rnd):
    base_cap(bm, low_front=0.7)
    for i in range(12):
        az, el = rnd.uniform(-170, 170), rnd.uniform(45, 85)
        b = surf(az, el, 0.98)
        n = (b - C).normalized()
        blade(bm, b, b + (n + Vector((0, 0.3, 0.4))).normalized() * rnd.uniform(0.14, 0.2), 0.06, 0.03)
    for i in range(5):
        az = 180 - 40 + 80 * i / 4
        b = surf(az, 60, 1.0)
        blade(bm, b, b + Vector((0, -0.1, 0.12)), 0.05, 0.025)


@style
def side_sweep(bm, rnd):
    base_cap(bm, low_front=0.58)
    for i in range(7):
        b = surf(150 + 10 * i, 62, 1.02)
        tip = Vector((-0.12 - 0.02 * i + 0.15, -0.27, 0.33 + 0.01 * i))
        tip.x = 0.16 - 0.06 * i
        blade(bm, b, tip, 0.07, 0.03, bend=(0.03, -0.05, 0.03))
    for side in (-1, 1):
        for i in range(3):
            az = side * (100 + 20 * i)
            blade(bm, surf(az, 35), out(surf(az, -5), 1.12), 0.065, 0.03)
    for i in range(5):
        az = -50 + 25 * i
        blade(bm, surf(az, 30), out(surf(az, -10), 1.1), 0.07, 0.03)


@style
def middle_part(bm, rnd):
    base_cap(bm, low_front=0.6)
    for side in (-1, 1):
        for i in range(4):
            az = 180 + side * (12 + 18 * i)
            b = surf(180 + side * 4, 78, 1.02)
            tip = out(surf(az + side * 12, 8, 1.0), 1.15)
            blade(bm, b, tip, 0.07, 0.03, bend=(side * 0.03, -0.03, 0.05))
        for i in range(3):
            az = side * (95 + 20 * i)
            blade(bm, surf(az, 30), out(surf(az, -18), 1.1), 0.065, 0.03)
    for i in range(5):
        az = -50 + 25 * i
        blade(bm, surf(az, 30), out(surf(az, -18), 1.1), 0.07, 0.03)


@style
def messy_fluffy(bm, rnd):
    base_cap(bm, low_front=0.6, puff=0.12)
    for i in range(22):
        az, el = rnd.uniform(-175, 175), rnd.uniform(10, 85)
        if abs(az) > 140 and el < 45:
            continue
        b = surf(az, el, 1.03)
        n = (b - C).normalized()
        jitter = Vector((rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), rnd.uniform(-0.2, 0.4)))
        blade(bm, b, b + (n + jitter).normalized() * rnd.uniform(0.08, 0.13), 0.06, 0.03)
    for i in range(5):
        az = 180 - 45 + 90 * i / 4
        b = surf(az, 55, 1.03)
        blade(bm, b, Vector((b.x, -0.27, 0.33)), 0.06, 0.03)


@style
def mullet(bm, rnd):
    base_cap(bm, low_front=0.66)
    for i in range(5):
        az = 180 - 40 + 80 * i / 4
        b = surf(az, 62)
        blade(bm, b, b + Vector((0, -0.08, 0.06)), 0.06, 0.03)
    for i in range(7):                                     # long back
        az = -75 + 150 * i / 6
        b = surf(az, 25)
        blade(bm, b, Vector((b.x * 1.1, max(b.y, 0.12) + 0.06, -0.12 - 0.03 * (i % 2))), 0.07, 0.03, bend=(0, 0.05, 0))
    for side in (-1, 1):
        blade(bm, surf(side * 100, 35), out(surf(side * 100, 5), 1.08), 0.06, 0.03)


@style
def emo_fringe(bm, rnd):
    base_cap(bm, low_front=0.6)
    for i in range(6):                                     # long fringe down over one eye
        b = surf(140 + 12 * i, 65, 1.02)
        tip = Vector((0.13 - 0.045 * i, -0.27, 0.22 + 0.025 * i))
        blade(bm, b, tip, 0.065, 0.03, bend=(0.02, -0.05, 0.02))
    for side in (-1, 1):
        for i in range(3):
            az = side * (100 + 20 * i)
            blade(bm, surf(az, 35), out(surf(az, -20), 1.1), 0.06, 0.03)
    for i in range(5):
        az = -50 + 25 * i
        blade(bm, surf(az, 30), out(surf(az, -15), 1.1), 0.07, 0.03)


@style
def short_crop(bm, rnd):
    base_cap(bm, low_front=0.66, low=-0.05, k=1.0)
    for i in range(14):
        az, el = rnd.uniform(-170, 170), rnd.uniform(35, 85)
        b = surf(az, el, 1.0)
        n = (b - C).normalized()
        blade(bm, b, b + (n + Vector((0, -0.3, 0.2))).normalized() * 0.06, 0.05, 0.02)


@style
def wolf_cut(bm, rnd):
    base_cap(bm, low_front=0.56, puff=0.08)
    for i in range(5):
        az = 180 - 45 + 90 * i / 4
        b = surf(az, 55, 1.03)
        blade(bm, b, Vector((b.x * 1.05, -0.275, 0.35)), 0.065, 0.03)
    for side in (-1, 1):
        for i in range(5):
            az = side * (85 + 11 * i)
            el = 45 if i % 2 else 15
            blade(bm, surf(az, el), out(surf(az + side * 8, el - 40), 1.25), 0.06, 0.03)
    for i in range(6):
        az = -60 + 24 * i
        blade(bm, surf(az, 40), out(surf(az, -10), 1.2), 0.065, 0.03)
    for az in (160, -170, 120):
        b = surf(az, 78)
        blade(bm, b, out(surf(az, 90), 1.3), 0.05, 0.025)


@style
def faux_hawk(bm, rnd):
    base_cap(bm, low_front=0.68, low=-0.05)
    for i in range(7):
        az = 170 - 340 * i / 6 if False else 180 - 150 * i / 6
        b = surf(az, 82 - abs(i - 3) * 3, 1.0)
        blade(bm, b, out(b, 1.0) + Vector((0, 0.04, 0.17 - 0.015 * abs(i - 2))), 0.06, 0.03)


def build(name, style_name, colour, head, coll, seed=3):
    global R
    R = bc.fit_ellipsoid(bc.head_points(head), C, (0.23, 0.225, 0.2), zmin=0.22, margin=1.05)
    mat = bc.mat(f"{name}_meshhair", colour, 0.7)
    mat.use_backface_culling = False
    bm = bmesh.new()
    STYLES[style_name](bm, random.Random(seed))
    return _mesh("MeshHair", bm, mat, head, coll)
