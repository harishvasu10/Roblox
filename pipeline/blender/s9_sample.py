"""Short #9 "The Smilers": 20-second sample (Harish 2026-12-20 05:51 IST), rendered in Blender Cycles.
Our locked family (white skin) + townsfolk Smilers in normal skin tones (like Baseplate), real Roblox hair,
approved round-eye faces. Roblox-game suburb (day / night / fog) + family kitchen. Everything is placed per frame
by world(f) (same idea as the three.js pages), faces swap on the key words.
  ~/.roblox-bvenv/bin/python blender/s9_sample.py OUTDIR [--frames a-b] [--scale 0.5] [--samples N] [--list 1,40,90]
"""
import math, random, sys
from pathlib import Path
import bpy, bmesh
from mathutils import Vector
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_render as kr          # noqa: E402
import kit_variants as kv        # noqa: E402
import kit_extras, kit_outfit, rbx_hair  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RF = ROOT / "assets/faces_round"
FPS = 30
END = 590                         # last word ends ~19.55 s; cut to black right after it
rng = random.Random(9)

# ------------------------------------------------------------------ materials
def mat(name, col, rough=0.8, emit=None, noise=None, waves=None, alpha=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    if noise or waves:                       # subtle real-world variation (Roblox Studio materials, not flat plastic)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        dk = tuple(c * (1 - (noise or waves)[1]) for c in col)
        ramp.color_ramp.elements[0].color = (*dk, 1); ramp.color_ramp.elements[1].color = (*col, 1)
        if waves:                            # lap siding / planks: bands along z (or x)
            w = nt.nodes.new("ShaderNodeTexWave"); w.wave_profile = "SAW"
            w.bands_direction = waves[2] if len(waves) > 2 else "Z"
            w.inputs["Scale"].default_value = waves[0]; w.inputs["Distortion"].default_value = 0.0
            nt.links.new(tc.outputs["Object"], w.inputs["Vector"]); nt.links.new(w.outputs["Fac"], ramp.inputs["Fac"])
        else:
            n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = noise[0]
            n.inputs["Detail"].default_value = 6
            nt.links.new(tc.outputs["Object"], n.inputs["Vector"]); nt.links.new(n.outputs["Fac"], ramp.inputs["Fac"])
            ramp.color_ramp.elements[0].position = 0.3; ramp.color_ramp.elements[1].position = 0.7
        nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    if emit:
        b.inputs["Emission Color"].default_value = (*emit[0], 1); b.inputs["Emission Strength"].default_value = emit[1]
    if alpha is not None:
        b.inputs["Alpha"].default_value = alpha
    return m

def obj(name, me, m=None, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    if m: o.data.materials.append(m)
    if parent: o.parent = parent
    return o

def _prim(name, build, loc, rot):
    """Make a primitive mesh with bmesh (no bpy.ops: each op rebuilt the whole depsgraph, O(n^2) on big sets)."""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bm.loops.layers.uv.new("UVMap")
    build(bm); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    return o

def box(name, size, loc, m, rot=(0, 0, 0), bevel=0.0, parent=None):
    def b(bm):
        bmesh.ops.create_cube(bm, size=1, calc_uvs=True); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    o = _prim(name, b, loc, rot)
    if bevel:
        md = o.modifiers.new("b", "BEVEL"); md.width = bevel; md.segments = 2
    o.data.materials.append(m)
    if parent: o.parent = parent
    return o

def cyl(name, r, h, loc, m, rot=(0, 0, 0), verts=24):
    o = _prim(name, lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts, radius1=r,
                                                       radius2=r, depth=h, calc_uvs=True), loc, rot)
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return o

def ball(name, r, loc, m, scale=(1, 1, 1)):
    o = _prim(name, lambda bm: bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=r, calc_uvs=True),
              loc, (0, 0, 0))
    o.scale = scale; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return o

def prism_roof(name, w, d, h, loc, m, over=0.45):
    """Gable roof along y (ridge parallel to y)."""
    hw, hd = w / 2 + over, d / 2 + over
    v = [(-hw, -hd, 0), (hw, -hd, 0), (0, -hd, h), (-hw, hd, 0), (hw, hd, 0), (0, hd, h)]
    f = [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f)
    o = obj(name, me, m, loc)
    s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = 0.18
    return o

# ------------------------------------------------------------------ scene, lights, world
NIGHT_OBJS, WINDOWS, LAMPS, FOG = [], [], [], []

def setup(res, samples):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
    sc.cycles.samples = samples; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.04
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2
    sc.cycles.transmission_bounces = 2; sc.cycles.transparent_max_bounces = 32; sc.cycles.caustics_reflective = False
    sc.cycles.caustics_refractive = False
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.fps = FPS
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
    sc.render.image_settings.file_format = "PNG"
    w = bpy.data.worlds.new("S9World"); sc.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes["Background"]
    tcw = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    sky = nt.nodes.new("ShaderNodeValToRGB")            # bright Roblox-game sky: pale horizon -> clear blue
    sky.color_ramp.elements[0].position = 0.0; sky.color_ramp.elements[0].color = (0.78, 0.88, 1.0, 1)
    sky.color_ramp.elements[1].position = 0.45; sky.color_ramp.elements[1].color = (0.30, 0.56, 0.95, 1)
    nt.links.new(tcw.outputs["Generated"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], sky.inputs["Fac"])
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.name = "NightMix"
    nt.links.new(sky.outputs["Color"], mix.inputs[6])
    mix.inputs[7].default_value = (0.012, 0.02, 0.05, 1)
    nt.links.new(mix.outputs[2], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 1.0
    def sun(name, rot, e, col=(1, 1, 1)):
        l = bpy.data.lights.new(name, "SUN"); l.energy = e; l.angle = math.radians(3); l.color = col
        o = bpy.data.objects.new(name, l); o.rotation_euler = [math.radians(a) for a in rot]
        sc.collection.objects.link(o); return o
    sun("Sun", (48, 0, 30), 4.2, (1, 0.97, 0.92))
    sun("Moon", (40, 0, -40), 0.0, (0.55, 0.65, 1.0))
    cam = bpy.data.cameras.new("Cam"); cam.lens = 32; cam.sensor_fit = "VERTICAL"; cam.sensor_height = 36
    cam.clip_start = 0.05; cam.clip_end = 600
    co = bpy.data.objects.new("Cam", cam); sc.collection.objects.link(co); sc.camera = co
    return co

def look(mode):
    """day | night | fog: world, sun, moon, street lamps, lit windows, fog cards."""
    sc = bpy.context.scene; nt = sc.world.node_tree
    sunl, moon = bpy.data.objects["Sun"].data, bpy.data.objects["Moon"].data
    mix = nt.nodes["NightMix"]; bg = nt.nodes["Background"]
    if mode == "day":
        mix.inputs[0].default_value = 0.0; bg.inputs["Strength"].default_value = 1.0; sunl.energy = 5.0; moon.energy = 0
    elif mode == "night":
        mix.inputs[0].default_value = 1.0; bg.inputs["Strength"].default_value = 1.0; sunl.energy = 0; moon.energy = 0.8
    else:                                   # fog morning: soft grey light
        mix.inputs[0].default_value = 0.65; mix.inputs[7].default_value = (0.55, 0.58, 0.62, 1)
        bg.inputs["Strength"].default_value = 1.0; sunl.energy = 0.9; moon.energy = 0
    if mode != "fog":
        mix.inputs[7].default_value = (0.012, 0.02, 0.05, 1)
    for l in LAMPS: l.data.energy = 900 if mode == "night" else 0
    for m in WINDOWS: m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.2 if mode == "night" else 0.0
    for o in FOG: o.hide_render = mode != "fog"

# ------------------------------------------------------------------ town (Roblox-game suburb)
HOUSE_COLS = [(0.62, 0.78, 0.90), (0.95, 0.88, 0.62), (0.94, 0.94, 0.90), (0.72, 0.84, 0.66), (0.93, 0.70, 0.62),
              (0.80, 0.74, 0.90), (0.98, 0.80, 0.55), (0.70, 0.80, 0.86)]
ROOF_COLS = [(0.20, 0.22, 0.27), (0.45, 0.20, 0.16), (0.28, 0.30, 0.34), (0.35, 0.25, 0.20)]

def house(i, x, y, face):
    """Bloxburg-style house: painted lap siding, gable roof, white trim, door, porch, windows (lit at night)."""
    col = HOUSE_COLS[i % len(HOUSE_COLS)]
    side = mat(f"siding{i}", col, 0.7, waves=(4.2, 0.10))
    trim = mat(f"trim{i}", (0.96, 0.96, 0.95), 0.5)
    roof = mat(f"roof{i}", ROOF_COLS[i % len(ROOF_COLS)], 0.85, waves=(9.0, 0.25))
    win = mat(f"win{i}", (0.30, 0.42, 0.52), 0.08, emit=((1.0, 0.78, 0.45), 0.0)); WINDOWS.append(win)
    door = mat(f"door{i}", [(0.45, 0.16, 0.14), (0.16, 0.24, 0.40), (0.30, 0.22, 0.15)][i % 3], 0.6)
    W, D, H = 9.0, 8.0, 4.4
    root = bpy.data.objects.new(f"House{i}", None); bpy.context.scene.collection.objects.link(root)
    root.location = (x, y, 0); root.rotation_euler = (0, 0, face)
    for o in (box(f"Walls{i}", (D, W, H), (0, 0, H / 2), side),
              box(f"Found{i}", (D + 0.3, W + 0.3, 0.35), (0, 0, 0.17), mat(f"found{i}", (0.55, 0.55, 0.56), 0.9, noise=(8, 0.2)))):
        o.parent = root
    r = prism_roof(f"Roof{i}", D, W, 2.6, (0, 0, H), roof); r.parent = root
    # front = local -x (faces the road)
    fx = -D / 2
    for o in (box(f"Door{i}", (0.12, 1.4, 2.6), (fx - 0.04, 0, 1.65), door), box(f"DoorTrim{i}", (0.08, 1.7, 2.85), (fx - 0.01, 0, 1.6), trim),
              box(f"Porch{i}", (1.6, 3.4, 0.3), (fx - 0.8, 0, 0.15), trim), box(f"Step{i}", (0.6, 2.0, 0.15), (fx - 1.9, 0, 0.07), trim)):
        o.parent = root
    for wy in (-2.9, 2.9):
        for o in (box(f"Win{i}_{wy}", (0.1, 1.7, 1.5), (fx - 0.05, wy, 2.4), win), box(f"WinTrim{i}_{wy}", (0.06, 2.0, 1.8), (fx - 0.02, wy, 2.4), trim),
                  box(f"Sill{i}_{wy}", (0.3, 2.1, 0.12), (fx - 0.12, wy, 1.55), trim), box(f"Mull{i}_{wy}", (0.12, 0.08, 1.5), (fx - 0.1, wy, 2.4), trim)):
            o.parent = root
    for wy in (-1.4, 1.4):               # side windows
        for sx in (-1, 1):
            o = box(f"SWin{i}_{wy}_{sx}", (1.2, 0.1, 1.3), (wy, sx * (W / 2 + 0.05), 2.4), win); o.parent = root
    ch = box(f"Chimney{i}", (0.9, 0.9, 2.4), (1.6, 2.6, H + 1.6), mat(f"brick{i}", (0.55, 0.25, 0.2), 0.9, noise=(14, 0.3))); ch.parent = root
    return root

def tree(name, x, y, s=1.0):
    trunk = mat("trunk", (0.36, 0.24, 0.15), 0.9, noise=(10, 0.3)) if "trunk" not in bpy.data.materials else bpy.data.materials["trunk"]
    leaf = mat("leaf", (0.22, 0.52, 0.20), 0.85, noise=(3, 0.35)) if "leaf" not in bpy.data.materials else bpy.data.materials["leaf"]
    cyl(name + "T", 0.28 * s, 3.2 * s, (x, y, 1.6 * s), trunk)
    ball(name + "A", 1.7 * s, (x, y, 3.9 * s), leaf)
    ball(name + "B", 1.2 * s, (x + 0.9 * s, y + 0.4 * s, 4.6 * s), leaf)
    ball(name + "C", 1.1 * s, (x - 0.7 * s, y - 0.5 * s, 4.8 * s), leaf)

def streetlamp(name, x, y, side):
    pole = mat("pole", (0.15, 0.16, 0.18), 0.4) if "pole" not in bpy.data.materials else bpy.data.materials["pole"]
    bulbm = mat("bulb", (1, 0.9, 0.7), 0.3, emit=((1.0, 0.82, 0.55), 0.0)); WINDOWS.append(bulbm)
    cyl(name + "P", 0.09, 5.2, (x, y, 2.6), pole)
    box(name + "A", (1.3, 0.14, 0.14), (x - side * 0.6, y, 5.15), pole)
    box(name + "H", (0.6, 0.35, 0.18), (x - side * 1.2, y, 5.05), bulbm)
    l = bpy.data.lights.new(name + "L", "SPOT"); l.energy = 0; l.color = (1.0, 0.80, 0.55); l.spot_size = math.radians(95)
    l.spot_blend = 0.6; l.shadow_soft_size = 0.3
    o = bpy.data.objects.new(name + "L", l); bpy.context.scene.collection.objects.link(o)
    o.location = (x - side * 1.2, y, 4.9); LAMPS.append(o)

def picket(name, x0, x1, y, rot=0.0):
    wm = bpy.data.materials.get("picket") or mat("picket", (0.96, 0.96, 0.94), 0.6)
    n = int(abs(x1 - x0) / 0.45)
    for k in range(n + 1):
        t = x0 + (x1 - x0) * k / max(n, 1)
        p = (t, y, 0.55) if rot == 0 else (y, t, 0.55)
        box(f"{name}{k}", (0.12, 0.12, 1.1), p, wm)
    mid = (x0 + x1) / 2
    for z in (0.35, 0.8):
        if rot == 0: box(f"{name}r{z}", (abs(x1 - x0), 0.06, 0.1), (mid, y + 0.08, z), wm)
        else: box(f"{name}r{z}", (0.06, abs(x1 - x0), 0.1), (y + 0.08, mid, z), wm)

def build_town():
    grass = mat("grass", (0.30, 0.62, 0.22), 0.95, noise=(1.5, 0.22))
    asph = mat("asphalt", (0.17, 0.17, 0.19), 0.9, noise=(25, 0.35))
    walk = mat("sidewalk", (0.76, 0.75, 0.72), 0.85, waves=(0.9, 0.07, "Y"))
    curb = mat("curb", (0.82, 0.82, 0.80), 0.8)
    yellow = mat("lineY", (0.95, 0.78, 0.15), 0.6)
    whitel = mat("lineW", (0.93, 0.93, 0.92), 0.6)
    box("Ground", (400, 400, 0.2), (0, 0, -0.1), grass)
    box("Road", (8.0, 260, 0.06), (0, 40, 0.03), asph)
    for sx in (-1, 1):
        box(f"Walk{sx}", (2.4, 260, 0.16), (sx * 5.2, 40, 0.08), walk)
        box(f"Curb{sx}", (0.25, 260, 0.2), (sx * 4.05, 40, 0.1), curb)
        box(f"Edge{sx}", (0.14, 260, 0.02), (sx * 3.65, 40, 0.07), whitel)
    for k in range(-8, 30):
        box(f"Dash{k}", (0.16, 1.8, 0.02), (0, k * 4.5, 0.07), yellow)
    ys = [-56, -42, -28, -14, 0, 14, 28, 42, 56, 70, 84]
    i = 0
    for y in ys:
        for sx in (-1, 1):
            house(i, sx * 15.5, y, 0 if sx > 0 else math.pi)
            dw = box(f"Drive{i}", (8.2, 3.0, 0.08), (sx * 9.4, y - 3.6, 0.05), walk)
            box(f"Path{i}", (4.6, 1.4, 0.09), (sx * 8.6, y, 0.05), walk)
            if i % 3 != 1:
                tree(f"Tree{i}", sx * 9.2, y + 4.6, 0.9 + 0.2 * rng.random())
            if i % 2 == 0:
                mb = bpy.data.materials.get("mailbox") or mat("mailbox", (0.15, 0.25, 0.55), 0.5)
                box(f"MailP{i}", (0.12, 0.12, 1.1), (sx * 6.9, y + 1.6, 0.55), bpy.data.materials.get("pole") or mat("pole", (0.15, 0.16, 0.18), 0.4))
                box(f"MailB{i}", (0.5, 0.3, 0.32), (sx * 6.9, y + 1.6, 1.2), mb, bevel=0.05)
            i += 1
        if (y // 14) % 2 == 0:
            for sx in (-1, 1):
                streetlamp(f"Lamp{y}_{sx}", sx * 6.7, y + 7, sx)
    for sx in (-1, 1):                    # picket fences between front lawns
        for y in ys:
            picket(f"Fence{y}_{sx}", sx * 7.2, sx * 11.0, y + 7)
    # far hills + fog cards
    hill = mat("hill", (0.26, 0.50, 0.22), 0.95, noise=(0.4, 0.2))
    for k, (x, y, r) in enumerate([(-60, 170, 40), (20, 190, 55), (90, 160, 45)]):
        ball(f"Hill{k}", r, (x, y, -r * 0.55), hill, (1.4, 1.0, 0.6))
    fogm = bpy.data.materials.new("fog"); fogm.use_nodes = True
    nt = fogm.node_tree; out = nt.nodes["Material Output"]
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0.80, 0.82, 0.85, 1); em.inputs["Strength"].default_value = 0.9
    mx = nt.nodes.new("ShaderNodeMixShader"); ns = nt.nodes.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 0.6
    ns.inputs["Detail"].default_value = 3; tc = nt.nodes.new("ShaderNodeTexCoord")
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 0.02; mr.inputs["To Max"].default_value = 0.11
    nt.links.new(tc.outputs["Object"], ns.inputs["Vector"]); nt.links.new(ns.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], mx.inputs["Fac"]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    for k in range(16):                    # many thin cards = smooth depth fog (few thick ones banded on the road)
        o = box(f"Fog{k}", (80, 0.02, 60), (0, 12 + k * 2.0, 29.0), fogm); o.hide_render = True; FOG.append(o)

# ------------------------------------------------------------------ kitchen (family breakfast)
KX = 300.0
def build_kitchen():
    floor = mat("kfloor", (0.62, 0.45, 0.30), 0.5, waves=(1.6, 0.25, "X"))
    wall = mat("kwall", (0.95, 0.90, 0.80), 0.85, noise=(6, 0.05))
    tile = mat("ktile", (0.88, 0.92, 0.95), 0.3, waves=(3.0, 0.12))
    wood = mat("ktable", (0.52, 0.34, 0.20), 0.45, waves=(6.0, 0.2, "X"))
    white = mat("kwhite", (0.95, 0.95, 0.94), 0.35)
    steel = mat("ksteel", (0.75, 0.77, 0.80), 0.25)
    box("KFloor", (14, 12, 0.1), (KX, 0, -0.05), floor)
    box("KCeil", (14, 12, 0.1), (KX, 0, 5.0), white)
    # back wall with a window opening (x -1.6..1.6, z 1.6..3.8)
    for nm, sz, lc in (("KWallL", (5.4, 0.3, 5.0), (KX - 4.3, 4.0, 2.5)), ("KWallR", (5.4, 0.3, 5.0), (KX + 4.3, 4.0, 2.5)),
                       ("KWallB", (3.2, 0.3, 1.6), (KX, 4.0, 0.8)), ("KWallT", (3.2, 0.3, 1.2), (KX, 4.0, 4.4))):
        box(nm, sz, lc, wall)
    box("KWinFrameB", (3.4, 0.4, 0.14), (KX, 3.9, 1.62), white); box("KWinFrameT", (3.4, 0.4, 0.14), (KX, 3.9, 3.8), white)
    box("KWinMull", (0.1, 0.12, 2.2), (KX, 4.0, 2.7), white)
    box("KWallSideL", (0.3, 12, 5.0), (KX - 7, 0, 2.5), wall); box("KWallSideR", (0.3, 12, 5.0), (KX + 7, 0, 2.5), wall)
    out = mat("kout", (0.45, 0.70, 0.95), 1.0, emit=((0.60, 0.80, 1.0), 0.6))
    box("KOutside", (30, 0.1, 20), (KX, 14, 5), out)
    box("KOutGrass", (30, 10, 0.1), (KX, 9, 0.4), mat("koutg", (0.32, 0.62, 0.24), 1.0, emit=((0.32, 0.62, 0.24), 0.8)))
    tree("KTree", KX + 3.5, 10, 1.0)
    # counter + cabinets along the back wall, fridge on the left
    box("KCounter", (3.6, 1.2, 1.4), (KX - 4.6, 3.2, 0.7), white, bevel=0.03)
    box("KCounterTop", (3.8, 1.3, 0.12), (KX - 4.6, 3.2, 1.45), mat("kstone", (0.25, 0.26, 0.28), 0.3, noise=(12, 0.3)))
    box("KBacksplash", (3.8, 0.05, 1.2), (KX - 4.6, 3.83, 2.1), tile)
    box("KCab", (3.6, 0.7, 1.2), (KX - 4.6, 3.5, 3.6), white, bevel=0.03)
    box("KFridge", (1.5, 1.2, 3.6), (KX + 5.2, 3.2, 1.8), steel, bevel=0.06)
    box("KFridgeH", (0.06, 0.06, 1.0), (KX + 4.6, 2.58, 2.3), white)
    box("KCounter2", (2.4, 1.2, 1.4), (KX + 3.0, 3.2, 0.7), white, bevel=0.03)
    box("KCounterTop2", (2.6, 1.3, 0.12), (KX + 3.0, 3.2, 1.45), bpy.data.materials["kstone"])
    # table + chairs + breakfast
    box("KTable", (4.6, 2.2, 0.14), (KX, 0.4, 1.12), wood, bevel=0.03)
    for dx in (-2.0, 2.0):
        for dy in (-0.7, 1.5):
            box(f"KLeg{dx}{dy}", (0.14, 0.14, 1.05), (KX + dx, dy, 0.52), wood)
    for k, (cx, cy) in enumerate([(-0.95, 1.45), (0.95, 1.45), (-2.85, 0.35), (2.85, 0.35)]):
        box(f"KSeat{k}", (0.95, 0.95, 0.12), (KX + cx, cy + (0.15 if k < 2 else 0), 0.55), wood)
        for lx in (-0.4, 0.4):
            for ly in (-0.4, 0.4):
                box(f"KCL{k}{lx}{ly}", (0.08, 0.08, 0.5), (KX + cx + lx, cy + ly + (0.15 if k < 2 else 0), 0.25), wood)
        if k < 2:
            box(f"KBack{k}", (0.95, 0.1, 1.2), (KX + cx, cy + 0.6, 1.15), wood)
        else:
            box(f"KBack{k}", (0.1, 0.95, 1.2), (KX + cx + (-0.5 if k == 2 else 0.5), cy, 1.15), wood)
    plate = mat("kplate", (0.97, 0.97, 0.96), 0.25)
    for k, (px, py) in enumerate([(-0.95, 1.0), (0.95, 1.0), (-1.9, 0.35), (1.9, 0.35)]):
        cyl(f"KPlate{k}", 0.34, 0.04, (KX + px, py, 1.21), plate, verts=32)
        cyl(f"KEgg{k}", 0.12, 0.03, (KX + px, py, 1.245), mat(f"kyolk{k}", (0.98, 0.72, 0.12), 0.3))
        cyl(f"KCup{k}", 0.1, 0.24, (KX + px + 0.38, py - 0.2, 1.31), mat(f"kcup{k}", [(0.85, 0.3, 0.3), (0.3, 0.5, 0.8), (0.95, 0.85, 0.3), (0.4, 0.7, 0.4)][k], 0.3))
    box("KCereal", (0.45, 0.18, 0.65), (KX + 0.0, 0.6, 1.52), mat("kcereal", (0.95, 0.55, 0.12), 0.6))
    box("KJug", (0.22, 0.22, 0.5), (KX - 0.4, 0.3, 1.44), mat("kmilk", (0.96, 0.96, 0.97), 0.3), bevel=0.04)
    l = bpy.data.lights.new("KLight", "AREA"); l.energy = 220; l.size = 4; l.color = (1, 0.95, 0.88)
    o = bpy.data.objects.new("KLight", l); bpy.context.scene.collection.objects.link(o); o.location = (KX, 0, 4.8)
    l2 = bpy.data.lights.new("KWin", "AREA"); l2.energy = 90; l2.size = 3; l2.color = (0.9, 0.95, 1.0)
    o2 = bpy.data.objects.new("KWin", l2); bpy.context.scene.collection.objects.link(o2); o2.location = (KX, 3.6, 2.7)
    o2.rotation_euler = (math.radians(90), 0, 0)
    l3 = bpy.data.lights.new("KFill", "AREA"); l3.energy = 160; l3.size = 6
    o3 = bpy.data.objects.new("KFill", l3); bpy.context.scene.collection.objects.link(o3); o3.location = (KX, -6, 3.2)
    o3.rotation_euler = (math.radians(-80), 0, 0)

# ------------------------------------------------------------------ cast
WSKIN = kv.WSKIN
LIGHT, DEF, TAN, BROWN, DARK = (0.98, 0.84, 0.70), (0.96, 0.78, 0.60), (0.80, 0.58, 0.42), (0.55, 0.36, 0.24), (0.36, 0.23, 0.15)

def reskin(v, skin):
    if isinstance(v, dict): return {k: reskin(x, skin) for k, x in v.items()}
    if isinstance(v, list): return [reskin(x, skin) for x in v]
    if isinstance(v, tuple):
        if len(v) == 3 and all(isinstance(c, float) for c in v) and v == WSKIN: return skin
        return tuple(reskin(x, skin) for x in v)
    return v

def _v(lst, tag):
    return dict(next(s for t, _, s in lst if t == tag))

def town(tag, base, skin, hair, tex, scale=None):
    s = reskin(base, skin); s.update(skin=skin, rbx_hair=hair, rbx_tex=tex)
    if scale: s["scale"] = scale
    return s

FAMILY = {
    "main": dict(kv.MAIN_CHARACTER, rbx_tex="gold_rich"),
    "sis": dict(kv.SISTER_CHARACTER), "mom": dict(kv.MOM_CHARACTER), "dad": dict(kv.DAD_CHARACTER),
}
TOWN = {   # townsfolk Smilers: normal Roblox skin tones, their own catalog hair (never the family's hair)
    "t1": town("t1", _v(kv.DAD5_V3, "d2"), TAN, 83013207, "black"),          # Mr. Smiler (the hungry one)
    "t2": town("t2", _v(kv.MOM5_V3, "m1"), BROWN, 74891131, "black"),
    "t3": town("t3", _v(kv.DAD5_V3, "d5"), LIGHT, 188003563, "brown"),
    "t4": town("t4", _v(kv.MOM5_V3, "m4"), DEF, 175136000, "ginger"),
    "t5": town("t5", _v(kv.DAD5, "d2"), DARK, 65941324, "black"),
    "t6": town("t6", _v(kv.MOM5_V3, "m5"), TAN, 62678172, "brown"),
    "t7": town("t7", _v(kv.SISTER5, "g2"), DEF, 212971294, "brown"),
    "t8": town("t8", _v(kv.DAD5_V3, "d3"), BROWN, 13655562, "black"),
    "t9": town("t9", _v(kv.SISTER5, "g4"), DARK, 280658331, "black"),
    "t10": town("t10", _v(kv.MOM5, "m3"), LIGHT, 63688835, "blonde"),
    "t11": town("t11", _v(kv.DAD5, "d5"), DEF, 188003563, "black"),
    "t12": town("t12", _v(kv.SISTER5, "g5"), TAN, 376526888, "ginger"),
}

class Actor:
    def __init__(self, tag, spec, coll):
        s = dict(kr.BASE); s.update(spec); s.pop("_yaw", None)
        root = kr.c6.build(tag, dict(s), coll)
        kit_extras.apply(tag, {k: v for k, v in s.items() if v is not None}, root, coll)
        if s.get("pattern"): kit_outfit.apply(tag, s, root, coll)
        if s.get("wear") or s.get("bib"): kit_outfit.apply3(tag, s, root, coll)
        if s.get("patterns") or s.get("paint"): kit_outfit.apply2(tag, s, root, coll)
        if s.get("fabricpat"): kit_outfit.fabric_patterns(tag, s)
        if s.get("fabric"): kit_outfit.fabric(tag, root)
        head = kr.c3.child(root, "Head")
        if s.get("classic_head", True): rbx_hair.classic_head(head)
        if s.get("rbx_hair"): rbx_hair.attach(head, s["rbx_hair"], coll, s.get("rbx_tex"))
        self.tag, self.root, self.head = tag, root, head
        self.parts = {p: kr.c3.child(root, p) for p in ("Torso", "LeftArm", "RightArm", "LeftLeg", "RightLeg")}
        self.face_obj = next(c for c in head.children if c.name.split(".")[0] == "Face")
        self.face_mat = self._face_material()
        self.face = None; self.set_face("happy")
        self.hip = self.parts["LeftLeg"].matrix_world.translation.z
        self.band = {}
        root.location = (0, 0, -50)

    def _face_material(self):
        src = self.face_obj.active_material
        m = src.copy(); m.name = f"Face_{self.tag}"
        nt = m.node_tree
        tex = next(n for n in nt.nodes if n.type == "TEX_IMAGE"); tex.extension = "CLIP"
        for n in [n for n in nt.nodes if n.type == "MAPPING"]:
            nt.nodes.remove(n)
        uv = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(uv.outputs["UV"], tex.inputs["Vector"])
        for slot in self.face_obj.material_slots: slot.material = m
        self.tex = tex
        return m

    def set_face(self, key):
        if key == self.face: return
        self.tex.image = bpy.data.images.load(str(RF / f"{key}.png"), check_existing=True); self.face = key

    def make_band(self, spans=(150, 190, 230, 270, 310, 345)):
        """Smiler mouth that wraps around the head past the ears: strips of the cylinder at mouth height."""
        bm = bpy.data.materials.new(f"Band_{self.tag}"); bm.use_nodes = True
        nt = bm.node_tree; b = nt.nodes["Principled BSDF"]
        tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(str(RF / "smiler_band.png"), check_existing=True)
        tex.extension = "CLIP"
        nt.links.new(tex.outputs["Color"], b.inputs["Base Color"]); nt.links.new(tex.outputs["Alpha"], b.inputs["Alpha"])
        b.inputs["Roughness"].default_value = 0.6
        S = rbx_hair.S
        fz = self.face_obj.location.z
        zc = fz - 0.09 * self.face_obj.scale.y          # mouth line (decal y ~ 0.66 of the face)
        r0 = rbx_hair._profile_r((zc - rbx_hair.HEAD_CENTRE) / S) * S + 0.02
        for sp in spans:
            n, hgt = 48, (0.20 + 0.10 * (sp - 150) / 200) * self.face_obj.scale.y
            verts, faces, uvs = [], [], []
            for i in range(n + 1):
                a = math.radians(-sp / 2 + sp * i / n) - math.pi / 2      # front of the head = -Y
                for j, dz in enumerate((-hgt / 2, hgt / 2)):
                    verts.append((r0 * math.cos(a), r0 * math.sin(a), zc + dz)); uvs.append((i / n, j))
            for i in range(n):
                faces.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
            me = bpy.data.meshes.new(f"Band{self.tag}{sp}"); me.from_pydata(verts, [], faces)
            uvl = me.uv_layers.new()
            for p in me.polygons:
                for li in p.loop_indices: uvl.data[li].uv = uvs[me.loops[li].vertex_index]
            o = bpy.data.objects.new(f"Band{self.tag}{sp}", me); bpy.context.scene.collection.objects.link(o)
            o.data.materials.append(bm); o.parent = self.head; o.hide_render = True
            for p in me.polygons: p.use_smooth = True
            self.band[sp] = o

    def show_band(self, sp):
        for k, o in self.band.items(): o.hide_render = k != sp

    def place(self, x, y, face_dir=0.0, z=0.0):
        self.root.location = (x, y, z); self.root.rotation_euler = (0, 0, face_dir)

    def pose(self, la=0.0, ra=0.0, ll=0.0, rl=0.0, head=0.0, ra_side=0.0, la_side=0.0, tilt=0.0):
        P = self.parts
        P["LeftArm"].rotation_euler = (la, la_side, 0); P["RightArm"].rotation_euler = (ra, ra_side, 0)
        P["LeftLeg"].rotation_euler = (ll, 0, 0); P["RightLeg"].rotation_euler = (rl, 0, 0)
        self.head.rotation_euler = (tilt, 0, head)

    def walk(self, t, speed=1.0, head=0.0):
        s = 0.62 * math.sin(t * 2 * math.pi * 1.6 * speed)
        self.pose(la=-s * 0.85, ra=s * 0.85, ll=s, rl=-s, head=head)

    def idle(self, t, head=0.0):
        b = 0.03 * math.sin(t * 1.7 + hash(self.tag) % 7)
        self.pose(la=b, ra=-b, head=head)

    def wave(self, t, head=0.0):
        self.pose(la=0.03, ra=0.0, ra_side=2.55 + 0.32 * math.sin(t * 9), head=head)

    def sit(self, seat_top, arms=-1.1):
        legw = 0.30 * (self.parts["LeftLeg"].matrix_world.to_scale().x)
        self.root.location.z = seat_top + 0.16 * self.root.matrix_world.to_scale().x + 0.02 - self.hip_local
        self.pose(la=arms, ra=arms, ll=-math.pi / 2, rl=-math.pi / 2)

# ------------------------------------------------------------------ camera
def cam_at(cam, pos, target, lens=32):
    cam.location = Vector(pos); cam.data.lens = lens
    cam.rotation_euler = (Vector(target) - cam.location).to_track_quat("-Z", "Y").to_euler()

def lerp(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))

# ------------------------------------------------------------------ the film: shot list (frames at 30 fps)
# voice v2 word times (s): world 0.35, smiles 1.52, day 2.56, night 3.40, happy 4.74, Smilers 5.70, watching 6.46,
# fog 8.92, world 10.03, us 11.53, clothes 12.36, faces 13.33, hungry 14.63, going 16.29, ear 17.36, past 18.31, ears 18.79
SHOTS = [("s1", 0, 66), ("s2", 66, 93), ("s3", 93, 120), ("s4", 120, 156), ("s5", 156, 216), ("s6", 216, 277),
         ("s7", 277, 321), ("s8", 321, 360), ("s9", 360, 423), ("s10", 423, 505), ("s11", 505, 535), ("s12", 535, END)]
SIDE = [(-5.2, -17.0), (5.0, -15.5), (-2.0, -12.0), (5.4, -9.0), (-5.0, -6.5), (2.2, -3.0), (-5.3, 0.5), (5.2, 3.0),
        (-1.5, 6.0), (5.0, 9.5), (-5.2, 12.0), (1.0, 15.0)]
LAWN = [("t2", -10.2, -14.5), ("t3", 10.8, -13.0), ("t4", -9.6, 1.5), ("t5", 9.4, 15.0), ("t6", -10.4, 14.0),
        ("t8", 10.6, 28.5), ("t10", -9.8, 28.0), ("t11", -10.6, 42.0), ("t7", 8.2, -27.0), ("t9", -8.6, -27.5),
        ("t12", 9.0, 42.5), ("t1", 10.2, 1.0)]

def world(f, A, cam):
    t = f / FPS
    shot = next(s for s in SHOTS if s[1] <= f < s[2]) if f < END else ("black", END, END + 10)
    name, a, b = shot; u = (f - a) / max(b - a, 1); ts = (f - a) / FPS
    for ac in A.values():                                    # everyone off stage unless placed below
        ac.root.location = (0, 0, -60); ac.pose(); ac.show_band(None) if ac.band else None
    look("night" if name == "s3" else "fog" if name == "s6" else "day")
    bpy.data.objects["BlackCard"].hide_render = name != "black"
    face_cam = lambda ac: None
    if name == "s1":                                          # hero walks to camera; neighbours smile and wave
        m = A["main"]; y = 9.0 - 1.45 * ts
        m.place(5.2, y, 0.0); m.walk(t); m.set_face("happy")
        for k, (tg, x, yy) in enumerate(LAWN[:6]):
            ac = A[tg]; ac.place(x, yy, math.atan2(x - 5.2, -(yy - (y - 6))) if False else (math.pi / 2 if x < 0 else -math.pi / 2) + (-0.5 if x < 0 else 0.5))
            (ac.wave if k % 2 == 0 else ac.idle)(t); ac.set_face("big_smile" if k % 2 else "happy")
        cam_at(cam, (5.15, y - 2.9, 1.45), (5.2, y, 1.2), 30)
    elif name in ("s2", "s3", "s7"):
        for k, (tg, x, yy) in enumerate(LAWN):
            ac = A[tg]
            if name == "s7":                                  # took over the world: all of them on the road and lawns, facing us
                gx = [-2.4, 2.2, -0.4, 1.0, -3.0, 3.2, -1.6, 0.4, 2.6, -2.2, 1.6, -0.8][k]
                gy = [-6, -4, -2, 0, 2, 4, 6, 8, 10, -9, -11, 12][k] + 2
                ac.place(gx, gy, 0.15 * math.sin(k)); ac.idle(t); ac.set_face("big_smile")
            elif name == "s2":
                sx, sy = SIDE[k]
                if k % 3 == 1:                                # strolling along the sidewalk, smiling
                    d = 1 if k % 2 else -1
                    ac.place(sx, sy - 1.1 * ts * d, 0.0 if d > 0 else math.pi); ac.walk(t + k * 0.3)
                else:
                    ac.place(sx, sy, (0.45 if sx < 0 else -0.45) if abs(sx) > 3.5 else 0.0)
                    (ac.wave if k % 3 == 0 else ac.idle)(t)
                ac.set_face("happy" if k % 2 else "big_smile")
            else:                                             # night: they stand on the lawns, smiling at the street
                sx, sy = SIDE[k]; ac.place(sx, sy, 0.0); ac.pose(); ac.set_face("big_smile")
        if name == "s2":                                      # Baseplate framing: one neighbour centred, mid shot, street behind
            A["t3"].place(5.0, -21.0, -0.2); A["t3"].wave(t); A["t3"].set_face("big_smile")
            cam_at(cam, lerp((4.75, -24.1, 1.45), (4.8, -23.7, 1.45), u), (5.0, -21.0, 1.25), 30)
        elif name == "s3":                                    # night: one of them under the street lamp, still smiling
            A["t2"].place(-5.3, -21.4, 0.0); A["t2"].pose(); A["t2"].set_face("big_smile")
            cam_at(cam, lerp((-5.05, -24.4, 1.4), (-5.1, -24.0, 1.42), u), (-5.3, -21.4, 1.25), 30)
        if name == "s7":
            cam_at(cam, lerp((-16, -26, 15), (-13.5, -22, 13), u), (0, 4, 0.8), 30)

    elif name == "s4":                                         # breakfast: everyone smiles, he forces it
        seats = {"mom": (-0.95, 1.6, 0.0), "main": (0.95, 1.6, 0.0), "dad": (-2.85, 0.35, math.pi / 2 - 0.45),
                 "sis": (2.85, 0.35, -math.pi / 2 + 0.45)}
        for tg, (x, y, d) in seats.items():
            ac = A[tg]; ac.place(KX + x, y, d); ac.sit(0.61, arms=-1.25)
            ac.set_face("big_smile" if tg in ("mom", "dad") else "happy")
        A["main"].set_face("nervous_grin")
        A["main"].head.rotation_euler = (0, 0, 0.25 * min(1, ts / 0.6))
        cam_at(cam, lerp((KX + 0.95, -1.7, 2.3), (KX + 0.95, -1.1, 2.2), u), (KX + 0.95, 1.6, 1.62), 30)
    elif name == "s5":                                         # the Smilers are watching: neighbour on his lawn, staring
        n = A["t1"]; n.place(-9.6, 0.6, math.pi / 2); n.pose(); n.set_face("smiler_w0" if ts > 0.9 else "big_smile")
        for tg, x, yy in (("t2", -10.0, -13.0), ("t6", -9.8, 14.5)):
            ac = A[tg]; ac.place(x, yy, math.pi / 2 + (0.6 if yy < 0 else -0.6)); ac.pose(); ac.set_face("big_smile")
        cam_at(cam, lerp((-5.5, 0.1, 1.2), (-6.1, 0.35, 1.3), u), (-9.6, 0.6, 1.5), 32)
    elif name == "s6":                                         # out of the fog
        for k, tg in enumerate(("t3", "t5", "t2", "t8", "t10", "t11")):
            x = [-1.4, 1.6, -3.2, 3.3, 0.1, -0.2][k]; y0 = [19, 21, 24, 23.5, 27, 31][k]
            ac = A[tg]; ac.place(x, y0 - 1.25 * ts * (1 + 0.05 * k), math.pi + 0.0); ac.walk(t + k * 0.2, 0.85)
            ac.root.rotation_euler.z = 0.0; ac.set_face("big_smile")
        cam_at(cam, lerp((0.0, 9.0, 1.1), (0.0, 10.2, 1.25), u), (0.0, 30, 2.3), 34)
    elif name == "s8":                                         # they look just like us
        m, k_ = A["main"], A["t7"]
        m.place(4.6, 2.0, 0.12); k_.place(5.9, 2.0, -0.12); m.idle(t); k_.idle(t)
        m.set_face("happy"); k_.set_face("happy")
        if ts > 0.7: m.set_face("side_eye")
        a0 = math.radians(-24 + 22 * u)
        cam_at(cam, (5.25 + 3.7 * math.sin(a0), 2.0 - 3.7 * math.cos(a0), 1.5), (5.25, 2.0, 1.15), 32)
    elif name == "s9":                                         # same clothes, same faces: a row of smiles
        row = ("t2", "t3", "t6", "t5", "t10", "t8", "t4")
        for k, tg in enumerate(row):
            ac = A[tg]; ac.place(-5.4, -6 + 1.5 * k, math.pi / 2 + 0.05 * math.sin(k)); ac.pose(); ac.set_face("big_smile")
        cy = -7.2 + 9.5 * u
        cam_at(cam, (-1.6, cy, 2.05), (-5.4, cy + 1.6, 2.05), 30)
    elif name in ("s10", "s11", "s12"):                       # his smile keeps going... ear to ear... past the ears
        n = A["t1"]; n.place(-9.6, 0.6, math.pi / 2); n.pose()
        if name == "s10":
            key = "big_smile" if f < 470 else "smiler_w0" if f < 482 else "smiler_w1" if f < 492 else "smiler_w2"
            n.set_face(key)
            cam_at(cam, lerp((-4.6, 0.6, 2.05), (-5.6, 0.6, 2.1), u), (-9.6, 0.6, 1.3), 32)
        elif name == "s11":
            n.set_face("smiler_eyes"); n.show_band(190 if f < 515 else 230)
            cam_at(cam, lerp((-6.4, 0.2, 2.0), (-6.9, 0.25, 2.0), u), (-9.6, 0.6, 1.5), 34)
        else:
            n.set_face("smiler_eyes")
            sp = 230 if f < 548 else 270 if f < 556 else 310 if f < 564 else 345
            n.show_band(sp)
            a0 = math.radians(-6 - 26 * u)
            cam_at(cam, (-9.6 + 3.2 * math.cos(a0), 0.6 + 3.2 * math.sin(a0), 1.15 + 0.25 * u), (-9.6, 0.6, 1.72), 30)

# ------------------------------------------------------------------ main
def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    out = Path(argv[0]); out.mkdir(parents=True, exist_ok=True)
    opt = {argv[i]: argv[i + 1] for i in range(1, len(argv) - 1, 2)}
    scale = float(opt.get("--scale", 1.0)); samples = int(opt.get("--samples", 18))
    if "--list" in opt: frames = [int(x) for x in opt["--list"].split(",")]
    else:
        frames = []
        for rg in opt.get("--frames", f"0-{END - 1}").split(","):          # ranges in the order given
            a, b = (int(x) for x in rg.split("-")); frames += list(range(a, b + 1))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cam = setup((int(1080 * scale), int(1920 * scale)), samples)
    build_town(); build_kitchen()
    bc = mat("black", (0, 0, 0), 1.0)
    card = box("BlackCard", (0.5, 0.01, 0.5), (0, 0, -100), bc); card.hide_render = True
    coll = bpy.data.collections.new("Cast"); bpy.context.scene.collection.children.link(coll)
    A = {}
    for tag, spec in list(FAMILY.items()) + list(TOWN.items()):
        A[tag] = Actor(tag, spec, coll)
        A[tag].hip_local = A[tag].parts["LeftLeg"].matrix_world.translation.z - A[tag].root.matrix_world.translation.z
        print("built", tag, flush=True)
    A["t1"].make_band()
    sc = bpy.context.scene
    for f in frames:
        world(f, A, cam)
        if f >= END:                                           # black after the last word
            card.hide_render = False; card.location = cam.location + (cam.matrix_world.to_quaternion() @ Vector((0, 0, -0.2)))
            card.rotation_euler = cam.rotation_euler; card.scale = (1, 1, 1)
        sc.frame_set(f)
        if "--skip" in opt and (out / f"f{f:04d}.png").exists(): continue
        sc.render.filepath = str(out / f"f{f:04d}.png")
        bpy.ops.render.render(write_still=True)
        print("frame", f, flush=True)

if __name__ == "__main__":
    main()
