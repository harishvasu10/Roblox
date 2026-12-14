"""Zombie gear for Short #4, from Harish's SensBlox reference frames (2026-12-13 22:49 IST: "zombies exactly like the reference").

The reference horde is made of ordinary people turned: a soldier in a blue-grey helmet and tactical vest, a cop in a
peaked cap, a chef in a tall white hat and apron, a builder in a white hard hat and dirty hi-vis vest, a teen with
headphones, office workers with ID badges, all in torn, faded, layered clothes with moss and dirt on the shoulders
and rips at the knees. These helpers add that gear to a built character; every part is parented to the Head, Torso
or a leg, so it moves with the rig in three.js.

Head frame: x +-0.22, y +-0.21 (front = -Y), z 0 .. 0.42 above the neck. Torso: 2S x 1S x 2S centred, front = -Y.
Spec keys: hat ('chef' | 'cap' | 'helmet' | 'hardhat'), hat_rgb, phones, hivis, tac (vest colour), apron, badge,
moss, rips.
"""
import math

import bpy

import build_characters as bc
import build_short03_cast as c3

S = bc.S
HW, HD, HH = S, S / 2, S


def _prim(kind, name, m, parent, coll, loc, scale, rot=(0, 0, 0), **kw):
    if kind == "cyl":
        bpy.ops.mesh.primitive_cylinder_add(vertices=kw.get("verts", 28), radius=1, depth=1)
    elif kind == "sph":
        bpy.ops.mesh.primitive_uv_sphere_add(segments=kw.get("segs", 28), ring_count=kw.get("rings", 14), radius=1)
    elif kind == "tor":
        bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=kw.get("minor", 0.1), major_segments=40, minor_segments=10)
    ob = bpy.context.active_object
    ob.name = ob.data.name = name
    for v in ob.data.vertices:
        v.co.x *= scale[0]; v.co.y *= scale[1]; v.co.z *= scale[2]
    ob.data.materials.append(m)
    for p in ob.data.polygons:
        p.use_smooth = True
    bc._relink(ob, coll)
    ob.parent = parent
    ob.location = loc
    ob.rotation_euler = rot
    return ob


def chef_hat(name, rgb, head, coll):
    m = bc.mat(f"{name}_chefhat", rgb, 0.95)
    band = bc.mat(f"{name}_chefband", tuple(c * 0.82 for c in rgb), 0.95)
    _prim("cyl", "ChefBand", band, head, coll, (0, 0.01, 0.43), (0.236, 0.228, 0.09))
    _prim("cyl", "ChefTube", m, head, coll, (0, 0.02, 0.56), (0.25, 0.24, 0.2))
    _prim("sph", "ChefPuff", m, head, coll, (0.01, 0.03, 0.68), (0.30, 0.28, 0.12))      # the slumped puffy top
    for k, (x, y) in enumerate(((-0.14, -0.1), (0.13, -0.08), (0.0, 0.14))):
        _prim("sph", f"ChefPleat{k}", m, head, coll, (x, y + 0.02, 0.66), (0.12, 0.12, 0.09))


def peaked_cap(name, rgb, head, coll):
    m = bc.mat(f"{name}_cap", rgb, 0.7)
    dark = bc.mat(f"{name}_capband", tuple(c * 0.5 for c in rgb), 0.6)
    _prim("cyl", "CapBand", dark, head, coll, (0, 0.0, 0.44), (0.236, 0.228, 0.07))
    _prim("cyl", "CapCrown", m, head, coll, (0, 0.02, 0.5), (0.27, 0.26, 0.07), rot=(0.12, 0, 0))
    _prim("cyl", "CapVisor", dark, head, coll, (0, -0.2, 0.41), (0.2, 0.1, 0.012), rot=(-0.25, 0, 0))
    bc.block("CapBadge", (0.05, 0.01, 0.04), (0, 0, 0), bc.mat(f"{name}_capbadge", (0.72, 0.62, 0.32), 0.4), head, loc=(0, -0.235, 0.455), bevel=0.004, coll=coll)


def helmet(name, rgb, head, coll):
    m = bc.mat(f"{name}_helmet", rgb, 0.75)
    _prim("sph", "Helmet", m, head, coll, (0, 0.01, 0.38), (0.262, 0.262, 0.2))
    _prim("cyl", "HelmetRim", m, head, coll, (0, 0.01, 0.37), (0.28, 0.275, 0.022))
    mud = bc.mat(f"{name}_helmetmud", (0.24, 0.20, 0.15), 1.0)
    for k, (x, z) in enumerate(((0.06, 0.48), (0.11, 0.45), (0.08, 0.42))):           # the mud splats on his helmet
        _prim("sph", f"HelmetMud{k}", mud, head, coll, (x, -0.22 + 0.02 * k, z), (0.035, 0.02, 0.03))
    strap = bc.mat(f"{name}_helmetstrap", (0.14, 0.13, 0.12), 0.8)
    for sx in (-1, 1):
        bc.block(f"HelmetStrap{'L' if sx > 0 else 'R'}", (0.02, 0.03, 0.2), (0, 0, 0), strap, head, loc=(sx * 0.225, -0.02, 0.2), bevel=0.004, coll=coll)


def hard_hat(name, rgb, head, coll):
    m = bc.mat(f"{name}_hardhat", rgb, 0.45)
    _prim("sph", "HardHat", m, head, coll, (0, 0.01, 0.42), (0.25, 0.25, 0.16))
    _prim("cyl", "HardHatBrim", m, head, coll, (0, -0.02, 0.4), (0.29, 0.30, 0.018))
    bc.block("HardHatRidge", (0.06, 0.42, 0.05), (0, 0, 0), m, head, loc=(0, 0.01, 0.56), bevel=0.02, coll=coll)


def headphones(name, head, coll):
    m = bc.mat(f"{name}_phones", (0.12, 0.12, 0.13), 0.5)
    pad = bc.mat(f"{name}_phonepad", (0.22, 0.22, 0.24), 0.8)
    _prim("tor", "PhoneBand", m, head, coll, (0, 0.0, 0.25), (0.255, 0.255, 0.255), rot=(0, math.pi / 2, 0), minor=0.09)
    for sx in (-1, 1):
        _prim("cyl", f"PhoneCup{'L' if sx > 0 else 'R'}", pad, head, coll, (sx * 0.235, 0.0, 0.22), (0.085, 0.085, 0.05), rot=(0, math.pi / 2, 0))


def hivis(name, rgb, torso, coll):
    import s4_layers as L
    m = bc.mat(f"{name}_hivis", rgb, 0.8)
    stripe = bc.mat(f"{name}_hivisstripe", (0.72, 0.72, 0.68), 0.35)
    L._panels("Hivis", m, torso, coll, gap=0.16, z0=-HH * 0.8, z1=HH + 0.005, t=0.035, bevel=0.01)
    for zc in (-0.02, -0.18):
        for sx in (-1, 1):
            bc.block(f"HivisStripe{zc}{sx}", (0.24, 0.012, 0.035), (0, 0, 0), stripe, torso, loc=(sx * 0.215, -HD - 0.043, zc), bevel=0.004, coll=coll)
        bc.block(f"HivisStripeBack{zc}", (0.72, 0.012, 0.035), (0, 0, 0), stripe, torso, loc=(0, HD + 0.043, zc), bevel=0.004, coll=coll)


def tac_vest(name, rgb, torso, coll):
    import s4_layers as L
    m = bc.mat(f"{name}_tac", rgb, 0.8)
    dark = bc.mat(f"{name}_tacdark", tuple(c * 0.6 for c in rgb), 0.85)
    L._panels("Tac", m, torso, coll, gap=0.0, z0=-HH * 0.75, z1=HH + 0.005, t=0.06, bevel=0.02)
    for k, (x, z) in enumerate(((-0.2, -0.12), (-0.07, -0.12), (0.07, -0.12), (0.2, -0.12), (0.18, 0.12))):
        bc.block(f"TacPouch{k}", (0.11, 0.05, 0.13), (0, 0, 0), dark, torso, loc=(x, -HD - 0.085, z), bevel=0.012, coll=coll)
    strap = bc.block("TacStrap", (0.06, 0.02, 0.95), (0, 0, 0), bc.mat(f"{name}_strap", (0.30, 0.22, 0.14), 0.8), torso,
                     loc=(0, -HD - 0.075, 0.02), bevel=0.006, coll=coll)
    strap.rotation_euler = (0, 0.75, 0)


def apron(name, rgb, torso, coll):
    m = bc.mat(f"{name}_apron", rgb, 0.95)
    bc.block("Apron", (0.56, 0.02, 0.62), (0, 0, 0), m, torso, loc=(0, -HD - 0.02, -0.18), bevel=0.008, coll=coll)
    bc.block("ApronBib", (0.36, 0.02, 0.26), (0, 0, 0), m, torso, loc=(0, -HD - 0.02, 0.22), bevel=0.008, coll=coll)
    stain = bc.mat(f"{name}_apronstain", (0.42, 0.22, 0.18), 1.0)
    for k, (x, z) in enumerate(((-0.12, -0.05), (0.1, -0.28), (0.04, 0.2))):
        c3.blob(f"ApronStain{k}", (x, -HD - 0.031, z), (0.06, 0.004, 0.045), stain, torso, coll, segs=12, rings=6)


def badge(name, torso, coll, x=0.15):
    card = bc.mat(f"{name}_badge", (0.86, 0.86, 0.84), 0.4)
    ink = bc.mat(f"{name}_badgeink", (0.12, 0.12, 0.14), 0.5)
    bc.block("Badge", (0.1, 0.012, 0.12), (0, 0, 0), card, torso, loc=(x, -HD - 0.07, 0.14), bevel=0.006, coll=coll)
    for k in range(3):
        bc.block(f"BadgeLine{k}", (0.06 - k * 0.012, 0.004, 0.01), (0, 0, 0), ink, torso, loc=(x, -HD - 0.078, 0.12 - k * 0.022), bevel=0, coll=coll)


def moss(name, torso, coll, seed=1):
    """Green growth and grime on the shoulders, like the reference horde."""
    s = [seed * 977 + 5]

    def rr():
        s[0] = (s[0] * 16807) % 2147483647
        return s[0] / 2147483647
    g = bc.mat(f"{name}_moss", (0.30, 0.36, 0.20), 1.0)
    for k in range(5):
        sx = -1 if k % 2 else 1
        c3.blob(f"Moss{k}", (sx * (0.12 + rr() * 0.2), -0.05 + rr() * 0.1, HH + 0.06), (0.06 + rr() * 0.05, 0.08, 0.03), g, torso, coll, segs=10, rings=6)


def rips(name, spec, root, coll, seed=1):
    """Torn knees: skin showing through ragged holes, plus dirt patches on the trousers."""
    skin = bc.mat(f"{name}_ripskin", spec.get("skin", (0.45, 0.52, 0.56)), 0.7)
    dirt = bc.mat(f"{name}_ripdirt", (0.20, 0.17, 0.14), 1.0)
    for k, side in enumerate(("LeftLeg", "RightLeg")):
        leg = c3.child(root, side)
        if leg is None:
            continue
        z = -1.0 * S + (0.06 if (k + seed) % 2 else -0.04)
        c3.blob(f"Rip{side}", (0.0, -0.5 * S - 0.003, z), (0.08, 0.004, 0.06), skin, leg, coll, segs=10, rings=6)
        c3.blob(f"Dirt{side}", (0.03, -0.5 * S - 0.002, z - 0.22), (0.07, 0.004, 0.05), dirt, leg, coll, segs=10, rings=6)


def claw_hands(name, spec, root, coll):
    """v5 (Harish 2026-12-14 refs): big skin-coloured hands with chunky drooping fingers instead of plain arm ends."""
    skin = bc.mat(f"{name}_hand", spec.get("skin", (0.6, 0.66, 0.7)), 0.7)
    for k, side in enumerate(("Left", "Right")):
        arm = c3.child(root, f"{side}Arm")
        if arm is None:
            continue
        bc.block(f"{side}Palm", (0.96 * S, 0.96 * S, 0.42 * S), (0, 0, 0), skin, arm, loc=(0, -0.02 * S, -1.86 * S), bevel=0.03, coll=coll)
        for i, x in enumerate((-0.33, -0.11, 0.11, 0.33)):
            f = bc.block(f"{side}Finger{i}", (0.2 * S, 0.28 * S, 0.46 * S), (0, 0, -0.23 * S), skin, arm,
                         loc=(x * S, -0.12 * S, -2.02 * S), bevel=0.02, coll=coll)
            f.rotation_euler = (-0.45 - 0.12 * ((i + k) % 2), 0, 0)
        th = bc.block(f"{side}Thumb", (0.22 * S, 0.28 * S, 0.4 * S), (0, 0, -0.2 * S), skin, arm,
                      loc=((0.5 if side == "Left" else -0.5) * S * -1, -0.3 * S, -1.8 * S), bevel=0.02, coll=coll)
        th.rotation_euler = (-0.7, 0, 0)


def rags(name, spec, root, coll, seed=1):
    """Torn shirt: ragged strips hanging under the hem and at the cuffs, skin through rips on the sleeves (refs)."""
    s = [seed * 613 + 11]

    def rr():
        s[0] = (s[0] * 16807) % 2147483647
        return s[0] / 2147483647
    shirt = spec.get("shirt", (0.6, 0.6, 0.6))
    under = bc.mat(f"{name}_rag", tuple(min(1, c * 0.5 + 0.42) for c in shirt), 0.95)
    sleeve = bc.mat(f"{name}_ragsleeve", shirt, 0.95)
    skin = bc.mat(f"{name}_ragskin", spec.get("skin", (0.6, 0.66, 0.7)), 0.7)
    torso = c3.child(root, "Torso")
    for k in range(3):                                   # a few uneven strips, not a fringe
        x = (-0.6 + k * 0.55 + (rr() - 0.5) * 0.3) * HW
        L = 0.1 + rr() * 0.22
        r = bc.block(f"Rag{k}", (0.07 + rr() * 0.07, 0.02, L), (0, 0, -L / 2), under, torso, loc=(x, -HD - 0.012, -HH + 0.03), bevel=0.004, coll=coll)
        r.rotation_euler = (0, (rr() - 0.5) * 0.5, 0)
    for side in ("Left", "Right"):
        arm = c3.child(root, f"{side}Arm")
        if arm is None:
            continue
        for k in range(2):
            L = 0.08 + rr() * 0.1
            r = bc.block(f"{side}Cuff{k}", (0.09, 0.02, L), (0, 0, -L / 2), sleeve, arm,
                         loc=((-0.3 + k * 0.3) * S, -0.5 * S - 0.012, -1.58 * S), bevel=0.004, coll=coll)
            r.rotation_euler = (0, (rr() - 0.5) * 0.6, 0)
        c3.blob(f"{side}SleeveRip", ((rr() - 0.5) * 0.2 * S, -0.5 * S - 0.004, -(0.7 + rr() * 0.5) * S), (0.06, 0.004, 0.05), skin, arm, coll, segs=10, rings=6)


def add_gear(name, spec, root, coll):
    head, torso = c3.child(root, "Head"), c3.child(root, "Torso")
    hat = spec.get("hat")
    if hat == "chef":
        chef_hat(name, spec.get("hat_rgb", (0.86, 0.85, 0.82)), head, coll)
    elif hat == "cap":
        peaked_cap(name, spec.get("hat_rgb", (0.16, 0.20, 0.30)), head, coll)
    elif hat == "helmet":
        helmet(name, spec.get("hat_rgb", (0.30, 0.40, 0.52)), head, coll)
    elif hat == "hardhat":
        hard_hat(name, spec.get("hat_rgb", (0.84, 0.83, 0.78)), head, coll)
    if spec.get("phones"):
        headphones(name, head, coll)
    if spec.get("hivis"):
        hivis(name, spec["hivis"], torso, coll)
    if spec.get("tac"):
        tac_vest(name, spec["tac"], torso, coll)
    if spec.get("apron"):
        apron(name, spec["apron"], torso, coll)
    if spec.get("badge"):
        badge(name, torso, coll)
    if spec.get("moss"):
        moss(name, torso, coll, seed=spec.get("moss"))
    if spec.get("rips"):
        rips(name, spec, root, coll, seed=spec.get("rips"))
    if spec.get("skin") and name != "s4_mom_z":
        claw_hands(name, spec, root, coll)
        rags(name, spec, root, coll, seed=len(name) + spec.get("rips", 0))
