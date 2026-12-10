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
    # hair: "messy" | "pigtails" | "short" (blocky) or "long" | "tufts" (sculpted locks) or "none"
    # hat: None | "beanie"; skirt: colour or None; print: decal on the torso front (assets/prints/<name>.png)
    "brother": dict(scale=1.0, skin=(0.96, 0.78, 0.60), shirt=(0.13, 0.36, 0.25), pants=(0.22, 0.33, 0.55),
                    hair=(0.22, 0.13, 0.07), hair_style="tufts", hood=True, sleeves=True,
                    hat="beanie", hat_color=(0.62, 0.12, 0.12), print="hoodie",
                    shoes=((0.95, 0.95, 0.93), (0.75, 0.1, 0.1))),
    "mia": dict(scale=0.78, skin=(0.96, 0.78, 0.60), shirt=(0.93, 0.70, 0.22), pants=(0.16, 0.17, 0.24),
                hair=(0.30, 0.15, 0.07), hair_style="long", hood=False, sleeves=True,
                skirt=(0.13, 0.18, 0.36), print="cardigan", bow=(0.85, 0.18, 0.25),
                shoes=((0.97, 0.96, 0.95), (0.95, 0.45, 0.6))),
    # Mia at bedtime (Short #1): same hair, pink star pajamas, bare feet
    "mia_pj": dict(scale=0.78, skin=(0.96, 0.78, 0.60), shirt=(0.95, 0.59, 0.73), pants=(0.95, 0.59, 0.73),
                   hair=(0.30, 0.15, 0.07), hair_style="long", hood=False, sleeves=True, print="pajamas"),
    "man": dict(scale=1.05, skin=(0.80, 0.58, 0.42), shirt=(0.20, 0.45, 0.30),
                pants=(0.18, 0.22, 0.40), hair=(0.05, 0.05, 0.05), hair_style="short", hood=False),
}


def mat(name, rgb, rough=0.6):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    # colours in CAST are written as sRGB (what a colour picker shows); Blender wants linear values
    lin = tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb)
    p.inputs["Base Color"].default_value = (*lin, 1.0)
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


# ---------------------------------------------------------------------------
# Wardrobe: sculpted hair locks, beanie, pleated skirt, sneakers, printed shirts.
# Everything is parented to the body part it sits on, so it moves with the rig.
# ---------------------------------------------------------------------------
import bmesh
from mathutils import Vector


def decal_mat(name, png):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    if not any(n.type == "TEX_IMAGE" for n in nt.nodes):
        p = nt.nodes.get("Principled BSDF")
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(str(png), check_existing=True)
        nt.links.new(tex.outputs["Color"], p.inputs["Base Color"])
        nt.links.new(tex.outputs["Alpha"], p.inputs["Alpha"])
        p.inputs["Roughness"].default_value = 0.85
        try:
            m.surface_render_method = "BLENDED"
        except AttributeError:
            m.blend_method = "BLEND"
    return m


def _parent_local(ob, parent, coll):
    _relink(ob, coll)
    ob.parent = parent          # identity parent-inverse: mesh coords are in the parent's local space
    ob.location = (0, 0, 0)
    return ob


def head_points(head):
    """Head surface points (bevel applied) in the head's local space."""
    dg = bpy.context.evaluated_depsgraph_get()
    ev = head.evaluated_get(dg)
    me = ev.to_mesh()
    pts = [v.co.copy() for v in me.vertices]
    ev.to_mesh_clear()
    return pts


def fit_ellipsoid(pts, center, radii, zmin, margin=1.05):
    c, r = Vector(center), Vector(radii)
    k = max((((p.x - c.x) / r.x) ** 2 + ((p.y - c.y) / r.y) ** 2 + ((p.z - c.z) / r.z) ** 2) ** 0.5
            for p in pts if p.z > zmin)
    return Vector((r.x * k * margin, r.y * k * margin, r.z * k * margin))


def shell(name, center, radii, keep, material, parent, coll, segs=48, rings=24, shape=None, subsurf=1):
    """Ellipsoid shell; `keep(nx, ny, nz)` decides which (normalised) vertices stay. shape() can push them."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=1.0)
    drop = [v for v in bm.verts if not keep(v.co.x, v.co.y, v.co.z)]
    bmesh.ops.delete(bm, geom=drop, context="VERTS")
    for v in bm.verts:
        n = v.co.copy()
        if shape:
            n = shape(n)
        v.co = Vector((center[0] + n.x * radii[0], center[1] + n.y * radii[1], center[2] + n.z * radii[2]))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for poly in me.polygons:
        poly.use_smooth = True
    me.materials.append(material)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    sol = ob.modifiers.new("Thickness", "SOLIDIFY")
    sol.thickness = 0.012
    if subsurf:
        sub = ob.modifiers.new("Subsurf", "SUBSURF")
        sub.levels = sub.render_levels = subsurf
    return _parent_local(ob, parent, coll)


def lock(name, pts, r0, r1, material, parent, coll):
    """One tapered lock of hair along `pts` (a NURBS tube that thins from r0 to r1)."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = 1.0
    cu.bevel_resolution = 3
    cu.use_fill_caps = True
    sp = cu.splines.new("NURBS")
    sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (p[0], p[1], p[2], 1)
        sp.points[i].radius = r0 + (r1 - r0) * (i / (len(pts) - 1)) ** 1.3
    sp.order_u = 3
    sp.use_endpoint_u = True
    sp.resolution_u = 6
    cu.materials.append(material)
    ob = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(ob)
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.convert(target="MESH")
    ob = bpy.context.active_object
    ob.name = name
    for poly in ob.data.polygons:
        poly.use_smooth = True
    return _parent_local(ob, parent, coll)


def wardrobe(name, spec, head, torso, coll):
    style = spec["hair_style"]
    hair = mat(f"{name}_hair_gloss", spec["hair"], 0.42)
    pts = head_points(head)
    c = (0, 0.01, 0.24)
    R = fit_ellipsoid(pts, c, (0.23, 0.225, 0.2), zmin=0.05, margin=1.03)

    def surf(az, el, k=1.0):
        """Point on the hair ellipsoid. az: 0 = back (+Y), +-90 = sides, 180 = front. el: degrees up."""
        a, e = math.radians(az), math.radians(el)
        return Vector((c[0] + math.sin(a) * math.cos(e) * R.x * k, c[1] + math.cos(a) * math.cos(e) * R.y * k,
                       c[2] + math.sin(e) * R.z * k))

    if style == "long":
        # scalp: leaves the face open, hairline above the forehead
        shell("HairCap", c, R * 1.0, lambda x, y, z: not (y < -0.3 and z < 0.62) and z > -0.55, hair, head, coll)
        n = 34
        for i in range(n):
            az = -150 + 300 * i / (n - 1)
            back = abs(az) < 70
            wave = 0.012 * math.sin(i * 1.7)
            p = [surf(az * 0.4, 80, 1.0), surf(az * 0.8, 45, 1.04), surf(az, 8, 1.08), surf(az, -25, 1.1)]
            if back:
                d = Vector((math.sin(math.radians(az)), math.cos(math.radians(az)), 0))
                base = surf(az, -25, 1.1)
                p += [Vector((base.x + wave, max(base.y, 0.2) + 0.03, -0.12)), Vector((base.x * 1.05 + wave, max(base.y, 0.2) + 0.05, -0.34 - 0.03 * (i % 3)))]
            else:
                base = surf(az, -30, 1.12)
                p += [Vector((base.x * 1.02, base.y + 0.06, 0.03)), Vector((base.x * 0.98, base.y + 0.16, -0.02))]
            lock(f"HairLock{i}", p, 0.058, 0.016, hair, head, coll)
        for i in range(9):                         # bangs sweep to one side
            az = 180 - 55 + 110 * i / 8
            top = surf(az * 0.2 + 180 * 0.8, 70, 1.02)
            mid = surf(az, 40, 1.08)
            end = Vector((mid.x * 0.9 + 0.04, -0.24, 0.36 - 0.012 * abs(i - 4)))
            lock(f"Bang{i}", [top, mid, end], 0.05, 0.014, hair, head, coll)
        if spec.get("bow"):
            bow = mat(f"{name}_bow", spec["bow"], 0.5)
            p = surf(70, 45, 1.08)
            for k, dx in (("L", -0.045), ("R", 0.045)):
                shell(f"Bow{k}", (p.x + 0.01, p.y + dx, p.z), (0.022, 0.045, 0.032), lambda x, y, z: True, bow, head, coll, segs=16, rings=8)
            shell("BowKnot", (p.x + 0.015, p.y, p.z), (0.022, 0.02, 0.02), lambda x, y, z: True, bow, head, coll, segs=12, rings=6)

    if style == "tufts":                           # short hair peeking out under the hat's cuff
        for i, az in enumerate((-120, -100, -80, -35, 0, 35, 80, 100, 120)):
            p0 = surf(az, 0, 0.98)
            out = surf(az + (6 if az > 0 else -6), -10, 1.04)
            tip = Vector((out.x, out.y + 0.005, out.z - 0.035))
            lock(f"Tuft{i}", [p0, out, tip], 0.03, 0.012, hair, head, coll)

    if spec.get("hat") == "beanie":
        knit = mat(f"{name}_beanie", spec["hat_color"], 0.9)
        hc = (0, 0.015, 0.33)
        HR = fit_ellipsoid(pts, hc, (0.24, 0.235, 0.22), zmin=0.3, margin=1.07)

        def ribs(n):
            a = math.atan2(n.y, n.x)
            k = 1 + 0.018 * math.sin(28 * a) * max(0.0, 1 - n.z)
            return Vector((n.x * k, n.y * k + 0.05 * max(0.0, n.z) ** 2, n.z * 1.15))   # slouch back + taller crown
        shell("Beanie", hc, HR, lambda x, y, z: z > -0.12, knit, head, coll, segs=64, rings=32, shape=ribs)

        def cuff(n):
            a = math.atan2(n.y, n.x)
            k = 1.07 + 0.025 * (1 if math.sin(40 * a) > 0 else -1) * 0.5
            return Vector((n.x * k, n.y * k, n.z))
        shell("BeanieCuff", hc, HR, lambda x, y, z: -0.16 < z < 0.32, knit, head, coll, segs=80, rings=48, shape=cuff)
        top = Vector((hc[0], hc[1] + 0.06, hc[2] + HR.z * 1.15))
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=3, radius=0.065)
        import random
        rnd = random.Random(2)
        for v in bm.verts:
            v.co *= 1 + 0.12 * rnd.random()
            v.co += top
        me = bpy.data.meshes.new("Pompom")
        bm.to_mesh(me)
        bm.free()
        me.materials.append(mat(f"{name}_pompom", (0.95, 0.93, 0.9), 1.0))
        ob = bpy.data.objects.new("Pompom", me)
        bpy.context.scene.collection.objects.link(ob)
        _parent_local(ob, head, coll)

    if spec.get("print"):
        bpy.ops.mesh.primitive_plane_add(size=1)
        pr = bpy.context.active_object
        pr.name = "ShirtPrint"
        pr.data.name = f"{name}_print"
        pr.data.materials.append(decal_mat(f"print_{spec['print']}", ASSETS / "prints" / f"{spec['print']}.png"))
        for v in pr.data.vertices:            # torso front is 2S wide x 2S tall, at y = -0.5S
            v.co = Vector((v.co.x * 2 * S * 0.98, -0.5 * S - 0.004, v.co.y * 2 * S * 0.98))
        _parent_local(pr, torso, coll)

    if spec.get("skirt"):
        cloth = mat(f"{name}_skirt", spec["skirt"], 0.8)
        bm = bmesh.new()
        segs = 72
        top, bot = [], []
        for i in range(segs):
            a = 2 * math.pi * i / segs
            pleat = 1 + 0.05 * abs(math.sin(9 * a))
            top.append(bm.verts.new((math.cos(a) * 1.02 * S * 1.06, math.sin(a) * 0.5 * S * 1.15, -0.55 * S)))
            bot.append(bm.verts.new((math.cos(a) * 1.3 * S * pleat, math.sin(a) * 0.85 * S * pleat, -1.75 * S)))
        for i in range(segs):
            j = (i + 1) % segs
            bm.faces.new((top[i], top[j], bot[j], bot[i]))
        me = bpy.data.meshes.new(f"{name}_skirt")
        bm.to_mesh(me)
        bm.free()
        for poly in me.polygons:
            poly.use_smooth = True
        me.materials.append(cloth)
        ob = bpy.data.objects.new("Skirt", me)
        bpy.context.scene.collection.objects.link(ob)
        sol = ob.modifiers.new("Thickness", "SOLIDIFY")
        sol.thickness = 0.015
        _parent_local(ob, torso, coll)
        band = mat(f"{name}_skirtband", tuple(min(1, x * 0.6) for x in spec["skirt"]), 0.7)
        block("Waistband", (2.06 * S, 1.06 * S, 0.12 * S), (0, 0, -0.55 * S), band, torso, bevel=0.01, coll=coll)

    if spec.get("shoes"):
        upper, accent = spec["shoes"]
        mu, ms, ma = mat(f"{name}_shoe", upper, 0.5), mat(f"{name}_sole", (0.98, 0.98, 0.97), 0.6), mat(f"{name}_shoeaccent", accent, 0.5)
        for side, x in (("Left", 1), ("Right", -1)):
            leg = bpy.data.objects.get(f"{side}Leg")
            block(f"{side}Shoe", (1.04 * S, 1.3 * S, 0.34 * S), (0, -0.12 * S, -1.79 * S), mu, leg, bevel=0.03, coll=coll)
            block(f"{side}Sole", (1.08 * S, 1.34 * S, 0.1 * S), (0, -0.12 * S, -1.97 * S), ms, leg, bevel=0.01, coll=coll)
            block(f"{side}Swoosh", (1.06 * S, 0.5 * S, 0.08 * S), (0, -0.05 * S, -1.78 * S), ma, leg, bevel=0.01, coll=coll)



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
        block(f"{side}Arm", (1 * S * 0.95, 1 * S * 0.95, 2 * S), (0, 0, -S + 0.15 * S), shirt if spec.get("sleeves", spec["hood"]) else skin,
              torso, loc=(x * 1.5 * S, 0, torso_h / 2 - 0.15 * S), coll=coll)
        block(f"{side}Leg", (1 * S * 0.98, 1 * S * 0.98, leg_h), (0, 0, -leg_h / 2), pants,
              torso, loc=(x * 0.5 * S, 0, -torso_h / 2), coll=coll)
    if spec.get("sleeves", spec["hood"]):  # hands poke out of the sleeves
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
    if style in ("messy", "pigtails", "short"):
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

    wardrobe(name, spec, head, torso, coll)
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
