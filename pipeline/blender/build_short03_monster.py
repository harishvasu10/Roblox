"""Short #3 monster, first pass: a hulking slush giant (NOT Roblox-shaped), sculpted with metaballs.

Harish's reference (2026-12-12): a huge blue-grey ogre, heavy brow, underbite, big belly, thick arms with
big hands, loincloth, striped headwear. Ours is an original take: pale slush-blue skin, tiny sunken eyes,
two tusks, ragged loincloth, a long drooping striped stocking cap.

Parts are separate objects with pivots on their joints, named like the R6 rig (Torso, Head, LeftArm,
RightArm, LeftLeg, RightLeg) so the three.js Character class can pose it. About 4.3 m tall.
Run: python blender/build_short03_monster.py  ->  ../assets/s3_giant.glb
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_characters as bc   # noqa: E402

SKIN = (0.47, 0.51, 0.66)


def meta(name, pivot, elems, material, parent, coll, res=0.06):
    """elems: (type, world centre, radius, (sx, sy, sz)). Mesh is built around `pivot` (the joint)."""
    mb = bpy.data.metaballs.new(name)
    mb.resolution = res
    mb.render_resolution = res
    mb.threshold = 0.15
    for el in elems:
        typ, co, r, size = el[:4]
        e = mb.elements.new(type=typ)
        e.co = Vector(co) - Vector(pivot)
        e.radius = r
        if len(el) > 4 and el[4]:          # negative element carves a hollow (e.g. an open mouth)
            e.use_negative = True
            e.stiffness = 10.0
        if typ == "ELLIPSOID":
            e.size_x, e.size_y, e.size_z = size
    ob = bpy.data.objects.new(name + "_mb", mb)
    bpy.context.scene.collection.objects.link(ob)
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.convert(target="MESH")
    me_ob = bpy.context.active_object
    me_ob.name = name
    for p in me_ob.data.polygons:
        p.use_smooth = True
    me_ob.data.materials.clear()
    me_ob.data.materials.append(material)
    bc._relink(me_ob, coll)
    me_ob.parent = parent
    me_ob.location = pivot if parent is None or parent.type == "EMPTY" else (Vector(pivot) - parent_world(parent))
    for o in list(bpy.data.objects):
        if o.type == "META":
            bpy.data.objects.remove(o)
    return me_ob


PIV = {}


def parent_world(ob):
    return Vector(PIV.get(ob.name, (0, 0, 0)))


def B(co, r):
    return ("BALL", co, r, None)


def E(co, r, s):
    return ("ELLIPSOID", co, r, s)


def build(coll):
    skin = bc.mat("giant_skin", SKIN, 0.5)
    dark = bc.mat("giant_mouth", (0.10, 0.05, 0.07), 0.8)
    tusk = bc.mat("giant_tusk", (0.90, 0.86, 0.72), 0.4)
    cloth = bc.mat("giant_cloth", (0.22, 0.12, 0.08), 0.95)
    eye = bc.mat("giant_eye", (0.92, 0.90, 0.80), 0.3)
    pupil = bc.mat("giant_pupil", (0.03, 0.03, 0.03), 0.3)
    stripeA, stripeB = bc.mat("giant_capA", (0.40, 0.30, 0.70), 0.9), bc.mat("giant_capB", (0.92, 0.92, 0.95), 0.9)

    root = bpy.data.objects.new("s3_giant", None)
    coll.objects.link(root)
    torso_p = (0, 0, 1.35)
    PIV["Torso"] = torso_p
    torso = meta("Torso", torso_p, [
        E((0, 0, 1.45), 0.75, (1.0, 0.85, 0.8)),        # hips
        B((0, -0.25, 1.85), 0.95),                       # belly
        E((0, 0.05, 2.6), 1.0, (1.15, 0.8, 0.7)),        # chest
        B((0.9, 0.05, 2.85), 0.5), B((-0.9, 0.05, 2.85), 0.5),   # shoulders
        E((0, 0.2, 3.05), 0.6, (1.2, 0.8, 0.6)),         # traps / hunch
        E((0.35, -0.55, 2.5), 0.35, (1.0, 0.5, 0.7)), E((-0.35, -0.55, 2.5), 0.35, (1.0, 0.5, 0.7)),  # pecs
    ], skin, root, coll)
    torso.location = torso_p
    # loincloth: tapered skirt hanging from the hips
    bm_pts = []
    import bmesh
    bm = bmesh.new()
    top, bot = [], []
    for i in range(40):
        a = 2 * math.pi * i / 40
        top.append(bm.verts.new((math.cos(a) * 0.82, math.sin(a) * 0.72 - 0.05, 0.25)))
        flap = 1.0 if abs(math.sin(a)) > 0.6 else 0.7       # longer at front and back
        bot.append(bm.verts.new((math.cos(a) * 0.9, math.sin(a) * 0.82 - 0.05, 0.25 - 0.75 * flap - 0.05 * math.sin(7 * a))))
    for i in range(40):
        j = (i + 1) % 40
        bm.faces.new((top[i], top[j], bot[j], bot[i]))
    me = bpy.data.meshes.new("loincloth")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(cloth)
    lc = bpy.data.objects.new("Loincloth", me)
    bpy.context.scene.collection.objects.link(lc)
    lc.modifiers.new("Thickness", "SOLIDIFY").thickness = 0.03
    bc._relink(lc, coll)
    lc.parent = torso
    lc.location = (0, 0, 0)

    head_p = (0, -0.1, 3.2)
    PIV["Head"] = head_p
    head = meta("Head", head_p, [
        E((0, -0.15, 3.5), 0.42, (0.9, 0.9, 1.0)),         # skull (small for the body)
        E((0, -0.48, 3.6), 0.3, (1.25, 0.35, 0.28)),       # heavy brow ridge
        E((0, -0.38, 3.22), 0.33, (1.1, 0.8, 0.55)),       # underbite jaw
        B((0, -0.6, 3.45), 0.12),                          # nose
        B((0.37, -0.1, 3.45), 0.1), B((-0.37, -0.1, 3.45), 0.1),   # ears
    ], skin, torso, coll)
    head.location = Vector(head_p) - Vector(torso_p)
    hl = lambda p: Vector(p) - Vector(head_p)
    for side in (-1, 1):
        bc.shell(f"Eye{side}", hl((side * 0.14, -0.55, 3.5)), (0.05, 0.03, 0.04), lambda x, y, z: True, eye, head, coll, segs=16, rings=8, subsurf=0)
        bc.shell(f"Pupil{side}", hl((side * 0.135, -0.58, 3.49)), (0.022, 0.012, 0.022), lambda x, y, z: True, pupil, head, coll, segs=12, rings=6, subsurf=0)
        bc.lock(f"Tusk{side}", [hl((side * 0.17, -0.62, 3.2)), hl((side * 0.18, -0.66, 3.3)), hl((side * 0.15, -0.66, 3.4))], 0.035, 0.006, tusk, head, coll)
    bc.shell("Mouth", hl((0, -0.64, 3.27)), (0.17, 0.02, 0.035), lambda x, y, z: True, dark, head, coll, segs=16, rings=8, subsurf=0)
    for k, x in enumerate((-0.06, 0.06)):           # two blunt lower teeth
        bc.block(f"Tooth{k}", (0.05, 0.03, 0.06), (0, 0, 0), tusk, head, loc=hl((x, -0.665, 3.29)), bevel=0.01, coll=coll)
    # long drooping striped stocking cap
    path = [Vector((0, -0.1, 3.82)), Vector((0, -0.05, 4.08)), Vector((0, 0.1, 4.3)), Vector((0, 0.35, 4.35)),
            Vector((0, 0.55, 4.18)), Vector((0, 0.62, 3.95))]
    bc.shell("CapBase", hl((0, -0.13, 3.68)), (0.46, 0.46, 0.25), lambda x, y, z: z > -0.1, stripeA, head, coll, segs=32, rings=16)
    segs = 10
    import mathutils.geometry as G
    curve = [path[0]]
    for i in range(1, len(path)):
        curve.append(path[i])
    pts = []
    for i in range(segs * 3 + 1):
        t = i / (segs * 3) * (len(curve) - 1)
        a = int(min(t, len(curve) - 2))
        f = t - a
        pts.append(curve[a].lerp(curve[a + 1], f))
    for s in range(segs):
        p = pts[s * 3:(s * 3) + 4]
        r0 = 0.36 * (1 - s / segs) + 0.04
        r1 = 0.36 * (1 - (s + 1) / segs) + 0.04
        bc.lock(f"Cap{s}", [hl(q) for q in p], r0, r1, stripeA if s % 2 == 0 else stripeB, head, coll)
    bc.shell("CapTip", hl((0, 0.62, 3.9)), (0.09, 0.09, 0.09), lambda x, y, z: True, stripeB, head, coll, segs=16, rings=8)

    for side, nm in ((1, "Left"), (-1, "Right")):
        sp = (side * 1.0, 0.05, 2.95)
        PIV[f"{nm}Arm"] = sp
        arm = meta(f"{nm}Arm", sp, [
            B((side * 1.18, 0.05, 2.45), 0.42),               # upper arm
            B((side * 1.25, 0.0, 2.05), 0.35),
            E((side * 1.35, -0.05, 1.6), 0.42, (0.85, 0.85, 1.0)),  # big forearm
            E((side * 1.38, -0.12, 1.05), 0.36, (0.95, 1.1, 0.95)),   # hand
            B((side * 1.3, -0.32, 0.9), 0.14), B((side * 1.45, -0.3, 0.88), 0.13),   # knuckles / fingers
        ], skin, torso, coll)
        arm.location = Vector(sp) - Vector(torso_p)
        hp = (side * 0.45, 0, 1.3)
        PIV[f"{nm}Leg"] = hp
        leg = meta(f"{nm}Leg", hp, [
            B((side * 0.48, 0, 1.0), 0.5),
            B((side * 0.52, -0.02, 0.55), 0.42),
            E((side * 0.54, -0.2, 0.14), 0.3, (1.1, 1.5, 0.6)),   # foot
        ], skin, torso, coll)
        leg.location = Vector(hp) - Vector(torso_p)
    for ob in root.children_recursive:
        ob["part"] = ob.name.split(".")[0]
    return root


def main():
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    coll = bpy.data.collections.new("Monster3")
    bpy.context.scene.collection.children.link(coll)
    root = build(coll)
    bc.export(root, bc.ASSETS / "s3_giant.glb")
    print("exported s3_giant")


if __name__ == "__main__":
    main()
