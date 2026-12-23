"""Put a REAL Roblox catalog hair (mesh + texture, fetched by tools/kit/rbx_fetch.py into ~/rbx_cache/<assetId>/)
on one of our R6 heads, placed the way Roblox places it: the accessory's HairAttachment is snapped onto the
head's HairAttachment, which sits 0.6 studs above the head centre.

Roblox space: X right (of the viewer facing the character), Y up, character looks down -Z.
Ours (build_characters): Z up, character looks down -Y, head origin at the neck, head centre 0.6 S above it.
  blender = (-X, Z, Y) * S        (det +1, front stays front, the character's right stays at -X)
Mesh files "version 1.00" store positions at 2x size (Roblox halves them on load); 1.01+ do not.
Only ADDS objects.
"""
import json, re
from pathlib import Path
import bpy
from build_characters import S

CACHE = Path.home() / "rbx_cache"
HEAD_CENTRE = 0.6 * S          # our head: 1.25 x 1.2 x 1.2 S box, origin at the neck
HEAD_HAIR_ATT = 0.6            # studs above the head centre (Roblox R6 Head.HairAttachment)
FLIP_V = False                  # text meshes already store V bottom-up for Blender (flipping put spikes on the white margin)


def _read_mesh_v2(raw):
    """Binary "version 2.00": header sizes, then vertices (pos, normal, uvw[, rgba]) and uint32 triangle indices."""
    import struct
    off = raw.index(b"\n") + 1
    hsize, vsize, fsize, nv, nf = struct.unpack_from("<HBBII", raw, off)
    off += hsize
    verts = []
    for i in range(nv):
        px, py, pz, nx, ny, nz, u, v, w = struct.unpack_from("<9f", raw, off + i * vsize)
        verts.append(((px, py, pz), (nx, ny, nz), (u, 1.0 - v)))   # v2 stores V top-down (unlike text 1.00)
    off += nv * vsize
    out = []
    for i in range(nf):
        a, b, c = struct.unpack_from("<3I", raw, off + i * fsize)
        out += [verts[a], verts[b], verts[c]]
    return out


def read_mesh(path):
    raw = Path(path).read_bytes()
    if raw.startswith(b"version 2."):
        return _read_mesh_v2(raw)
    txt = raw.decode(errors="replace")
    head, rest = txt.split("\n", 1)
    if not head.startswith("version 1."):
        raise ValueError(f"{path}: only text meshes (version 1.xx) handled, got {head!r}")
    nf_line, data = rest.split("\n", 1)
    nums = [float(x) for x in re.findall(r"[-\d.eE+]+", data)]
    half = 0.5 if head.strip() == "version 1.00" else 1.0
    verts = [nums[i:i + 9] for i in range(0, int(nf_line) * 27, 9)]       # pos(3) normal(3) uvw(3) per corner
    return [((v[0] * half, v[1] * half, v[2] * half), (v[3], v[4], v[5]), (v[6], v[7])) for v in verts]


def _material(name, tex_path, glow=0.0, mask_path=None):
    """glow > 0: the streaks (mask_path) softly emit their own gold colour at that strength."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(tex_path), check_existing=True)
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    bsdf.inputs["Roughness"].default_value = 0.62
    if glow > 0 and mask_path and Path(mask_path).exists():
        mk = nt.nodes.new("ShaderNodeTexImage"); mk.image = bpy.data.images.load(str(mask_path), check_existing=True)
        mk.image.colorspace_settings.name = "Non-Color"
        mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = glow
        nt.links.new(mk.outputs["Color"], mul.inputs[0])
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
        nt.links.new(mul.outputs["Value"], bsdf.inputs["Emission Strength"])
        bsdf.inputs["Roughness"].default_value = 0.45
    try:
        m.surface_render_method = "DITHERED"
    except AttributeError:
        pass
    return m


def attach(head, asset_id, coll, tex=None):
    """Build the hair object as a child of `head` (our R6 Head object). tex: recoloured texture name
    (tools/kit/rbx_tint.py -> tex_<name>.png). Returns it."""
    d = CACHE / str(asset_id)
    meta = json.loads((d / "meta.json").read_text())
    corners = read_mesh(d / "mesh.bin")
    sc, off, att = meta["scale"], meta["offset"], meta["att_pos"]

    def to_bl(p):
        x, y, z = (p[i] * sc[i] + off[i] - att[i] for i in range(3))     # handle space -> relative to attachment
        y += HEAD_HAIR_ATT                                                 # -> head-centre space (studs)
        return (-x * S, z * S, y * S + HEAD_CENTRE)

    verts = [to_bl(c[0]) for c in corners]
    faces = [(i, i + 1, i + 2) for i in range(0, len(verts), 3)]
    me = bpy.data.meshes.new(f"RbxHair_{asset_id}")
    me.from_pydata(verts, [], faces)
    uv = me.uv_layers.new(name="UVMap")
    for li, loop in enumerate(me.loops):
        u, v = corners[loop.vertex_index][2]
        uv.data[li].uv = (u, 1.0 - v) if FLIP_V else (u, v)
    me.validate(clean_customdata=False)
    for p in me.polygons:
        p.use_smooth = True
    try:
        me.normals_split_custom_set([(-corners[l.vertex_index][1][0], corners[l.vertex_index][1][2],
                                      corners[l.vertex_index][1][1]) for l in me.loops])
    except Exception as e:                       # older/newer API differences: smooth shading is still fine
        print("rbx_hair: custom normals skipped:", e)
    tname, glow = (tex.split("@") + ["0"])[:2] if tex else (None, "0")
    me.materials.append(_material(f"RbxHair_{asset_id}_{tex or 'orig'}", d / (f"tex_{tname}.png" if tname else "tex.png"),
                                  float(glow), d / f"tex_{tname}_mask.png" if tname else None))
    ob = bpy.data.objects.new("RbxHair", me)
    coll.objects.link(ob)
    ob.parent = head
    return ob


# ---- classic Roblox head shape: catalog hair is modelled around it (round from the top, ~1.2 studs across) ----
HEAD_R, HEAD_HALF, FILLET = 0.6, 0.6, 0.2       # studs: radius, half height, top/bottom edge rounding
FACE_DROP = 0.1                                  # studs: our face atlas has high eyes; anime fringes hid them


def _profile_r(z):
    """Head radius (studs) at height z (studs from the head centre)."""
    a = abs(z)
    if a <= HEAD_HALF - FILLET:
        return HEAD_R
    dz = min(a - (HEAD_HALF - FILLET), FILLET)
    return HEAD_R - FILLET + (FILLET * FILLET - dz * dz) ** 0.5


def classic_head(head, segs=64, rings=24):
    """Reshape our boxy R6 head into the classic Roblox head (a rounded cylinder) and wrap the face decal onto it.
    The head keeps its object, material and children; only its mesh data is replaced."""
    import math
    zs = [-HEAD_HALF + 2 * HEAD_HALF * i / rings for i in range(rings + 1)]
    verts = [(0, 0, -HEAD_HALF)]
    for z in zs:
        r = _profile_r(z) if abs(z) < HEAD_HALF else 0.0
        if r <= 1e-6:
            continue
        verts += [(r * math.cos(2 * math.pi * k / segs), r * math.sin(2 * math.pi * k / segs), z) for k in range(segs)]
    verts.append((0, 0, HEAD_HALF))
    n_r = (len(verts) - 2) // segs
    faces = [(0, 1 + (k + 1) % segs, 1 + k) for k in range(segs)]
    for j in range(n_r - 1):
        a, b = 1 + j * segs, 1 + (j + 1) * segs
        faces += [(a + k, a + (k + 1) % segs, b + (k + 1) % segs, b + k) for k in range(segs)]
    top, last = len(verts) - 1, 1 + (n_r - 1) * segs
    faces += [(last + k, last + (k + 1) % segs, top) for k in range(segs)]
    mats = list(head.data.materials)
    me = bpy.data.meshes.new(head.data.name + "_classic")
    me.from_pydata([(x * S, y * S, z * S + HEAD_CENTRE) for x, y, z in verts], [], faces)
    for m in mats:
        me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    head.data = me
    for mod in list(head.modifiers):
        if mod.type == "BEVEL":
            head.modifiers.remove(mod)
    face = next((c for c in head.children if c.name.split(".")[0] == "Face"), None)
    if face:
        face.location.z -= FACE_DROP * S       # eyes just above the head centre, like the default Roblox face
        _wrap_face(face)


def _wrap_face(face, n=32):
    """Curved copy of the flat face plane hugging the round head 1 cm out (plane local z points forward)."""
    sx, sz = face.scale.x, face.scale.y          # plane local x -> world x, local y -> world z (rotated 90 deg on X)
    cz = face.location.z
    verts, uvs = [], []
    for j in range(n + 1):
        for i in range(n + 1):
            x, y = i / n - 0.5, j / n - 0.5
            X, Z = x * sx, cz + y * sz                       # head-local metres
            r = _profile_r((Z - HEAD_CENTRE) / S) * S + 0.01
            front = -face.location.y                         # plane sits this far in front of the head axis
            depth = front - (max(r * r - X * X, 0.0)) ** 0.5
            verts.append((x, y, -depth))
            uvs.append((x + 0.5, y + 0.5))
    faces = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i)
             for j in range(n) for i in range(n)]
    me = bpy.data.meshes.new(face.data.name + "_wrap")
    me.from_pydata(verts, [], faces)
    uv = me.uv_layers.new(name="UVMap")
    for li, loop in enumerate(me.loops):
        uv.data[li].uv = uvs[loop.vertex_index]
    for m in face.data.materials:
        me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    face.data = me
