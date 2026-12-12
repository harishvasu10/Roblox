"""Short #3 ("Never Smash A Snowman"): cast look options (4 per person) + Mister Buttons snowman looks.

Same R6-style rig as build_characters.py. Exports ../assets/s3_<look>.glb.
New wardrobe: short sculpted hair (sidepart, buzz, bun, ponytail, twintails, curly), scarf, earmuffs,
glasses, mittens. Prints come from tools/make_short03_prints.py (run it first).

Run in Blender: Scripting tab -> Open -> Run Script (only ADDS a "Cast3" collection).
Headless: python blender/build_short03_cast.py [look_name ...]
"""
import math
import random
import sys
from pathlib import Path

import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_characters as bc   # noqa: E402

ASSETS, S = bc.ASSETS, bc.S
SKIN = (0.96, 0.78, 0.60)
BOOTS = ((0.35, 0.22, 0.14), (0.20, 0.13, 0.08))


def P(**kw):
    base = dict(scale=1.0, skin=SKIN, hood=False, sleeves=True, hair_style="none")
    base.update(kw)
    return base


LOOKS = {
    # Jake, the narrator (big brother, ~12)
    "s3_jake_1": P(shirt=(0.78, 0.16, 0.16), pants=(0.22, 0.33, 0.55), hair=(0.22, 0.13, 0.07), hair_style="tufts",
                   hat="beanie", hat_color=(0.12, 0.18, 0.38), print="s3_puffer_red", shoes=BOOTS),
    "s3_jake_2": P(shirt=(0.27, 0.37, 0.24), pants=(0.18, 0.18, 0.22), hair=(0.30, 0.18, 0.08), s3_hair="sidepart",
                   print="s3_parka_green", scarf=(0.93, 0.50, 0.12), shoes=((0.95, 0.95, 0.93), (0.75, 0.1, 0.1))),
    "s3_jake_3": P(shirt=(0.16, 0.29, 0.59), pants=(0.25, 0.25, 0.30), hair=(0.06, 0.05, 0.05), s3_hair="curly",
                   print="s3_xmas_blue", earmuffs=(0.85, 0.15, 0.18), shoes=BOOTS),
    "s3_jake_4": P(shirt=(0.94, 0.75, 0.16), pants=(0.20, 0.26, 0.42), hair=(0.55, 0.36, 0.18), s3_hair="buzz",
                   hat="beanie", hat_color=(0.15, 0.50, 0.30), print="s3_puffer_yellow", mittens=(0.15, 0.50, 0.30),
                   shoes=((0.15, 0.15, 0.17), (0.95, 0.85, 0.2))),
    # Mia, the little sister (6)
    "s3_mia_1": P(scale=0.78, shirt=(0.94, 0.51, 0.67), pants=(0.16, 0.17, 0.24), hair=(0.30, 0.15, 0.07),
                  hair_style="long", hat="beanie", hat_color=(0.96, 0.95, 0.93), print="s3_puffer_pink",
                  mittens=(0.96, 0.95, 0.93), shoes=((0.97, 0.96, 0.95), (0.95, 0.45, 0.6))),
    "s3_mia_2": P(scale=0.78, shirt=(0.47, 0.31, 0.63), pants=(0.20, 0.18, 0.28), hair=(0.62, 0.40, 0.18),
                  s3_hair="twintails", print="s3_parka_purple", scarf=(0.98, 0.85, 0.25), shoes=BOOTS),
    "s3_mia_3": P(scale=0.78, shirt=(0.73, 0.14, 0.18), pants=(0.16, 0.17, 0.24), hair=(0.30, 0.15, 0.07),
                  hair_style="long", bow=(0.20, 0.55, 0.30), skirt=(0.13, 0.30, 0.20), print="s3_xmas_red",
                  shoes=((0.97, 0.96, 0.95), (0.85, 0.2, 0.25))),
    "s3_mia_4": P(scale=0.78, shirt=(0.47, 0.80, 0.70), pants=(0.25, 0.25, 0.35), hair=(0.08, 0.06, 0.05),
                  s3_hair="ponytail", print="s3_puffer_mint", earmuffs=(0.95, 0.55, 0.70),
                  mittens=(0.95, 0.55, 0.70), shoes=((0.95, 0.6, 0.7), (0.9, 0.9, 0.9))),
    # Dad
    "s3_dad_1": P(scale=1.08, shirt=(0.69, 0.14, 0.14), pants=(0.22, 0.27, 0.40), hair=(0.22, 0.13, 0.07),
                  s3_hair="sidepart", print="s3_flannel_red", shoes=BOOTS),
    "s3_dad_2": P(scale=1.08, shirt=(0.14, 0.18, 0.29), pants=(0.25, 0.25, 0.28), hair=(0.06, 0.05, 0.05),
                  s3_hair="sidepart", print="s3_coat_navy", scarf=(0.55, 0.55, 0.58), shoes=((0.1, 0.1, 0.1), (0.1, 0.1, 0.1))),
    "s3_dad_3": P(scale=1.08, shirt=(0.16, 0.22, 0.37), pants=(0.30, 0.25, 0.20), hair=(0.35, 0.22, 0.10),
                  hair_style="tufts", hat="beanie", hat_color=(0.45, 0.30, 0.18), print="s3_parka_navy",
                  mittens=(0.12, 0.12, 0.14), shoes=BOOTS),
    "s3_dad_4": P(scale=1.08, shirt=(0.59, 0.59, 0.61), pants=(0.20, 0.22, 0.30), hair=(0.10, 0.08, 0.06),
                  s3_hair="buzz", print="s3_vest_grey", glasses=(0.1, 0.1, 0.1), shoes=BOOTS),
    # Mrs. Holt, the old neighbour
    "s3_holt_1": P(scale=0.96, skin=(0.93, 0.80, 0.70), shirt=(0.20, 0.39, 0.27), pants=(0.20, 0.20, 0.22),
                   hair=(0.78, 0.78, 0.80), s3_hair="bun", print="s3_coat_green", glasses=(0.55, 0.45, 0.2),
                   shoes=((0.1, 0.1, 0.1), (0.1, 0.1, 0.1))),
    "s3_holt_2": P(scale=0.96, skin=(0.93, 0.80, 0.70), shirt=(0.65, 0.51, 0.75), pants=(0.25, 0.22, 0.30),
                   hair=(0.92, 0.92, 0.94), s3_hair="curly", skirt=(0.30, 0.25, 0.38), print="s3_cardigan_lilac",
                   shoes=((0.3, 0.2, 0.15), (0.3, 0.2, 0.15))),
    "s3_holt_3": P(scale=0.96, skin=(0.93, 0.80, 0.70), shirt=(0.47, 0.31, 0.20), pants=(0.20, 0.20, 0.22),
                   hair=(0.70, 0.70, 0.72), hair_style="tufts", hat="beanie", hat_color=(0.60, 0.12, 0.15),
                   print="s3_coat_brown", scarf=(0.85, 0.80, 0.70), glasses=(0.1, 0.1, 0.1), shoes=BOOTS),
    "s3_holt_4": P(scale=0.96, skin=(0.62, 0.42, 0.30), shirt=(0.43, 0.12, 0.18), pants=(0.20, 0.20, 0.22),
                   hair=(0.85, 0.85, 0.87), s3_hair="bun", print="s3_xmas_maroon", earmuffs=(0.25, 0.45, 0.30),
                   shoes=((0.1, 0.1, 0.1), (0.1, 0.1, 0.1))),
}

# Round 2 (Harish 2026-12-12): Jake = spiky hair + ribbed knit sweater from his reference, new colours (3 options);
# Mia = blonde high pigtails with pink bobbles, floral blouse + denim overalls; Dad = D1 + scarf + round glasses.
LOOKS2 = {
    "s3_jake_a": P(shirt=(0.92, 0.89, 0.80), pants=(0.16, 0.20, 0.36), hair=(0.35, 0.20, 0.10), s3_hair="spiky",
                   print="s3_knit_cream", shoes=((0.95, 0.95, 0.93), (0.2, 0.3, 0.6))),
    "s3_jake_b": P(shirt=(0.58, 0.74, 0.90), pants=(0.36, 0.26, 0.18), hair=(0.07, 0.06, 0.06), s3_hair="spiky",
                   print="s3_knit_sky", shoes=((0.95, 0.95, 0.93), (0.55, 0.35, 0.2))),
    "s3_jake_c": P(shirt=(0.69, 0.18, 0.20), pants=(0.30, 0.31, 0.34), hair=(0.93, 0.78, 0.40), s3_hair="spiky",
                   print="s3_knit_red", shoes=((0.95, 0.95, 0.93), (0.75, 0.1, 0.1))),
    "s3_jake_c2": P(shirt=(0.69, 0.18, 0.20), pants=(0.30, 0.31, 0.34), hair=(0.93, 0.78, 0.40), s3_hair="shaggy",
                    print="s3_knit_red", shoes=((0.95, 0.95, 0.93), (0.75, 0.1, 0.1))),
    **{f"s3_hair_{k:02d}": P(shirt=(0.69, 0.18, 0.20), pants=(0.30, 0.31, 0.34), hair=(0.93, 0.78, 0.40), print="s3_knit_red",
                             shoes=((0.95, 0.95, 0.93), (0.75, 0.1, 0.1)), **st)
       for k, st in enumerate([dict(s3_hair="shaggy"), dict(s3_hair="spiky"), dict(s3_hair="sidepart"), dict(s3_hair="buzz"),
                               dict(s3_hair="curly"), dict(s3_hair="mohawk"), dict(s3_hair="curtains"), dict(s3_hair="swoop"),
                               dict(s3_hair="quiff"), dict(hair_style="messy")], 1)},
    **{f"s3_mhair_{k:02d}": P(shirt=(0.69, 0.18, 0.20), pants=(0.30, 0.31, 0.34), hair=(0.93, 0.78, 0.40), print="s3_knit_red",
                              shoes=((0.95, 0.95, 0.93), (0.75, 0.1, 0.1)), mesh_hair=st)
       for k, st in enumerate(["ref_shaggy", "spiky_up", "side_sweep", "middle_part", "messy_fluffy", "mullet",
                               "emo_fringe", "short_crop", "wolf_cut", "faux_hawk"], 1)},
    # FINAL Jake (Harish 2026-12-12): Jake C colours + Curly Puffs UGC hair (was s3_uhair_09)
    "s3_jake": P(shirt=(0.69, 0.18, 0.20), pants=(0.30, 0.31, 0.34), hair=(0.93, 0.78, 0.40), print="s3_knit_red",
                 shoes=((0.95, 0.95, 0.93), (0.75, 0.1, 0.1)), ugc_hair="curly_puffs"),
    # Round 4 (Harish: "study our competitors' hairstyles"): smooth sculpted UGC hair (blender/s3_ugchair.py)
    **{f"s3_uhair_{k:02d}": P(shirt=(0.69, 0.18, 0.20), pants=(0.30, 0.31, 0.34), hair=(0.93, 0.78, 0.40), print="s3_knit_red",
                              shoes=((0.95, 0.95, 0.93), (0.75, 0.1, 0.1)), ugc_hair=st)
       for k, st in enumerate(["ref_flicks", "big_wave", "side_swoop", "messy_top", "bowl_bob", "spiky_up",
                               "curtains", "slick_back", "curly_puffs", "long_fringe"], 1)},
    "s3_mia_5": P(scale=0.78, skin=(0.96, 0.80, 0.62), shirt=(0.98, 0.96, 0.89), pants=(0.27, 0.41, 0.65),
                  hair=(0.98, 0.80, 0.30), s3_hair="highpigtails", bobbles=(0.95, 0.35, 0.55), sleeves=False,
                  print="s3_overalls", shoes=((0.97, 0.96, 0.95), (0.95, 0.45, 0.6))),
    "s3_dad_5": P(scale=1.08, shirt=(0.69, 0.14, 0.14), pants=(0.22, 0.27, 0.40), hair=(0.22, 0.13, 0.07),
                  s3_hair="sidepart", print="s3_flannel_red", scarf=(0.55, 0.55, 0.58), glasses=(0.12, 0.12, 0.12), shoes=BOOTS),
}

SNOWMEN = {
    "s3_buttons": dict(scarf=(0.80, 0.12, 0.14), hat=None, haunted=True),   # both faces inside: FaceNormal / FaceHaunted
    "s3_buttons_1": dict(scarf=(0.80, 0.12, 0.14), hat=None),            # Mom's red scarf
    "s3_buttons_2": dict(scarf=(0.80, 0.12, 0.14), hat="beanie", hat_color=(0.94, 0.51, 0.67)),   # Mia's pink beanie
    "s3_buttons_3": dict(scarf=(0.20, 0.35, 0.65), hat="tophat"),
}


def child(root, part):
    for ob in root.children_recursive:
        if ob.get("part") == part or ob.name == part:
            return ob
    return None


def blob(name, center, radii, material, parent, coll, segs=24, rings=12):
    return bc.shell(name, center, radii, lambda x, y, z: True, material, parent, coll, segs=segs, rings=rings, subsurf=0)


def hair_extra(name, spec, head, coll):
    style = spec.get("s3_hair")
    if not style:
        return
    hair = bc.mat(f"{name}_hair3", spec["hair"], 0.45)
    pts = bc.head_points(head)
    c = (0, 0.01, 0.24)
    R = bc.fit_ellipsoid(pts, c, (0.23, 0.225, 0.2), zmin=0.05, margin=1.03)

    def surf(az, el, k=1.0):
        a, e = math.radians(az), math.radians(el)
        return Vector((c[0] + math.sin(a) * math.cos(e) * R.x * k, c[1] + math.cos(a) * math.cos(e) * R.y * k,
                       c[2] + math.sin(e) * R.z * k))

    # short scalp: above the ears, face left open
    low = -0.05 if style != "buzz" else 0.0
    kk = 1.0 if style != "buzz" else 0.97
    bc.shell("HairCap", c, R * kk, lambda x, y, z: not (y < -0.35 and z < 0.6) and z > low, hair, head, coll)
    if style == "sidepart":
        for i in range(8):
            az = 150 + 60 * i / 7
            top = surf(az - 150 + 20, 75, 1.02)
            mid = surf(az, 45, 1.1)
            end = Vector((mid.x * 1.15 + 0.02, mid.y * 0.95, mid.z - 0.01))
            bc.lock(f"Sweep{i}", [top, mid, end], 0.05, 0.02, hair, head, coll)
    if style == "bun":
        p = surf(0, 50, 1.12)
        blob("Bun", (p.x, p.y + 0.02, p.z + 0.02), (0.085, 0.08, 0.08), hair, head, coll)
    if style == "ponytail":
        base = surf(0, 35, 1.05)
        blob("TieBand", (base.x, base.y + 0.01, base.z), (0.035, 0.03, 0.035), bc.mat(f"{name}_tie", (0.9, 0.3, 0.45), 0.5), head, coll)
        for i, dx in enumerate((-0.02, 0.0, 0.02)):
            pts_ = [base, Vector((base.x + dx, base.y + 0.10, base.z - 0.05)), Vector((base.x + dx * 1.5, base.y + 0.12, base.z - 0.25)),
                    Vector((base.x + dx, base.y + 0.10, base.z - 0.42))]
            bc.lock(f"Pony{i}", pts_, 0.05, 0.012, hair, head, coll)
    if style == "twintails":
        for side in (-1, 1):
            base = surf(side * 105, 20, 1.04)
            out = Vector((base.x * 1.25, base.y + 0.03, base.z - 0.06))
            for i, dy in enumerate((-0.015, 0.015)):
                bc.lock(f"Twin{side}{i}", [base, out, Vector((base.x * 1.3, base.y + dy, base.z - 0.25)),
                                           Vector((base.x * 1.2, base.y + dy, base.z - 0.38))], 0.045, 0.012, hair, head, coll)
            blob(f"TwinTie{side}", (base.x * 1.08, base.y, base.z), (0.03, 0.03, 0.03), bc.mat(f"{name}_tie", (0.98, 0.85, 0.25), 0.5), head, coll)
    if style == "spiky":
        rnd = random.Random(9)
        for i in range(26):
            az = rnd.uniform(-150, 150) if i > 6 else 150 + 60 * i / 6
            el = rnd.uniform(25, 80) if i > 6 else rnd.uniform(35, 55)
            p0 = surf(az, el, 0.98)
            n = (p0 - Vector(c)).normalized()
            fwd = Vector((0, -0.6, 0.15)) if abs(az) > 120 else Vector((0, 0.25, 0.35))
            tip = p0 + (n * 0.12 + fwd * 0.06) * rnd.uniform(0.9, 1.3)
            bc.lock(f"Spike{i}", [p0, p0 + n * 0.05, tip], 0.055, 0.006, hair, head, coll)
    if style == "shaggy":
        # Harish's reference: thick choppy locks falling over the forehead and ears, a few cowlicks up top
        bc.shell("HairVolume", c, R * 1.05, lambda x, y, z: not (y < -0.35 and z < 0.55) and z > 0.0, hair, head, coll)
        for i in range(8):                                     # bangs, swept a little to one side
            x = -0.19 + 0.38 * i / 7
            top = surf(180 + 55 * x / 0.19, 72, 1.04)
            mid = Vector((x * 1.05 + 0.02, -0.245, 0.40))
            end = Vector((x * 1.0 + 0.045, -0.25, 0.315 + 0.02 * ((i * 37) % 3)))
            bc.lock(f"Bang{i}", [top, mid, end], 0.06, 0.018, hair, head, coll)
        for i in range(18):                                    # sides + back fall over the ears
            az = -122 + 244 * i / 17
            p0 = surf(az * 0.5, 70, 1.03)
            p1 = surf(az, 30, 1.12)
            p2 = surf(az + (8 if az > 0 else -8), -2, 1.13)
            tip = Vector((p2.x * 1.02, p2.y * 1.02, p2.z - 0.05 - 0.02 * (i % 3)))
            bc.lock(f"Shag{i}", [p0, p1, p2, tip], 0.065, 0.02, hair, head, coll)
        for i, (az, el) in enumerate(((150, 80), (-30, 70), (20, 75), (-160, 78), (60, 60))):   # cowlicks
            p0 = surf(az, el, 1.02)
            n = (p0 - Vector(c)).normalized()
            bc.lock(f"Cowlick{i}", [p0, p0 + n * 0.06 + Vector((0, 0.03, 0.02)), p0 + n * 0.11 + Vector((0, 0.07, -0.01))], 0.05, 0.008, hair, head, coll)
    if style == "mohawk":
        for i in range(11):
            az = 165 - 330 * i / 10 if False else 180 - 170 * i / 10
            p0 = surf(az, 88 - abs(i - 5) * 4, 0.99)
            n = (p0 - Vector(c)).normalized()
            bc.lock(f"Hawk{i}", [p0, p0 + n * 0.08, p0 + n * 0.16 + Vector((0, 0.03, 0))], 0.05, 0.01, hair, head, coll)
    if style == "curtains":                                  # middle part, two curtains framing the face
        for side in (-1, 1):
            for i in range(6):
                az = 180 + side * (8 + 14 * i)
                top = surf(180 + side * 3, 80, 1.04)
                mid = surf(az, 45, 1.11)
                end = surf(az + side * 10, 15, 1.13)
                bc.lock(f"Curtain{side}{i}", [top, mid, end], 0.06, 0.02, hair, head, coll)
        for i in range(12):
            az = -110 + 220 * i / 11
            bc.lock(f"Back{i}", [surf(az * 0.4, 70, 1.03), surf(az, 25, 1.1), surf(az, 0, 1.1)], 0.06, 0.025, hair, head, coll)
    if style == "swoop":                                     # long side fringe sweeping across one eye-brow
        for i in range(9):
            top = surf(150 + 8 * i, 78, 1.04)
            mid = Vector((0.12 - 0.035 * i, -0.25, 0.43))
            end = Vector((-0.06 - 0.03 * i, -0.255, 0.33 + 0.012 * i))
            bc.lock(f"Swoop{i}", [top, mid, end], 0.06, 0.016, hair, head, coll)
        for i in range(12):
            az = -120 + 240 * i / 11
            bc.lock(f"Back{i}", [surf(az * 0.4, 70, 1.03), surf(az, 25, 1.1), surf(az, -5, 1.08)], 0.06, 0.02, hair, head, coll)
    if style == "quiff":                                     # pompadour: tall swept-up front, short sides
        for i in range(9):
            x = -0.14 + 0.28 * i / 8
            base = Vector((x, -0.2, 0.42))
            bc.lock(f"Quiff{i}", [base, Vector((x * 0.9, -0.24, 0.52)), Vector((x * 0.8, -0.18, 0.6)), Vector((x * 0.7, -0.05, 0.6))],
                    0.065, 0.03, hair, head, coll)
    if style == "highpigtails":
        for i in range(9):                     # thick blunt bangs
            x = -0.17 + 0.34 * i / 8
            top = surf(180 + 70 * x / 0.17, 70, 1.0)
            bc.lock(f"Bang{i}", [top, Vector((x * 1.1, -0.235, 0.40)), Vector((x * 1.08, -0.245, 0.35))], 0.045, 0.03, hair, head, coll)
        bob = bc.mat(f"{name}_bobble", spec.get("bobbles", (0.95, 0.35, 0.55)), 0.35)
        for side in (-1, 1):
            base = surf(side * 95, 55, 1.03)
            blob(f"Bobble{side}", (base.x, base.y, base.z + 0.02), (0.035, 0.035, 0.035), bob, head, coll, segs=16, rings=8)
            blob(f"Bobble2{side}", (base.x * 0.92, base.y + 0.03, base.z + 0.04), (0.03, 0.03, 0.03), bob, head, coll, segs=16, rings=8)
            for k, dy in enumerate((-0.02, 0.0, 0.02)):
                pts_ = [base, Vector((base.x * 1.25, base.y + dy, base.z + 0.06)), Vector((base.x * 1.55, base.y + dy, base.z - 0.02)),
                        Vector((base.x * 1.6, base.y + dy * 1.5, base.z - 0.16))]
                bc.lock(f"Tail{side}{k}", pts_, 0.06, 0.02, hair, head, coll)
    if style == "curly":
        bm = bmesh.new()
        rnd = random.Random(5)
        for i in range(70):
            az, el = rnd.uniform(-165, 165), rnd.uniform(-5, 85)
            if abs(az) > 140 and el < 55:
                continue
            p = surf(az, el, 1.07)
            r = rnd.uniform(0.04, 0.06)
            g = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r)
            for v in g["verts"]:
                v.co += p
        me = bpy.data.meshes.new(f"{name}_curls")
        bm.to_mesh(me)
        bm.free()
        for poly in me.polygons:
            poly.use_smooth = True
        me.materials.append(hair)
        ob = bpy.data.objects.new("Curls", me)
        bpy.context.scene.collection.objects.link(ob)
        bc._parent_local(ob, head, coll)


def accessories(name, spec, root, coll):
    head, torso = child(root, "Head"), child(root, "Torso")
    th = 2 * S
    if spec.get("scarf"):
        m = bc.mat(f"{name}_scarf", spec["scarf"], 0.9)
        bc.shell("Scarf", (0, 0, th / 2 + 0.035), (0.27, 0.2, 0.07), lambda x, y, z: True, m, torso, coll, segs=32, rings=12)
        bc.block("ScarfTail", (0.11, 0.035, 0.34), (0, 0, 0), m, torso, loc=(0.13, -0.5 * S - 0.03, th / 2 - 0.15), bevel=0.01, coll=coll)
    if spec.get("earmuffs"):
        m = bc.mat(f"{name}_muffs", spec["earmuffs"], 1.0)
        for side in (-1, 1):
            blob(f"Muff{side}", (side * 0.245, 0.02, 0.22), (0.035, 0.075, 0.075), m, head, coll)
        band = bc.mat(f"{name}_muffband", (0.2, 0.2, 0.22), 0.4)
        arc = [Vector((side * 0.24 * math.cos(a), 0.02, 0.22 + 0.24 * math.sin(a))) for side in (1,) for a in
               [math.radians(d) for d in (0, 30, 60, 90, 120, 150, 180)]]
        bc.lock("MuffBand", arc, 0.014, 0.014, band, head, coll)
    if spec.get("glasses"):
        m = bc.mat(f"{name}_glasses", spec["glasses"], 0.3)
        y = -0.61 * S - 0.012
        for side in (-1, 1):
            ring = [Vector((side * 0.064 + 0.058 * math.cos(a), y, 0.244 + 0.058 * math.sin(a))) for a in   # fits the big round eyes
                    [math.radians(d) for d in range(0, 361, 30)]]
            bc.lock(f"Lens{side}", ring, 0.007, 0.007, m, head, coll)
        bc.lock("Bridge", [Vector((-0.012, y, 0.262)), Vector((0, y - 0.004, 0.268)), Vector((0.012, y, 0.262))], 0.006, 0.006, m, head, coll)
    if spec.get("mittens"):
        m = bc.mat(f"{name}_mittens", spec["mittens"], 1.0)
        for side in ("Left", "Right"):
            arm = child(root, f"{side}Arm")
            bc.block(f"{side}Mitten", (0.95 * S, 0.95 * S, 0.42 * S), (0, 0, 0), m, arm, loc=(0, 0, -1.85 * S), bevel=0.04, coll=coll)


def build_person(name, spec, coll):
    root = bc.build(name, spec, coll)
    if spec.get("mesh_hair"):
        import s3_meshhair
        s3_meshhair.build(name, spec["mesh_hair"], spec["hair"], child(root, "Head"), coll)
    if spec.get("ugc_hair"):
        import s3_ugchair
        s3_ugchair.build(name, spec["ugc_hair"], spec["hair"], child(root, "Head"), coll)
    hair_extra(name, spec, child(root, "Head"), coll)
    accessories(name, spec, root, coll)
    return root


def build_snowman(name, spec, coll):
    """Mister Buttons: 3 snowballs. Head is its own object ('Head') so it can turn; arms are sticks."""
    snow = bc.mat(f"{name}_snow", (0.95, 0.97, 1.0), 0.55)
    root = bpy.data.objects.new(name, None)
    coll.objects.link(root)
    body = bc.shell("Body", (0, 0, 0.42), (0.45, 0.43, 0.42), lambda x, y, z: True, snow, root, coll, segs=40, rings=20, subsurf=0)
    body["part"] = "Body"
    mid = bc.shell("Chest", (0, 0, 0.98), (0.33, 0.31, 0.3), lambda x, y, z: True, snow, body, coll, segs=36, rings=18, subsurf=0)
    head_e = bpy.data.objects.new("Head", None)
    coll.objects.link(head_e)
    head_e.parent = body
    head_e.location = (0, 0, 1.28)
    bc.shell("HeadBall", (0, 0, 0.2), (0.23, 0.22, 0.22), lambda x, y, z: True, snow, head_e, coll, segs=32, rings=16, subsurf=0)
    coal = bc.mat(f"{name}_coal", (0.04, 0.04, 0.045), 0.9)
    red = bc.mat(f"{name}_buttons", (0.85, 0.10, 0.12), 0.35)
    carrot = bc.mat(f"{name}_carrot", (0.95, 0.45, 0.10), 0.6)
    normal = head_e
    if spec.get("haunted"):
        normal = bpy.data.objects.new("FaceNormal", None)
        coll.objects.link(normal)
        normal.parent = head_e
    for side in (-1, 1):
        blob(f"Eye{side}", (side * 0.075, -0.205, 0.27), (0.03, 0.02, 0.03), coal, normal, coll)
    bc.lock("Carrot", [Vector((0, -0.2, 0.2)), Vector((0, -0.3, 0.19)), Vector((0, -0.38, 0.18))], 0.03, 0.004, carrot, normal, coll)
    for i in range(5):                          # smile of red buttons
        a = math.radians(-50 + 25 * i)
        x, z = 0.1 * math.sin(a), 0.12 - 0.035 * math.cos(a) + 0.035
        blob(f"Smile{i}", (x, -0.205 - 0.006 * (1 - abs(i - 2) / 2), z), (0.018, 0.012, 0.018), red, normal, coll, segs=12, rings=6)
    if spec.get("haunted"):
        # after he turns: sunken black eye pits with tiny red pinpricks, angry twig brows, drooping broken carrot,
        # a wide crooked grin of jagged coal and stretched red buttons, cracks running through the snow.
        hf = bpy.data.objects.new("FaceHaunted", None)
        coll.objects.link(hf)
        hf.parent = head_e
        pit = bc.mat(f"{name}_pit", (0.01, 0.01, 0.012), 1.0)
        pin = bc.mat(f"{name}_pin", (0.75, 0.02, 0.02), 0.3)
        stick = bc.mat(f"{name}_brow", (0.22, 0.14, 0.08), 0.9)
        for side in (-1, 1):
            blob(f"Pit{side}", (side * 0.078, -0.19, 0.265), (0.05, 0.03, 0.058), pit, hf, coll)
            blob(f"Pin{side}", (side * 0.072, -0.218, 0.258), (0.009, 0.006, 0.009), pin, hf, coll, segs=10, rings=5)
            bc.lock(f"Brow{side}", [Vector((side * 0.13, -0.2, 0.345)), Vector((side * 0.07, -0.222, 0.33)), Vector((side * 0.015, -0.222, 0.3))],
                    0.012, 0.006, stick, hf, coll)
        bc.lock("CarrotBroken", [Vector((0, -0.2, 0.2)), Vector((0.01, -0.27, 0.175)), Vector((0.02, -0.3, 0.12))], 0.03, 0.012, carrot, hf, coll)
        for i in range(9):
            a = math.radians(-80 + 20 * i)
            x, z = 0.15 * math.sin(a), 0.115 - 0.05 * math.cos(a) + 0.04 + (0.008 if i % 2 else -0.008)
            mat_ = red if i in (2, 6) else coal
            r = (0.016, 0.012, 0.024) if mat_ is coal else (0.018, 0.012, 0.018)
            blob(f"Grin{i}", (x, -0.2 + 0.03 * abs(math.sin(a)) ** 2 - 0.006, z), r, mat_, hf, coll, segs=10, rings=6)
        crack = bc.mat(f"{name}_crack", (0.35, 0.37, 0.42), 1.0)
        for k, pts_ in enumerate(([(0.12, -0.19, 0.36), (0.1, -0.2, 0.3), (0.135, -0.18, 0.24)],
                                  [(-0.16, -0.15, 0.33), (-0.13, -0.18, 0.28), (-0.17, -0.14, 0.2), (-0.15, -0.16, 0.14)])):
            bc.lock(f"Crack{k}", [Vector(p) for p in pts_], 0.005, 0.003, crack, hf, coll)
    for i, z in enumerate((0.86, 1.0, 1.14)):
        blob(f"Coal{i}", (0, -0.31 + 0.02 * (i - 1) ** 2, z - 0.02), (0.03, 0.02, 0.03), coal, body, coll)
    stick = bc.mat(f"{name}_stick", (0.30, 0.20, 0.12), 0.9)
    for side in (-1, 1):
        arm = bpy.data.objects.new(f"{'Left' if side > 0 else 'Right'}Arm", None)
        coll.objects.link(arm)
        arm.parent = body
        arm.location = (side * 0.28, 0, 1.02)
        bc.lock(f"Stick{side}", [Vector((0, 0, 0)), Vector((side * 0.3, 0, 0.12)), Vector((side * 0.55, 0.02, 0.3))], 0.018, 0.008, stick, arm, coll)
        bc.lock(f"Twig{side}", [Vector((side * 0.4, 0, 0.18)), Vector((side * 0.47, 0, 0.3))], 0.008, 0.004, stick, arm, coll)
    if spec.get("scarf"):
        m = bc.mat(f"{name}_scarf", spec["scarf"], 0.9)
        bc.shell("Scarf", (0, 0, 1.25), (0.27, 0.26, 0.06), lambda x, y, z: True, m, body, coll, segs=32, rings=12)
        bc.block("ScarfTail", (0.1, 0.035, 0.32), (0, 0, 0), m, body, loc=(0.12, -0.27, 1.1), bevel=0.01, coll=coll)
    if spec.get("hat") == "beanie":
        m = bc.mat(f"{name}_beanie", spec["hat_color"], 0.9)
        bc.shell("Beanie", (0, 0, 0.3), (0.22, 0.215, 0.2), lambda x, y, z: z > 0.05, m, head_e, coll)
        blob("Pompom", (0, 0, 0.53), (0.055, 0.055, 0.055), bc.mat(f"{name}_pom", (0.97, 0.96, 0.94), 1.0), head_e, coll)
    if spec.get("hat") == "tophat":
        m = bc.mat(f"{name}_tophat", (0.08, 0.08, 0.09), 0.5)
        bc.block("HatBrim", (0.42, 0.42, 0.025), (0, 0, 0), m, head_e, loc=(0, 0, 0.39), bevel=0.01, coll=coll)
        bc.block("HatTop", (0.27, 0.27, 0.28), (0, 0, 0), m, head_e, loc=(0, 0, 0.53), bevel=0.02, coll=coll)
        bc.block("HatBand", (0.28, 0.28, 0.05), (0, 0, 0), red, head_e, loc=(0, 0, 0.425), bevel=0.01, coll=coll)
    for ob in root.children_recursive:
        if "part" not in ob:
            ob["part"] = ob.name.split(".")[0]
    return root


def main(only):
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    coll = bpy.data.collections.new("Cast3")
    bpy.context.scene.collection.children.link(coll)
    items = [(n, s, build_person) for n, s in {**LOOKS, **LOOKS2}.items()] + [(n, s, build_snowman) for n, s in SNOWMEN.items()]
    for i, (name, spec, fn) in enumerate(items):
        if only and name not in only:
            continue
        root = fn(name, spec, coll)
        for ob in root.children_recursive:
            if "part" not in ob:
                ob["part"] = ob.name.split(".")[0]
        bc.export(root, ASSETS / f"{name}.glb")
        for ob in list(root.children_recursive):
            ob.name = f"{name}:{ob['part']}"
        root.location.x = 3 + i * 2.0
        print("exported", name)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    main(set(argv))
