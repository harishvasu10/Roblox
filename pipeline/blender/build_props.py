"""Build reusable backyard/horror props and export them to ../assets/props.glb.

Run in Blender: Scripting tab -> Open -> Run Script (adds a "Props" collection, deletes nothing).
Headless: python blender/build_props.py
Each prop is one root object sitting on the ground at the origin; three.js clones them by name:
  Pumpkin, JackOLantern, Lantern, Flashlight, TrashCan, TireSwing, Ball, Crate, Gnome
"""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
RND = random.Random(11)


def srgb(c):
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def mat(name, rgb, rough=0.6, metal=0.0, emit=None, strength=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*srgb(rgb), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*srgb(emit), 1)
        b.inputs["Emission Strength"].default_value = strength
    return m


def obj_from_bm(name, bm, material, coll, parent=None, smooth=True, subsurf=0):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    me.materials.append(material)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    if subsurf:
        m = ob.modifiers.new("Subsurf", "SUBSURF")
        m.levels = m.render_levels = subsurf
    if parent:
        ob.parent = parent
    return ob


def box(name, size, loc, material, coll, parent=None, bevel=0.01):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        v.co = Vector((v.co.x * size[0] + loc[0], v.co.y * size[1] + loc[1], v.co.z * size[2] + loc[2]))
    ob = obj_from_bm(name, bm, material, coll, parent, smooth=False)
    if bevel:
        m = ob.modifiers.new("Bevel", "BEVEL")
        m.width = bevel
        m.segments = 2
    return ob


def cyl(name, r, h, loc, material, coll, parent=None, segs=24, r2=None, caps=True, fn=None):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=caps, segments=segs, radius1=r, radius2=r if r2 is None else r2, depth=h)
    for v in bm.verts:
        if fn:
            fn(v)
        v.co += Vector(loc)
    return obj_from_bm(name, bm, material, coll, parent)


def pumpkin(name, coll, size=0.32, carved=False):
    skin = mat("pumpkin_skin", (0.93, 0.45, 0.08), 0.55)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1)
    for v in bm.verts:
        a = math.atan2(v.co.y, v.co.x)
        k = 1 - 0.07 * (1 - abs(math.cos(5 * a)))          # 10 ribs
        flat = 0.78
        v.co = Vector((v.co.x * k * size, v.co.y * k * size, (v.co.z * flat * size) + flat * size))
        if abs(v.co.z - 2 * flat * size) < 0.04 * size or v.co.z < 0.04 * size:
            pass
    root = obj_from_bm(name, bm, skin, coll)
    stem = cyl(name + "_stem", 0.045 * size / 0.32, 0.12 * size / 0.32, (0, 0, 2 * 0.78 * size + 0.03), mat("pumpkin_stem", (0.35, 0.3, 0.12), 0.8), coll, root, segs=8, r2=0.03 * size / 0.32)
    stem.rotation_euler = (0.25, 0.1, 0)
    if carved:
        glow = mat("pumpkin_glow", (1.0, 0.6, 0.15), 0.5, emit=(1.0, 0.55, 0.1), strength=12.0)
        z0 = 0.78 * size
        def tri(n, pts):
            bm = bmesh.new()
            vs = [bm.verts.new(p) for p in pts]
            bm.faces.new(vs)
            return obj_from_bm(n, bm, glow, coll, root, smooth=False)
        f = -size * 0.985                               # front surface (-Y)
        for sx in (1, -1):
            cx = sx * 0.33 * size
            tri(f"{name}_eye{sx}", [(cx - 0.12 * size, f, z0 + 0.12 * size), (cx + 0.12 * size, f, z0 + 0.12 * size), (cx, f, z0 + 0.34 * size)])
        tri(f"{name}_nose", [(-0.07 * size, f, z0), (0.07 * size, f, z0), (0, f, z0 + 0.12 * size)])
        pts = []
        for i in range(9):
            x = (-0.5 + i / 8) * size
            pts.append((x, f, z0 - 0.16 * size - (0.08 * size if i % 2 else 0) - 0.08 * size * (1 - abs(x / (0.5 * size)))))
        for i in range(8, -1, -1):
            x = (-0.5 + i / 8) * size
            pts.append((x, f, z0 - 0.34 * size - 0.06 * size * (1 - abs(x / (0.5 * size)))))
        bm = bmesh.new()
        vs = [bm.verts.new(p) for p in pts]
        bm.faces.new(vs)
        obj_from_bm(f"{name}_mouth", bm, glow, coll, root, smooth=False)
    return root


def lantern(coll):
    iron = mat("iron", (0.08, 0.08, 0.09), 0.45, metal=0.8)
    glass = mat("lantern_glass", (1.0, 0.8, 0.5), 0.2, emit=(1.0, 0.72, 0.35), strength=8.0)
    root = box("Lantern", (0.2, 0.2, 0.03), (0, 0, 0.015), iron, coll)
    box("Lantern_glass", (0.15, 0.15, 0.24), (0, 0, 0.15), glass, coll, root, bevel=0)
    for x in (-1, 1):
        for y in (-1, 1):
            box("Lantern_post", (0.02, 0.02, 0.26), (x * 0.085, y * 0.085, 0.15), iron, coll, root, bevel=0)
    cyl("Lantern_roof", 0.15, 0.08, (0, 0, 0.32), iron, coll, root, segs=4, r2=0.02).rotation_euler = (0, 0, math.pi / 4)
    bpy.data.objects["Lantern_roof"].rotation_euler = (0, 0, 0)
    ring = bpy.ops.mesh.primitive_torus_add(major_radius=0.04, minor_radius=0.008, location=(0, 0, 0.4), rotation=(math.pi / 2, 0, 0))
    r = bpy.context.active_object
    r.name = "Lantern_ring"
    r.data.materials.append(iron)
    for c in list(r.users_collection):
        c.objects.unlink(r)
    coll.objects.link(r)
    r.parent = root
    return root


def flashlight(coll):
    body = mat("flashlight_body", (0.12, 0.12, 0.13), 0.35, metal=0.6)
    grip = mat("flashlight_grip", (0.85, 0.75, 0.1), 0.6)
    lens = mat("flashlight_lens", (1, 0.97, 0.9), 0.1, emit=(1.0, 0.95, 0.85), strength=20.0)
    # points along -Y (forward). Origin = where the hand holds it.
    def rot(v):
        v.co = Vector((v.co.x, -v.co.z, v.co.y))
    root = cyl("Flashlight", 0.022, 0.16, (0, 0, 0), grip, coll, segs=16, fn=rot)
    cyl("Flashlight_head", 0.022, 0.07, (0, -0.11, 0), body, coll, root, segs=20, r2=0.036, fn=rot)
    cyl("Flashlight_lens", 0.033, 0.006, (0, -0.148, 0), lens, coll, root, segs=20, fn=rot)
    return root


def trash_can(coll):
    metal = mat("can_metal", (0.45, 0.48, 0.5), 0.35, metal=0.85)
    def ribs(v):
        a = math.atan2(v.co.y, v.co.x)
        for z in (-0.18, 0.0, 0.18):
            if abs(v.co.z - z) < 0.02:
                v.co.x *= 1.03
                v.co.y *= 1.03
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=0.24, radius2=0.27, depth=0.65)
    bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > 0.3], cuts=12)
    for v in bm.verts:
        ribs(v)
        v.co.z += 0.325
    root = obj_from_bm("TrashCan", bm, metal, coll)
    lid = cyl("TrashCan_lid", 0.29, 0.05, (0.04, 0.02, 0.68), metal, coll, root, segs=32, r2=0.2)
    lid.rotation_euler = (0.12, -0.06, 0)
    cyl("TrashCan_handle", 0.05, 0.03, (0.04, 0.02, 0.72), metal, coll, root, segs=12)
    return root


def tire_swing(coll):
    rubber = mat("rubber", (0.06, 0.06, 0.065), 0.75)
    rope = mat("rope", (0.55, 0.45, 0.3), 0.9)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.3, minor_radius=0.1, major_segments=40, minor_segments=16)
    t = bpy.context.active_object
    t.name = "TireSwing"
    t.data.transform(Matrix.Translation((0, 0, 0.75)))   # tire hangs 0.75 m up; origin stays on the ground
    t.data.materials.append(rubber)
    for p in t.data.polygons:
        p.use_smooth = True
    for c in list(t.users_collection):
        c.objects.unlink(t)
    coll.objects.link(t)
    knot = Vector((0, 0, 2.6))
    for i, a in enumerate((0, 2.1, 4.2)):
        base = Vector((math.cos(a) * 0.3, math.sin(a) * 0.3, 0.82))
        r = cyl(f"TireSwing_rope{i}", 0.012, (knot - base).length, (0, 0, 0), rope, coll, t, segs=6)
        r.location = (knot + base) / 2
        r.rotation_mode = "QUATERNION"
        r.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(knot - base)
    cyl("TireSwing_rope_main", 0.016, 1.6, (0, 0, 3.4), rope, coll, t, segs=6)
    return t


def gnome(coll):
    red = mat("gnome_hat", (0.75, 0.1, 0.1), 0.5)
    blue = mat("gnome_coat", (0.15, 0.3, 0.6), 0.5)
    skin = mat("gnome_skin", (0.95, 0.75, 0.6), 0.5)
    beard = mat("gnome_beard", (0.95, 0.95, 0.93), 0.8)
    root = cyl("Gnome", 0.09, 0.18, (0, 0, 0.09), blue, coll, segs=20, r2=0.07)
    ball("Gnome_head", (0, 0, 0.23), (0.055, 0.055, 0.055), skin, coll, root)
    ball("Gnome_beard", (0, -0.03, 0.2), (0.06, 0.04, 0.07), beard, coll, root)
    cyl("Gnome_hat", 0.065, 0.16, (0, 0.01, 0.33), red, coll, root, segs=20, r2=0.0)
    return root


def ball(name, loc, scale, material, coll, parent=None):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=1)
    for v in bm.verts:
        v.co = Vector((v.co.x * scale[0] + loc[0], v.co.y * scale[1] + loc[1], v.co.z * scale[2] + loc[2]))
    return obj_from_bm(name, bm, material, coll, parent)


def hand_mirror(coll):
    """Oval hand mirror lying in the XZ plane, glass facing -Y. Origin at the bottom of the handle."""
    frame = mat("mirror_frame", (0.85, 0.65, 0.25), 0.3, metal=0.9)
    glass = mat("mirror_glass", (0.8, 0.85, 0.9), 0.05, metal=1.0)
    def oval(name, rx, rz, depth, material, y, parent=None):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=1, radius2=1, depth=depth)
        for v in bm.verts:
            v.co = Vector((v.co.x * rx, v.co.z + y, v.co.y * rz + 0.28))
        return obj_from_bm(name, bm, material, coll, parent)
    root = cyl("HandMirror", 0.018, 0.16, (0, 0, 0.08), frame, coll, segs=12)
    oval("HandMirror_frame", 0.1, 0.13, 0.025, frame, 0, root)
    oval("HandMirror_glass", 0.085, 0.115, 0.004, glass, -0.014, root)
    return root


def teddy(coll):
    fur = mat("teddy_fur", (0.62, 0.42, 0.25), 0.95)
    light = mat("teddy_muzzle", (0.85, 0.72, 0.55), 0.95)
    dark = mat("teddy_eyes", (0.03, 0.03, 0.03), 0.3)
    root = ball("Teddy", (0, 0, 0.13), (0.11, 0.09, 0.13), fur, coll)
    ball("Teddy_head", (0, 0, 0.31), (0.09, 0.08, 0.085), fur, coll, root)
    for x in (-1, 1):
        ball("Teddy_ear", (x * 0.065, 0.01, 0.39), (0.035, 0.02, 0.035), fur, coll, root)
        ball("Teddy_arm", (x * 0.11, -0.02, 0.16), (0.035, 0.035, 0.07), fur, coll, root)
        ball("Teddy_leg", (x * 0.06, -0.05, 0.03), (0.045, 0.06, 0.035), fur, coll, root)
        ball("Teddy_eye", (x * 0.03, -0.075, 0.33), (0.012, 0.008, 0.012), dark, coll, root)
    ball("Teddy_muzzle", (0, -0.07, 0.29), (0.035, 0.025, 0.028), light, coll, root)
    ball("Teddy_nose", (0, -0.093, 0.3), (0.012, 0.008, 0.009), dark, coll, root)
    return root


def build(coll):
    hand_mirror(coll)
    teddy(coll)
    pumpkin("Pumpkin", coll, 0.28)
    pumpkin("JackOLantern", coll, 0.3, carved=True)
    lantern(coll)
    flashlight(coll)
    trash_can(coll)
    tire_swing(coll)
    gnome(coll)
    ball("Ball", (0, 0, 0.11), (0.11, 0.11, 0.11), mat("ball_red", (0.85, 0.12, 0.12), 0.35), coll)
    box("Crate", (0.5, 0.5, 0.5), (0, 0, 0.25), mat("crate_wood", (0.55, 0.38, 0.2), 0.8), coll, bevel=0.02)


def main():
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    coll = bpy.data.collections.new("Props")
    bpy.context.scene.collection.children.link(coll)
    build(coll)
    bpy.ops.object.select_all(action="DESELECT")
    for ob in coll.all_objects:
        ob.select_set(True)
    ASSETS.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=str(ASSETS / "props.glb"), export_format="GLB", use_selection=True,
                              export_apply=True, export_yup=True)
    print("exported props:", sorted(o.name for o in coll.objects if o.parent is None))


if __name__ == "__main__":
    main()
