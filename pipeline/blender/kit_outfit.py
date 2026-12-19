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
