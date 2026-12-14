"""Short #3 creature options, round 2 (Harish 2026-12-12: "the giant is kinda not good, try totally different ones").

Four original concepts, each a different take on "the thing hiding in warm rooms":
  s3_cr_thaw     THE THAW: 4.6 m starved slush stalker, endless arms, eyeless head, slit mouth of icicle teeth
  s3_cr_yeti     FROSTBACK: hunched white yeti, shaggy fur clumps, curled horns, glowing ice-blue eyes
  s3_cr_frosty   BIG FROSTY: a 5 m rotten snowman giant, dirty slush balls, tree-branch arms, cracked coal grin
  s3_cr_creeper  CHIMNEY CREEPER: small sooty body on four very long folded limbs, round head with six glowing eyes
All are metaball-sculpted, split into R6-named parts (Torso, Head, LeftArm, RightArm, LeftLeg, RightLeg) with
pivots on the joints so the three.js Character class can pose them.
Run: python blender/build_short03_giants.py [name ...]  ->  ../assets/<name>.glb
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_characters as bc            # noqa: E402
import build_short03_monster as gm       # noqa: E402

B, E, PIV, meta = gm.B, gm.E, gm.PIV, gm.meta


def glow(name, rgb, strength=4.0):
    m = bc.mat(name, rgb, 0.3)
    p = m.node_tree.nodes.get("Principled BSDF")
    lin = tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb)
    for k in ("Emission Color", "Emission"):
        if k in p.inputs:
            p.inputs[k].default_value = (*lin, 1.0)
    if "Emission Strength" in p.inputs:
        p.inputs["Emission Strength"].default_value = strength
    return m


class Rig:
    def __init__(self, name, coll, torso_p, torso_el, skin, res=0.05):
        self.coll, self.res, self.skin = coll, res, skin
        self.root = bpy.data.objects.new(name, None)
        coll.objects.link(self.root)
        self.torso_p = Vector(torso_p)
        PIV["Torso"] = torso_p
        self.torso = meta("Torso", torso_p, torso_el, skin, self.root, coll, res=res)
        self.torso.location = torso_p
        self.parts = {"Torso": self.torso}

    def part(self, nm, pivot, el, mat=None, parent="Torso"):
        PIV[nm] = pivot
        ob = meta(nm, pivot, el, mat or self.skin, self.parts[parent], self.coll, res=self.res)
        ob.location = Vector(pivot) - Vector(PIV[parent])
        self.parts[nm] = ob
        return ob

    def at(self, nm, p):
        """World point -> local point of part nm."""
        return Vector(p) - Vector(PIV[nm])

    def ball(self, nm, label, p, r, material, sq=(1, 1, 1)):
        bc.shell(label, self.at(nm, p), (r * sq[0], r * sq[1], r * sq[2]), lambda x, y, z: True, material,
                 self.parts[nm], self.coll, segs=20, rings=10, subsurf=0)

    def tube(self, nm, label, pts, r0, r1, material):
        bc.lock(label, [self.at(nm, p) for p in pts], r0, r1, material, self.parts[nm], self.coll)

    def finish(self):
        for ob in self.root.children_recursive:
            ob["part"] = ob.name.split(".")[0]
        return self.root


CHAIN_K = 1.0     # thins every chain (limbs/spine) of the creature being built


def chain(a, b, r0, r1, n):
    a, b = Vector(a), Vector(b)
    r0, r1 = r0 * CHAIN_K, r1 * CHAIN_K
    n = max(n, int((b - a).length / (0.3 * min(r0, r1))) + 2)      # dense enough to merge into one smooth limb
    return [B(a.lerp(b, i / (n - 1)), r0 + (r1 - r0) * i / (n - 1)) for i in range(n)]


# ---------------------------------------------------------------------------------------------------------
def thaw(coll, name="s3_cr_thaw", skin_rgb=(0.62, 0.70, 0.78), rough=0.18, eyes=None, grin=False,
         mouth_glow=None, frost=False, teeth_rgb=(0.88, 0.95, 1.0), hollow=False, defined=False):
    skin = bc.mat(f"{name}_skin", skin_rgb, rough)
    dark = glow(f"{name}_mouth", mouth_glow, 3.0) if mouth_glow else bc.mat(f"{name}_mouth", (0.02, 0.02, 0.03), 0.9)
    ice = bc.mat(f"{name}_ice", teeth_rgb, 0.15)
    r = Rig(name, coll, (0, 0, 2.2), [
        E((0, 0.05, 2.3), 0.30, (1.0, 0.8, 1.2)),                 # narrow hips
        *chain((0, 0.05, 2.4), (0, 0.25, 3.5), 0.26, 0.30, 7),    # thin spine, bending forward at the top
        E((0, 0.2, 3.65), 0.42, (1.5, 0.8, 0.6)),                  # bony shoulders
        *[B((sx * 0.16, -0.08, 2.75 + 0.14 * k), 0.09) for sx in (-1, 1) for k in range(4)],   # ribs
        *(_anatomy() if defined else []),
    ], skin, res=0.04 if not defined else 0.03)
    r.part("Head", (0, 0.0, 3.85), [
        *chain((0, 0.15, 3.8), (0, -0.25, 3.95), 0.14, 0.16, 5),   # long neck reaching forward
        E((0, -0.42, 4.05), 0.34, (0.75, 1.0, 1.35)),               # long eyeless skull
        *([("ELLIPSOID", (0, -0.76, 3.93), 0.34, (0.62, 0.75, 0.36), True)] if hollow else []),   # carved open mouth
    ])
    if hollow:
        _hollow_mouth(r, name, ice)
    else:
        r.ball("Head", "Mouth", (0, -0.61, 3.93), 0.22, dark, (1.0, 0.3, 0.32))
        for k in range(11):                                            # thin needle teeth, top and bottom
            x = -0.15 + 0.03 * k
            y = -0.66 + abs(x) * 0.4
            r.tube("Head", f"ToothU{k}", [(x, y, 3.99), (x, y - 0.01, 3.95), (x, y - 0.01, 3.91)], 0.012, 0.002, ice)
            if True:
                r.tube("Head", f"ToothL{k}", [(x, y, 3.85), (x, y - 0.01, 3.88), (x, y - 0.01, 3.92)], 0.011, 0.002, ice)
    for sx in (-1, 1):
        r.ball("Head", f"Socket{sx}", (sx * 0.075, -0.62, 4.2), 0.06, bc.mat(f"{name}_socket", (0.01, 0.01, 0.01), 0.9), (1, 0.4, 0.6))
        if eyes:                                                  # tiny glowing pinpoints deep in the sockets
            r.ball("Head", f"Eye{sx}", (sx * 0.075, -0.655, 4.2), 0.018, glow(f"{name}_eye", eyes, 8.0))
    if grin:                                                      # a too-wide grin of teeth across the skull
        for k in range(13):
            a = math.radians(-60 + 120 * k / 12)                 # grin wraps round the sides of the skull
            r.tube("Head", f"Grin{k}", [(math.sin(a) * 0.2, -0.45 - math.cos(a) * 0.22, 3.99),
                                        (math.sin(a) * 0.2, -0.45 - math.cos(a) * 0.23, 3.93)], 0.012, 0.002, ice)
    if frost:                                                     # pale frost patches on the dark skin
        fm = bc.mat(f"{name}_frost", (0.75, 0.82, 0.90), 0.6)
        for k, (p, rr) in enumerate((((0.35, 0.05, 3.72), 0.16), ((-0.3, 0.1, 3.7), 0.13),                                      ((-0.12, -0.12, 2.9), 0.1), ((0.15, -0.1, 2.55), 0.08))):
            nm = "Head" if p[2] > 4.0 else "Torso"
            r.ball(nm, f"Frost{k}", p, rr, fm, (1, 1, 0.35))
    for side, nm in ((1, "Left"), (-1, "Right")):
        sp = (side * 0.6, 0.2, 3.65)
        r.part(f"{nm}Arm", sp, [
            *chain((side * 0.65, 0.2, 3.55), (side * 0.75, 0.05, 2.3), 0.15, 0.12, 8),
            *chain((side * 0.75, 0.05, 2.3), (side * 0.75, -0.25, 1.0), 0.12, 0.09, 8),
            E((side * 0.75, -0.28, 0.85), 0.14, (0.8, 0.6, 1.2)),
            *([B((side * 0.76, 0.08, 2.32), 0.17),                          # bony elbow
               E((side * 0.7, 0.15, 3.0), 0.17, (0.8, 0.8, 1.6)),            # stringy upper-arm muscle
               E((side * 0.76, -0.1, 1.75), 0.14, (0.8, 0.8, 1.7)),          # forearm
               B((side * 0.75, -0.24, 1.02), 0.12),                          # wrist knob
               *[B((side * 0.75 + (f - 1.5) * 0.05, -0.31, 0.83), 0.06) for f in range(4)]]   # knuckles
              if defined else []),
        ])
        for f in range(4):                                         # long icicle fingers
            a = (f - 1.5) * 0.06
            r.tube(f"{nm}Arm", f"Finger{nm}{f}", [(side * 0.75 + a, -0.3, 0.8), (side * 0.75 + a * 1.6, -0.36, 0.5),
                                                  (side * 0.75 + a * 2, -0.33, 0.2)], 0.035, 0.006, ice)
        hp = (side * 0.2, 0.05, 2.25)
        r.part(f"{nm}Leg", hp, [
            *chain((side * 0.22, 0.05, 2.15), (side * 0.3, -0.15, 1.15), 0.15, 0.11, 7),     # bent knee
            *chain((side * 0.3, -0.15, 1.15), (side * 0.3, 0.1, 0.12), 0.11, 0.09, 7),
            E((side * 0.3, -0.12, 0.07), 0.12, (0.9, 2.0, 0.6)),
            *([B((side * 0.3, -0.2, 1.16), 0.18),                           # knee cap
               E((side * 0.25, -0.05, 1.7), 0.18, (0.85, 0.85, 1.9)),        # thigh
               E((side * 0.3, 0.06, 0.7), 0.14, (0.8, 0.9, 1.8)),            # calf
               B((side * 0.31, 0.08, 0.16), 0.1)]                            # ankle
              if defined else []),
        ])
    for k in range(6):                                              # drips hanging off the shoulders
        sx = -1 if k % 2 else 1
        p = (sx * (0.2 + 0.08 * k), 0.0, 3.55)
        r.tube("Torso", f"Drip{k}", [p, (p[0], p[1] - 0.02, p[2] - 0.15), (p[0], p[1] - 0.02, p[2] - 0.3)], 0.03, 0.004, skin if name != "s3_cr_thaw" else ice)
    return r.finish()


# ---------------------------------------------------------------------------------------------------------
def yeti(coll):
    fur = bc.mat("yeti_fur", (0.92, 0.93, 0.96), 0.9)
    face = bc.mat("yeti_face", (0.20, 0.24, 0.32), 0.6)
    horn = bc.mat("yeti_horn", (0.30, 0.26, 0.24), 0.5)
    eye = glow("yeti_eye", (0.45, 0.85, 1.0), 6.0)
    claw = bc.mat("yeti_claw", (0.12, 0.12, 0.14), 0.4)

    def shag(c, rx, ry, rz, n, r0, seed):      # fur clumps scattered over an ellipsoid
        out = []
        for i in range(n):
            u = (i * 0.618 + seed) % 1.0
            v = (i * 0.414 + seed * 0.3) % 1.0
            az, el = 2 * math.pi * u, math.asin(2 * v - 1)
            out.append(B((c[0] + rx * math.cos(el) * math.cos(az), c[1] + ry * math.cos(el) * math.sin(az),
                          c[2] + rz * math.sin(el)), r0))
        return out
    r = Rig("s3_cr_yeti", coll, (0, 0, 1.4), [
        E((0, 0.0, 1.6), 0.8, (1.0, 0.85, 0.9)),
        E((0, 0.15, 2.5), 1.05, (1.15, 0.95, 0.75)),               # huge hunched back
        *shag((0, 0.1, 2.2), 0.95, 0.75, 0.9, 40, 0.28, 0.13),
    ], fur, res=0.05)
    r.part("Head", (0, -0.45, 2.85), [
        E((0, -0.75, 2.9), 0.45, (1.0, 0.95, 0.9)),
        *shag((0, -0.7, 3.0), 0.42, 0.4, 0.38, 14, 0.16, 0.4),
        *[B((x, -0.95, 2.62 - abs(x) * 0.5), 0.12) for x in (-0.2, -0.08, 0.06, 0.18)],   # shaggy beard
    ])
    r.ball("Head", "Face", (0, -1.07, 2.92), 0.3, face, (1.0, 0.25, 0.75))
    for sx in (-1, 1):
        r.ball("Head", f"Eye{sx}", (sx * 0.12, -1.15, 3.0), 0.06, eye, (1, 0.5, 0.7))
        r.tube("Head", f"Horn{sx}", [(sx * 0.3, -0.7, 3.25), (sx * 0.62, -0.6, 3.5), (sx * 0.75, -0.85, 3.7),
                                     (sx * 0.6, -1.0, 3.6)], 0.11, 0.02, horn)
    r.ball("Head", "Mouth", (0, -1.16, 2.75), 0.11, claw, (1.0, 0.4, 0.35))
    for side, nm in ((1, "Left"), (-1, "Right")):
        sp = (side * 1.0, -0.1, 2.75)
        r.part(f"{nm}Arm", sp, [
            *chain((side * 1.1, -0.1, 2.6), (side * 1.3, -0.35, 1.4), 0.42, 0.35, 6),
            *chain((side * 1.3, -0.35, 1.4), (side * 1.3, -0.5, 0.45), 0.35, 0.3, 5),
            E((side * 1.3, -0.55, 0.3), 0.32, (1.0, 1.1, 0.7)),
        ], fur)
        for f in range(3):
            x = side * 1.3 + (f - 1) * 0.13
            r.tube(f"{nm}Arm", f"Claw{nm}{f}", [(x, -0.75, 0.3), (x, -0.9, 0.22), (x, -0.95, 0.08)], 0.05, 0.008, claw)
        hp = (side * 0.5, 0, 1.3)
        r.part(f"{nm}Leg", hp, [
            *chain((side * 0.5, 0, 1.15), (side * 0.6, -0.1, 0.35), 0.45, 0.35, 5),
            E((side * 0.62, -0.3, 0.12), 0.3, (1.1, 1.5, 0.6)),
        ], fur)
    return r.finish()


# ---------------------------------------------------------------------------------------------------------
def frosty(coll):
    snow = bc.mat("frosty_snow", (0.80, 0.80, 0.76), 0.95)         # old grey-yellow street snow
    dirt = bc.mat("frosty_dirt", (0.45, 0.40, 0.33), 0.95)
    coal = bc.mat("frosty_coal", (0.06, 0.06, 0.07), 0.6)
    wood = bc.mat("frosty_wood", (0.30, 0.20, 0.12), 0.85)
    carrot = bc.mat("frosty_carrot", (0.85, 0.40, 0.10), 0.6)
    hat = bc.mat("frosty_hat", (0.10, 0.10, 0.12), 0.7)
    band = bc.mat("frosty_band", (0.55, 0.08, 0.10), 0.7)
    ember = glow("frosty_ember", (1.0, 0.45, 0.1), 5.0)
    r = Rig("s3_cr_frosty", coll, (0, 0, 1.2), [
        E((0, 0, 1.25), 1.25, (1.0, 0.95, 0.85)),                  # base ball (lumpy)
        B((0.6, -0.6, 1.0), 0.45), B((-0.7, 0.3, 1.5), 0.4),
        E((0, -0.05, 2.75), 0.95, (1.0, 0.95, 0.95)),              # middle ball
        B((0.45, -0.55, 3.0), 0.3),
        B((0, -0.05, 3.55), 0.6),                                  # neck: head sits on the body
    ], snow, res=0.06)
    for k, (x, z) in enumerate(((0.5, 1.6), (-0.4, 0.9), (0.2, 2.4), (-0.6, 2.9))):   # dirt smears
        r.ball("Torso", f"Dirt{k}", (x, -1.0 + abs(x) * 0.25, z), 0.28, dirt, (1, 0.12, 0.6))
    for k, z in enumerate((3.2, 2.85, 2.5, 1.9)):                   # coal buttons, one missing
        if k != 3:
            r.ball("Torso", f"Button{k}", (0, -0.93 + (3.2 - z) * 0.05, z), 0.1, coal, (1, 0.6, 1))
    r.part("Head", (0, -0.05, 3.6), [
        E((0, -0.05, 4.15), 0.72, (1.0, 0.95, 0.95)),
        B((-0.35, -0.3, 4.55), 0.25),
    ], snow)
    for sx in (-1, 1):                                              # cracked coal eyes with embers
        r.ball("Head", f"Eye{sx}", (sx * 0.24, -0.66, 4.3), 0.13, coal, (1, 0.5, 1.1))
        r.ball("Head", f"Ember{sx}", (sx * 0.24, -0.72, 4.29), 0.04, ember, (1, 0.5, 1))
    for k in range(9):                                              # jagged coal grin
        a = math.radians(-60 + 15 * k)
        r.ball("Head", f"Grin{k}", (math.sin(a) * 0.42, -0.62 + abs(math.sin(a)) * 0.15, 3.95 - math.cos(a) * 0.08 + 0.05),
               0.055 + 0.02 * (k % 2), coal, (1, 0.6, 1.2))
    r.tube("Head", "Carrot", [(0, -0.68, 4.12), (0.05, -0.9, 4.06), (0.18, -1.05, 3.92)], 0.09, 0.015, carrot)
    bc.block("HatBrim", (1.2, 1.2, 0.08), (0, 0, 0), hat, r.parts["Head"], loc=r.at("Head", (0.05, -0.02, 4.72)), bevel=0.03, coll=coll)
    bc.block("HatTop", (0.8, 0.8, 0.7), (0, 0, 0), hat, r.parts["Head"], loc=r.at("Head", (0.05, -0.02, 5.1)), bevel=0.03, coll=coll)
    bc.block("HatBand", (0.82, 0.82, 0.14), (0, 0, 0), band, r.parts["Head"], loc=r.at("Head", (0.05, -0.02, 4.84)), bevel=0.02, coll=coll)
    for side, nm in ((1, "Left"), (-1, "Right")):                  # tree-branch arms ending in twig claws
        sp = (side * 0.8, -0.05, 3.0)
        r.part(f"{nm}Arm", sp, [B((side * 0.85, -0.05, 3.0), 0.22)], snow)
        r.tube(f"{nm}Arm", f"Branch{nm}", [(side * 0.85, -0.05, 3.0), (side * 1.6, -0.2, 2.6), (side * 2.0, -0.4, 1.7),
                                           (side * 2.1, -0.5, 1.0)], 0.13, 0.05, wood)
        for f in range(4):
            a = (f - 1.5) * 0.35
            r.tube(f"{nm}Arm", f"Twig{nm}{f}", [(side * 2.1, -0.5, 1.05), (side * (2.1 + 0.15 * math.sin(a)), -0.6 - 0.1 * math.cos(a), 0.7),
                                                (side * (2.1 + 0.3 * math.sin(a)), -0.75, 0.45)], 0.045, 0.008, wood)
        r.tube(f"{nm}Arm", f"Twig{nm}up", [(side * 1.6, -0.2, 2.6), (side * 1.85, -0.25, 3.0), (side * 1.9, -0.3, 3.3)], 0.05, 0.01, wood)
        hp = (side * 0.5, 0, 0.6)
        r.part(f"{nm}Leg", hp, [E((side * 0.55, -0.1, 0.3), 0.42, (1.0, 1.2, 0.75))], snow)
    return r.finish()


# ---------------------------------------------------------------------------------------------------------
def creeper(coll):
    soot = bc.mat("creeper_soot", (0.16, 0.15, 0.17), 0.8)
    ash = bc.mat("creeper_ash", (0.40, 0.38, 0.40), 0.9)
    eye = glow("creeper_eye", (1.0, 0.85, 0.35), 6.0)
    teeth = bc.mat("creeper_teeth", (0.92, 0.90, 0.82), 0.4)
    mouth = bc.mat("creeper_mouth", (0.35, 0.05, 0.07), 0.7)
    r = Rig("s3_cr_creeper", coll, (0, 0, 2.2), [
        E((0, 0.2, 2.3), 0.45, (0.9, 1.4, 0.8)),                   # small long body, held high
        *chain((0, 0.6, 2.3), (0, 1.1, 2.0), 0.2, 0.06, 6),        # tail of soot
    ], soot, res=0.035)
    r.part("Head", (0, -0.25, 2.45), [E((0, -0.55, 2.55), 0.42, (1.0, 0.95, 0.9))], soot)
    for k, (x, z, rr) in enumerate(((-0.13, 2.72, 0.07), (0.13, 2.72, 0.07), (-0.27, 2.62, 0.05), (0.27, 2.62, 0.05),
                                     (-0.07, 2.86, 0.04), (0.07, 2.86, 0.04))):
        r.ball("Head", f"Eye{k}", (x, -0.9 + abs(x) * 0.35, z), rr, eye, (1, 0.6, 1))
    r.ball("Head", "Mouth", (0, -0.86, 2.4), 0.24, mouth, (1.0, 0.3, 0.35))
    for k in range(10):
        x = -0.2 + 0.044 * k
        r.tube("Head", f"Tooth{k}", [(x, -0.92, 2.48), (x, -0.94, 2.42)], 0.02, 0.004, teeth)
        r.tube("Head", f"ToothL{k}", [(x, -0.92, 2.32), (x, -0.94, 2.38)], 0.02, 0.004, teeth)
    for side, nm in ((1, "Left"), (-1, "Right")):                  # front limbs: long, folded high like a spider
        sp = (side * 0.3, -0.1, 2.35)
        r.part(f"{nm}Arm", sp, [
            *chain((side * 0.35, -0.1, 2.35), (side * 1.2, -0.5, 3.4), 0.17, 0.13, 9),
            *chain((side * 1.2, -0.5, 3.4), (side * 1.6, -1.0, 0.1), 0.13, 0.07, 14),
        ], soot)
        hp = (side * 0.3, 0.45, 2.2)
        r.part(f"{nm}Leg", hp, [
            *chain((side * 0.35, 0.45, 2.2), (side * 1.4, 0.9, 3.2), 0.17, 0.13, 9),
            *chain((side * 1.4, 0.9, 3.2), (side * 1.8, 1.3, 0.1), 0.13, 0.07, 14),
        ], soot)
        for k in range(3):
            t = 0.3 + 0.2 * k
            p = Vector((side * 1.2, -0.5, 3.4)).lerp(Vector((side * 1.6, -1.0, 0.1)), t)
            r.ball(f"{nm}Arm", f"Ash{nm}{k}", p, 0.11, ash, (1, 1, 0.6))
    return r.finish()


def _anatomy():
    """Readable starved anatomy for the torso: ribcage, rib arcs, sternum, collarbones, shoulder blades,
    spine bumps, pelvis bones, sunken belly line. All world coordinates (torso is built around them)."""
    el = [E((0, -0.02, 3.1), 0.36, (0.95, 0.75, 1.05)),                 # ribcage volume
          E((0, -0.04, 3.42), 0.40, (1.2, 0.72, 0.62)),                  # upper chest filled up to the shoulders
          E((0.2, -0.1, 3.38), 0.22, (1.0, 0.65, 0.8)), E((-0.2, -0.1, 3.38), 0.22, (1.0, 0.65, 0.8))]   # flat bony pecs
    for k in range(5):                                                   # rib arcs wrapping the front
        z = 3.32 - 0.13 * k
        w = 0.30 - 0.012 * k
        for j in range(5):
            a = math.radians(25 + 26 * j)
            for sx in (-1, 1):
                el.append(B((sx * w * math.sin(a), -0.05 - w * 0.75 * math.cos(a) + 0.12, z - 0.03 * j), 0.06))
    el += chain((0, -0.2, 3.45), (0, -0.21, 2.85), 0.07, 0.06, 6)       # sternum
    for sx in (-1, 1):
        el += chain((sx * 0.05, -0.12, 3.52), (sx * 0.52, 0.08, 3.64), 0.07, 0.07, 7)   # collarbones
        el.append(E((sx * 0.25, 0.36, 3.35), 0.2, (1.0, 0.45, 1.3)))    # shoulder blades
        el.append(B((sx * 0.22, -0.06, 2.38), 0.13))                     # hip bones
    el += [B((0, 0.34 - 0.01 * k, 2.45 + 0.13 * k), 0.075) for k in range(9)]   # spine bumps
    return el


def _hollow_mouth(r, name, ice):
    """Open cavity carved in the skull (negative metaball), dark-red throat at the back, two rows of sharp teeth
    standing on the rim: long canines, shorter teeth between, the lower row staggered between the upper."""
    throat = bc.mat(f"{name}_throat", (0.16, 0.03, 0.04), 0.8)
    r.ball("Head", "Throat", (0, -0.50, 3.93), 0.15, throat, (1.0, 0.5, 0.45))
    r.ball("Head", "Tongue", (0, -0.56, 3.875), 0.08, bc.mat(f"{name}_tongue", (0.35, 0.08, 0.10), 0.6), (1.2, 1.0, 0.35))

    def rim(x, z):                       # just inside the skull surface at the mouth edge
        y = -0.42 - 0.235 * math.sqrt(max(0.0, 1 - (x / 0.19) ** 2))
        return y + 0.025
    for k in range(9):                   # upper row
        x = -0.128 + 0.032 * k
        canine = k in (1, 7)
        ln = 0.085 if canine else 0.05
        y, z0 = rim(x, 4.01), 4.012 - abs(x) * 0.06
        r.tube("Head", f"ToothU{k}", [(x, y, z0), (x, y + 0.004, z0 - ln * 0.5), (x * 0.97, y + 0.01, z0 - ln)],
               0.016 if canine else 0.013, 0.0015, ice)
    for k in range(8):                   # lower row, between the upper teeth
        x = -0.112 + 0.032 * k
        canine = k in (0, 7)
        ln = 0.07 if canine else 0.042
        y, z0 = rim(x, 3.85), 3.848 + abs(x) * 0.05
        r.tube("Head", f"ToothL{k}", [(x, y, z0), (x, y + 0.004, z0 + ln * 0.5), (x * 0.97, y + 0.01, z0 + ln)],
               0.015 if canine else 0.012, 0.0015, ice)


def thaw_variant(**kw):
    def fn(coll):
        global CHAIN_K
        CHAIN_K = kw.pop("thin", 1.0) if "thin" in kw else 1.0
        try:
            return thaw(coll, **kw)
        finally:
            CHAIN_K = 1.0
    return fn


# Harish 2026-12-12: The Thaw hides in dark rooms -> lean, dark, creepy versions
THAW_DARK = {
    "s3_th_shadow": dict(name="s3_th_shadow", skin_rgb=(0.07, 0.08, 0.11), rough=0.15, thin=0.78, teeth_rgb=(0.80, 0.82, 0.80)),
    "s3_th_pale_eyes": dict(name="s3_th_pale_eyes", skin_rgb=(0.11, 0.11, 0.13), rough=0.35, thin=0.72, eyes=(0.95, 0.95, 1.0),
                            grin=True, teeth_rgb=(0.85, 0.83, 0.76)),
    # FINAL creature (Harish 2026-12-12): Pale Eyes + hollow open mouth with structured teeth
    "s3_thaw": dict(name="s3_thaw", skin_rgb=(0.15, 0.15, 0.18), rough=0.3, thin=0.95, eyes=(0.95, 0.95, 1.0),
                    hollow=True, defined=True, teeth_rgb=(0.90, 0.88, 0.80)),
    "s3_th_frostbite": dict(name="s3_th_frostbite", skin_rgb=(0.14, 0.17, 0.22), rough=0.2, thin=0.8, eyes=(0.45, 0.85, 1.0),
                            mouth_glow=(0.30, 0.65, 1.0), frost=True),
}

BUILDERS = {**{k: thaw_variant(**dict(v)) for k, v in THAW_DARK.items()}, "s3_cr_thaw": thaw, "s3_cr_yeti": yeti, "s3_cr_frosty": frosty, "s3_cr_creeper": creeper}


def main(names):
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    for name, fn in BUILDERS.items():
        if names and name not in names:
            continue
        coll = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(coll)
        PIV.clear()
        root = fn(coll)
        bc.export(root, bc.ASSETS / f"{name}.glb")
        for ob in [root] + list(root.children_recursive):
            ob.name = f"{name}:{ob['part']}" if "part" in ob else ob.name + "_done"
        root.location.x = 20
        print("exported", name)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    main(set(argv))
