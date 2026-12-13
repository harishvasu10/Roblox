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

P, BOOTS, S = c3.P, c3.BOOTS, bc.S
Z1, Z2, Z3 = (0.56, 0.62, 0.66), (0.52, 0.60, 0.56), (0.62, 0.64, 0.66)   # zombie skins: blue-grey, grey-green, ash
DULL = [(0.30, 0.31, 0.33), (0.26, 0.24, 0.22), (0.22, 0.25, 0.30), (0.33, 0.30, 0.26)]
OLD_SHOES = ((0.25, 0.23, 0.21), (0.18, 0.17, 0.16))

LOOKS = {
    "s4_mom": P(scale=1.03, shirt=(0.91, 0.70, 0.20), pants=(0.24, 0.30, 0.46), hair=(0.36, 0.21, 0.11),
                hair_style="long", print="s4_cardigan_mom", flower=(0.86, 0.16, 0.22), shoes=((0.95, 0.94, 0.92), (0.86, 0.16, 0.22))),
    "s4_mom_z": P(scale=1.03, skin=Z1, shirt=(0.74, 0.60, 0.28), pants=(0.22, 0.26, 0.34), hair=(0.30, 0.22, 0.16),
                  hair_style="long", print="s4_cardigan_mom_z", flower=(0.72, 0.18, 0.22), shoes=OLD_SHOES),
    # the crowd: 8 bodies x hair x clothes; the page tints and mixes them so no two neighbours look the same
    "s4_z1": P(skin=Z1, shirt=(0.42, 0.25, 0.22), pants=DULL[2], hair=(0.20, 0.17, 0.15), s3_hair="shaggy", print="s4_rag_flannel", shoes=OLD_SHOES,
               coat=(0.36, 0.33, 0.27), coat_seed=1),
    "s4_z2": P(skin=Z2, shirt=(0.30, 0.38, 0.50), pants=DULL[0], hair=(0.12, 0.11, 0.10), s3_hair="buzz", print="s4_rag_tee_blue", shoes=OLD_SHOES),
    "s4_z3": P(scale=1.08, skin=Z3, shirt=(0.78, 0.78, 0.80), pants=(0.18, 0.18, 0.22), hair=(0.35, 0.33, 0.30), s3_hair="sidepart",
               print="s4_rag_office", sleeves=True, shoes=((0.10, 0.10, 0.10), (0.10, 0.10, 0.10)), coat=(0.24, 0.25, 0.28), coat_seed=2),
    "s4_z4": P(skin=Z1, shirt=(0.36, 0.37, 0.40), pants=DULL[1], hair=(0.25, 0.20, 0.16), hood=True, print="s4_rag_hoodie", shoes=OLD_SHOES),
    "s4_z5": P(scale=0.96, skin=Z2, shirt=(0.62, 0.62, 0.64), pants=DULL[3], hair=(0.55, 0.45, 0.30), s3_hair="ponytail", print="s4_rag_apron", shoes=OLD_SHOES),
    "s4_z6": P(skin=Z3, shirt=(0.30, 0.42, 0.30), pants=DULL[2], hair=(0.10, 0.09, 0.09), s3_hair="mohawk", print="s4_rag_tee_green", shoes=OLD_SHOES),
    "s4_z7": P(scale=1.04, skin=Z1, shirt=(0.48, 0.42, 0.33), pants=DULL[0], hair=(0.70, 0.70, 0.72), s3_hair="bun", print="s4_rag_knit", shoes=OLD_SHOES),
    "s4_z8": P(scale=1.1, skin=Z2, shirt=(0.30, 0.24, 0.20), pants=DULL[1], hair=(0.18, 0.14, 0.12), s3_hair="curly", print="s4_rag_coat", shoes=OLD_SHOES,
               coat=(0.40, 0.30, 0.22), coat_seed=3),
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
