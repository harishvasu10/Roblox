"""Short #2 ("The Ice Cream Truck Only Comes At Midnight"): new cast + the ice cream truck.

Cast (same R6-style rig as build_characters.py, exported to ../assets/<name>.glb):
  leo, icecream_man (Toby, grey, too tall), toby_kid, sam_driver (Sam in the apron + paper hat), kid_a/b/c
Truck (../assets/truck.glb): pastel 1950s ice cream van, hollow serving box with a side window,
  hinged rear freezer doors, menu board, roof cone + speaker, bulbs, headlights, spinning wheels.
  Front of the truck = +X in Blender (three.js: +X). Serving window faces Blender -Y (three.js +Z).

Run in Blender: Scripting tab -> Open -> Run Script. It only ADDS collections ("Cast2", "Truck").
Headless:  python blender/build_short02.py   (needs tools/make_short02_art.py run first for the prints)
"""
import math
import sys
from pathlib import Path

import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_characters as bc   # noqa: E402  (reuses block/shell/mat/build/export)

ASSETS = bc.ASSETS
S = bc.S

CAST2 = {
    "leo": dict(scale=0.98, skin=(0.62, 0.42, 0.28), shirt=(0.91, 0.44, 0.14), pants=(0.20, 0.26, 0.42),
                hair=(0.08, 0.06, 0.05), hair_style="none", hood=True, sleeves=True, print="leo_hoodie",
                cap=(0.12, 0.35, 0.75), shoes=((0.15, 0.15, 0.17), (0.95, 0.85, 0.2))),
    # the ice cream man: Toby after forty years in the truck. Tall, thin-armed, grey, apron + paper hat
    "icecream_man": dict(scale=1.14, skin=(0.60, 0.63, 0.64), shirt=(0.93, 0.93, 0.90), pants=(0.22, 0.22, 0.26),
                         hair=(0.1, 0.1, 0.1), hair_style="none", hood=False, sleeves=True, print="apron_toby",
                         paper_hat=True, shoes=((0.12, 0.12, 0.12), (0.5, 0.1, 0.1))),
    "toby_kid": dict(scale=0.8, skin=(0.97, 0.78, 0.64), shirt=(0.93, 0.93, 0.90), pants=(0.22, 0.22, 0.26),
                     hair=(0.55, 0.36, 0.18), hair_style="short", hood=False, sleeves=True, print="apron_toby_clean",
                     shoes=((0.12, 0.12, 0.12), (0.5, 0.1, 0.1))),
    # Sam at the end: same hair as the brother, apron + paper hat, a little paler
    "sam_driver": dict(scale=1.0, skin=(0.84, 0.76, 0.70), shirt=(0.93, 0.93, 0.90), pants=(0.22, 0.33, 0.55),
                       hair=(0.22, 0.13, 0.07), hair_style="tufts", hood=False, sleeves=True, print="apron_sam",
                       paper_hat=True, shoes=((0.95, 0.95, 0.93), (0.75, 0.1, 0.1))),
    # the other "flavors" who come home
    "kid_a": dict(scale=0.85, skin=(0.96, 0.80, 0.66), shirt=(0.27, 0.51, 0.78), pants=(0.25, 0.25, 0.3),
                  hair=(0.85, 0.65, 0.3), hair_style="messy", hood=False, sleeves=False, print="kid_tee_a",
                  shoes=((0.9, 0.9, 0.9), (0.2, 0.4, 0.9))),
    "kid_b": dict(scale=0.9, skin=(0.45, 0.30, 0.20), shirt=(0.24, 0.63, 0.35), pants=(0.15, 0.18, 0.3),
                  hair=(0.05, 0.04, 0.04), hair_style="short", hood=False, sleeves=False, print="kid_tee_b",
                  shoes=((0.2, 0.2, 0.2), (0.9, 0.9, 0.9))),
    "kid_c": dict(scale=0.8, skin=(0.98, 0.85, 0.72), shirt=(0.59, 0.27, 0.67), pants=(0.3, 0.2, 0.35),
                  hair=(0.6, 0.12, 0.08), hair_style="pigtails", hood=False, sleeves=False, print="kid_tee_c",
                  shoes=((0.95, 0.6, 0.7), (0.9, 0.9, 0.9))),
}


def child(root, part):
    for ob in root.children_recursive:
        if ob.get("part") == part or ob.name == part:
            return ob
    return None


def paper_hat(head, coll, name):
    """Soda-jerk garrison cap: a folded paper wedge, front-to-back, with a red band."""
    white = bc.mat(f"{name}_paperhat", (0.97, 0.96, 0.93), 0.75)
    band = bc.mat(f"{name}_paperband", (0.78, 0.13, 0.16), 0.6)
    bm = bmesh.new()
    L, W, Hh, z0 = 0.30, 0.17, 0.15, 0.405       # half-length (front-back), half-width, height, base height
    n = 10
    rows = []
    for i in range(n + 1):
        y = -L + 2 * L * i / n
        sag = 0.03 * (1 - (y / L) ** 2)             # the ridge dips slightly in the middle
        hl = Hh * (1 - 0.35 * (abs(y) / L) ** 3)
        rows.append([bm.verts.new((-W, y, z0)), bm.verts.new((0, y, z0 + hl - sag)), bm.verts.new((W, y, z0))])
    for i in range(n):
        a, b = rows[i], rows[i + 1]
        bm.faces.new((a[0], b[0], b[1], a[1]))
        bm.faces.new((a[1], b[1], b[2], a[2]))
    for end in (rows[0], rows[-1]):
        bm.faces.new(end if end is rows[-1] else end[::-1])
    me = bpy.data.meshes.new(f"{name}_paperhat")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(white)
    ob = bpy.data.objects.new("PaperHat", me)
    bpy.context.scene.collection.objects.link(ob)
    sol = ob.modifiers.new("Thickness", "SOLIDIFY")
    sol.thickness = 0.01
    bc._parent_local(ob, head, coll)
    ob.location = (0, 0.02, 0)
    ob.rotation_euler = (math.radians(-6), 0, 0)
    bc.block("PaperHatBand", (2 * W + 0.03, 2 * L + 0.02, 0.035), (0, 0, 0), band, head, loc=(0, 0.02, z0 + 0.02), bevel=0.005, coll=coll)


def backwards_cap(head, coll, name, rgb):
    cloth = bc.mat(f"{name}_cap", rgb, 0.7)
    pts = bc.head_points(head)
    hc = (0, 0.01, 0.30)
    HR = bc.fit_ellipsoid(pts, hc, (0.24, 0.235, 0.2), zmin=0.28, margin=1.06)
    bc.shell("Cap", hc, HR, lambda x, y, z: z > -0.05, cloth, head, coll, segs=48, rings=24)
    bc.block("CapBrim", (0.36, 0.26, 0.025), (0, 0, 0), cloth, head, loc=(0, 0.01 + HR.y + 0.08, 0.31), bevel=0.01, coll=coll)
    bc.block("CapButton", (0.04, 0.04, 0.03), (0, 0, 0), cloth, head, loc=(0, 0.01, hc[2] + HR.z + 0.005), bevel=0.01, coll=coll)


def build_cast(coll):
    for i, (name, spec) in enumerate(CAST2.items()):
        root = bc.build(name, spec, coll)
        head = child(root, "Head")
        if spec.get("paper_hat"):
            paper_hat(head, coll, name)
        if spec.get("cap"):
            backwards_cap(head, coll, name, spec["cap"])
        for ob in root.children_recursive:
            if "part" not in ob:
                ob["part"] = ob.name.split(".")[0]
        bc.export(root, ASSETS / f"{name}.glb")
        for ob in list(root.children_recursive):
            ob.name = f"{name}:{ob['part']}"
        root.location.x = -3 - i * 2.0
        print("exported", name)


# ------------------------------------------------------------------ truck
def srgb(c):
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def tmat(name, rgb, rough=0.5, metal=0.0, emit=None, strength=0.0, alpha=1.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*srgb(rgb), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*srgb(emit), 1)
        b.inputs["Emission Strength"].default_value = strength
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        try:
            m.surface_render_method = "BLENDED"
        except AttributeError:
            m.blend_method = "BLEND"
    return m


def tbox(name, size, loc, material, coll, parent, bevel=0.02, segs=3):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        v.co = Vector((v.co.x * size[0] + loc[0], v.co.y * size[1] + loc[1], v.co.z * size[2] + loc[2]))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(material)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    ob.parent = parent
    if bevel:
        m = ob.modifiers.new("Bevel", "BEVEL")
        m.width = bevel
        m.segments = segs
        m.limit_method = "ANGLE"
    for p in me.polygons:
        p.use_smooth = True
    return ob


def tcyl(name, r, h, loc, material, coll, parent, axis="Y", segs=32, r2=None):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r, radius2=r if r2 is None else r2, depth=h)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(material)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    ob.parent = parent
    ob.location = loc
    if axis == "Y":
        ob.rotation_euler = (math.radians(90), 0, 0)
    elif axis == "X":
        ob.rotation_euler = (0, math.radians(90), 0)
    return ob


def sphere(name, r, loc, material, coll, parent, scale=(1, 1, 1), segs=24):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=segs // 2, radius=r)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(material)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    ob.parent = parent
    ob.location = loc
    ob.scale = scale
    return ob


def empty(name, loc, coll, parent):
    e = bpy.data.objects.new(name, None)
    coll.objects.link(e)
    e.parent = parent
    e.location = loc
    return e


def build_truck(coll):
    mint = tmat("truck_mint", (0.56, 0.80, 0.72), 0.45)
    cream = tmat("truck_cream", (0.95, 0.90, 0.80), 0.5)
    pink = tmat("truck_pink", (0.93, 0.55, 0.62), 0.45)
    rust = tmat("truck_rust", (0.36, 0.26, 0.18), 0.95)
    chrome = tmat("truck_chrome", (0.85, 0.86, 0.88), 0.18, metal=1.0)
    rubber = tmat("truck_rubber", (0.06, 0.06, 0.07), 0.85)
    glass = tmat("truck_glass", (0.05, 0.07, 0.09), 0.05, metal=0.2)
    inside = tmat("truck_inside", (0.30, 0.28, 0.26), 0.8)
    frost = tmat("truck_frost", (0.80, 0.90, 0.97), 0.35, emit=(0.6, 0.85, 1.0), strength=0.6)
    head = tmat("truck_headlight", (1.0, 0.95, 0.8), 0.2, emit=(1.0, 0.92, 0.7), strength=4.0)
    bulb = tmat("truck_bulb", (1.0, 0.85, 0.6), 0.3, emit=(1.0, 0.8, 0.5), strength=3.0)
    tail = tmat("truck_taillight", (0.7, 0.05, 0.05), 0.3, emit=(1.0, 0.05, 0.05), strength=2.0)
    menu = tmat("menu", (0.95, 0.92, 0.85), 0.6)
    cone_m = tmat("truck_cone", (0.82, 0.60, 0.32), 0.7)
    scoop = [tmat("truck_scoop_pink", (0.97, 0.62, 0.70), 0.6), tmat("truck_scoop_mint", (0.70, 0.92, 0.78), 0.6),
             tmat("truck_scoop_choc", (0.42, 0.24, 0.14), 0.6)]

    root = bpy.data.objects.new("truck", None)
    coll.objects.link(root)

    # serving box: hollow (floor, roof, walls) so the ice cream man can stand inside behind the window
    X0, X1, Y, Z0, Z1, T = -2.7, 1.0, 1.15, 0.55, 2.95, 0.07
    tbox("BoxFloor", (X1 - X0, 2 * Y, T), ((X0 + X1) / 2, 0, Z0 + T / 2), inside, coll, root, bevel=0)
    tbox("BoxRoof", (X1 - X0 + 0.1, 2 * Y + 0.1, 0.12), ((X0 + X1) / 2, 0, Z1), cream, coll, root, bevel=0.05)
    tbox("BoxWallBack", (X1 - X0, T, Z1 - Z0), ((X0 + X1) / 2, Y - T / 2, (Z0 + Z1) / 2), mint, coll, root, bevel=0.03)
    tbox("BoxWallFront", (T, 2 * Y, Z1 - Z0), (X1 - T / 2, 0, (Z0 + Z1) / 2), mint, coll, root, bevel=0.03)
    # side with the serving window (Blender -Y): built from pieces around a 1.7 x 0.95 m hole
    WX0, WX1, WZ0, WZ1 = -1.75, 0.05, 1.55, 2.5
    yS = -Y + T / 2
    tbox("BoxSideLow", (X1 - X0, T, WZ0 - Z0), ((X0 + X1) / 2, yS, (Z0 + WZ0) / 2), mint, coll, root, bevel=0.03)
    tbox("BoxSideTop", (X1 - X0, T, Z1 - WZ1), ((X0 + X1) / 2, yS, (WZ1 + Z1) / 2), cream, coll, root, bevel=0.03)
    tbox("BoxSideL", (WX0 - X0, T, WZ1 - WZ0), ((X0 + WX0) / 2, yS, (WZ0 + WZ1) / 2), cream, coll, root, bevel=0.02)
    tbox("BoxSideR", (X1 - WX1, T, WZ1 - WZ0), ((WX1 + X1) / 2, yS, (WZ0 + WZ1) / 2), cream, coll, root, bevel=0.02)
    # two-tone pink pinstripe + window trim + counter
    tbox("Pinstripe", (X1 - X0 + 0.02, 0.02, 0.07), ((X0 + X1) / 2, -Y - 0.005, 1.45), pink, coll, root, bevel=0)
    tbox("Pinstripe2", (X1 - X0 + 0.02, 0.02, 0.07), ((X0 + X1) / 2, Y + 0.005, 1.45), pink, coll, root, bevel=0)
    for nm, sz, lc in (("TrimTop", (WX1 - WX0 + 0.12, 0.06, 0.06), ((WX0 + WX1) / 2, -Y - 0.02, WZ1 + 0.03)),
                       ("TrimL", (0.06, 0.06, WZ1 - WZ0), (WX0 - 0.03, -Y - 0.02, (WZ0 + WZ1) / 2)),
                       ("TrimR", (0.06, 0.06, WZ1 - WZ0), (WX1 + 0.03, -Y - 0.02, (WZ0 + WZ1) / 2))):
        tbox(nm, sz, lc, chrome, coll, root, bevel=0.01)
    tbox("Counter", (WX1 - WX0 + 0.2, 0.42, 0.06), ((WX0 + WX1) / 2, -Y - 0.12, WZ0), chrome, coll, root, bevel=0.01)
    # awning (hinged at the top of the window; three.js can flap it): pink/cream scallops
    aw = empty("AwningPivot", ((WX0 + WX1) / 2, -Y - 0.03, WZ1 + 0.06), coll, root)
    for i in range(9):
        x = -0.95 + i * 0.2375
        tbox(f"Awning{i}", (0.2375, 0.62, 0.025), (x + 0.119, -0.31, 0), pink if i % 2 == 0 else cream, coll, aw, bevel=0.005)
        sphere(f"Scallop{i}", 0.12, (x + 0.119, -0.62, -0.005), pink if i % 2 == 0 else cream, coll, aw, scale=(1, 0.4, 0.2), segs=16)
    aw.rotation_euler = (math.radians(20), 0, 0)
    # menu board (three.js puts a canvas texture on it; UVs = whole plane)
    bpy.ops.mesh.primitive_plane_add(size=1)
    mb = bpy.context.active_object
    mb.name = "MenuBoard"
    mb.data.name = "MenuBoard"
    for c in list(mb.users_collection):
        c.objects.unlink(mb)
    coll.objects.link(mb)
    mb.data.materials.append(menu)
    mb.parent = root
    mb.rotation_euler = (math.radians(90), 0, 0)
    mb.scale = (0.75, 1.0, 1)
    mb.location = (-2.27, -Y - 0.022, 2.05)
    tbox("MenuFrame", (0.82, 0.02, 1.07), (-2.27, -Y - 0.003, 2.05), chrome, coll, root, bevel=0.01)
    # sign over the window (canvas texture in three.js)
    bpy.ops.mesh.primitive_plane_add(size=1)
    sg = bpy.context.active_object
    sg.name = "SideSign"
    sg.data.name = "SideSign"
    for c in list(sg.users_collection):
        c.objects.unlink(sg)
    coll.objects.link(sg)
    sg.data.materials.append(tmat("sidesign", (0.95, 0.92, 0.85), 0.5))
    sg.parent = root
    sg.rotation_euler = (math.radians(90), 0, 0)
    sg.scale = (3.3, 0.36, 1)
    sg.location = ((X0 + X1) / 2, -Y - 0.012, 2.73)

    # rear freezer doors (pivots on the outer hinges; open = rotate about Z)
    for side, yy, sgn in (("L", -Y + 0.02, 1), ("R", Y - 0.02, -1)):
        pv = empty(f"RearDoor{side}", (X0 - 0.02, yy, 0), coll, root)
        tbox(f"RearDoor{side}Panel", (0.06, Y - 0.04, Z1 - Z0 - 0.15), (0, sgn * (Y - 0.04) / 2, (Z0 + Z1) / 2 - 0.02), mint, coll, pv, bevel=0.02)
        tbox(f"RearDoor{side}Window", (0.02, 0.5, 0.45), (-0.035, sgn * (Y - 0.04) / 2, 2.3), glass, coll, pv, bevel=0.01)
        tbox(f"RearDoor{side}Handle", (0.04, 0.05, 0.3), (-0.06, sgn * (Y - 0.12), 1.6), chrome, coll, pv, bevel=0.01)
    # freezer: a frosty cabinet filling the back of the box (lit from inside; tubs are added in three.js)
    tbox("FreezerBack", (0.06, 2 * Y - 0.2, 1.9), (X0 + 1.25, 0, 1.55), frost, coll, root, bevel=0.01)
    for k, zz in enumerate((1.0, 1.65, 2.3)):
        tbox(f"FreezerShelf{k}", (1.15, 2 * Y - 0.2, 0.04), (X0 + 0.65, 0, zz), frost, coll, root, bevel=0.005)
    tbox("FreezerSideL", (1.2, 0.05, 1.9), (X0 + 0.65, -Y + 0.12, 1.55), frost, coll, root, bevel=0.005)
    tbox("FreezerSideR", (1.2, 0.05, 1.9), (X0 + 0.65, Y - 0.12, 1.55), frost, coll, root, bevel=0.005)
    empty("FreezerLight", (X0 + 0.5, 0, 2.6), coll, root)
    empty("ServeSpot", ((WX0 + WX1) / 2, -0.35, Z0 + T), coll, root)     # where the ice cream man stands
    empty("Speaker", (X1 - 0.6, 0, Z1 + 0.6), coll, root)

    # cab: rounded front with a sloped windshield and a long hood
    tbox("CabBody", (1.3, 2 * Y, 1.25), (X1 + 0.65, 0, Z0 + 0.62), mint, coll, root, bevel=0.18, segs=5)
    tbox("CabTop", (1.0, 2 * Y - 0.06, 0.9), (X1 + 0.5, 0, 2.27), mint, coll, root, bevel=0.2, segs=5)
    tbox("CabRoofCap", (1.04, 2 * Y - 0.02, 0.12), (X1 + 0.5, 0, 2.72), cream, coll, root, bevel=0.05)
    tbox("Hood", (0.9, 2 * Y - 0.1, 0.75), (X1 + 1.7, 0, 0.95), mint, coll, root, bevel=0.25, segs=6)
    ws = tbox("Windshield", (0.04, 2 * Y - 0.35, 0.68), (X1 + 1.02, 0, 2.18), glass, coll, root, bevel=0.03)
    ws.rotation_euler = (0, math.radians(-28), 0)
    for yy, sgn in ((-Y - 0.003, -1), (Y + 0.003, 1)):
        tbox(f"CabWindow{'L' if sgn < 0 else 'R'}", (0.8, 0.03, 0.6), (X1 + 0.5, yy, 2.25), glass, coll, root, bevel=0.03)
        tbox(f"CabWinFrame{'L' if sgn < 0 else 'R'}", (0.9, 0.02, 0.7), (X1 + 0.5, yy - sgn * 0.004, 2.25), chrome, coll, root, bevel=0.02)
    tbox("Grille", (0.06, 1.2, 0.42), (X1 + 2.15, 0, 0.95), chrome, coll, root, bevel=0.03)
    for k in range(6):
        tbox(f"GrilleBar{k}", (0.07, 1.15, 0.025), (X1 + 2.16, 0, 0.8 + k * 0.06), rubber, coll, root, bevel=0)
    for side, yy in (("L", -0.78), ("R", 0.78)):
        tcyl(f"Headlight{side}Ring", 0.17, 0.08, (X1 + 2.08, yy, 1.12), chrome, coll, root, axis="X")
        sphere(f"Headlight{side}", 0.14, (X1 + 2.12, yy, 1.12), head, coll, root, scale=(0.5, 1, 1))
        empty(f"HeadlightAim{side}", (X1 + 2.2, yy, 1.12), coll, root)
        tbox(f"Taillight{side}", (0.05, 0.14, 0.26), (X0 - 0.03, yy * 1.3, 1.0), tail, coll, root, bevel=0.02)
    tbox("BumperFront", (0.16, 2 * Y + 0.1, 0.16), (X1 + 2.22, 0, 0.6), chrome, coll, root, bevel=0.06)
    tbox("BumperBack", (0.16, 2 * Y + 0.1, 0.16), (X0 - 0.1, 0, 0.6), chrome, coll, root, bevel=0.06)
    tbox("Chassis", (X1 - X0 + 2.0, 2 * Y - 0.2, 0.3), ((X0 + X1 + 2.0) / 2, 0, 0.55), rubber, coll, root, bevel=0.02)
    # rust and dents: a few dark patches low on the body (it has been driving for forty years)
    import random
    rnd = random.Random(5)
    for k in range(9):
        x = rnd.uniform(X0 + 0.2, X1 + 1.9)
        yy = -Y - 0.01 if k % 2 == 0 else Y + 0.01
        sphere(f"Rust{k}", rnd.uniform(0.04, 0.09), (x, yy, rnd.uniform(0.62, 1.0)), rust, coll, root, scale=(1.6, 0.06, 0.7), segs=12)
    # wheels (pivot at the hub so three.js can spin them about the axle)
    for nm, x in (("F", X1 + 1.45), ("B", X0 + 0.9)):
        for side, yy in (("L", -Y + 0.05), ("R", Y - 0.05)):
            hub = empty(f"Wheel{nm}{side}", (x, yy, 0.45), coll, root)
            tcyl(f"Tyre{nm}{side}", 0.45, 0.32, (0, 0, 0), rubber, coll, hub, axis="Y", segs=40)
            tcyl(f"Hubcap{nm}{side}", 0.24, 0.34, (0, 0, 0), chrome, coll, hub, axis="Y", segs=24)
            tcyl(f"HubNut{nm}{side}", 0.06, 0.38, (0, 0, 0), rubber, coll, hub, axis="Y", segs=12)
            tbox(f"Arch{nm}{side}", (1.15, 0.12, 0.2), (x, yy - math.copysign(0.03, yy), 1.0), pink, coll, root, bevel=0.06)

    # roof: giant cone with three scoops + a music-box speaker horn + bulbs around the edge
    cone = tcyl("RoofCone", 0.38, 1.3, (-1.0, 0, Z1 + 0.15), cone_m, coll, root, axis=None, segs=24, r2=0.04)
    cone.rotation_euler = (math.radians(180), 0, 0)
    cone.location.z = Z1 + 0.75
    for k, (dx, dz) in enumerate(((0, 1.48), (-0.12, 1.75), (0.08, 1.98))):
        sphere(f"RoofScoop{k}", 0.37 - 0.05 * k, (-1.0 + dx, 0, Z1 + dz), scoop[k], coll, root, scale=(1, 1, 0.85))
    tcyl("SpeakerHorn", 0.26, 0.55, (X1 - 0.6, -0.35, Z1 + 0.42), chrome, coll, root, axis="Y", r2=0.06)
    tcyl("SpeakerHorn2", 0.26, 0.55, (X1 - 0.6, 0.35, Z1 + 0.42), chrome, coll, root, axis="Y", r2=0.06).rotation_euler = (math.radians(-90), 0, 0)
    tbox("SpeakerPost", (0.08, 0.08, 0.4), (X1 - 0.6, 0, Z1 + 0.22), chrome, coll, root, bevel=0.01)
    k = 0
    for x in [X0 + 0.15 + i * 0.3 for i in range(13)]:
        for yy in (-Y - 0.05, Y + 0.05):
            sphere(f"Bulb{k}", 0.045, (x, yy, Z1 + 0.03), bulb, coll, root, segs=10)
            k += 1
    return root


def main():
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    coll = bpy.data.collections.new("Cast2")
    bpy.context.scene.collection.children.link(coll)
    build_cast(coll)
    tcoll = bpy.data.collections.new("Truck")
    bpy.context.scene.collection.children.link(tcoll)
    root = build_truck(tcoll)
    bpy.ops.object.select_all(action="DESELECT")
    for ob in [root] + list(root.children_recursive):
        ob.select_set(True)
    bpy.context.view_layer.objects.active = root
    bpy.ops.export_scene.gltf(filepath=str(ASSETS / "truck.glb"), export_format="GLB", use_selection=True,
                              export_apply=True, export_extras=True, export_yup=True)
    print("exported truck")


if __name__ == "__main__":
    main()
