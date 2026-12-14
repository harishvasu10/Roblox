"""Short #4 ("The Red Chalk"): Mom, zombie Mom and the zombie crowd variants.

Jake (s3_jake), Mia (s3_mia_5) and Dad (s3_dad_5) are reused from Short #3 (recurring cast, already approved).
Zombies follow SensBlox's look: blue-grey skin, faded torn clothes, droopy-lid faces (assets/faces_zombie.png,
swapped in by the page). Mom keeps her mustard cardigan + red flower clip as a zombie so she reads in a grey crowd.
Prints: run tools/make_short04_prints.py first.

Run in Blender: Scripting tab -> Open -> Run Script (only ADDS a "Cast4" collection).
Headless: python blender/build_short04_cast.py [look_name ...]
"""
import math
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_characters as bc       # noqa: E402
import build_short03_cast as c3     # noqa: E402
import s4_layers                    # noqa: E402
import s4_zgear                     # noqa: E402

P, BOOTS, S = c3.P, c3.BOOTS, bc.S
Z1, Z2, Z3 = (0.56, 0.62, 0.66), (0.52, 0.60, 0.56), (0.62, 0.64, 0.66)   # zombie skins: blue-grey, grey-green, ash
ZA, ZB, ZC = (0.58, 0.66, 0.72), (0.60, 0.68, 0.64), (0.66, 0.69, 0.72)   # v5 (Harish 2026-12-14 refs): PALE blue-grey / grey-green / ash
DULL = [(0.36, 0.37, 0.39), (0.32, 0.30, 0.27), (0.28, 0.32, 0.38), (0.40, 0.37, 0.32)]   # v5: faded, lighter
OLD_SHOES = ((0.25, 0.23, 0.21), (0.18, 0.17, 0.16))

LOOKS = {
    "s4_mom": P(scale=1.03, shirt=(0.91, 0.70, 0.20), pants=(0.24, 0.30, 0.46), hair=(0.36, 0.21, 0.11),
                hair_style="long", print="s4_cardigan_mom", flower=(0.86, 0.16, 0.22), shoes=((0.95, 0.94, 0.92), (0.86, 0.16, 0.22))),
    "s4_mom_z": P(scale=1.03, skin=ZA, shirt=(0.62, 0.50, 0.24), pants=(0.20, 0.23, 0.30), hair=(0.26, 0.20, 0.15),
                  hair_style="long", print="s4_cardigan_mom_z", flower=(0.70, 0.16, 0.20), shoes=OLD_SHOES, moss=2, rips=1),
    # the crowd, from Harish's SensBlox reference frames (v4): ordinary people turned, each with ONE readable job/item,
    # torn faded layered clothes, moss and dirt on the shoulders, ripped knees; the page tints and mixes them
    "s4_z1": P(skin=ZB, shirt=(0.50, 0.30, 0.24), pants=DULL[2], hair=(0.44, 0.44, 0.46), s3_hair="shaggy", print="s4_rag_flannel", shoes=OLD_SHOES,
               moss=1, rips=1, badge=True),                                                         # plaid flannel, ID card
    "s4_z2": P(skin=ZA, shirt=(0.38, 0.46, 0.58), pants=(0.20, 0.24, 0.30), hair=(0.36, 0.36, 0.38), s3_hair="buzz", print="s4_rag_tee_blue", shoes=OLD_SHOES,
               hat="helmet", tac=(0.30, 0.40, 0.55), moss=3),                                       # soldier: blue-grey helmet + vest
    "s4_z3": P(scale=1.08, skin=ZC, shirt=(0.80, 0.80, 0.82), pants=(0.18, 0.18, 0.22), hair=(0.54, 0.54, 0.57), s3_hair="sidepart",
               print="s4_rag_office", sleeves=True, shoes=((0.10, 0.10, 0.10), (0.10, 0.10, 0.10)), coat=(0.46, 0.48, 0.52), coat_seed=2, badge=True, rips=2),
    "s4_z4": P(skin=ZA, shirt=(0.50, 0.52, 0.56), pants=DULL[1], hair=(0.42, 0.42, 0.44), hood=True, print="s4_rag_hoodie", shoes=OLD_SHOES,
               phones=True, rips=1),                                                                # hoodie teen + headphones
    "s4_z5": P(scale=0.98, skin=ZB, shirt=(0.80, 0.79, 0.76), pants=DULL[3], hair=(0.30, 0.28, 0.26), s3_hair="buzz", print="s4_rag_apron", shoes=OLD_SHOES,
               hat="chef", apron=(0.78, 0.77, 0.73), moss=4),                                       # chef: tall hat + apron
    "s4_z6": P(skin=ZC, shirt=(0.44, 0.52, 0.44), pants=DULL[2], hair=(0.40, 0.40, 0.42), s3_hair="buzz", print="s4_rag_tee_green", shoes=OLD_SHOES,
               hat="hardhat", hivis=(0.58, 0.58, 0.32), rips=2),                                    # builder: hard hat + dirty hi-vis
    "s4_z7": P(scale=1.02, skin=ZA, shirt=(0.60, 0.52, 0.42), pants=DULL[0], hair=(0.74, 0.74, 0.76), s3_hair="bun", print="s4_rag_knit", shoes=OLD_SHOES,
               moss=5, rips=1),                                                                     # granny bun, knit cardigan
    "s4_z8": P(scale=1.1, skin=ZB, shirt=(0.46, 0.38, 0.32), pants=DULL[1], hair=(0.62, 0.62, 0.64), s3_hair="curly", print="s4_rag_coat", shoes=OLD_SHOES,
               coat=(0.52, 0.44, 0.36), coat_seed=3, moss=6, rips=2),                               # long torn coat
    "s4_z9": P(scale=1.04, skin=ZC, shirt=(0.36, 0.44, 0.58), pants=(0.24, 0.28, 0.36), hair=(0.36, 0.36, 0.38), s3_hair="buzz", print="s4_rag_office",
               sleeves=True, shoes=((0.08, 0.08, 0.08), (0.08, 0.08, 0.08)), hat="cap", badge=True, rips=1),   # cop: peaked cap
    "s4_z10": P(scale=0.96, skin=ZA, shirt=(0.58, 0.36, 0.34), pants=DULL[3], hair=(0.56, 0.56, 0.58), s3_hair="bun", print="s4_rag_tee_green",
                shoes=OLD_SHOES, coat=(0.58, 0.54, 0.48), coat_seed=5, moss=7, rips=2),            # torn trench over a tee
    "s4_z11": P(skin=ZB, shirt=(0.52, 0.50, 0.46), pants=DULL[0], hair=(0.48, 0.48, 0.50), s3_hair="sidepart", print="s4_rag_flannel", shoes=OLD_SHOES,
                vest=(0.40, 0.44, 0.40), moss=8, rips=1),                                           # puffer vest over flannel
    "s4_z12": P(scale=1.06, skin=ZC, shirt=(0.72, 0.72, 0.74), pants=(0.22, 0.20, 0.18), hair=(0.40, 0.40, 0.42), s3_hair="sidepart", print="s4_rag_apron",
                shoes=OLD_SHOES, hat="helmet", hat_rgb=(0.34, 0.38, 0.30), tac=(0.34, 0.37, 0.30), rips=2),   # army green helmet + vest
    # SensBlox-style 3D layered clothes (s4_layers.py) on the recurring cast; identities kept (red knit, flannel+scarf+glasses, overalls)
    "s4_jake": dict(c3.LOOKS2["s3_jake"], vest=(0.16, 0.22, 0.36)),
    "s4_dad": dict(c3.LOOKS2["s3_dad_5"], jacket=(0.62, 0.50, 0.32)),
    "s4_mia": dict(c3.LOOKS2["s3_mia_5"], bib=(0.27, 0.41, 0.65)),
    # kids of the street (alive)
    "s4_kid1": P(scale=0.82, shirt=(0.20, 0.55, 0.85), pants=(0.25, 0.25, 0.30), hair=(0.08, 0.06, 0.05), s3_hair="spiky", shoes=((0.95, 0.95, 0.93), (0.2, 0.3, 0.6))),
    "s4_kid2": P(scale=0.8, shirt=(0.95, 0.55, 0.20), pants=(0.30, 0.35, 0.55), hair=(0.55, 0.30, 0.12), s3_hair="twintails", shoes=((0.95, 0.95, 0.93), (0.9, 0.4, 0.2))),
}


def flower_clip(name, spec, head, coll):
    """Mom's red flower hair clip above the left ear: 5 petals + a yellow centre."""
    petal = bc.mat(f"{name}_flower", spec["flower"], 0.5)
    mid = bc.mat(f"{name}_flowermid", (0.98, 0.82, 0.25), 0.5)
    cx, cy, cz = 0.275, -0.03, 0.37
    for k in range(5):
        a = k / 5 * 2 * math.pi
        c3.blob(f"Petal{k}", (cx, cy + 0.045 * math.cos(a), cz + 0.045 * math.sin(a)), (0.022, 0.032, 0.032), petal, head, coll, segs=12, rings=8)
    c3.blob("FlowerMid", (cx + 0.012, cy, cz), (0.02, 0.022, 0.022), mid, head, coll, segs=12, rings=8)


def build(name, spec, coll):
    root = c3.build_person(name, spec, coll)
    if spec.get("flower"):
        flower_clip(name, spec, c3.child(root, "Head"), coll)
    s4_layers.add_layers(name, spec, root, coll)
    s4_zgear.add_gear(name, spec, root, coll)
    return root


def main(only):
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    coll = bpy.data.collections.new("Cast4")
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
