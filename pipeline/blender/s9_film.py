"""Short #9 "The Smilers": FULL film sample (Harish 2026-12-20 07:00 IST), Blender Cycles.
Builds on s9_sample.py (cast, town, kitchen) and adds: real Poly Haven PBR textures + HDRI skies everywhere,
real Poly Haven furniture/props, new sets (bedroom, classroom, treehouse, basement + stairs, town square with
clock tower), Lily, Grandpa, the Mayor, Mrs. Kemp's dog. Shots follow the voice (voice V2 recipe) word times.
Framing = Baseplate (acting character centred, eyes on the upper third, medium/knee-up); camera = measured
competitor moves (constant-speed slide/orbit + push or pull, ~2 s clips).
  ~/.roblox-bvenv/bin/python blender/s9_film.py OUTDIR [--frames a-b,c-d] [--scale 0.45] [--samples 10] [--list ..] [--skip 1] [--threads N]
"""
import math, sys
from pathlib import Path
import bpy
from mathutils import Vector, Matrix
sys.path.insert(0, str(Path(__file__).resolve().parent))
import s9_sample as B           # noqa: E402
from s9_sample import mat, box, cyl, ball, obj, Actor, town, _v, kv, rbx_hair, LIGHT, DEF, TAN, BROWN, DARK  # noqa: E402

ROOT = B.ROOT
TEX, HDRI, PH, S9 = ROOT / "assets/tex", ROOT / "assets/hdri", ROOT / "assets/ph", ROOT / "assets/s9"
FPS = 30

# ------------------------------------------------------------------ realism: PBR textures, HDRI, real props
def _img(path, color=True):
    im = bpy.data.images.load(str(path), check_existing=True)
    if not color: im.colorspace_settings.name = "Non-Color"
    return im

def _texfile(tex, kind):
    for res in ("2k", "1k"):
        p = TEX / f"{tex}_{kind}_{res}.jpg"
        if p.exists(): return p
    return None

def pbr_into(m, tex, scale=1.0, tint=None, nstr=0.7, rough_add=0.0):
    """Rebuild material m (in place) as a Poly Haven PBR surface, box-projected in object space."""
    m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); nt.links.new(b.outputs[0], out.inputs[0])
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale); nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    def tx(kind, color):
        f = _texfile(tex, kind)
        if not f: return None
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = _img(f, color); t.projection = "BOX"; t.projection_blend = 0.25
        nt.links.new(mp.outputs["Vector"], t.inputs["Vector"]); return t
    d = tx("diff", True)
    if d:
        if tint:
            mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1.0
            # normalise the texture's own colour so the tint decides the hue (painted siding, roof colours)
            hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 0.15; hs.inputs["Value"].default_value = 1.6
            nt.links.new(d.outputs["Color"], hs.inputs["Color"]); nt.links.new(hs.outputs[0], mx.inputs[6])
            mx.inputs[7].default_value = (*tint, 1); nt.links.new(mx.outputs[2], b.inputs["Base Color"])
        else:
            nt.links.new(d.outputs["Color"], b.inputs["Base Color"])
    r = tx("rough", False)
    if r:
        if rough_add:
            ma = nt.nodes.new("ShaderNodeMath"); ma.operation = "ADD"; ma.inputs[1].default_value = rough_add; ma.use_clamp = True
            nt.links.new(r.outputs["Color"], ma.inputs[0]); nt.links.new(ma.outputs[0], b.inputs["Roughness"])
        else:
            nt.links.new(r.outputs["Color"], b.inputs["Roughness"])
    n = tx("nor_gl", False)
    if n:
        nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nstr
        nt.links.new(n.outputs["Color"], nm.inputs["Color"]); nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    return m

def pbr(name, tex, scale=1.0, tint=None, nstr=0.7):
    return pbr_into(bpy.data.materials.new(name), tex, scale, tint, nstr)

def retex(name, tex, scale=1.0, tint=None, nstr=0.7):
    m = bpy.data.materials.get(name)
    if m: pbr_into(m, tex, scale, tint, nstr)

def col_of(name):
    m = bpy.data.materials.get(name)
    return tuple(m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value[:3]) if m and m.node_tree.nodes.get("Principled BSDF") else (1, 1, 1)

def realism_pass():
    """Swap the procedural sample materials for real photo textures (Harish 07:01 IST: everything very real)."""
    for m in list(bpy.data.materials):
        n = m.name
        if n.startswith("siding"): pbr_into(m, "exterior_wall_cladding", 0.55, col_of(n))
        elif n.startswith("roof"): pbr_into(m, "grey_roof_tiles", 0.45, tuple(min(1, c * 2.2) for c in col_of(n)))
        elif n.startswith("found"): pbr_into(m, "concrete_wall_008", 0.6)
        elif n.startswith("brick") or n == "kcereal_": pbr_into(m, "red_brick_03", 0.8)
        elif n.startswith("door") and n[4:].isdigit(): pbr_into(m, "white_planks_clean", 0.9, col_of(n))
    for name, tex, sc, tint in (("grass", "leafy_grass", 0.35, None), ("asphalt", "asphalt_02", 0.22, None),
                                ("sidewalk", "concrete_floor_worn_001", 0.45, None), ("curb", "concrete_wall_003", 0.8, None),
                                ("trunk", "bark_brown_02", 0.9, None), ("leaf", "leafy_grass", 0.9, (0.55, 0.85, 0.45)),
                                ("hill", "leafy_grass", 0.06, None), ("kfloor", "wood_floor", 0.45, None),
                                ("kwall", "painted_plaster_wall", 0.5, (1.0, 0.95, 0.86)), ("ktable", "rough_wood", 0.6, None),
                                ("kstone", "concrete_wall_004", 0.9, (0.45, 0.45, 0.48)), ("ktile", "white_planks_clean", 1.2, None),
                                ("mailbox", "rusty_metal_02", 1.2, (0.4, 0.55, 1.0))):
        retex(name, tex, sc, tint)

def import_ph(name):
    """Import a Poly Haven glTF once (hidden master), return its root empty."""
    key = f"PH_{name}"
    if key in bpy.data.objects: return bpy.data.objects[key]
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(PH / name / f"{name}.gltf"))
    new = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new(key, None); bpy.context.scene.collection.objects.link(root)
    for o in new:
        if o.parent is None: o.parent = root
    mn = Vector((1e9,) * 3); mx = -mn
    for o in new:
        if o.type == "MESH":
            for c in o.bound_box:
                w = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    root["h"] = max(mx.z - mn.z, 1e-3); root["z0"] = mn.z
    root.location = (0, 0, -200)
    return root

def ph(name, loc, rz=0.0, height=None, scale=None):
    """Place a linked copy of a Poly Haven model, scaled to a height (m) or by a factor; base sits on loc z."""
    master = import_ph(name)
    s = scale or (height / master["h"] if height else 1.0)
    root = bpy.data.objects.new(f"{name}_inst", None); bpy.context.scene.collection.objects.link(root)
    def dup(src, parent):
        o = src.copy(); bpy.context.scene.collection.objects.link(o); o.parent = parent
        o.matrix_parent_inverse = src.matrix_parent_inverse.copy()
        for c in src.children: dup(c, o)
    for c in master.children: dup(c, root)
    root.scale = (s, s, s); root.rotation_euler = (0, 0, rz)
    root.location = (loc[0], loc[1], loc[2] - master["z0"] * s)
    return root

# ------------------------------------------------------------------ world / looks
def setup(res, samples):
    cam = B.setup(res, samples)
    sc = bpy.context.scene
    sc.cycles.diffuse_bounces = 2; sc.cycles.adaptive_threshold = 0.06; sc.render.use_persistent_data = True
    w = sc.world; nt = w.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_WORLD": nt.nodes.remove(n)
    out = next(n for n in nt.nodes if n.type == "OUTPUT_WORLD")
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.name = "EnvMap"
    env = nt.nodes.new("ShaderNodeTexEnvironment"); env.name = "Env"
    bg = nt.nodes.new("ShaderNodeBackground"); bg.name = "Background"
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], env.inputs["Vector"])
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.name = "EnvHS"
    tint = nt.nodes.new("ShaderNodeMix"); tint.name = "EnvTint"; tint.data_type = "RGBA"; tint.blend_type = "MULTIPLY"
    tint.inputs[0].default_value = 1.0; tint.inputs[7].default_value = (1, 1, 1, 1)
    nt.links.new(env.outputs["Color"], hs.inputs["Color"]); nt.links.new(hs.outputs["Color"], tint.inputs[6])
    nt.links.new(tint.outputs[2], bg.inputs["Color"]); nt.links.new(bg.outputs[0], out.inputs[0])
    return cam

LOOKS = {   # hdri, strength, sun energy, sun colour, sun rotation, moon energy, lamps, windows lit, fog
    "day": ("kloofendal_48d_partly_cloudy_puresky_4k.hdr", 1.0, 4.6, (1, 0.96, 0.9), (48, 0, 30), 0, False, False, False),
    "night": ("moonless_golf_1k.hdr", 1.1, 0.0, (1, 1, 1), (48, 0, 30), 0.9, True, True, False),
    "dark": ("moonless_golf_1k.hdr", 0.7, 0.0, (1, 1, 1), (48, 0, 30), 0.7, False, False, False),
    "fog": ("kloofendal_overcast_puresky_4k.hdr", 1.0, 0.8, (1, 1, 1), (48, 0, 30), 0, False, False, True),
    "dusk": ("industrial_sunset_puresky_1k.hdr", 1.1, 3.2, (1.0, 0.62, 0.36), (78, 0, -60), 0, True, False, False),
}
_look = [None]
def look(mode):
    if _look[0] == mode: return
    _look[0] = mode
    hd, st, se, scol, srot, me, lamps, wins, fog = LOOKS[mode]
    nt = bpy.context.scene.world.node_tree
    nt.nodes["Env"].image = _img(HDRI / hd); nt.nodes["Background"].inputs["Strength"].default_value = st
    nightish = mode in ("night", "dark")
    nt.nodes["EnvHS"].inputs["Saturation"].default_value = 0.15 if nightish else 1.0
    nt.nodes["EnvTint"].inputs[7].default_value = (0.45, 0.58, 1.0, 1) if nightish else (1, 1, 1, 1)
    s = bpy.data.objects["Sun"]; s.data.energy = se; s.data.color = scol; s.rotation_euler = [math.radians(a) for a in srot]
    bpy.data.objects["Moon"].data.energy = me
    for l in B.LAMPS: l.data.energy = 900 if lamps else 0
    for m in B.WINDOWS: m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.2 if wins else 0.0
    for o in B.FOG: o.hide_render = not fog

# ------------------------------------------------------------------ new sets
BED = Vector((300, 60, 0)); CLS = Vector((300, 120, 0)); BAS = Vector((300, -60, 0)); TRE = Vector((-300, 0, 0)); SQ = Vector((0, 400, 0))

def room(name, c, w, d, h, floor_tex, wall_tex, wall_tint=None, ceiling=True, window=None, fsc=0.45, wsc=0.5):
    """Box room open toward -y (camera side). window=(x_center, z_bottom, width, height) on the back wall (+y)."""
    fl = pbr(f"{name}_floor", floor_tex, fsc); wa = pbr(f"{name}_wall", wall_tex, wsc, wall_tint)
    box(f"{name}F", (w, d, 0.1), (c.x, c.y, -0.05), fl)
    if ceiling: box(f"{name}C", (w, d, 0.1), (c.x, c.y, h + 0.05), mat(f"{name}_ceil", (0.93, 0.93, 0.92), 0.9))
    by = c.y + d / 2
    if window:
        wx, wz, ww, wh = window
        box(f"{name}BL", ((w / 2 + wx - ww / 2), 0.25, h), (c.x - w / 2 + (w / 2 + wx - ww / 2) / 2, by, h / 2), wa)
        box(f"{name}BR", ((w / 2 - wx - ww / 2), 0.25, h), (c.x + w / 2 - (w / 2 - wx - ww / 2) / 2, by, h / 2), wa)
        box(f"{name}BB", (ww, 0.25, wz), (c.x + wx, by, wz / 2), wa)
        box(f"{name}BT", (ww, 0.25, h - wz - wh), (c.x + wx, by, (wz + wh + h) / 2), wa)
        trim = mat(f"{name}_wtrim", (0.95, 0.95, 0.94), 0.4)
        box(f"{name}Sill", (ww + 0.3, 0.4, 0.1), (c.x + wx, by - 0.1, wz), trim)
        box(f"{name}Mul", (0.08, 0.1, wh), (c.x + wx, by, wz + wh / 2), trim)
        box(f"{name}MulH", (ww, 0.1, 0.08), (c.x + wx, by - 0.012, wz + wh / 2), trim)
    else:
        box(f"{name}B", (w, 0.25, h), (c.x, by, h / 2), wa)
    for sx in (-1, 1):
        box(f"{name}S{sx}", (0.25, d, h), (c.x + sx * w / 2, c.y, h / 2), wa)
    box(f"{name}Base", (w, 0.06, 0.18), (c.x, by - 0.15, 0.09), mat(f"{name}_skirt", (0.95, 0.95, 0.93), 0.5))
    return fl, wa

def area(name, loc, energy, size, rot=(0, 0, 0), col=(1, 0.95, 0.88)):
    l = bpy.data.lights.new(name, "AREA"); l.energy = energy; l.size = size; l.color = col
    o = bpy.data.objects.new(name, l); bpy.context.scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = [math.radians(a) for a in rot]; return o

def point(name, loc, energy, col=(1, 0.8, 0.55), r=0.08):
    l = bpy.data.lights.new(name, "POINT"); l.energy = energy; l.color = col; l.shadow_soft_size = r
    o = bpy.data.objects.new(name, l); bpy.context.scene.collection.objects.link(o); o.location = loc; return o

def backdrop(name, c, col, strength, w=40, h=24):
    m = mat(name, col, 1.0, emit=(col, strength)); box(name, (w, 0.1, h), (c.x, c.y, c.z + h / 2 - 2), m); return m

def build_bedroom():
    c = BED
    room("Bed", c, 8, 7, 4.2, "wood_floor", "painted_plaster_wall", (0.72, 0.82, 0.95), window=(1.6, 0.85, 2.0, 2.3))
    backdrop("BedNight", c + Vector((1.6, 9, 0)), (0.05, 0.08, 0.16), 0.6, 14, 12)
    ball("BedMoon", 0.9, (c.x + 2.6, c.y + 8.8, 4.6), mat("moon", (1, 1, 0.9), 0.5, emit=((0.9, 0.92, 1.0), 6)))
    lin = pbr("bed_linen", "rough_linen", 1.2, (0.35, 0.55, 0.85)); wood = pbr("bed_wood", "dark_planks", 0.8)
    box("BedFrame", (2.2, 3.6, 0.5), (c.x - 2.0, c.y + 1.4, 0.35), wood, bevel=0.04)
    box("BedHead", (2.3, 0.18, 1.6), (c.x - 2.0, c.y + 3.25, 0.8), wood, bevel=0.04)
    box("BedMat", (2.05, 3.4, 0.35), (c.x - 2.0, c.y + 1.4, 0.77), mat("mattress", (0.95, 0.95, 0.94), 0.8), bevel=0.08)
    box("BedBlanket", (2.15, 2.5, 0.12), (c.x - 2.0, c.y + 0.9, 0.98), lin, bevel=0.05)
    box("BedPillow", (1.4, 0.6, 0.25), (c.x - 2.0, c.y + 2.75, 1.05), pbr("pillow", "rough_linen", 1.5, (1, 1, 1)), bevel=0.1)
    ph("ClassicNightstand_01", (c.x - 0.35, c.y + 2.9, 0), math.pi, height=1.0)
    ph("alarm_clock_01", (c.x - 0.35, c.y + 2.9, 1.0), math.pi + 0.4, height=0.22)
    ph("desk_lamp_arm_01", (c.x + 3.0, c.y + 2.8, 1.45), math.pi, height=0.7)
    box("BedDesk", (1.8, 0.9, 0.08), (c.x + 3.0, c.y + 2.9, 1.4), wood); box("BedDeskL", (1.7, 0.8, 1.36), (c.x + 3.0, c.y + 2.9, 0.68), pbr("desk_body", "white_planks_clean", 0.9))
    box("BedRug", (3.0, 2.0, 0.02), (c.x + 0.6, c.y + 0.2, 0.01), pbr("rug", "knitted_fleece", 1.0, (0.85, 0.45, 0.35)))
    ph("vintage_suitcase", (c.x - 1.6, c.y + 0.9, 1.04), 0.3, height=0.5)
    area("BedMoonL", (c.x + 1.6, c.y + 5, 2.8), 200, 2.5, (90, 0, 180), (0.6, 0.7, 1.0))
    point("BedLamp", (c.x + 2.9, c.y + 2.6, 1.95), 25)
    area("BedFill", (c.x, c.y - 4, 3.0), 150, 4, (-75, 0, 0), (0.7, 0.78, 1.0))

def build_classroom():
    c = CLS
    room("Cls", c, 14, 11, 4.6, "laminate_floor", "beige_wall_001", None, window=(0, 1.2, 6.0, 2.4))
    backdrop("ClsOut", c + Vector((0, 10, 0)), (0.55, 0.75, 0.95), 1.2, 30, 16)
    box("ClsOutG", (30, 8, 0.1), (c.x, c.y + 8, 0.5), mat("clsg", (0.3, 0.6, 0.25), 1, emit=((0.3, 0.6, 0.25), 0.8)))
    board = mat("chalk", (0.10, 0.20, 0.15), 0.8, noise=(5, 0.15))
    box("ClsBoard", (0.1, 5.0, 2.2), (c.x - 6.85, c.y, 2.4), board); box("ClsBoardF", (0.12, 5.2, 2.4), (c.x - 6.88, c.y, 2.4), pbr("bfr", "rough_wood", 1.0))
    for row in range(3):
        for k in range(4):
            x, y = c.x - 3.0 + row * 2.6, c.y - 3.6 + k * 2.0
            ph("SchoolDesk_01", (x, y, 0), -math.pi / 2, height=1.05)
            ph("SchoolChair_01", (x + 0.85, y, 0), -math.pi / 2, height=1.25)
    area("ClsL1", (c.x, c.y, 4.4), 600, 8, (0, 0, 0)); area("ClsWin", (c.x, c.y + 5.2, 2.4), 300, 5, (90, 0, 180), (0.85, 0.92, 1.0))
    area("ClsFill", (c.x + 5, c.y - 6, 3), 220, 5, (-75, 0, 30))

def build_treehouse():
    c = TRE
    box("TreGround", (120, 120, 0.2), (c.x, c.y, -0.1), bpy.data.materials["grass"])
    bark = bpy.data.materials["trunk"]
    cyl("TreTrunk", 0.75, 5.0, (c.x, c.y + 2.0, 2.5), bark); cyl("TreTrunkTop", 0.6, 2.6, (c.x, c.y + 2.0, 10.9), bark)
    leaf = bpy.data.materials["leaf"]
    for k, (dx, dy, dz, r) in enumerate([(0, 2, 10.5, 3.2), (2.2, 3, 9.6, 2.4), (-2.4, 1, 9.8, 2.5), (0.5, 0.0, 11.6, 2.2), (-1, 4, 11, 2.3)]):
        ball(f"TreLeaf{k}", r, (c.x + dx, c.y + dy, dz + 1.4), leaf)
    pl = pbr("tre_planks", "old_planks_02", 0.8); sid = pbr("tre_siding", "weathered_plank_siding", 0.6)
    fz = 5.0
    box("TreFloor", (5.0, 5.0, 0.25), (c.x, c.y, fz), pl)
    box("TreBack", (5.0, 0.2, 2.8), (c.x, c.y + 2.5, fz + 1.4), sid)
    box("TreL", (0.2, 5.0, 2.8), (c.x - 2.5, c.y, fz + 1.4), sid); box("TreR", (0.2, 5.0, 2.8), (c.x + 2.5, c.y, fz + 1.4), sid)
    box("TreFrontL", (1.6, 0.2, 2.8), (c.x - 1.7, c.y - 2.5, fz + 1.4), sid); box("TreFrontR", (1.6, 0.2, 2.8), (c.x + 1.7, c.y - 2.5, fz + 1.4), sid)
    box("TreFrontT", (1.8, 0.2, 0.9), (c.x, c.y - 2.5, fz + 2.35), sid)
    B.prism_roof("TreRoof", 5.4, 5.4, 1.6, (c.x, c.y, fz + 2.8), pbr("tre_roof", "grey_roof_01", 0.6))
    box("TreCeil", (4.8, 4.8, 0.08), (c.x, c.y, fz + 2.76), pl)
    for k in range(9):
        box(f"TreRung{k}", (0.9, 0.12, 0.1), (c.x, c.y - 2.7, 0.5 + k * 0.55), pl)
    box("TreRailL", (0.1, 0.1, 5.2), (c.x - 0.45, c.y - 2.72, 2.6), pl); box("TreRailR", (0.1, 0.1, 5.2), (c.x + 0.45, c.y - 2.72, 2.6), pl)
    # cracked mirror leaning on the back wall
    mm = bpy.data.materials.new("mirror"); mm.use_nodes = True; nt = mm.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Metallic"].default_value = 1.0; b.inputs["Roughness"].default_value = 0.04
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = _img(S9 / "mirror_crack.png", False)
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = (0.92, 0.93, 0.95, 1); mx.inputs[7].default_value = (0.05, 0.05, 0.05, 1)
    nt.links.new(t.outputs["Color"], mx.inputs[0]); nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    rr = nt.nodes.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = 0.04; rr.inputs["To Max"].default_value = 0.6
    nt.links.new(t.outputs["Color"], rr.inputs["Value"]); nt.links.new(rr.outputs[0], b.inputs["Roughness"])
    bpy.ops.mesh.primitive_plane_add(size=1, location=(c.x + 0.2, c.y + 2.32, fz + 1.55), rotation=(math.radians(84), 0, 0))
    mo = bpy.context.active_object; mo.name = "TreMirror"; mo.scale = (1.8, 1.6, 1); mo.data.materials.append(mm)
    box("TreMirrorFrame", (1.94, 0.06, 1.74), (c.x + 0.2, c.y + 2.36, fz + 1.55), pbr("mframe", "dark_planks", 1.0), rot=(math.radians(-6), 0, 0))
    ph("vintage_flashlight", (c.x - 1.4, c.y + 0.8, fz + 0.13), 0.8, height=0.18)
    point("TreFlash", (c.x - 0.4, c.y + 0.2, fz + 1.2), 150, (1, 0.9, 0.7), 0.1)
    area("TreFill", (c.x, c.y - 1.9, fz + 2.4), 140, 2.2, (60, 0, 0), (1.0, 0.86, 0.66))
    area("TreMoon", (c.x - 6, c.y - 8, 12), 200, 6, (-50, 0, -30), (0.55, 0.65, 1.0))

def build_basement():
    c = BAS
    # storage room (stairs come down on the right, paint cans hide grandpa's door on the back wall)
    room("Bas", c, 10, 8, 3.6, "concrete_floor_worn_001", "concrete_wall_008", None, fsc=0.4, wsc=0.4)
    door = pbr("bas_door", "old_planks_02", 1.0, (0.8, 0.7, 0.6))
    hinge = bpy.data.objects.new("BasHinge", None); bpy.context.scene.collection.objects.link(hinge)
    hinge.location = (c.x - 0.8, c.y + 3.85, 0)
    d = box("BasDoor", (1.6, 0.1, 2.7), (0.8, 0, 1.35), door); d.parent = hinge
    box("BasDoorHole", (1.6, 0.05, 2.7), (c.x, c.y + 3.99, 1.35), mat("bas_dark", (0.0, 0.0, 0.0), 1.0))
    ph("steel_frame_shelves_01", (c.x + 3.6, c.y + 3.3, 0), math.pi, height=2.4)
    ph("cardboard_box_01", (c.x + 3.4, c.y + 3.0, 2.4), 0.2, height=0.4)
    ph("spray_paint_bottles", (c.x + 3.3, c.y + 3.2, 1.2), 0.0, height=0.3)
    bulbm = mat("bas_bulb", (1, 0.9, 0.7), 0.3, emit=((1.0, 0.85, 0.6), 30))
    ball("BasBulb", 0.09, (c.x, c.y + 1.0, 3.25), bulbm); cyl("BasCord", 0.01, 0.35, (c.x, c.y + 1.0, 3.45), bpy.data.materials["pole"])
    point("BasBulbL", (c.x, c.y + 1.0, 3.1), 120, (1, 0.8, 0.55))
    area("BasFill", (c.x, c.y - 5, 2.5), 60, 4, (-80, 0, 0), (0.8, 0.85, 1.0))
    # stairs on the right wall
    stw = pbr("stairs", "dark_planks", 0.9)
    for k in range(11):
        box(f"BasStep{k}", (1.4, 0.45, 0.12), (c.x + 4.2, c.y - 3.6 + k * 0.45, 0.3 + k * 0.32), stw)
    box("BasRail", (0.06, 5.2, 0.06), (c.x + 3.45, c.y - 1.3, 2.6), stw, rot=(math.atan2(0.32, 0.45), 0, 0))
    # paint cans
    cols = [(0.85, 0.2, 0.2), (0.2, 0.45, 0.85), (0.95, 0.8, 0.2), (0.3, 0.65, 0.35), (0.95, 0.95, 0.94), (0.6, 0.35, 0.75)]
    lid = mat("can_lid", (0.62, 0.63, 0.66), 0.3)
    B.CANS = []
    for k in range(12):
        row, col = divmod(k, 4)
        cm = bpy.data.materials.get(f"can{k % 6}") or pbr_into(bpy.data.materials.new(f"can{k % 6}"), "rusty_metal_02", 2.0, cols[k % 6])
        o = cyl(f"Can{k}", 0.24, 0.46, (0, 0, 0), cm, verts=28)
        cyl(f"CanLid{k}", 0.245, 0.03, (0, 0, 0.245), lid, verts=28).parent = o
        home = Vector((c.x - 0.75 + col * 0.5, c.y + 3.45 - (row % 2) * 0.05, 0.23 + row * 0.47))
        moved = Vector((c.x - 3.2 + (k % 3) * 0.55, c.y + 1.6 + (k // 3) * 0.55, 0.23))
        o.location = home; B.CANS.append((o, home, moved))
    # grandpa's room behind the door (seen through it): armchair under a lamp
    g = c + Vector((0, 7.5, 0))
    room("Gpa", g, 6, 6.5, 3.4, "old_planks_02", "patterned_plaster_wall", (0.85, 0.78, 0.62), fsc=0.5, wsc=0.6)
    ph("ArmChair_01", (g.x, g.y + 1.6, 0), math.pi, height=1.3)
    ph("side_table_01", (g.x + 1.3, g.y + 1.7, 0), 0.0, height=0.7)
    ph("vintage_grandfather_clock_01", (g.x - 2.2, g.y + 2.8, 0), math.pi, height=2.4)
    ph("wooden_bowl_01", (g.x + 1.3, g.y + 1.7, 0.72), 0.0, height=0.12)
    box("GpaRug", (2.6, 2.0, 0.02), (g.x, g.y + 0.6, 0.01), pbr("gparug", "quatrefoil_jacquard_fabric", 1.2))
    point("GpaLamp", (g.x + 1.3, g.y + 1.4, 1.6), 45, (1, 0.75, 0.45))
    area("GpaFill", (g.x, g.y - 2, 2.4), 25, 3, (-80, 0, 0), (1, 0.85, 0.7))

def build_square():
    c = SQ
    pav = pbr("pavers", "red_brick_03", 0.45, (0.85, 0.8, 0.75))
    box("SqGround", (160, 160, 0.2), (c.x, c.y, -0.1), pav)
    brick = pbr("tower_brick", "red_brick_03", 0.7); stone = pbr("tower_stone", "concrete_wall_003", 0.6, (0.9, 0.88, 0.82))
    tx, ty = c.x, c.y + 16
    box("TowerBase", (6, 6, 1.0), (tx, ty, 0.5), stone)
    box("Tower", (5, 5, 18), (tx, ty, 9.5), brick)
    box("TowerTop", (5.6, 5.6, 0.6), (tx, ty, 18.8), stone)
    B.prism_roof("TowerRoof", 5.4, 5.4, 4.5, (tx, ty, 19.1), pbr("tower_roof", "grey_roof_tiles", 0.5, (0.35, 0.45, 0.5)), over=0.2)
    cf = mat("clockface", (1, 1, 1), 0.4)
    cf.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.0
    t = cf.node_tree.nodes.new("ShaderNodeTexImage"); t.image = _img(S9 / "clock_face.png")
    cf.node_tree.links.new(t.outputs["Color"], cf.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    for ang, (dx, dy) in ((0, (0, -2.53)), (math.pi / 2, (2.53, 0))):
        bpy.ops.mesh.primitive_circle_add(vertices=48, radius=1.6, fill_type="NGON", location=(tx + dx, ty + dy, 15.5), rotation=(math.radians(90), 0, ang))
        o = bpy.context.active_object; o.name = f"Clock{ang}"; o.data.materials.append(cf)
        uv = o.data.uv_layers.new()
        for p in o.data.polygons:
            for li in p.loop_indices:
                v = o.data.vertices[o.data.loops[li].vertex_index].co
                uv.data[li].uv = (0.5 + v.x / 3.2, 0.5 + v.y / 3.2)
    # shop facades around the square
    cols = [(0.70, 0.30, 0.25), (0.85, 0.78, 0.62), (0.45, 0.55, 0.65), (0.75, 0.65, 0.45), (0.55, 0.40, 0.35)]
    for k in range(10):
        side = -1 if k < 5 else 1; j = k % 5
        x = c.x + side * 17; y = c.y - 8 + j * 7.5
        m = pbr(f"shop{k}", "red_brick_03" if j % 2 else "painted_plaster_wall", 0.6, cols[j] if j % 2 == 0 else None)
        box(f"Shop{k}", (6, 7.2, 8 + (j % 3) * 1.6), (x + side * 2, y, (8 + (j % 3) * 1.6) / 2), m)
        win = mat(f"shopwin{k}", (0.25, 0.35, 0.42), 0.05, emit=((1.0, 0.8, 0.5), 1.2)); B.WINDOWS.append(win)
        box(f"ShopWin{k}", (0.1, 4.0, 2.0), (x - side * 1.0, y, 1.8), win)
        box(f"ShopAwn{k}", (1.4, 4.6, 0.12), (x - side * 1.6, y, 3.2), mat(f"awn{k}", [(0.7, 0.15, 0.15), (0.15, 0.4, 0.3), (0.2, 0.3, 0.6)][k % 3], 0.8), rot=(0, side * math.radians(-15), 0))
        for z in (5.4, 7.0):
            box(f"ShopUp{k}{z}", (0.1, 1.2, 1.2), (x - side * 1.0, y - 1.6, z), win); box(f"ShopUp2{k}{z}", (0.1, 1.2, 1.2), (x - side * 1.0, y + 1.6, z), win)
    for k, (x, y) in enumerate([(-8, 2), (8, 2), (-8, 12), (8, 12)]):
        B.streetlamp(f"SqLamp{k}", c.x + x, c.y + y, 1 if x > 0 else -1)
    ph("Lantern_01", (0, 0, -150), 0, height=0.4)

def build_dog():
    """Mrs. Kemp's dog: blocky Roblox dog, a grin of forty teeth (Smiler)."""
    fur = pbr("dog_fur", "knitted_fleece", 2.0, (0.62, 0.42, 0.24))
    root = bpy.data.objects.new("Dog", None); bpy.context.scene.collection.objects.link(root)
    def part(n, s, l):
        o = box(n, s, l, fur, bevel=0.04); o.parent = root; return o
    part("DogBody", (0.55, 1.1, 0.5), (0, 0.1, 0.55)); head = part("DogHead", (0.62, 0.55, 0.55), (0, -0.62, 0.85))
    part("DogSnout", (0.36, 0.25, 0.26), (0, -0.98, 0.76))
    for k, (x, y) in enumerate([(-0.18, -0.42), (0.18, -0.42), (-0.18, 0.5), (0.18, 0.5)]):
        part(f"DogLeg{k}", (0.16, 0.16, 0.52), (x, y, 0.26))
    for x in (-0.22, 0.22):
        part(f"DogEar{x}", (0.14, 0.08, 0.26), (x, -0.62, 1.2))
    tail = part("DogTail", (0.1, 0.1, 0.45), (0, 0.72, 0.88)); tail.rotation_euler = (math.radians(-35), 0, 0)
    fm = bpy.data.materials.new("dog_face"); fm.use_nodes = True; nt = fm.node_tree; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = _img(B.RF / "smiler_w2.png"); t.extension = "CLIP"
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -1.115, 0.83), rotation=(math.radians(90), 0, 0))
    f = bpy.context.active_object; f.name = "DogFace"; f.scale = (0.62, 0.55, 1); f.data.materials.append(fm); f.parent = root
    root.location = (0, 0, -80); return root

def build_posters():
    pm = mat("poster", (1, 1, 1), 0.7)
    t = pm.node_tree.nodes.new("ShaderNodeTexImage"); t.image = _img(S9 / "poster_smile_inspection.png")
    pm.node_tree.links.new(t.outputs["Color"], pm.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    out = []
    for k, (x, y, rz) in enumerate([(6.62, -14.0 + 7, -math.pi / 2), (-6.62, 7.0, math.pi / 2), (6.62, 35.0, -math.pi / 2)]):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(x + (0.13 if x < 0 else -0.13), y, 2.4), rotation=(math.radians(90), 0, rz))
        o = bpy.context.active_object; o.name = f"Poster{k}"; o.scale = (0.85, 1.2, 1); o.data.materials.append(pm); out.append(o)
    # one on our street pole near the hero's walk + a board poster in the square
    bpy.ops.mesh.primitive_plane_add(size=1, location=(SQ.x - 4, SQ.y + 13.4, 2.2), rotation=(math.radians(90), 0, 0))
    o = bpy.context.active_object; o.name = "PosterSq"; o.scale = (1.1, 1.55, 1); o.data.materials.append(pm)
    box("PosterBoard", (1.4, 0.08, 2.0), (SQ.x - 4, SQ.y + 13.48, 2.2), pbr("pboard", "rough_wood", 1.0))
    box("PosterBoardLeg", (0.12, 0.12, 2.4), (SQ.x - 4, SQ.y + 13.55, 1.2), pbr("pboard2", "rough_wood", 1.0))
    return out

def street_props():
    for k, (x, y) in enumerate([(4.6, -10.5), (-4.6, 20.5), (4.6, 48.5)]):
        ph("fire_hydrant", (x, y, 0.16), 0.0, height=0.75)
    for k, (x, y) in enumerate([(7.4, -3.2), (-7.4, 10.4), (7.4, 24.6), (-7.4, -17.6)]):
        ph("metal_trash_can", (x, y, 0.05), 0.0, height=1.0)
    for k, (x, y) in enumerate([(13.0, 4.2), (-13.0, -4.2), (13.0, 18.2), (-13.0, 28.2), (13.0, -9.8)]):
        ph("shrub_01" if k % 2 else "shrub_02", (x, y, 0), k * 0.7, height=1.1)

# ------------------------------------------------------------------ cast additions
FAM = dict(B.FAMILY)
TOWN = dict(B.TOWN)
EXTRA = {
    "lily": town("lily", _v(kv.SISTER5, "g3"), DEF, 11721349, "ginger", 0.95),
    "gpa": dict(_v(kv.DAD5, "d4"), skin=kv.WSKIN, rbx_hair=188003563, rbx_tex="grey", scale=1.06),
    "mayor": town("mayor", _v(kv.DAD5_V3, "d1"), TAN, None, None, 1.14),
}

def tophat(ac):
    m = mat("tophat", (0.05, 0.05, 0.06), 0.45); band = mat("hatband", (0.55, 0.08, 0.1), 0.5)
    S = rbx_hair.S; hz = rbx_hair.HEAD_CENTRE + 0.62 * S
    for n, r, h, z, mm in (("HatBrim", 0.42 * 1.0, 0.03, hz, m), ("HatTop", 0.27, 0.42, hz + 0.22, m), ("HatBand", 0.275, 0.07, hz + 0.06, band)):
        o = cyl(n, r, h, (0, 0, 0), mm, verts=32); o.parent = ac.head; o.location = (0, 0, z)

def hand_of(ac, side="Right"):
    arm = ac.parts[f"{side}Arm"]
    zmin = min(Vector(c).z for c in arm.bound_box)
    e = bpy.data.objects.new(f"{ac.tag}_{side}Hand", None); bpy.context.scene.collection.objects.link(e)
    e.parent = arm; e.location = (0, -0.05, zmin + 0.08); return e

# ------------------------------------------------------------------ camera helpers
def cam_at(cam, pos, target, lens=32, roll=0.0):
    cam.location = Vector(pos); cam.data.lens = lens
    q = (Vector(target) - cam.location).to_track_quat("-Z", "Y")
    cam.rotation_euler = (q @ Matrix.Rotation(math.radians(roll), 4, "Z").to_quaternion()).to_euler() if roll else q.to_euler()

def L(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))

def eye(ac):
    bpy.context.view_layer.update()
    S = rbx_hair.S; sc = ac.root.matrix_world.to_scale().x
    return ac.head.matrix_world @ Vector((0, 0, rbx_hair.HEAD_CENTRE + 0.02 * S / max(sc, 1e-3)))

def frame(cam, ac, u, d=(2.6, 2.3), ang=(-12, 8), h=(0.0, 0.0), lens=32, roll=(0, 0), third=True, side=0.0):
    """Baseplate framing: subject centred, eyes on the upper third; camera orbits sideways + pushes/pulls at a
    constant speed (measured competitor moves). ang = degrees around the subject's facing, h = camera height above eyes."""
    e = eye(ac); F = ac.root.rotation_euler.z
    dist = d[0] + (d[1] - d[0]) * u; a = F + math.radians(ang[0] + (ang[1] - ang[0]) * u)
    hh = h[0] + (h[1] - h[0]) * u
    pos = e + Vector((math.sin(a) * dist, -math.cos(a) * dist, hh))
    off = dist * (18.0 / lens) / 3.0 if third else 0.0
    tgt = e - Vector((0, 0, off)) + Vector((math.cos(a) * side, math.sin(a) * side, 0))
    cam_at(cam, pos, tgt, lens, roll[0] + (roll[1] - roll[0]) * u)

def frame2(cam, a1, a2, u, **kw):
    """Two people: frame their midpoint (both centred as a pair)."""
    class _M: pass
    m = _M(); e1, e2 = eye(a1), eye(a2)
    mid = (e1 + e2) / 2
    m.root = a1.root; m.head = a1.head
    F = a1.root.rotation_euler.z
    d = kw.get("d", (3.0, 2.7)); ang = kw.get("ang", (-10, 10)); h = kw.get("h", (0, 0)); lens = kw.get("lens", 32)
    dist = d[0] + (d[1] - d[0]) * u; a = F + math.radians(ang[0] + (ang[1] - ang[0]) * u)
    pos = mid + Vector((math.sin(a) * dist, -math.cos(a) * dist, h[0] + (h[1] - h[0]) * u))
    cam_at(cam, pos, mid - Vector((0, 0, dist * (18.0 / lens) / 3.0)), lens, kw.get("roll", 0))

# ------------------------------------------------------------------ the film (times = voice V2 word starts, s)
CLIPS = [("c01", 0.00), ("c02", 2.10), ("c03", 3.05), ("c04", 3.90), ("c05", 5.00), ("c06", 7.05), ("c07", 9.00),
         ("c08", 10.40), ("c09", 11.60), ("c10", 13.50), ("c11", 16.15), ("c12", 17.00), ("c13", 18.40), ("c14", 19.95),
         ("c15", 21.65), ("c16", 22.90), ("c17", 24.70), ("c18", 25.95), ("c19", 26.95), ("c20", 27.80), ("c21", 30.40),
         ("c22", 31.50), ("c23", 33.80), ("c24", 35.45), ("c25", 36.80), ("c26", 38.60), ("c27", 41.00), ("c28", 42.55),
         ("c29", 45.40), ("c30", 47.30), ("c31", 48.40), ("c32", 50.70), ("c33", 53.35), ("c34", 54.35), ("c35", 56.10),
         ("c36", 58.10), ("c37", 60.40), ("c38", 62.30), ("c39", 64.85), ("c40", 67.90), ("c41", 70.00), ("c42", 72.05),
         ("c43", 74.50), ("c44", 75.95), ("c45", 77.10), ("c46", 78.50), ("c47", 79.65), ("c48", 81.05), ("c49", 82.85),
         ("c50", 83.80), ("c51", 86.20), ("c52", 88.00), ("c53", 89.40), ("c54", 91.80), ("c55", 93.45), ("c56", 95.10),
         ("c57", 97.75), ("c58", 98.85), ("c59", 101.60), ("c60", 104.55), ("c61", 105.50), ("c62", 106.80), ("c63", 108.20),
         ("c64", 110.40), ("c65", 112.65), ("c66", 114.75), ("c67", 118.25), ("c68", 120.80), ("c69", 122.55), ("c70", 123.85),
         ("c71", 125.55), ("c72", 127.35), ("c73", 130.35), ("c74", 132.45)]
END_S = 133.05
END = int(round(END_S * FPS))
LINE = ["t2", "t3", "t4", "t5", "t6", "t11", "t8", "t9", "main", "lily", "t10", "t12", "t7", "t1"]
LINE_Y = SQ.y + 6.0
def line_x(tag): return SQ.x - 8.45 + 1.3 * LINE.index(tag)
KX = B.KX

def clip_at(t):
    cur = CLIPS[0]
    for c in CLIPS:
        if c[1] <= t: cur = c
    i = CLIPS.index(cur); end = CLIPS[i + 1][1] if i + 1 < len(CLIPS) else END_S
    return cur[0], cur[1], end

def flap(ac, ts, a="talking", b="happy", rate=7.0):
    ac.set_face(a if int(ts * rate) % 2 == 0 else b)

def seat_kitchen(A):
    seats = {"mom": (-0.95, 1.6, 0.0), "main": (0.95, 1.6, 0.0), "dad": (-2.85, 0.35, math.pi / 2 - 0.45), "sis": (2.85, 0.35, -math.pi / 2 + 0.45)}
    for tg, (x, y, d) in seats.items():
        ac = A[tg]; ac.place(KX + x, y, d); ac.sit(0.61, arms=-1.25); ac.set_face("big_smile" if tg in ("mom", "dad") else "happy")

def lawn_watchers(A, t, faces="big_smile"):
    for k, (tg, x, yy) in enumerate(B.LAWN[:6]):
        ac = A[tg]; ac.place(x, yy, (math.pi / 2 if x < 0 else -math.pi / 2) + (-0.5 if x < 0 else 0.5))
        (ac.wave if k % 2 == 0 else ac.idle)(t); ac.set_face(faces if k % 2 else "happy")

def square_line(A, t, skip=()):
    for tg in LINE:
        if tg in skip: continue
        ac = A[tg]; ac.place(line_x(tg), LINE_Y, 0.0); ac.idle(t); ac.set_face("big_smile")
    A["main"].set_face("nervous_grin"); A["lily"].set_face("happy")

def world(f, A, cam, X):
    t = f / FPS
    name, a, b = clip_at(t); u = min(max((t - a) / max(b - a, 1e-3), 0), 1); ts = t - a
    for ac in A.values():
        ac.root.location = (0, 0, -60); ac.pose(); ac.root.rotation_euler = (0, 0, 0)
        if ac.band: ac.show_band(None)
    X["dog"].location = (0, 0, -80); X["bowl"].location = (0, 0, -80)
    X["lantern"].hide_render = True; X["lantern_light"].data.energy = 0
    for p in X["posters"]: p.hide_render = t < 60.4
    moved = t >= 120.0
    for o, home, mv in B.CANS: o.location = mv if moved else home
    bpy.data.objects["BasHinge"].rotation_euler.z = math.radians(-105) if t >= 120.0 else 0.0
    m, ly, gp, my = A["main"], A["lily"], A["gpa"], A["mayor"]
    def lantern_on(strength=60):
        X["lantern"].hide_render = False; X["lantern_light"].data.energy = strength

    if name == "c01":                                  # In this world, everybody smiles.
        look("day"); y = 9.0 - 1.45 * ts; m.place(5.2, y, 0.0); m.walk(t); m.set_face("happy"); lawn_watchers(A, t)
        frame(cam, m, u, d=(2.9, 2.6), ang=(-12, 6), roll=(1, -1))
    elif name == "c02":                                # All day.
        look("day")
        for k, (tg, _, _) in enumerate(B.LAWN):
            sx, sy = B.SIDE[k]; A[tg].place(sx, sy, 0.0); A[tg].idle(t); A[tg].set_face("happy")
        A["t3"].place(5.0, -21.0, -0.2); A["t3"].wave(t); A["t3"].set_face("big_smile")
        frame(cam, A["t3"], u, d=(2.8, 2.5), ang=(-16, 4))
    elif name == "c03":                                # All night.
        look("night")
        for k, (tg, _, _) in enumerate(B.LAWN):
            sx, sy = B.SIDE[k]; A[tg].place(sx, sy, 0.0); A[tg].set_face("big_smile")
        A["t2"].place(-5.3, -21.4, 0.0); A["t2"].set_face("big_smile")
        frame(cam, A["t2"], u, d=(3.0, 2.7), ang=(10, -6))
    elif name == "c04":                                # Not because they're happy.
        look("day"); seat_kitchen(A); m.set_face("nervous_grin"); m.head.rotation_euler = (0, 0, 0.25 * min(1, ts / 0.5))
        frame(cam, m, u, d=(2.7, 2.3), ang=(-14, 4), h=(0.55, 0.45))
    elif name == "c05":                                # Because the Smilers are watching.
        look("day"); n = A["t1"]; n.place(-9.6, 0.6, math.pi / 2); n.set_face("smiler_w0" if ts > 1.3 else "big_smile")
        for tg, x, yy in (("t2", -10.0, -13.0), ("t6", -9.8, 14.5)):
            A[tg].place(x, yy, math.pi / 2); A[tg].set_face("big_smile")
        frame(cam, n, u, d=(4.4, 3.3), ang=(-20, -8), h=(-0.6, -0.45))
    elif name == "c06":                                # Three years ago, they came out of the fog
        look("fog")
        for k, tg in enumerate(("t3", "t5", "t2", "t8", "t10", "t11")):
            x = [-1.4, 1.6, -3.2, 3.3, 0.1, -0.2][k]; y0 = [19, 21, 24, 23.5, 27, 31][k]
            A[tg].place(x, y0 - 1.25 * ts * (1 + 0.05 * k), 0.0); A[tg].walk(t + k * 0.2, 0.85); A[tg].set_face("big_smile")
        cam_at(cam, L((0.6, 9.0, 1.1), (-0.4, 10.4, 1.3), u), (0.0, 30, 2.3), 34)
    elif name == "c07":                                # and took over the world.
        look("day")
        for k, (tg, _, _) in enumerate(B.LAWN):
            gx = [-2.4, 2.2, -0.4, 1.0, -3.0, 3.2, -1.6, 0.4, 2.6, -2.2, 1.6, -0.8][k]
            gy = [-6, -4, -2, 0, 2, 4, 6, 8, 10, -9, -11, 12][k] + 2
            A[tg].place(gx, gy, 0.15 * math.sin(k)); A[tg].idle(t); A[tg].set_face("big_smile")
        cam_at(cam, L((-16, -26, 15), (-12.5, -22.5, 12.5), u), (0, 4, 0.8), 30)
    elif name == "c08":                                # They look just like us.
        look("day"); k_ = A["t7"]; m.place(4.6, 2.0, 0.12); k_.place(5.9, 2.0, -0.12); m.idle(t); k_.idle(t)
        m.set_face("side_eye" if ts > 0.7 else "happy"); k_.set_face("happy")
        frame2(cam, m, k_, u, d=(3.6, 3.2), ang=(-22, 0))
    elif name == "c09":                                # Same clothes. Same faces.
        look("day")
        for k, tg in enumerate(("t2", "t3", "t6", "t5", "t10", "t8", "t4")):
            A[tg].place(-5.4, -6 + 1.5 * k, math.pi / 2 + 0.05 * math.sin(k)); A[tg].set_face("big_smile")
        cy = -7.2 + 9.5 * u; cam_at(cam, (-1.6, cy, 2.0), (-5.4, cy + 1.6, 1.75), 30)
    elif name in ("c10", "c11", "c12"):                # But when they're hungry... ear to ear... past the ears.
        look("day"); n = A["t1"]; n.place(-9.6, 0.6, math.pi / 2)
        if name == "c10":
            n.set_face("big_smile" if ts < 1.3 else "smiler_w0" if ts < 1.75 else "smiler_w1" if ts < 2.15 else "smiler_w2")
            frame(cam, n, u, d=(3.3, 2.6), ang=(8, -4))
        elif name == "c11":
            n.set_face("smiler_eyes"); n.show_band(190 if ts < 0.35 else 230)
            frame(cam, n, u, d=(2.0, 1.8), ang=(-6, 6))
        else:
            n.set_face("smiler_eyes"); n.show_band(230 if ts < 0.4 else 270 if ts < 0.7 else 310 if ts < 1.0 else 345)
            frame(cam, n, u, d=(2.5, 2.0), ang=(-10, -42), h=(-0.7, -0.5), third=False)
    elif name == "c13":                                # There's only one rule here:
        look("day"); m.place(5.0, -2.0, -0.15); m.idle(t); m.set_face("worried"); lawn_watchers(A, t)
        frame(cam, m, u, d=(2.8, 2.4), ang=(22, 6))
    elif name == "c14":                                # never stop smiling.
        look("day"); m.place(5.0, -2.0, -0.15); m.set_face("big_smile"); frame(cam, m, u, d=(2.0, 1.6), ang=(-6, 6), roll=(-1, 1))
    elif name == "c15":                                # Frown in front of a Smiler,
        look("day"); a8, a1 = A["t8"], A["t1"]
        a8.place(4.4, 6.0, 0.35); a1.place(5.9, 6.4, -0.6); a8.set_face("sad"); a1.set_face("smiler_w0" if ts > 0.6 else "big_smile")
        a1.head.rotation_euler = (0, 0, -0.3 * min(1, ts / 0.6))
        frame2(cam, a8, a1, u, d=(4.3, 3.9), ang=(-44, -30))
    elif name == "c16":                                # and by morning, you're one of them.
        look("day"); a8 = A["t8"]; a8.place(10.6, 28.5, -math.pi / 2 + 0.25); a8.set_face("smiler_w1")
        frame(cam, a8, u, d=(3.0, 2.5), ang=(18, 4))
    elif name == "c17":                                # So I smile.
        look("day"); m.place(5.1, -9.5, 0.0); m.set_face("big_smile"); frame(cam, m, u, d=(1.9, 1.65), ang=(6, -6))
    elif name == "c18":                                # When I eat breakfast.
        look("day"); seat_kitchen(A); m.set_face("nervous_grin")
        m.parts["RightArm"].rotation_euler = (-1.35 - 0.35 * abs(math.sin(ts * 5)), 0, 0)
        frame(cam, m, u, d=(2.3, 2.1), ang=(-20, -6), h=(0.6, 0.5))
    elif name == "c19":                                # When I walk to school.
        look("day"); y = -2 - 1.45 * ts; m.place(5.2, y, 0.0); m.walk(t); m.set_face("happy"); lawn_watchers(A, t)
        frame(cam, m, u, d=(3.0, 3.0), ang=(-62, -48))
    elif name in ("c20", "c21"):                       # Mrs. Kemp's dog ... with forty teeth.
        look("day"); D = X["dog"]; D.location = (-10.9, 14.0, 0.3); D.rotation_euler = (0, 0, math.pi / 2)
        bpy.data.objects["DogBody"].location.z = 0.55 + 0.01 * math.sin(t * 3)
        hx = Vector((-10.9 + 1.0, 14.0, 1.15))
        if name == "c20":
            m.place(5.2, 14 - 1.4 * ts, 0.0); m.walk(t); m.set_face("nervous_grin")
            cam_at(cam, L((-4.6, 11.8, 0.85), (-6.4, 13.2, 0.95), u), hx, 32, 1.0)
        else:
            cam_at(cam, L((-8.05, 12.45, 1.15), (-8.45, 12.85, 1.2), u), hx + Vector((-0.55, 0.0, -0.25)), 30)
    elif name == "c22":                                # My cheeks hurt so bad I can't sleep.
        look("night"); m.place(BED.x - 2.0, BED.y + 0.75, 0.0, 1.12); m.root.rotation_euler = (-math.pi / 2, 0, 0)
        m.set_face("sad"); m.pose(la=0.1, ra=-0.1)
        e = eye(m); cam_at(cam, e + Vector(L((0.2, -1.2, 1.2), (0.08, -0.95, 1.0), u)), e - Vector((0, 0.3, 0)), 32, 2)
    elif name == "c23":                                # The only one who gets it is Lily.
        look("day"); ly.place(-5.2, -4.0, 0.25); ly.wave(t); ly.set_face("happy")
        frame(cam, ly, u, d=(2.5, 2.1), ang=(-16, 10))
    elif name in ("c24", "c25"):                       # She sits next to me in class, and her smile is perfect.
        look("day")
        seats = {"main": (1, 1), "lily": (1, 2), "t7": (0, 1), "t9": (2, 2), "t12": (0, 2)}
        for tg, (row, k) in seats.items():
            x, y = CLS.x - 3.0 + row * 2.6 + 0.85, CLS.y - 3.6 + k * 2.0
            A[tg].place(x, y, -math.pi / 2); A[tg].sit(0.5, arms=-1.0); A[tg].set_face("happy")
        A["t6"].place(CLS.x - 6.0, CLS.y + 1.0, -math.pi / 2 + math.pi); A["t6"].set_face("big_smile")
        A["t6"].root.rotation_euler.z = math.pi / 2 * -1 + math.pi
        if name == "c24":
            m.set_face("nervous_grin"); frame2(cam, m, ly, u, d=(4.0, 3.6), ang=(-60, -50), h=(0.3, 0.25))
        else:
            ly.set_face("happy"); frame(cam, ly, u, d=(1.8, 1.55), ang=(12, -4), h=(0.1, 0.05))
    elif name == "c26":                                # Every night we meet in the treehouse with a flashlight
        look("night"); m.place(TRE.x, TRE.y - 2.95, 0.0, 0.6 + 0.9 * u); m.root.rotation_euler.z = math.pi
        s = math.sin(t * 6); m.pose(la=-2.6 + 0.3 * s, ra=-2.6 - 0.3 * s, ll=-0.4 * s, rl=0.4 * s); m.set_face("happy")
        cam_at(cam, L((TRE.x - 5.5, TRE.y - 10.5, 1.6), (TRE.x - 3.8, TRE.y - 10.0, 2.2), u), (TRE.x, TRE.y, 5.6), 28)
    elif name in ("c27", "c28", "c29", "c53", "c54", "c55", "c56", "c57", "c58", "c59", "c60", "c61", "c62"):
        look("night"); fz = 5.125
        if name == "c27":                              # practice in a cracked mirror (we see them in it)
            m.place(TRE.x - 0.15, TRE.y + 0.9, math.pi, fz); ly.place(TRE.x + 0.65, TRE.y + 0.95, math.pi, fz)
            m.set_face("big_smile"); ly.set_face("happy")
            cam_at(cam, L((TRE.x - 2.0, TRE.y - 0.35, fz + 1.65), (TRE.x - 1.85, TRE.y - 0.05, fz + 1.6), u), (TRE.x - 0.4, TRE.y + 1.45, fz + 1.5), 26)
        elif name in ("c28", "c29"):                   # Higher... Eyes too. They check the eyes.
            m.place(TRE.x - 0.45, TRE.y + 0.4, math.pi / 2, fz); ly.place(TRE.x + 0.55, TRE.y + 0.4, -math.pi / 2, fz)
            if name == "c28":
                ly.pose(la=-1.75, ra=-1.75, la_side=0.25, ra_side=-0.25); flap(ly, ts)
                m.set_face("straining" if ts < 1.2 else "big_smile")
                frame2(cam, m, ly, u, d=(2.6, 2.3), ang=(-80, -66))
            else:
                ly.pose(ra=-2.2); flap(ly, ts); m.set_face("happy")
                frame(cam, ly, u, d=(1.7, 1.5), ang=(50, 40))
        else:                                          # the crying night: both sit on the floor
            m.place(TRE.x - 0.5, TRE.y + 0.2, 0.35, fz); ly.place(TRE.x + 0.55, TRE.y + 0.3, -0.35, fz)
            m.sit(fz, arms=-0.6); ly.sit(fz, arms=-0.6); m.set_face("sad"); ly.set_face("happy")
            if name == "c53":
                m.set_face("crying"); frame(cam, m, u, d=(2.4, 2.1), ang=(-20, -6), h=(0.2, 0.1))
            elif name == "c54":
                flap(m, ts, "crying", "sad", 6); frame(cam, m, u, d=(1.65, 1.45), ang=(-6, 6))
            elif name == "c55":
                flap(ly, ts); frame(cam, ly, u, d=(1.7, 1.5), ang=(8, -6))
            elif name == "c56":
                flap(ly, ts); m.set_face("worried"); frame2(cam, ly, m, u, d=(3.0, 2.7), ang=(-8, 10), h=(0.25, 0.2))
            elif name == "c57":
                ly.set_face("smirk" if ts > 0.5 else "talking"); frame(cam, ly, u, d=(1.7, 1.35), ang=(4, -2))
            elif name == "c58":
                m.set_face("worried" if ts < 1.4 else "thinking"); frame(cam, m, u, d=(1.9, 1.6), ang=(16, 2))
            elif name == "c59":
                flap(m, ts, "speechless", "worried", 6); frame(cam, m, u, d=(1.8, 1.55), ang=(-10, 4))
            else:                                      # the hug: her face over his shoulder shows the secret
                m.place(TRE.x - 0.15, TRE.y + 0.15, math.pi / 2 - 0.2, fz); ly.place(TRE.x + 0.6, TRE.y + 0.15, -math.pi / 2 - 0.2, fz)
                m.pose(la=-1.35, ra=-1.35, la_side=-0.65, ra_side=0.65); ly.pose(la=-1.35, ra=-1.35, la_side=-0.65, ra_side=0.65)
                m.set_face("eyes_shut"); ly.set_face("smirk")
                if name == "c61": flap(ly, ts, "talking", "smirk")
                if name == "c62": flap(ly, ts, "talking", "scheming")
                frame(cam, ly, u, d=(2.0, 1.8), ang=(-56, -46) if name == "c60" else (-52, -42), h=(0.55, 0.5))
    elif name in ("c30", "c32", "c33", "c35", "c36"):  # Grandpa in his basement room
        look("dark"); g = BAS + Vector((0, 7.5, 0)); gp.place(g.x, g.y + 1.45, 0.0); gp.sit(0.55, arms=-0.4); gp.set_face("sad")
        if name == "c30": frame(cam, gp, u, d=(3.1, 2.6), ang=(-15, 0), h=(0.25, 0.15))
        elif name == "c32": frame(cam, gp, u, d=(1.85, 1.6), ang=(10, -2))
        elif name == "c33":
            gp.head.rotation_euler = (0.22, 0, 0); frame(cam, gp, u, d=(2.2, 3.5), ang=(-6, 14), h=(0.3, 0.6))
        elif name == "c35":
            m.place(g.x + 1.0, g.y + 0.6, -0.9); m.idle(t); m.set_face("happy"); frame2(cam, gp, m, u, d=(3.2, 2.9), ang=(-12, 6))
        else:
            flap(gp, ts, "speechless", "sad", 6); frame(cam, gp, u, d=(1.7, 1.5), ang=(-6, 4))
    elif name == "c31":                                # He lives in our basement, behind the paint cans.
        look("dark"); cam_at(cam, L((BAS.x + 2.1, BAS.y + 0.1, 1.45), (BAS.x + 0.5, BAS.y + 0.5, 1.3), u), (BAS.x - 0.1, BAS.y + 3.5, 0.95), 30)
    elif name == "c34":                                # I bring him soup every night,
        look("dark"); g = BAS + Vector((0, 7.5, 0)); gp.place(g.x, g.y + 1.45, 0.0); gp.sit(0.55, arms=-0.4); gp.set_face("sad")
        y = g.y - 2.2 + 1.1 * ts; m.place(g.x + 0.3, y, math.pi); m.walk(t, 0.7); m.pose(la=-1.3, ra=-1.3, ll=0.4 * math.sin(t * 7), rl=-0.4 * math.sin(t * 7))
        m.set_face("happy"); bpy.context.view_layer.update()
        X["bowl"].location = (X["hands"]["main"][0].matrix_world.translation + X["hands"]["main"][1].matrix_world.translation) / 2 + Vector((0, 0, 0.05))
        frame(cam, m, u, d=(2.6, 2.4), ang=(-14, 10))
    elif name in ("c37", "c38"):                       # Then the posters went up. Smile Inspection. Saturday. Everyone.
        look("day")
        if name == "c37":
            a5 = A["t5"]; a5.place(5.75, -7.0, math.pi / 2)
            a5.pose(la=-2.5, ra=-2.4); a5.set_face("big_smile")
            cam_at(cam, L((2.6, -9.6, 1.9), (3.0, -8.6, 2.0), u), (6.0, -7.0, 2.05), 30, -1)
        else:
            cam_at(cam, L((4.75, -7.25, 2.4), (5.25, -6.95, 2.4), u), (6.49, -7.0, 2.4), 32)
    elif name in ("c39", "c40", "c41", "c42", "c43", "c44", "c45", "c46", "c47", "c48", "c49", "c50", "c51", "c52"):
        look("dusk"); skip = ("t11", "t5", "t8") if name == "c43" else ()
        square_line(A, t, skip)
        mx = line_x("main")
        if name == "c39":
            cam_at(cam, L((SQ.x + 2, SQ.y - 9.5, 2.8), (SQ.x + 2.6, SQ.y - 12.0, 3.4), u), (SQ.x, SQ.y + 8, 3.6), 28)
        elif name == "c40":
            my.place(SQ.x - 7.0 + 1.1 * ts, LINE_Y - 1.4, math.pi / 2); my.walk(t, 0.8); my.pose(ra=-2.0, la=0.3 * math.sin(t * 10)); my.set_face("big_smile"); lantern_on()
            frame(cam, my, u, d=(3.2, 3.0), ang=(-52, -40))
        elif name == "c41":
            my.place(line_x("t4") - 0.8, LINE_Y - 0.95, math.pi * 0.75); my.pose(ra=-2.35); my.set_face("big_smile"); lantern_on(80)
            frame2(cam, A["t4"], my, u, d=(3.2, 2.9), ang=(22, 12))
        elif name == "c42":
            d11 = A["t11"]; shake = 0.6 < ts < 1.6
            d11.set_face(("nervous_grin" if int(ts * 15) % 2 else "big_smile") if shake else "big_smile")
            d11.head.rotation_euler = (0, 0, 0.05 * math.sin(ts * 40) if shake else 0)
            frame(cam, d11, u, d=(1.85, 1.6), ang=(-8, 6))
        elif name == "c43":
            d11, a5, a8 = A["t11"], A["t5"], A["t8"]; y = LINE_Y + 1.6 * ts
            d11.place(line_x("t11"), y, math.pi); d11.walk(t, 0.7); d11.set_face("worried")
            a5.place(line_x("t11") - 0.9, y, math.pi); a5.walk(t, 0.7); a5.pose(ra=-1.2, la=0.0); a5.set_face("big_smile")
            a8.place(line_x("t11") + 0.9, y, math.pi); a8.walk(t, 0.7); a8.pose(la=-1.2); a8.set_face("big_smile")
            cam_at(cam, L((SQ.x - 7.0, SQ.y + 1.5, 2.2), (SQ.x - 6.0, SQ.y + 2.6, 2.4), u), (line_x("t11"), y + 2, 1.6), 30)
        elif name == "c44":
            m.set_face("side_eye" if ts < 0.7 else "nervous_grin"); frame(cam, m, u, d=(1.9, 1.7), ang=(10, -4))
        elif name == "c45":
            cx = SQ.x - 7 + 8 * u; cam_at(cam, (cx, LINE_Y - 2.6, 2.0), (cx + 1.0, LINE_Y, 1.8), 30, 1)
        elif name in ("c46", "c47", "c48", "c49", "c50", "c51", "c52"):
            my.place(mx, LINE_Y - 2.3, 0.0 + math.pi); my.pose(ra=-2.3); my.set_face("big_smile"); lantern_on(70)
            my.root.rotation_euler.z = math.pi
            if name == "c46":
                m.root.location.z = -60   # POV: we are the hero looking up at him
                frame(cam, my, u, d=(2.4, 1.9), ang=(10, -6), h=(-0.45, -0.5), third=False)
            elif name == "c47":
                m.set_face("nervous_grin" if int(ts * 10) % 2 else "worried"); m.head.rotation_euler = (0, 0, 0.03 * math.sin(ts * 50))
                frame(cam, m, u, d=(1.65, 1.45), ang=(-8, 4))
            elif name == "c48":
                ly.set_face("laughing" if int(ts * 6) % 2 == 0 else "big_smile"); ly.head.rotation_euler = (-0.15, 0, 0)
                frame(cam, ly, u, d=(1.9, 1.7), ang=(12, -2))
            elif name == "c49":
                ly.set_face("happy"); ly.pose(ra_side=0.3 * min(1, ts / 0.4)); m.pose(la_side=-0.3 * min(1, ts / 0.4))
                my.root.location.z = -60; X['lantern_light'].data.energy = 0
                frame2(cam, m, ly, u, d=(2.7, 2.45), ang=(-8, 6), h=(-0.3, -0.35), lens=24)
            elif name == "c50":
                ly.pose(ra_side=0.3); m.pose(la_side=-0.3); flap(ly, ts); ly.head.rotation_euler = (0, 0, -0.2)
                frame(cam, ly, u, d=(2.0, 1.8), ang=(16, 4))
            elif name == "c51":
                my.set_face("big_smile" if ts < 0.6 else "smiler_w1" if ts < 1.1 else "smiler_w2"); m.root.location.z = -60
                frame(cam, my, u, d=(1.9, 1.6), ang=(-6, 6), h=(-0.35, -0.4))
            else:
                my.place(mx + 1.2 * ts, LINE_Y - 2.3, math.pi / 2); my.walk(t, 0.8); my.pose(ra=-2.0); my.set_face("smiler_w2")
                m.set_face("nervous_grin" if ts < 0.8 else "worried"); frame(cam, m, u, d=(2.6, 2.3), ang=(-24, -12))
        if X["lantern"].hide_render is False:
            pass
    elif name == "c63":                                # I ran home and threw clothes in my bag.
        look("night"); m.place(BED.x - 0.6, BED.y + 0.9, math.pi / 2 + 0.3); s = math.sin(ts * 9)
        m.pose(ra=-1.6 - 0.6 * s, la=-0.8); m.set_face("worried"); frame(cam, m, u, d=(2.5, 2.2), ang=(-26, -10))
    elif name == "c64":                                # That's when I noticed the whole street had gone dark.
        look("dark"); m.place(BED.x + 1.6, BED.y + 2.6, math.pi); m.set_face("surprised" if ts > 0.6 else "worried")
        e = eye(m); cam_at(cam, L((BED.x + 1.9, BED.y + 5.6, e.z + 0.2), (BED.x + 1.7, BED.y + 5.0, e.z + 0.1), u), e - Vector((0, 0, 0.35)), 32)
    elif name == "c65":                                # Every window. Every porch.
        look("dark"); cam_at(cam, L((3.0, -9.0, 2.3), (3.0, -2.5, 2.3), u), (-14, L((-4, 2.5), (-4, 2.5), u)[0] + 6 * u, 2.0), 30)
    elif name in ("c66", "c67"):                       # every Smiler on their lawn, facing our house
        look("dark")
        tags = ["t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8", "t9", "t10", "t11", "t12"]
        for k, tg in enumerate(tags):
            x = -9.6 if k % 2 == 0 else 9.4; y = -20 + (k // 2) * 7.5 + (3 if k % 2 else 0)
            if x > 0 and abs(y) < 5: y += 9
            A[tg].place(x, y, math.atan2(15.5 - x, y))
            A[tg].set_face("big_smile")
        my.place(-9.0, 1.5, math.pi / 2); my.set_face("smiler_w0"); my.pose(ra=-2.0); lantern_on(60)
        if name == "c66":
            cam_at(cam, L((9.0, -0.6, 1.9), (10.7, -0.35, 2.35), u), (-4.0, 1.0, 1.6), 30)
        else:
            frame(cam, my, u, d=(2.5, 2.05), ang=(-10, 6))
    elif name == "c68":                                # They just needed someone to show them.
        look("dark"); ly.place(8.4 + 1.3 * ts, 0.2, -math.pi / 2); ly.walk(t, 0.8); ly.set_face("happy")
        frame(cam, ly, u, d=(2.7, 2.4), ang=(-12, 10))
    elif name == "c69":                                # I ran down the stairs.
        look("dark"); k = min(10, int(5 + 5 * u * 1.3)); yy = BAS.y - 3.6 + (10 - (k - 5) * 2) * 0.45 * 0.5
        y = BAS.y - 0.9 - 2.6 * u; z = max(0.0, 0.3 + (y - (BAS.y - 3.6)) / 0.45 * 0.32 + 0.06)
        m.place(BAS.x + 4.2, y, 0.0, z); m.walk(t, 1.5); m.set_face("scared")
        frame(cam, m, u, d=(3.2, 2.8), ang=(-15, 5), h=(-0.5, -0.3))
    elif name == "c70":                                # The paint cans were already moved.
        look("dark"); cam_at(cam, L((BAS.x + 1.6, BAS.y - 1.0, 1.35), (BAS.x + 0.1, BAS.y - 0.4, 1.2), u), (BAS.x - 2.2, BAS.y + 2.3, 0.45), 30)
    elif name == "c71":                                # The basement door was wide open.
        look("dark"); m.place(BAS.x + 0.2, BAS.y + 0.2 + 1.2 * u, math.pi); m.walk(t, 0.5); m.set_face("scared")
        cam_at(cam, L((BAS.x + 0.35, BAS.y - 2.4, 1.75), (BAS.x + 0.2, BAS.y - 1.1, 1.65), u), (BAS.x, BAS.y + 4.5, 1.35), 30)
    elif name in ("c72", "c73", "c74"):                # Hi, Lily. / Hi, Grandpa... / Smile.
        look("dark"); g = BAS + Vector((0, 7.5, 0)); gp.place(g.x, g.y + 1.45, 0.0); gp.sit(0.55, arms=-0.4)
        ly.place(g.x - 0.35, g.y - 0.35, math.pi + 0.1); ly.set_face("happy")
        if name == "c72":
            gp.set_face("scared" if t < 129.5 else ("speechless" if int(ts * 6) % 2 else "scared"))
            frame(cam, gp, u, d=(2.7, 2.3), ang=(36, 26))
        else:
            ly.root.rotation_euler.z = math.pi + 0.1; gp.root.location.z = -60   # POV: we are Grandpa
            if name == "c73":
                flap(ly, ts); frame(cam, ly, u, d=(1.9, 1.6), ang=(-6, 6), h=(-0.15, -0.2))
            else:
                ly.set_face("smiler_eyes"); ly.show_band(190 if ts < 0.15 else 270 if ts < 0.3 else 345)
                frame(cam, ly, u, d=(1.6, 1.25), ang=(-4, -30), h=(-0.3, -0.35), third=False)
    else:
        look("day")

# ------------------------------------------------------------------ main
def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    out = Path(argv[0]); out.mkdir(parents=True, exist_ok=True)
    opt = {argv[i]: argv[i + 1] for i in range(1, len(argv) - 1, 2)}
    scale = float(opt.get("--scale", 0.45)); samples = int(opt.get("--samples", 10))
    if "--list" in opt: frames = [int(x) for x in opt["--list"].split(",")]
    else:
        frames = []
        for rg in opt.get("--frames", f"0-{END - 1}").split(","):
            a, b = (int(x) for x in rg.split("-")); frames += list(range(a, b + 1))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cam = setup((int(1080 * scale) // 2 * 2, int(1920 * scale) // 2 * 2), samples)
    B.build_town(); B.build_kitchen()
    build_bedroom(); build_classroom(); build_treehouse(); build_basement(); build_square()
    X = {"dog": build_dog(), "posters": build_posters()}
    street_props()
    realism_pass()
    coll = bpy.data.collections.new("Cast"); bpy.context.scene.collection.children.link(coll)
    A = {}
    for tag, spec in list(FAM.items()) + list(TOWN.items()) + list(EXTRA.items()):
        A[tag] = Actor(tag, spec, coll)
        A[tag].hip_local = A[tag].parts["LeftLeg"].matrix_world.translation.z - A[tag].root.matrix_world.translation.z
        print("built", tag, flush=True)
    A["t1"].make_band(); A["lily"].make_band(); tophat(A["mayor"])
    hands = {k: (hand_of(A[k], "Left"), hand_of(A[k], "Right")) for k in ("main", "mayor")}
    lant = ph("Lantern_01", (0, 0, 0), 0.0, height=0.42); lant.parent = hands["mayor"][1]; lant.location = (0, 0, -0.3)
    lant.matrix_parent_inverse.identity()
    ll = point("LanternL", (0, 0, 0), 0, (1.0, 0.72, 0.38), 0.05); ll.parent = lant; ll.location = (0, 0, 0.18 / max(lant.scale.x, 1e-3))
    X.update(lantern=lant, lantern_light=ll, hands=hands, bowl=ph("wooden_bowl_01", (0, 0, -80), 0.0, height=0.14))
    def _hide_tree(o, v):
        o.hide_render = v
        for c in o.children_recursive: c.hide_render = v
    class _L:                                           # hide_render that also hides the lantern's meshes
        pass
    sc = bpy.context.scene
    if "--threads" in opt:
        sc.render.threads_mode = "FIXED"; sc.render.threads = int(opt["--threads"])
    for f in frames:
        if "--skip" in opt and (out / f"f{f:04d}.png").exists(): continue
        world(f, A, cam, X)
        _hide_tree(lant, lant.hide_render)
        sc.frame_set(f)
        sc.render.filepath = str(out / f"f{f:04d}.png")
        bpy.ops.render.render(write_still=True)
        print("frame", f, flush=True)

if __name__ == "__main__":
    main()
