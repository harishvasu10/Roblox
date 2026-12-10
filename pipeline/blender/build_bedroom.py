"""Build Mia's bedroom (Short #1) as blocky Roblox-style props and export ../assets/bedroom.glb.

Objects three.js looks up by name: MirrorSurface, FallenSheet, NightLight, WindowGlass,
ClockFace, Bed, Wardrobe. Run headless with `python build_bedroom.py`, or in Blender's
Text Editor (it only ADDS a "Bedroom" collection; it never deletes anything).
"""
from pathlib import Path

import bpy

ASSETS = Path(__file__).resolve().parent.parent / "assets"


def mat(name, rgb, rough=0.7, emit=None, metal=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*rgb, 1.0)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if emit:
        p.inputs["Emission Color"].default_value = (*emit[0], 1.0)
        p.inputs["Emission Strength"].default_value = emit[1]
    return m


def box(coll, name, size, loc, material, bevel=0.02, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod = ob.modifiers.new("Bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 2
    ob.data.materials.append(material)
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    coll.objects.link(ob)
    return ob


def main():
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    coll = bpy.data.collections.new("Bedroom")
    bpy.context.scene.collection.children.link(coll)

    wall = mat("Wall", (0.42, 0.50, 0.62), 0.9)
    trim = mat("Trim", (0.85, 0.85, 0.80), 0.6)
    floor = mat("FloorWood", (0.45, 0.30, 0.18), 0.6)
    wood = mat("Wood", (0.55, 0.36, 0.20), 0.6)
    dark_wood = mat("DarkWood", (0.30, 0.19, 0.11), 0.6)
    sheet = mat("Blanket", (0.55, 0.75, 0.95), 0.9)
    pillow = mat("Pillow", (0.95, 0.95, 0.92), 0.9)
    rug = mat("Rug", (0.70, 0.35, 0.45), 0.95)
    cover = mat("CoverSheet", (0.92, 0.92, 0.88), 0.95)
    mirror = mat("Mirror", (0.55, 0.62, 0.70), 0.05, metal=1.0)
    glass = mat("NightGlass", (0.05, 0.08, 0.20), 0.2, emit=((0.25, 0.35, 0.75), 0.6))
    lamp = mat("LampGlow", (1.0, 0.75, 0.45), 0.4, emit=((1.0, 0.65, 0.35), 4.0))
    clock_body = mat("ClockBody", (0.08, 0.08, 0.09), 0.5)
    clock_face = mat("ClockFace", (0.05, 0.0, 0.0), 0.5, emit=((1.0, 0.15, 0.1), 2.0))
    toy = mat("Toy", (0.95, 0.80, 0.25), 0.7)
    poster = mat("Poster", (0.30, 0.70, 0.55), 0.8)

    # shell: floor, back wall, left wall, right wall (front stays open for the camera)
    box(coll, "Floor", (5, 5, 0.1), (0, 0, -0.05), floor, 0)
    box(coll, "WallBack", (5, 0.1, 3), (0, 2.5, 1.5), wall, 0)
    box(coll, "WallLeft", (0.1, 5, 3), (-2.5, 0, 1.5), wall, 0)
    box(coll, "WallRight", (0.1, 5, 3), (2.5, 0, 1.5), wall, 0)
    box(coll, "Baseboard", (5, 0.05, 0.15), (0, 2.43, 0.075), trim, 0)
    box(coll, "Rug", (1.8, 1.4, 0.02), (0.2, 0.4, 0.01), rug, 0)

    # bed along the left wall, head at the back
    box(coll, "Bed", (1.1, 2.1, 0.35), (-1.85, 1.3, 0.25), wood)
    box(coll, "BedHead", (1.1, 0.1, 0.9), (-1.85, 2.38, 0.45), dark_wood)
    box(coll, "Mattress", (1.0, 2.0, 0.2), (-1.85, 1.3, 0.52), pillow)
    box(coll, "Blanket", (1.04, 1.3, 0.08), (-1.85, 0.95, 0.65), sheet)
    box(coll, "Pillow", (0.7, 0.4, 0.15), (-1.85, 2.08, 0.68), pillow, 0.06)

    # nightstand with the nightlight and the digital clock
    box(coll, "Nightstand", (0.55, 0.45, 0.6), (-0.95, 2.2, 0.3), wood)
    box(coll, "LampBase", (0.12, 0.12, 0.12), (-1.05, 2.2, 0.66), dark_wood)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(-1.05, 2.2, 0.84))
    nl = bpy.context.active_object
    nl.name = "NightLight"
    nl.data.materials.append(lamp)
    for c in list(nl.users_collection):
        c.objects.unlink(nl)
    coll.objects.link(nl)
    box(coll, "Clock", (0.26, 0.12, 0.13), (-0.8, 2.15, 0.665), clock_body, 0.01)
    box(coll, "ClockFace", (0.22, 0.01, 0.09), (-0.8, 2.088, 0.665), clock_face, 0)

    # window on the back wall
    box(coll, "WindowFrame", (1.1, 0.12, 1.2), (-0.3, 2.47, 1.75), trim, 0.01)
    box(coll, "WindowGlass", (0.95, 0.05, 1.05), (-0.3, 2.42, 1.75), glass, 0)
    box(coll, "WindowBar", (0.05, 0.06, 1.05), (-0.3, 2.40, 1.75), trim, 0)

    # wardrobe with the full-length mirror, back right
    box(coll, "Wardrobe", (1.3, 0.6, 2.3), (1.55, 2.15, 1.15), dark_wood)
    box(coll, "MirrorFrame", (0.8, 0.04, 1.75), (1.55, 1.83, 1.12), wood, 0.01)
    box(coll, "MirrorSurface", (0.68, 0.02, 1.6), (1.55, 1.81, 1.12), mirror, 0)
    box(coll, "FallenSheet", (0.9, 0.6, 0.06), (1.5, 1.35, 0.03), cover, 0.03, rot=(0, 0, 0.25))

    # small story-free details
    box(coll, "ToyBox", (0.6, 0.4, 0.4), (2.0, 0.6, 0.2), toy)
    box(coll, "Poster", (0.6, 0.02, 0.8), (0.75, 2.44, 1.9), poster, 0)
    box(coll, "Shelf", (0.08, 0.9, 0.05), (-2.45, -0.3, 1.6), wood, 0)

    bpy.ops.object.select_all(action="DESELECT")
    for ob in coll.objects:
        ob.select_set(True)
    ASSETS.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=str(ASSETS / "bedroom.glb"), export_format="GLB",
                              use_selection=True, export_apply=True, export_yup=True)
    print("exported bedroom")


if __name__ == "__main__":
    main()
