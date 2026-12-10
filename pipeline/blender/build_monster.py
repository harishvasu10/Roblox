"""Build "the Watcher": a tall, thin, pale horror monster for the horror Shorts.

Run in Blender: Scripting tab -> Open this file -> Run Script. It adds a new "Monster" collection and
never deletes your objects. Headless: python blender/build_monster.py (with the bpy venv).
Exports ../assets/watcher.glb. Every movable part has its pivot at its joint so three.js can animate it:
  Torso (hips) > Neck > Head (eye sockets, glints, mouth), Torso > LeftArm > LeftForearm,
  HandL / HandR (separate, so they can grip a ledge) > Finger0..3a > Finger0..3b.
Blender front is -Y; it becomes +Z (facing the camera) in three.js.
"""
import bpy, bmesh, math
from mathutils import Vector, Matrix
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"


def mat(name, rgb, rough=0.55, emit=None, strength=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = strength
    return m


def vcol_mat(name, rgb, rough):
    m = mat(name, rgb, rough)
    nt = m.node_tree
    attr = nt.nodes.new("ShaderNodeVertexColor"); attr.layer_name = "Col"
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
    mix.inputs["Factor"].default_value = 1.0
    mix.inputs["A"].default_value = (*rgb, 1)
    nt.links.new(attr.outputs["Color"], mix.inputs["B"])
    nt.links.new(mix.outputs["Result"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


def make_materials():
    global SKIN, DARK, GLINT, GUMS, TEETH
    SKIN = vcol_mat("watcher_skin", (0.72, 0.68, 0.62), 0.5)
    DARK = mat("watcher_socket", (0.015, 0.01, 0.01), 0.9)
    GLINT = mat("watcher_glint", (0.9, 0.85, 0.6), 0.3, emit=(1.0, 0.92, 0.6), strength=4.0)
    GUMS = mat("watcher_mouth", (0.08, 0.02, 0.02), 0.8)
    TEETH = mat("watcher_teeth", (0.85, 0.8, 0.68), 0.35)


def link(ob, coll):
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    coll.objects.link(ob)


def finish(ob, name, material, coll, parent=None, pivot=(0, 0, 0), subsurf=2, smooth=True):
    """Name it, move its origin to `pivot` (world space) and parent it, keeping its place."""
    ob.name = name
    ob.data.name = "watcher_" + name
    ob.data.materials.clear()
    ob.data.materials.append(material)
    bpy.context.view_layer.update()
    mw = ob.matrix_world.copy()
    piv = Vector(pivot)
    ob.data.transform(mw)                      # bake current transform into the mesh
    ob.matrix_world = Matrix.Identity(4)
    ob.data.transform(Matrix.Translation(-piv))
    ob.location = piv
    if smooth:
        for p in ob.data.polygons:
            p.use_smooth = True
    if subsurf:
        mod = ob.modifiers.new("Subsurf", "SUBSURF")
        mod.levels = mod.render_levels = subsurf
    link(ob, coll)
    if parent:
        bpy.context.view_layer.update()
        ob.parent = parent
        ob.matrix_parent_inverse = parent.matrix_world.inverted()   # keep its world position
    return ob


def cyl(name, p0, p1, r0, r1, material, coll, parent=None, verts=10):
    """Tapered limb from p0 (pivot) to p1."""
    p0, p1 = Vector(p0), Vector(p1)
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r0, radius2=r1, depth=(p1 - p0).length)
    ob = bpy.context.active_object
    ob.location = (p0 + p1) / 2
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(p1 - p0)
    return finish(ob, name, material, coll, parent, pivot=p0, subsurf=1)


def ball(name, loc, scale, material, coll, parent=None, subsurf=1, segs=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segs, ring_count=segs // 2, radius=1, location=loc)
    ob = bpy.context.active_object
    ob.scale = scale
    return finish(ob, name, material, coll, parent, pivot=loc, subsurf=subsurf)


def build(coll):
    root = bpy.data.objects.new("watcher", None)
    coll.objects.link(root)

    # torso: thin, long, slightly hunched; pivot at the hips (z = 1.05)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.5))
    t = bpy.context.active_object
    t.scale = (0.34, 0.2, 0.95)
    bpy.context.view_layer.update()
    for v in t.data.vertices:                 # narrow waist, wider ribcage
        if v.co.z < 0:
            v.co.x *= 0.7
    torso = finish(t, "Torso", SKIN, coll, root, pivot=(0, 0, 1.05), subsurf=2)

    neck = cyl("Neck", (0, 0.02, 1.95), (0, -0.02, 2.2), 0.055, 0.045, SKIN, coll, torso)

    # head: one sculpted mesh. Sockets, brow, nose, cheekbones and a wide grin are carved into a dense
    # sphere with smooth falloffs, and crevices are darkened with vertex colours (exported as COLOR_0).
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1, location=(0, 0, 0))
    h = bpy.context.active_object
    me = h.data
    g = lambda d, r: math.exp(-(d / r) ** 2)
    mouth_z = lambda x: -0.46 + 0.42 * x * x
    shade = []
    for v in me.vertices:
        x, y, z = v.co
        n = v.co.normalized()
        off, dark = 0.0, 0.0
        front = max(0.0, -y)
        for sx in (1, -1):
            d = (Vector((x, y, z)) - Vector((sx * 0.36, -0.86, 0.12))).length
            off -= 0.27 * g(d, 0.2); dark = max(dark, g(d, 0.2))
            d = (Vector((x, y, z)) - Vector((sx * 0.56, -0.72, -0.12))).length
            off += 0.05 * g(d, 0.16)                                   # cheekbones
            d = (Vector((x, y, z)) - Vector((sx * 0.48, -0.78, -0.38))).length
            off -= 0.07 * g(d, 0.16); dark = max(dark, 0.35 * g(d, 0.16))  # hollow cheeks
        off += 0.07 * g(z - 0.33, 0.07) * g(x, 0.55) * front            # heavy brow ridge
        off += 0.14 * g(x, 0.065) * (g(z + 0.05, 0.16)) * front          # long nose
        if abs(x) < 0.75 and y < 0:
            d = z - mouth_z(x)
            off -= 0.11 * g(d, 0.04) * g(x, 0.6) ** 0.3; dark = max(dark, 0.95 * g(d, 0.035) * (1 if abs(x) < 0.68 else 0))
        v.co = v.co + n * off
        if z < 0:                                                        # long narrow jaw
            k = 1 - 0.42 * (-z)
            v.co.x *= k
        shade.append(1.0 - 0.92 * min(1.0, dark))
    col = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    for i, c in enumerate(shade):
        col.data[i].color = (c, c * 0.97, c * 0.95, 1.0)
    h.location = (0, -0.02, 2.42)
    h.scale = (0.15, 0.17, 0.25)
    head = finish(h, "Head", SKIN, coll, neck, pivot=(0, -0.02, 2.2), subsurf=0)

    def surface(x, z, inset):
        """Point on the carved face (approx.) at normalised x, z, pushed in by `inset` (normalised)."""
        y = -math.sqrt(max(0.0, 1 - x * x - z * z)) + inset
        if z < 0:
            x *= 1 - 0.42 * (-z)
        return Vector((x * 0.15, y * 0.17 - 0.02, z * 0.25 + 2.42))

    for side, sx in (("L", 1), ("R", -1)):
        ball(f"Glint{side}", surface(sx * 0.36, 0.12, 0.2), (0.007, 0.004, 0.007), GLINT, coll, head, subsurf=0, segs=12)
    for i in range(15):                                                  # two rows of small uneven teeth
        x = (i - 7) / 7 * 0.62
        for row, dz in (("u", 0.022), ("l", -0.022)):
            p = surface(x, mouth_z(x) + dz, 0.07)
            bpy.ops.mesh.primitive_cube_add(size=1, location=p)
            tooth = bpy.context.active_object
            tooth.scale = (0.0075, 0.005, 0.009 + 0.002 * ((i * 7) % 3))
            finish(tooth, f"Tooth{row}{i}", TEETH, coll, head, pivot=tooth.location.copy(), subsurf=1)

    # long arms (mostly hidden behind walls/fences in shots)
    for side, x in (("Left", 1), ("Right", -1)):
        up = cyl(f"{side}Arm", (x * 0.2, 0, 1.88), (x * 0.26, 0, 1.25), 0.05, 0.04, SKIN, coll, torso)
        cyl(f"{side}Forearm", (x * 0.26, 0, 1.25), (x * 0.28, 0, 0.62), 0.04, 0.028, SKIN, coll, up)
        cyl(f"{side}Leg", (x * 0.1, 0, 1.05), (x * 0.12, 0, 0.0), 0.06, 0.035, SKIN, coll, torso)

    # hands: separate roots so they can grip a ledge. Built pointing forward (-Y) with fingers to curl.
    for side, x in (("L", 1), ("R", -1)):
        hx = x * 0.35
        bpy.ops.mesh.primitive_cube_add(size=1, location=(hx, 0, 0))
        palm = bpy.context.active_object
        palm.scale = (0.09, 0.11, 0.025)
        hand = finish(palm, f"Hand{side}", SKIN, coll, root, pivot=(hx, 0.05, 0), subsurf=2)
        for i in range(4):
            fx = hx + (i - 1.5) * 0.024
            a = cyl(f"Finger{side}{i}a", (fx, -0.05, 0), (fx, -0.15 - 0.01 * (i % 3), 0), 0.011, 0.009, SKIN, coll, hand, verts=8)
            cyl(f"Finger{side}{i}b", (fx, -0.15 - 0.01 * (i % 3), 0), (fx, -0.25 - 0.015 * (i % 3), 0), 0.009, 0.005, SKIN, coll, a, verts=8)
    return root


def export(root, path):
    bpy.ops.object.select_all(action="DESELECT")
    for ob in [root] + list(root.children_recursive):
        ob.select_set(True)
    bpy.context.view_layer.objects.active = root
    bpy.ops.export_scene.gltf(filepath=str(path), export_format="GLB", use_selection=True,
                              export_apply=True, export_yup=True, export_vertex_color="ACTIVE")


def main():
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    make_materials()
    coll = bpy.data.collections.new("Monster")
    bpy.context.scene.collection.children.link(coll)
    ASSETS.mkdir(parents=True, exist_ok=True)
    root = build(coll)
    export(root, ASSETS / "watcher.glb")
    print("exported watcher")


if __name__ == "__main__":
    main()
