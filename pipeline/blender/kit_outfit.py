"""Main-character outfit patterns (Harish 2026-12-20 02:00 IST: "patterns that are unique and professional... my
character's identification should be good"). Adds pattern pieces / shader on top of kit_extras.hoodie.
Torso-local: centre, 2S wide x 1S deep x 2S tall, front = -Y. Arm-local: shoulder origin, arm spans z 0.15S..-1.85S.
spec["pattern"] = (kind, params):
  bolt    (colour,)                   big lightning bolt on the chest  (signature mark)
  chevron (outer, inner)              triple chevron across the chest, matching bands round both sleeves
  split   (colour2,)                  two-tone: character's right half + right sleeve in colour2, bolt badge
  band    (band, edge)                racing band round chest and sleeves with thin edge lines
  check   (colour2, mark)             buffalo-check fabric (shader) with a plain chest badge + bolt
  raglan  (sleeve, mark)              contrast raglan sleeves + hood, star on the chest
Only ADDS objects / edits this character's own materials.
"""
import math
import bpy
import build_characters as bc
import build_short03_cast as c3

S = bc.S
HW, HD, HH = S, S / 2, S
ARM_Z0 = HH - 0.15 * S          # arm origin height in torso space


def _flat(name, pts2d, mat, parent, coll, loc, th=0.014):
    """Flat badge from a 2D outline (x right, z up), lying on the torso front (thickness toward -Y)."""
    me = bpy.data.meshes.new(name)
    n = len(pts2d)
    verts = [(x, 0, z) for x, z in pts2d] + [(x, -th, z) for x, z in pts2d]
    faces = [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    faces += [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me.from_pydata(verts, [], faces)
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    ob.parent = parent
    ob.location = loc
    return ob


BOLT = [(0.035, 0.13), (-0.055, -0.005), (-0.006, -0.005), (-0.035, -0.13), (0.06, 0.02), (0.01, 0.02), (0.05, 0.13)]


def _star(r1, r2, n=5):
    return [((r1 if k % 2 == 0 else r2) * math.sin(math.pi * k / n), (r1 if k % 2 == 0 else r2) * math.cos(math.pi * k / n))
            for k in range(2 * n)]


def _bolt(name, col, torso, coll, scale=1.0, x=0.0, z=0.07, outline=None):
    if outline:
        o = bc.mat(f"{name}_boltline", outline, 0.6)
        _flat("BoltLine", [(px * scale * 1.18, pz * scale * 1.12) for px, pz in BOLT], o, torso, coll, (x, -HD - 0.002, z), th=0.012)
    m = bc.mat(f"{name}_bolt", col, 0.45)
    _flat("Bolt", [(px * scale, pz * scale) for px, pz in BOLT], m, torso, coll, (x, -HD - 0.006, z), th=0.014)


def _ring(name, mat, root, coll, z_torso, h, torso_too=True):
    """A band all round the torso (optional) and both sleeves at the same height."""
    torso = c3.child(root, "Torso")
    if torso_too:
        bc.block(f"{name}T", (2 * HW + 0.014, 2 * HD + 0.014, h), (0, 0, 0), mat, torso, loc=(0, 0, z_torso), bevel=0.004, coll=coll)
    for side in ("Left", "Right"):
        arm = c3.child(root, f"{side}Arm")
        bc.block(f"{name}{side}", (0.95 * S + 0.016, 0.95 * S + 0.016, h), (0, 0, 0), mat, arm, loc=(0, 0, z_torso - ARM_Z0), bevel=0.004, coll=coll)


def _check_shader(mat, c1, c2, scale=16.0):
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    tc, ck = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeTexChecker")
    ck.inputs["Scale"].default_value = scale
    ck.inputs["Color1"].default_value = (*_lin(c1), 1)
    ck.inputs["Color2"].default_value = (*_lin(c2), 1)
    nt.links.new(tc.outputs["Object"], ck.inputs["Vector"])
    nt.links.new(ck.outputs["Color"], bsdf.inputs["Base Color"])


def apply(name, spec, root, coll):
    kind, p = spec["pattern"]
    torso = c3.child(root, "Torso")
    if kind == "bolt":
        _bolt(name, p[0], torso, coll, scale=1.12, z=0.11, outline=p[1] if len(p) > 1 else None)
    elif kind == "chevron":
        outer, inner = bc.mat(f"{name}_chev_o", p[0], 0.6), bc.mat(f"{name}_chev_i", p[1], 0.5)
        for k, m in enumerate((outer, inner, outer)):
            zc = 0.04 + k * 0.075
            for sx in (-1, 1):
                b = bc.block(f"Chev{k}{'L' if sx > 0 else 'R'}", (0.40, 0.012, 0.045), (0, 0, 0), m, torso,
                             loc=(sx * 0.17, -HD - 0.008, zc + 0.11), bevel=0.003, coll=coll)
                b.rotation_euler = (0, -sx * math.radians(33), 0)
            _ring(f"ChevBand{k}", m, root, coll, zc - 0.02, 0.045, torso_too=False)   # sleeves: below the shoulder
    elif kind == "split":
        m2 = bc.mat(f"{name}_split", p[0], 0.9)
        bc.block("SplitHalf", (HW + 0.007, 2 * HD + 0.012, 2 * HH - 0.075), (0, 0, 0), m2, torso,
                 loc=(-HW / 2 - 0.0035, 0, 0.035), bevel=0.004, coll=coll)
        arm = c3.child(root, "RightArm")
        arm.data.materials.clear(); arm.data.materials.append(m2)
        _bolt(name, p[1], torso, coll, scale=0.75, x=0.2, z=0.15)
    elif kind == "band":
        band, edge = bc.mat(f"{name}_band", p[0], 0.8), bc.mat(f"{name}_bedge", p[1], 0.6)
        _ring("Band", band, root, coll, 0.06, 0.13)
        _ring("BandUp", edge, root, coll, 0.06 + 0.083, 0.022)
        _ring("BandDn", edge, root, coll, 0.06 - 0.083, 0.022)
        _bolt(name, p[1], torso, coll, scale=0.48, x=0.0, z=0.06)
    elif kind == "check":
        _check_shader(bpy.data.materials[f"{name}_shirt"], spec["shirt"], p[0])
        badge = bc.mat(f"{name}_badge", p[0], 0.8)
        bc.block("Badge", (0.22, 0.012, 0.24), (0, 0, 0), badge, torso, loc=(0, -HD - 0.004, 0.08), bevel=0.02, coll=coll)
        m = bc.mat(f"{name}_bolt", p[1], 0.45)
        _flat("Bolt", [(px * 0.75, pz * 0.75) for px, pz in BOLT], m, torso, coll, (0, -HD - 0.011, 0.08), th=0.012)
    elif kind == "raglan":
        m2 = bc.mat(f"{name}_ragl", p[0], 0.9)
        for side in ("Left", "Right"):
            arm = c3.child(root, f"{side}Arm")
            arm.data.materials.clear(); arm.data.materials.append(m2)
        for ob in torso.children:
            if ob.name.split(".")[0] in ("HoodRest", "HoodRim"):
                ob.data.materials.clear(); ob.data.materials.append(m2)
        m = bc.mat(f"{name}_star", p[1], 0.45)
        _flat("Star", _star(0.11, 0.045), m, torso, coll, (0, -HD - 0.006, 0.08), th=0.014)


# ---- fabric texture (Harish 02:01 IST: "more texture and designs like SensBlox, but not too much") ----
def _lin(rgb):
    return tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb)


def _fabric(mat, kind="knit", strength=0.22):
    """Subtle cloth: fine knit ribs (or denim twill) as bump + soft colour mottling, object space (moves with the part)."""
    if mat.get("kit_fabric"):
        return
    nt = mat.node_tree
    bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if not bsdf:
        return
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wave = nt.nodes.new("ShaderNodeTexWave")
    if kind == "denim":
        wave.bands_direction = "DIAGONAL"; wave.inputs["Scale"].default_value = 70
    else:
        wave.bands_direction = "Z"; wave.inputs["Scale"].default_value = 55
    wave.inputs["Distortion"].default_value = 1.2
    noise = nt.nodes.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 18; noise.inputs["Detail"].default_value = 6
    fine = nt.nodes.new("ShaderNodeTexNoise"); fine.inputs["Scale"].default_value = 260; fine.inputs["Detail"].default_value = 2
    for t in (wave, noise, fine):
        nt.links.new(tc.outputs["Object"], t.inputs["Vector"])
    mix_h = nt.nodes.new("ShaderNodeMath"); mix_h.operation = "ADD"
    nt.links.new(wave.outputs["Fac"], mix_h.inputs[0]); nt.links.new(fine.outputs["Fac"], mix_h.inputs[1])
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = strength; bump.inputs["Distance"].default_value = 0.002
    nt.links.new(mix_h.outputs[0], bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    # colour mottling +-7 % around the existing base colour (or the linked colour, e.g. the check pattern)
    src = bsdf.inputs["Base Color"].links[0].from_socket if bsdf.inputs["Base Color"].is_linked else None
    base = tuple(bsdf.inputs["Base Color"].default_value)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = 0.88 if kind == "denim" else 0.93
    mr.inputs["To Max"].default_value = 1.08 if kind == "denim" else 1.05
    nt.links.new(noise.outputs["Fac"], mr.inputs["Value"])
    mul = nt.nodes.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"
    mul.inputs["Factor"].default_value = 1.0
    if src:
        nt.links.new(src, mul.inputs["A"])
    else:
        mul.inputs["A"].default_value = base
    nt.links.new(mr.outputs["Result"], mul.inputs["B"])
    nt.links.new(mul.outputs["Result"], bsdf.inputs["Base Color"])
    mat["kit_fabric"] = 1


def fabric(name, root):
    """Fabric on every clothing material of this character (not skin, hair, face, badges, shoes' rubber)."""
    skip = ("skin", "hair", "white", "bolt", "star", "boltline", "sole", "lace")
    seen = set()
    for ob in [root] + list(root.children_recursive):
        if ob.type != "MESH":
            continue
        for m in ob.data.materials:
            if not m or m.name in seen or not m.name.startswith(name + "_"):
                continue
            seen.add(m.name)
            suffix = m.name[len(name) + 1:].split(".")[0]
            if suffix in skip or suffix.startswith("RbxHair"):
                continue
            kind = "denim" if suffix.startswith(("pants", "seam")) else "knit"
            _fabric(m, kind, 0.16 if kind == "denim" else 0.22)


# ---- Harish 02:10 IST: 15 styles, no gold on clothes; SensBlox blue-jacket look on 3-4 of them ----
# SensBlox's jacket (refs/sensblox_stairway t029): flat Roblox shirt painted with soft lighter fold blotches, darker
# creases, thin dark outlines on the open front edges, dashed stitching on cuffs/hem, plain tee underneath.
def _painted(mat, seed=0.0):
    """Hand-painted fold shading: soft light blotches + darker creases around the base colour (object space)."""
    if mat.get("kit_painted"):
        return
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    base = tuple(bsdf.inputs["Base Color"].default_value)[:3]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (seed, seed * 0.7, seed * 1.3)
    mp.inputs["Scale"].default_value = (1.0, 1.0, 0.55)           # folds run along the limbs: stretched vertically
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 4.2
    nz.inputs["Detail"].default_value = 1.5; nz.inputs["Distortion"].default_value = 0.9
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB"); cr = ramp.color_ramp; cr.interpolation = "EASE"
    dark = tuple(c * 0.70 for c in base); light = tuple(min(1, c * 1.55 + 0.035) for c in base)
    cr.elements[0].position, cr.elements[0].color = 0.30, (*dark, 1)
    cr.elements[1].position, cr.elements[1].color = 0.62, (*light, 1)
    mid = cr.elements.new(0.44); mid.color = (*base, 1)
    mid2 = cr.elements.new(0.52); mid2.color = (*base, 1)
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.85
    mat["kit_painted"] = 1


def _stitch_ring(tag, mat, parent, coll, z, hx, hy, out=0.004, dash=0.026, gap=0.018, th=0.006):
    """Dashed stitch line all round a box section (half sizes hx, hy) at height z, just outside the surface."""
    k = 0
    for (x0, y0, x1, y1) in ((-hx, -hy, hx, -hy), (hx, -hy, hx, hy), (hx, hy, -hx, hy), (-hx, hy, -hx, -hy)):
        L = math.hypot(x1 - x0, y1 - y0); n = int(L / (dash + gap))
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        nx, ny = uy, -ux                                   # outward normal (counter-clockwise walk)
        for i in range(n):
            c = (i + 0.5) * (dash + gap) + gap / 2
            px, py = x0 + ux * c + nx * out, y0 + uy * c + ny * out
            sx, sy = (dash if abs(ux) > 0.5 else th), (dash if abs(uy) > 0.5 else th)
            bc.block(f"{tag}St{k}", (sx, sy, th), (0, 0, 0), mat, parent, loc=(px, py, z), bevel=0, coll=coll)
            k += 1


def sensblox_trim(name, spec, root, coll, jacket_suffix, gap, depth_out, sleeve_half=0.535 * S):
    """Dark outline lines on the open front edges + stitched cuffs and hem, like SensBlox's painted jacket."""
    torso = c3.child(root, "Torso")
    jm = bpy.data.materials[f"{name}_{jacket_suffix}"]
    base = tuple(next(n for n in jm.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value)[:3]
    line = bc.mat(f"{name}_trimline", (0.06, 0.07, 0.10), 0.7)
    lin_to_srgb = lambda c: 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055   # noqa: E731
    st = bc.mat(f"{name}_trimstitch", tuple(min(1, lin_to_srgb(c) * 0.55) for c in base), 0.8)
    for sx in (-1, 1) if gap is not None else ():
        bc.block(f"TrimEdge{'L' if sx > 0 else 'R'}", (0.011, 0.008, 2 * HH + 0.02), (0, 0, 0), line, torso,
                 loc=(sx * (gap / 2 + 0.004), -HD - depth_out - 0.003, 0), bevel=0, coll=coll)
    _stitch_ring("Hem", st, torso, coll, -HH + 0.035, HW + depth_out + 0.004, HD + depth_out + 0.004)
    for side in ("Left", "Right"):
        arm = c3.child(root, f"{side}Arm")
        _stitch_ring(f"Cuff{side}", st, arm, coll, -1.42 * S, sleeve_half + 0.004, sleeve_half + 0.004)


def _yoke(name, col, root, coll):
    """Colour-block yoke: chest + shoulders + upper sleeves in a second colour, thin white seam line under it."""
    torso = c3.child(root, "Torso")
    m, w = bc.mat(f"{name}_yoke", col, 0.8), bc.mat(f"{name}_yokeseam", (0.95, 0.95, 0.93), 0.6)
    bc.block("YokeT", (2 * HW + 0.012, 2 * HD + 0.012, 0.2), (0, 0, 0), m, torso, loc=(0, 0, HH - 0.1 + 0.003), bevel=0.01, coll=coll)
    bc.block("YokeSeam", (2 * HW + 0.016, 2 * HD + 0.016, 0.014), (0, 0, 0), w, torso, loc=(0, 0, HH - 0.2), bevel=0.002, coll=coll)
    for side in ("Left", "Right"):
        arm = c3.child(root, f"{side}Arm")
        bc.block(f"Yoke{side}", (0.95 * S + 0.014, 0.95 * S + 0.014, 0.2 + 0.15 * S), (0, 0, 0), m, arm,
                 loc=(0, 0, 0.15 * S - (0.2 + 0.15 * S) / 2 + 0.003), bevel=0.01, coll=coll)
        bc.block(f"YokeSeam{side}", (0.95 * S + 0.018, 0.95 * S + 0.018, 0.014), (0, 0, 0), w, arm, loc=(0, 0, -0.2 + 0.0), bevel=0.002, coll=coll)


def _chevron2(name, c_out, c_in, torso, coll):
    """One clean wide two-tone chevron on the chest only (v1's sleeve bands looked odd)."""
    for k, col in enumerate((c_out, c_in)):
        m = bc.mat(f"{name}_chev2_{k}", col, 0.6)
        for sx in (-1, 1):
            b = bc.block(f"Chev2{k}{'L' if sx > 0 else 'R'}", (0.36, 0.012, 0.06), (0, 0, 0), m, torso,
                         loc=(sx * 0.15, -HD - 0.008 - 0.002 * k, 0.12 + k * 0.07), bevel=0.003, coll=coll)
            b.rotation_euler = (0, -sx * math.radians(30), 0)


def apply2(name, spec, root, coll):
    """Several patterns per outfit: spec['patterns'] = [(kind, params), ...]; spec['paint'] = material suffixes."""
    torso = c3.child(root, "Torso")
    for kind, p in spec.get("patterns", []):
        if kind in ("bolt", "chevron", "split", "band", "check", "raglan"):
            apply(name, dict(spec, pattern=(kind, p)), root, coll)
        elif kind == "yoke":
            _yoke(name, p[0], root, coll)
        elif kind == "chevron2":
            _chevron2(name, p[0], p[1], torso, coll)
        elif kind == "checkmat":               # check fabric on another garment: (suffix, colour1, colour2, scale)
            _check_shader(bpy.data.materials[f"{name}_{p[0]}"], p[1], p[2], p[3] if len(p) > 3 else 16.0)
        elif kind == "star":
            m = bc.mat(f"{name}_star", p[0], 0.45)
            _flat("Star", _star(0.08, 0.033), m, torso, coll, (p[1] if len(p) > 1 else 0.0, -HD - 0.006, 0.12), th=0.012)
        elif kind == "trim":                   # SensBlox outlines + stitching: (jacket suffix, front gap, depth)
            sensblox_trim(name, spec, root, coll, *p)
    for i, suf in enumerate(spec.get("paint", [])):
        m = bpy.data.materials.get(f"{name}_{suf}")
        if m:
            _painted(m, seed=1.7 * i + 0.3)


# ---- family wardrobe (Harish 02:36 IST: "overall style should suit the character": dad / mom / sister) ----
def _collar(name, col, torso, coll, depth=0.0, placket=0.42, buttons=(0.95, 0.95, 0.93), flap=0.13):
    """Shirt / polo collar: two pointed flaps + back band, a placket strip and buttons down the front."""
    m, b = bc.mat(f"{name}_collar", col, 0.7), bc.mat(f"{name}_button", buttons, 0.4)
    y = -HD - 0.010 - depth
    for sx in (-1, 1):
        f = bc.block(f"Collar{'L' if sx > 0 else 'R'}", (flap, 0.014, 0.075), (0, 0, 0), m, torso,
                     loc=(sx * 0.055, y, HH - 0.035), bevel=0.006, coll=coll)
        f.rotation_euler = (0, sx * math.radians(38), 0)
    bc.block("CollarBack", (0.34, 0.05, 0.06), (0, 0, 0), m, torso, loc=(0, HD - 0.05, HH + 0.02), bevel=0.012, coll=coll)
    if placket:
        bc.block("Placket", (0.034, 0.008, placket), (0, 0, 0), m, torso, loc=(0, y + 0.004, HH - 0.06 - placket / 2), bevel=0.002, coll=coll)
        n = max(2, int(placket / 0.1))
        for k in range(n):
            bc.block(f"Button{k}", (0.016, 0.008, 0.016), (0, 0, 0), b, torso, loc=(0, y - 0.002, HH - 0.1 - k * 0.1), bevel=0.004, coll=coll)


def _tie(name, col, torso, coll, depth=0.0):
    m = bc.mat(f"{name}_tie", col, 0.5)
    y = -HD - 0.018 - depth
    bc.block("TieKnot", (0.05, 0.018, 0.045), (0, 0, 0), m, torso, loc=(0, y, HH - 0.06), bevel=0.008, coll=coll)
    tie = bc.block("Tie", (0.055, 0.012, 0.36), (0, 0, 0), m, torso, loc=(0, y, HH - 0.27), bevel=0.006, coll=coll)
    tip = bc.block("TieTip", (0.04, 0.012, 0.04), (0, 0, 0), m, torso, loc=(0, y, HH - 0.455), bevel=0.004, coll=coll)
    tip.rotation_euler = (0, math.radians(45), 0)


def _belt(name, col, buckle, torso, coll, z=None):
    """Belt at the hips, or at the waist (z) over a dress's skirt band."""
    m, b = bc.mat(f"{name}_belt", col, 0.5), bc.mat(f"{name}_buckle", buckle, 0.3)
    z = -HH + 0.025 if z is None else z
    w = 2 * HW + 0.018 if z < -HH + 0.1 else 2.08 * S + 0.012
    d = 2 * HD + 0.018 if z < -HH + 0.1 else 1.1 * S + 0.012
    bc.block("Belt", (w, d, 0.045), (0, 0, 0), m, torso, loc=(0, 0, z), bevel=0.006, coll=coll)
    bc.block("Buckle", (0.06, 0.014, 0.045), (0, 0, 0), b, torso, loc=(0, -d / 2 - 0.004, z), bevel=0.004, coll=coll)


def _midi(name, col, torso, coll, bottom=-2.5, flare=1.32):
    """Midi skirt (below the knee) hanging from the waist; material '<name>_midi' (paintable)."""
    import bmesh
    m = bc.mat(f"{name}_midi", col, 0.85)
    bm = bmesh.new(); segs = 72; top, hip, bot = [], [], []
    for i in range(segs):
        a = 2 * math.pi * i / segs
        pleat = 1 + 0.04 * abs(math.sin(7 * a))
        top.append(bm.verts.new((math.cos(a) * 1.10 * S, math.sin(a) * 0.60 * S, -0.62 * S)))
        # hip ring: wide enough that the blouse's lower corners stay hidden (Harish 05:00 IST: blouse showed under the skirt)
        hip.append(bm.verts.new((math.cos(a) * 1.26 * S, math.sin(a) * 0.76 * S, -1.12 * S)))
        bot.append(bm.verts.new((math.cos(a) * max(flare, 1.36) * S * pleat, math.sin(a) * 0.90 * S * pleat, bottom * S)))
    for i in range(segs):
        j = (i + 1) % segs
        bm.faces.new((top[i], top[j], hip[j], hip[i]))
        bm.faces.new((hip[i], hip[j], bot[j], bot[i]))
    me = bpy.data.meshes.new(f"{name}_midi"); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(m)
    ob = bpy.data.objects.new("Midi", me); coll.objects.link(ob); ob.parent = torso
    ob.modifiers.new("Thickness", "SOLIDIFY").thickness = 0.015
    band = bc.mat(f"{name}_midiband", tuple(c * 0.75 for c in col), 0.8)
    bc.block("MidiBand", (2.14 * S, 1.16 * S, 0.12 * S), (0, 0, 0), band, torso, loc=(0, 0, -0.62 * S), bevel=0.01, coll=coll)


def _jacket_buttons(name, col, torso, coll, gap=0.17, depth=0.045, n=4):
    b = bc.mat(f"{name}_jbutton", col, 0.4)
    for k in range(n):
        bc.block(f"JButton{k}", (0.02, 0.01, 0.02), (0, 0, 0), b, torso, loc=(gap / 2 + 0.03, -HD - depth - 0.006, 0.2 - k * 0.12),
                 bevel=0.005, coll=coll)


def _lapels(name, col, torso, coll, gap=0.17, depth=0.045):
    m = bc.mat(f"{name}_lapel", col, 0.6)
    for sx in (-1, 1):
        lp = bc.block(f"Lapel{'L' if sx > 0 else 'R'}", (0.085, 0.014, 0.22), (0, 0, 0), m, torso,
                      loc=(sx * (gap / 2 + 0.03), -HD - depth - 0.008, HH - 0.12), bevel=0.006, coll=coll)
        lp.rotation_euler = (0, sx * math.radians(18), 0)


def apply3(name, spec, root, coll):
    """Family pieces: spec['wear'] = [(kind, params), ...]."""
    torso = c3.child(root, "Torso")
    for kind, p in spec.get("wear", []):
        if kind == "collar":
            _collar(name, *p[:1], torso, coll, **(p[1] if len(p) > 1 else {}))
        elif kind == "tie":
            _tie(name, p[0], torso, coll, **(p[1] if len(p) > 1 else {}))
        elif kind == "belt":                   # over a midi skirt: sits on its waistband
            midi = any(k == "midi" for k, _ in spec.get("wear", []))
            _belt(name, p[0], p[1], torso, coll, z=-0.62 * S if midi else None)
        elif kind == "midi":
            _midi(name, p[0], torso, coll, **(p[1] if len(p) > 1 else {}))
        elif kind == "buttons":
            _jacket_buttons(name, p[0], torso, coll, **(p[1] if len(p) > 1 else {}))
        elif kind == "lapels":
            _lapels(name, p[0], torso, coll)
    bb = bpy.data.materials.get(f"{name}_bibbutton")          # no gold: overall buttons silver
    if bb:
        next(n for n in bb.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (0.75, 0.76, 0.8, 1)


# ---- fabric patterns for mom + dad (Harish 04:15 IST: not the main character's painted print; no pattern repeats) ----
class _N:
    """Tiny node-math helper on a material's tree (object-space coordinates, metres)."""
    def __init__(self, mat):
        self.nt = mat.node_tree
        tc = self.nt.nodes.new("ShaderNodeTexCoord")
        sep = self.nt.nodes.new("ShaderNodeSeparateXYZ")
        self.nt.links.new(tc.outputs["Object"], sep.inputs[0])
        self.vec, self.x, self.y, self.z = tc.outputs["Object"], sep.outputs[0], sep.outputs[1], sep.outputs[2]
        # u = the horizontal coordinate along the surface: x on faces looking along y, y on faces looking along x
        # (box-style projection, so stripes and checks run straight on the torso, arms and curved skirts)
        ns = self.nt.nodes.new("ShaderNodeSeparateXYZ")
        self.nt.links.new(tc.outputs["Normal"], ns.inputs[0])
        side = self.m("GREATER_THAN", self.m("ABSOLUTE", ns.outputs[0]), self.m("ABSOLUTE", ns.outputs[1]))
        self.u = self.m("ADD", self.m("MULTIPLY", self.x, self.m("SUBTRACT", 1.0, side)), self.m("MULTIPLY", self.y, side))
        cx = self.nt.nodes.new("ShaderNodeCombineXYZ")
        self.nt.links.new(self.u, cx.inputs[0]); self.nt.links.new(self.z, cx.inputs[1])
        self.uz = cx.outputs[0]                                  # 2D surface coordinate (u, z) for dots / flowers

    def m(self, op, a, b=None):
        n = self.nt.nodes.new("ShaderNodeMath"); n.operation = op
        for i, v in enumerate((a, b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                self.nt.links.new(v, n.inputs[i])
        return n.outputs[0]

    def band(self, coord, scale, width, phase=0.0):          # 1 inside a stripe, 0 outside
        return self.m("LESS_THAN", self.m("FRACT", self.m("ADD", self.m("MULTIPLY", coord, scale), phase)), width)

    def mix(self, fac, c1, c2):
        n = self.nt.nodes.new("ShaderNodeMix"); n.data_type = "RGBA"
        n.inputs["A"].default_value = (*_lin(c1), 1) if isinstance(c1, tuple) else (0, 0, 0, 1)
        n.inputs["B"].default_value = (*_lin(c2), 1)
        if not isinstance(c1, tuple):
            self.nt.links.new(c1, n.inputs["A"])
        self.nt.links.new(fac, n.inputs["Factor"])
        return n.outputs["Result"]


def _pattern_shader(mat, kind, c1, c2, scale=10.0, c3=(0.97, 0.97, 0.95)):
    if mat.get("kit_pattern"):
        return
    N = _N(mat)
    bsdf = next(n for n in N.nt.nodes if n.type == "BSDF_PRINCIPLED")
    bump_h = None
    if kind == "stripes_h":                                   # Breton: thin horizontal stripes
        col = N.mix(N.band(N.z, scale, 0.32), c1, c2)
    elif kind == "pinstripe":                                 # fine vertical chalk lines
        col = N.mix(N.band(N.u, scale, 0.07), c1, c2)
    elif kind == "gingham":                                   # two crossing bands: light, mid, dark squares
        fac = N.m("MULTIPLY", N.m("ADD", N.band(N.u, scale, 0.5), N.band(N.z, scale, 0.5)), 0.5)
        col = N.mix(fac, c1, c2)
    elif kind == "tartan":                                    # wide crossing bands + thin light over-check
        col = N.mix(N.m("MULTIPLY", N.m("ADD", N.band(N.u, scale, 0.34), N.band(N.z, scale, 0.34)), 0.5), c1, c2)
        thin = N.m("MAXIMUM", N.band(N.u, scale, 0.05, 0.62), N.band(N.z, scale, 0.05, 0.62))
        col = _mix_socket(N, thin, col, c3)
    elif kind == "argyle":                                    # diamonds from two diagonal bands + thin crossing lines
        u, v = N.m("ADD", N.u, N.z), N.m("SUBTRACT", N.u, N.z)
        dia = N.m("ABSOLUTE", N.m("SUBTRACT", N.band(u, scale, 0.5), N.band(v, scale, 0.5)))
        col = N.mix(dia, c1, c2)
        line = N.m("MAXIMUM", N.band(u, scale * 2, 0.05), N.band(v, scale * 2, 0.05))
        col = _mix_socket(N, line, col, c3)
    elif kind in ("dots", "floral"):                          # Voronoi cell centres: dots / tiny five-petal-ish flowers
        vo = N.nt.nodes.new("ShaderNodeTexVoronoi"); vo.voronoi_dimensions = "2D"; vo.inputs["Scale"].default_value = scale
        vo.inputs["Randomness"].default_value = 0.0 if kind == "dots" else 0.75
        N.nt.links.new(N.uz, vo.inputs["Vector"])
        d = vo.outputs["Distance"]
        col = N.mix(N.m("LESS_THAN", d, 0.22 if kind == "dots" else 0.30), c1, c2)
        if kind == "floral":
            col = _mix_socket(N, N.m("LESS_THAN", d, 0.11), col, c3)
    elif kind == "cord":                                      # corduroy: vertical ribs (bump) + soft rib shading
        w = N.nt.nodes.new("ShaderNodeTexWave"); w.wave_type = "BANDS"; w.bands_direction = "X"
        w.inputs["Scale"].default_value = scale; N.nt.links.new(N.vec, w.inputs["Vector"])
        col = N.mix(w.outputs["Fac"], c1, c2); bump_h = w.outputs["Fac"]
    elif kind == "herringbone":                               # tweed: zig-zag columns, low contrast
        zig = N.m("ABSOLUTE", N.m("SUBTRACT", N.m("FRACT", N.m("MULTIPLY", N.m("ADD", N.x, N.y), scale * 0.5)), 0.5))
        col = N.mix(N.band(N.m("ADD", N.z, N.m("MULTIPLY", zig, 1.0 / scale * 2)), scale * 1.5, 0.5), c1, c2)
        nz = N.nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 300; N.nt.links.new(N.vec, nz.inputs["Vector"])
        bump_h = nz.outputs["Fac"]
    elif kind == "cable":                                     # cable knit: braided vertical columns (bump) on one colour
        w = N.nt.nodes.new("ShaderNodeTexWave"); w.wave_type = "BANDS"; w.bands_direction = "X"
        w.inputs["Scale"].default_value = scale; w.inputs["Distortion"].default_value = 6.0
        N.nt.links.new(N.vec, w.inputs["Vector"])
        col = N.mix(w.outputs["Fac"], c2, c1); bump_h = w.outputs["Fac"]
    else:
        return
    N.nt.links.new(col, bsdf.inputs["Base Color"])
    if bump_h is not None:
        bp = N.nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.5; bp.inputs["Distance"].default_value = 0.004
        N.nt.links.new(bump_h, bp.inputs["Height"]); N.nt.links.new(bp.outputs["Normal"], bsdf.inputs["Normal"])
    mat["kit_pattern"] = 1
    mat["kit_fabric"] = 1 if bump_h is not None else 0       # own bump: skip the generic fabric bump


def _mix_socket(N, fac, col_socket, c):
    n = N.nt.nodes.new("ShaderNodeMix"); n.data_type = "RGBA"
    N.nt.links.new(fac, n.inputs["Factor"]); N.nt.links.new(col_socket, n.inputs["A"])
    n.inputs["B"].default_value = (*_lin(c), 1)
    return n.outputs["Result"]


def fabric_patterns(name, spec):
    """spec['fabricpat'] = [(material suffix, kind, colour1, colour2, scale[, colour3]), ...]"""
    for item in spec.get("fabricpat", []):
        suf, kind, c1, c2, sc = item[:5]
        m = bpy.data.materials.get(f"{name}_{suf}")
        if m:
            _pattern_shader(m, kind, c1, c2, sc, *(item[5:6]))
