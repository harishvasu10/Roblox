"""Short #6 ("The Gift Taker"): Jake (narrator), his best friend Sam (fire), Tommy from next door (speed),
two street kids, and the Gift Taker.

Jake keeps his approved look (Curly Puffs hair, red knit, navy puffer vest) with a green winter scarf, plus Christmas
pyjamas for the night at Sam's. Sam: dark curls spiked up, red knit under an orange puffer vest (fire). Tommy: small,
ginger messy hair, mint puffer (speed). The Gift Taker: a tall, thin R6 body (~2.6 m) covered in soot, hundreds of
little brass bells, long claw fingers, and a torn paper mask with a cut-out smile (tools/make_short06_mask.py).

Run in Blender: Scripting tab -> Open -> Run Script (only ADDS a "Cast6" collection, never deletes anything).
Headless: python blender/build_short06_cast.py [look_name ...]
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_characters as bc       # noqa: E402
import build_short03_cast as c3     # noqa: E402
import build_short04_cast as c4     # noqa: E402
import s4_layers                    # noqa: E402
import s5_sens                      # noqa: E402  cast v3: SensBlox tall head, high hairline, soft body
import s5_hair                      # noqa: E402,F401  Short #5 cast v2 sculpted hair (grooves on, jake_curls)

P, BOOTS, S = c3.P, c3.BOOTS, bc.S
SOOT = (0.035, 0.032, 0.03)
JAKE = c4.LOOKS["s4_jake"]

LOOKS = {
    "s6_jake": dict(JAKE, scarf=(0.16, 0.44, 0.28)),
    "s6_jake_pj": dict(JAKE, vest=None, shirt=(0.20, 0.36, 0.66), pants=(0.62, 0.14, 0.16), print="s3_xmas_blue",
                       shoes=((0.62, 0.14, 0.16), (0.95, 0.95, 0.93))),
    "s6_sam": P(skin=(0.56, 0.38, 0.26), shirt=(0.69, 0.18, 0.20), pants=(0.18, 0.18, 0.22), hair=(0.06, 0.05, 0.05),
                ugc_hair="spiky_up", print="s3_knit_red", vest=(0.90, 0.46, 0.10), shoes=((0.10, 0.10, 0.11), (0.95, 0.45, 0.10))),
    "s6_sam_pj": P(skin=(0.56, 0.38, 0.26), shirt=(0.55, 0.12, 0.14), pants=(0.16, 0.30, 0.20), hair=(0.06, 0.05, 0.05),
                   ugc_hair="spiky_up", print="s3_xmas_maroon", shoes=((0.16, 0.30, 0.20), (0.95, 0.95, 0.93))),
    "s6_tommy": P(scale=0.84, shirt=(0.36, 0.74, 0.64), pants=(0.25, 0.27, 0.32), hair=(0.78, 0.36, 0.12),
                  ugc_hair="messy_top", print="s3_puffer_mint", scarf=(0.95, 0.80, 0.20),
                  shoes=((0.95, 0.95, 0.93), (0.55, 0.85, 0.20))),
    "s6_kid_a": dict(c4.LOOKS["s4_kid1"], s3_hair=None, hat="beanie", hat_color=(0.85, 0.15, 0.18), scarf=(0.95, 0.95, 0.93)),
    "s6_kid_b": dict(c4.LOOKS["s4_kid2"], scarf=(0.45, 0.25, 0.65), mittens=(0.45, 0.25, 0.65)),
    "s6_taker": P(scale=1.42, skin=SOOT, shirt=SOOT, pants=SOOT, hair=SOOT, taker=True, shoes=(SOOT, SOOT)),
}
# cast v3 (Short #5 49c325f): pale matte skin like SensBlox, a hint of each kid's own tone (Sam stays warmer)
PALE6 = {"s6_jake": s5_sens.PALE["s5_jake"], "s6_jake_pj": s5_sens.PALE["s5_jake"], "s6_sam": (0.86, 0.74, 0.62),
         "s6_sam_pj": (0.86, 0.74, 0.62), "s6_tommy": (0.97, 0.90, 0.85), "s6_kid_a": (0.95, 0.91, 0.87), "s6_kid_b": (0.93, 0.90, 0.88)}
# v7 (Harish 15:06 UTC): keep each character's original body/skin colour; only the texture work changes (pale skins off)
USE_PALE = False
for _n, _sk in PALE6.items():
    if USE_PALE:
        LOOKS[_n] = dict(LOOKS[_n], skin=_sk)
# cast v2 hair (shared with Short #5): sculpted UGC hair, old shell hair off
HAIR = {"s6_jake": "jake_curls", "s6_jake_pj": "jake_curls", "s6_sam": "spiky_up", "s6_sam_pj": "spiky_up", "s6_tommy": "messy_top",
        "s6_kid_b": "mia_pigtails"}   # v5: kid B gets the sculpted pigtails that hug the head (old shell pigtails floated)
for _n, _st in HAIR.items():
    LOOKS[_n] = dict(LOOKS[_n], s3_hair=None, hair_style="none", ugc_hair=_st)


def _scale_mesh(ob, sx, sy, sz):
    """Scale an object's own mesh about its pivot (children keep their size)."""
    if ob.type == "MESH":
        ob.data.transform(Matrix.Diagonal((sx, sy, sz, 1.0)))
        ob.data.update()


def _metal(name, rgb, rough=0.32):
    m = bc.mat(name, rgb, rough)
    m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 1.0
    return m


def taker(name, root, coll):
    """Thin out the body, stretch arms and legs, add soot, bells, claws and the paper mask."""
    torso, head = c3.child(root, "Torso"), c3.child(root, "Head")
    soot = bc.mat(f"{name}_soot", SOOT, 0.95)
    ash = bc.mat(f"{name}_ash", (0.11, 0.10, 0.095), 0.98)
    for ob in [root] + list(root.children_recursive):
        if ob.type == "MESH" and ob.get("part") not in ("Face",):
            ob.data.materials.clear()
            ob.data.materials.append(soot)
    face = c3.child(root, "Face")
    if face is not None:                       # no cartoon face: the paper mask is the face
        face.hide_render = True
        face.scale = (0.0001, 0.0001, 1)
    _scale_mesh(torso, 0.56, 0.62, 1.12)
    torso.location.z += 1.2 * S                # make room for the longer legs
    for side, x in (("Left", 1), ("Right", -1)):
        arm, leg = c3.child(root, f"{side}Arm"), c3.child(root, f"{side}Leg")
        for part, (kx, kz) in ((arm, (0.42, 1.6)), (leg, (0.46, 1.6))):
            for ch in list(part.children):     # shoes, cuffs, hands: follow the stretched limb
                ch.location = (ch.location.x * kx, ch.location.y * kx, ch.location.z * kz)
                _scale_mesh(ch, kx * 1.15, kx * 1.15, 1.0)
        _scale_mesh(arm, 0.42, 0.42, 1.6)
        arm.location.x = x * (0.56 * S + 0.24 * S)
        _scale_mesh(leg, 0.46, 0.46, 1.6)
        leg.location.x = x * 0.27 * S
        hand = c3.child(root, f"{side}Hand")
        hz = -1.85 * S * 1.6 - 0.1 * S
        for k in range(4):                     # long claw fingers
            a = (k - 1.5) * 0.12
            bc.lock(f"{side}Claw{k}", [Vector((a * S * 1.4, -0.12 * S, hz)), Vector((a * S * 2.0, -0.22 * S, hz - 0.35 * S)),
                                        Vector((a * S * 2.3, -0.40 * S, hz - 0.62 * S))], 0.022, 0.003, ash, arm, coll)
    _scale_mesh(head, 0.9, 0.9, 1.25)
    # soot clumps and drips
    s = [606]

    def rr():
        s[0] = (s[0] * 16807) % 2147483647
        return s[0] / 2147483647
    for k in range(14):
        c3.blob(f"SootLump{k}", ((rr() - 0.5) * 0.36 * S, (rr() - 0.5) * 0.7 * S, (rr() - 0.4) * 2.2 * S),
                (0.03 + rr() * 0.04, 0.03 + rr() * 0.03, 0.04 + rr() * 0.05), ash, torso, coll, segs=10, rings=6)
    # the paper mask, curved a little around the front of the head
    mask_png = bc.ASSETS / "s6_taker_mask.png"
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=16, y_subdivisions=16, size=1)
    m = bpy.context.active_object
    m.name = "Mask"
    for v in m.data.vertices:
        v.co.z = -0.18 * (v.co.x ** 2) * 1.0
    m.data.materials.append(bc.decal_mat(f"{name}_mask", mask_png))
    m.scale = (1.35 * S, 1.45 * S, 1.0 * S)
    m.rotation_euler = (math.radians(90), 0, 0)
    bc._relink(m, coll)
    m.parent = head
    m.location = (0, -0.6 * S * 0.9 - 0.012, 0.66 * S)
    m["part"] = "Mask"
    # hundreds of little brass bells: rows across the chest/back, cuffs, a necklace and the legs
    brass = _metal(f"{name}_brass", (0.78, 0.58, 0.22), 0.3)
    slit = bc.mat(f"{name}_slit", (0.02, 0.015, 0.01), 0.9)
    bells = [0]

    def bell(parent, loc, r):
        i = bells[0]
        bells[0] += 1
        b = c3.blob(f"Bell{i}", loc, (r, r, r * 1.05), brass, parent, coll, segs=12, rings=8)
        c3.blob(f"BellSlit{i}", (loc[0], loc[1] - r * 0.92, loc[2] - r * 0.35), (r * 0.55, r * 0.12, r * 0.14), slit, parent, coll, segs=8, rings=4)
        return b
    tw, td = 0.56 * S, 0.62 * S / 2
    for row in range(5):                       # front + back rows
        z = 2.2 * S * 0.5 - 0.1 - row * 0.15
        for j in range(6):
            x = (j - 2.5) / 2.5 * tw * 0.85 + (0.03 if row % 2 else 0)
            bell(torso, (x, -td - 0.03, z), 0.028 + 0.006 * rr())
            if j % 2 == 0:
                bell(torso, (x, td + 0.03, z), 0.026)
    for k in range(12):                        # necklace
        a = k / 12 * 2 * math.pi
        bell(torso, (math.cos(a) * tw * 1.05, math.sin(a) * td * 1.4, 2.2 * S * 0.5 + 0.02), 0.034)
    for side in ("Left", "Right"):
        arm, leg = c3.child(root, f"{side}Arm"), c3.child(root, f"{side}Leg")
        for k in range(8):                     # cuff bracelet + a line down the arm
            a = k / 8 * 2 * math.pi
            bell(arm, (math.cos(a) * 0.09, math.sin(a) * 0.09, -1.85 * S * 1.6 + 0.12), 0.025)
        for k in range(5):
            bell(arm, (0, -0.085, -0.15 - k * 0.2), 0.024)
        for k in range(6):                     # ankle ring
            a = k / 6 * 2 * math.pi
            bell(leg, (math.cos(a) * 0.095, math.sin(a) * 0.095, -2 * S * 1.6 + 0.12), 0.027)
    print(name, "bells", bells[0])


def build(name, spec, coll):
    spec = {k: v for k, v in spec.items() if v is not None}
    root = c3.build_person(name, spec, coll)
    s4_layers.add_layers(name, spec, root, coll)
    if spec.get("ugc_hair") in ("spiky_up", "messy_top"):   # same hug layer as s5_hair.cap2: no gap between hair and head
        bc.block("HairHug", (0.4, 0.38, 0.17), (0, 0, 0), bc.mat(f"{name}_hair", spec["hair"], 0.7), c3.child(root, "Head"),
                 loc=(0, 0, 0.335), bevel=0.03, coll=coll)
    if spec.get("taker"):
        taker(name, root, coll)
    elif not spec.get("classic_head"):      # classic_head: keep the classic Roblox head (real catalog hair fits it)
        s5_sens.sensify(name, root)
    return root


def main(only):
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    coll = bpy.data.collections.new("Cast6")
    bpy.context.scene.collection.children.link(coll)
    for i, (name, spec) in enumerate(LOOKS.items()):
        if only and name not in only:
            continue
        root = build(name, spec, coll)
        for ob in root.children_recursive:
            if "part" not in ob:
                ob["part"] = ob.name.split(".")[0]
        bc.export(root, bc.ASSETS / f"{name}.glb")
        for ob in list(root.children_recursive):
            ob.name = f"{name}:{ob['part']}"
        root.location.x = 3 + i * 2.0
        print("exported", name)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    main(set(argv))
