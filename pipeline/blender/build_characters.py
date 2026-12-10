"""Build the Short #1 cast as blocky Roblox-style characters and export each to GLB.

Rig style: R6-like. Every body part is its own object whose origin sits on its
joint (neck, shoulders, hips), parented to the torso. three.js animates those
objects directly, so no armature is needed.

Run headless:  python build_characters.py         (uses the `bpy` module)
Run in Blender: open in the Text Editor and press Run Script. It only ADDS a
collection called "Cast"; it never deletes your objects.
Output: ../assets/<name>.glb
"""
import math
from pathlib import Path

import bpy

HERE = Path(bpy.data.filepath).parent if bpy.data.filepath else Path(__file__).resolve().parent
ASSETS = (Path(__file__).resolve().parent.parent / "assets")
FACES_PNG = ASSETS / "faces.png"
S = 0.35  # metres per Roblox "stud"

CAST = {
    "brother": dict(scale=1.0, skin=(0.96, 0.78, 0.60), shirt=(0.10, 0.18, 0.38),
                    pants=(0.16, 0.16, 0.18), hair=(0.30, 0.18, 0.10), hair_style="messy", hood=True),
    "mia": dict(scale=0.78, skin=(0.96, 0.78, 0.60), shirt=(0.95, 0.55, 0.72),
                pants=(0.95, 0.55, 0.72), hair=(0.18, 0.10, 0.06), hair_style="pigtails", hood=False),
    "man": dict(scale=1.05, skin=(0.80, 0.58, 0.42), shirt=(0.20, 0.45, 0.30),
                pants=(0.18, 0.22, 0.40), hair=(0.05, 0.05, 0.05), hair_style="short", hood=False),
}


def mat(name, rgb, rough=0.6):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*rgb, 1.0)
    p.inputs["Roughness"].default_value = rough
    return m


def face_mat():
    m = bpy.data.materials.get("Face") or bpy.data.materials.new("Face")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes.get("Principled BSDF")
    if any(n.type == "TEX_IMAGE" for n in nt.nodes):
        return m
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(FACES_PNG), check_existing=True)
    nt.links.new(tex.outputs["Color"], p.inputs["Base Color"])
    nt.links.new(tex.outputs["Alpha"], p.inputs["Alpha"])
    p.inputs["Roughness"].default_value = 0.8
    try:
        m.surface_render_method = "BLENDED"
    except AttributeError:
        m.blend_method = "BLEND"
    return m


def block(name, size, pivot_offset, material, parent=None, loc=(0, 0, 0), bevel=0.04, coll=None):
    """Box of `size` (x, y, z) whose mesh is shifted by pivot_offset from its origin."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    ob = bpy.context.active_object
    ob.name = name
    ob.data.name = name
    for v in ob.data.vertices:
        v.co.x = v.co.x * size[0] + pivot_offset[0]
        v.co.y = v.co.y * size[1] + pivot_offset[1]
        v.co.z = v.co.z * size[2] + pivot_offset[2]
    if bevel:
        mod = ob.modifiers.new("Bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 3
    ob.data.materials.append(material)
    for poly in ob.data.polygons:
        poly.use_smooth = True
    _relink(ob, coll)
    if parent:
        ob.parent = parent
    ob.location = loc
    return ob


def _relink(ob, coll):
    if coll is None:
        return
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    coll.objects.link(ob)


def build(name, spec, coll):
    k = spec["scale"]
    skin = mat(f"{name}_skin", spec["skin"], 0.5)
    shirt = mat(f"{name}_shirt", spec["shirt"], 0.85)
    pants = mat(f"{name}_pants", spec["pants"], 0.85)
    hair = mat(f"{name}_hair", spec["hair"], 0.7)

    root = bpy.data.objects.new(name, None)
    coll.objects.link(root)
    root.scale = (k, k, k)

    leg_h, torso_h = 2 * S, 2 * S
    torso = block("Torso", (2 * S, 1 * S, torso_h), (0, 0, 0), shirt, root,
                  loc=(0, 0, leg_h + torso_h / 2), coll=coll)
    for side, x in (("Left", 1), ("Right", -1)):
        block(f"{side}Arm", (1 * S * 0.95, 1 * S * 0.95, 2 * S), (0, 0, -S + 0.15 * S), skin if not spec["hood"] else shirt,
              torso, loc=(x * 1.5 * S, 0, torso_h / 2 - 0.15 * S), coll=coll)
        block(f"{side}Leg", (1 * S * 0.98, 1 * S * 0.98, leg_h), (0, 0, -leg_h / 2), pants,
              torso, loc=(x * 0.5 * S, 0, -torso_h / 2), coll=coll)
    if spec["hood"]:  # hands poke out of the hoodie sleeves
        for side in ("Left", "Right"):
            arm = bpy.data.objects[f"{side}Arm"] if f"{side}Arm" in bpy.data.objects else None
            if arm:
                block(f"{side}Hand", (0.9 * S, 0.9 * S, 0.35 * S), (0, 0, 0), skin, arm,
                      loc=(0, 0, -1.85 * S), bevel=0.03, coll=coll)

    # head: rounded box like the classic Roblox head
    head = block("Head", (1.25 * S, 1.2 * S, 1.2 * S), (0, 0, 0.6 * S), skin, torso,
                 loc=(0, 0, torso_h / 2), bevel=0.12, coll=coll)
    # face decal: plane just in front of the head (-Y is "forward" in Blender front view)
    bpy.ops.mesh.primitive_plane_add(size=1)
    face = bpy.context.active_object
    face.name = "Face"
    face.data.name = f"{name}_face"
    face.scale = (1.1 * S, 1.1 * S, 1)
    face.rotation_euler = (math.radians(90), 0, 0)
    face.data.materials.append(face_mat())
    _relink(face, coll)
    face.parent = head
    face.location = (0, -0.61 * S, 0.6 * S)

    # hair
    style = spec["hair_style"]
    block("HairTop", (1.35 * S, 1.3 * S, 0.35 * S), (0, 0, 0), hair, head, loc=(0, 0.03 * S, 1.22 * S), bevel=0.06, coll=coll)
    block("HairBack", (1.35 * S, 0.3 * S, 0.9 * S), (0, 0, 0), hair, head, loc=(0, 0.55 * S, 0.85 * S), bevel=0.05, coll=coll)
    if style == "messy":
        for i, (x, y, z) in enumerate([(-0.35, -0.45, 1.28), (0.1, -0.5, 1.32), (0.45, -0.4, 1.25)]):
            b = block(f"HairTuft{i}", (0.45 * S, 0.4 * S, 0.3 * S), (0, 0, 0), hair, head,
                      loc=(x * S, y * S, z * S), bevel=0.04, coll=coll)
            b.rotation_euler = (0.3, 0.2 * (i - 1), 0.3 * (i - 1))
    elif style == "pigtails":
        for x in (-1, 1):
            block(f"Pigtail{'L' if x > 0 else 'R'}", (0.4 * S, 0.4 * S, 0.7 * S), (0, 0, 0), hair, head,
                  loc=(x * 0.82 * S, 0.25 * S, 0.75 * S), bevel=0.08, coll=coll)
        block("Bangs", (1.3 * S, 0.25 * S, 0.25 * S), (0, 0, 0), hair, head, loc=(0, -0.55 * S, 1.12 * S), bevel=0.04, coll=coll)
    if spec["hood"]:
        block("Hood", (1.6 * S, 0.5 * S, 0.7 * S), (0, 0, 0), shirt, torso, loc=(0, 0.55 * S, torso_h / 2 + 0.1 * S), bevel=0.1, coll=coll)

    # keep names unique per character for later lookups in this Blender session
    for ob in [root] + list(root.children_recursive):
        if ob is not root and not ob.name.startswith(name + ":"):
            ob["part"] = ob.name.split(".")[0]
    return root


def export(root, path):
    bpy.ops.object.select_all(action="DESELECT")
    for ob in [root] + list(root.children_recursive):
        ob.select_set(True)
    bpy.context.view_layer.objects.active = root
    bpy.ops.export_scene.gltf(filepath=str(path), export_format="GLB", use_selection=True,
                              export_apply=True, export_extras=True, export_yup=True)


def main():
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    coll = bpy.data.collections.new("Cast")
    bpy.context.scene.collection.children.link(coll)
    ASSETS.mkdir(parents=True, exist_ok=True)
    for i, (name, spec) in enumerate(CAST.items()):
        root = build(name, spec, coll)
        export(root, ASSETS / f"{name}.glb")
        # rename parts so the next character can reuse the plain names
        for ob in list(root.children_recursive):
            ob.name = f"{name}:{ob['part']}"
        root.location.x = i * 2.0
        print("exported", name)


if __name__ == "__main__":
    main()
