"""Short #5 ("The Sky Shakes"): the family in winter, Dad after two years on the glass, and the giant kid.

Recurring cast from Short #4 (s4_jake, s4_mia, s4_mom, s4_dad) with winter pieces for a snowy town:
Jake keeps his Short #4 look, Mia pink earmuffs, Mom a red scarf. Dad keeps his own scarf + glasses.
s5_dad_lost = the same Dad after two years stuck on the glass of the sky: pale cold skin, frost crusted on his
shoulders and sleeves, torn knees and cuffs, faded clothes. He must still read as Dad (glasses, scarf, flannel).
s5_giant = the giant kid who owns the snow globe: an ordinary kid in pyjamas with messy hair; the page scales him up
hundreds of times and gives him the creepy wide smile face.

Run in Blender: Scripting tab -> Open -> Run Script (only ADDS a "Cast5" collection, never deletes anything).
Headless: python blender/build_short05_cast.py [look_name ...]
"""
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_characters as bc       # noqa: E402
import build_short03_cast as c3     # noqa: E402
import build_short04_cast as c4     # noqa: E402
import s4_layers                    # noqa: E402
import s4_zgear                     # noqa: E402
import s5_hair                      # noqa: E402,F401  registers the new UGC hair styles
import s5_sens                      # noqa: E402  SensBlox tall head, high hairline, soft body (cast v3)

P, BOOTS, S = c3.P, c3.BOOTS, bc.S
HH = S
FADE = lambda rgb, k=0.72, g=0.12: tuple(min(1, c * k + g) for c in rgb)   # noqa: E731  sun/frost-faded colour

DAD = c4.LOOKS["s4_dad"]
# Cast v2 (Harish 10:06 UTC): sculpted UGC hair for everyone (blender/s5_hair.py); the old shell hair is switched off.
NEW_HAIR = dict(s3_hair=None, hair_style="none")
HAIR = {"s5_jake": "jake_curls", "s5_mia": "mia_pigtails", "s5_mom": "mom_long", "s5_dad": "dad_neat",
        "s5_dad_lost": "dad_neat", "s5_giant": "giant_bedhead"}
LOOKS = {
    "s5_jake": dict(c4.LOOKS["s4_jake"]),
    "s5_mia": dict(c4.LOOKS["s4_mia"], earmuffs=(0.95, 0.45, 0.62)),
    "s5_mom": dict(c4.LOOKS["s4_mom"], scarf=(0.80, 0.14, 0.18)),
    "s5_dad": dict(DAD),
    "s5_dad_lost": dict(DAD, skin=(0.80, 0.84, 0.88), shirt=FADE(DAD["shirt"]), pants=FADE(DAD["pants"]),
                        hair=(0.30, 0.22, 0.17), jacket=FADE(DAD["jacket"]), scarf=FADE(DAD["scarf"]),
                        frost=True, rips=2, lost=True),
    "s5_giant": P(scale=0.86, shirt=(0.36, 0.52, 0.78), pants=(0.36, 0.52, 0.78), hair=(0.20, 0.13, 0.08),
                  s3_hair="shaggy", print="pajamas", shoes=((0.85, 0.82, 0.78), (0.85, 0.82, 0.78))),
}
for _n, _st in HAIR.items():
    LOOKS[_n] = dict(LOOKS[_n], **NEW_HAIR, ugc_hair=_st)
# Harish 2026-12-15 15:07 UTC: "why does our character went back like white color? Keep the body color of our characters
# as same before. Just work on the texture." -> everyone keeps their ORIGINAL skin; only lost Dad keeps his cold pale skin
# (story: two years frozen on the glass). The SensBlox head/hair/face shapes (sensify) stay.
LOOKS["s5_dad_lost"] = dict(LOOKS["s5_dad_lost"], skin=s5_sens.PALE["s5_dad_lost"])


def bobbles(name, spec, root, coll):
    """Mia's pink hair bobbles where the pigtails meet the head (old s3 hair drew them, the UGC hair does not)."""
    m = bc.mat(f"{name}_bobble", spec["bobbles"], 0.5)
    for s in (-1, 1):
        c3.blob(f"Bobble{s}", (s * 0.27, 0.06, 0.47), (0.04, 0.04, 0.04), m, c3.child(root, "Head"), coll, segs=16, rings=10)


def frost(name, root, coll):
    """Frost crust: white-blue lumps on the shoulders, the top of the head and the arms (two years on the glass)."""
    s = [4242]

    def rr():
        s[0] = (s[0] * 16807) % 2147483647
        return s[0] / 2147483647
    ice = bc.mat(f"{name}_frost", (0.90, 0.95, 1.0), 0.35)
    torso, head = c3.child(root, "Torso"), c3.child(root, "Head")
    for k in range(7):
        sx = -1 if k % 2 else 1
        c3.blob(f"Frost{k}", (sx * (0.08 + rr() * 0.26), -0.08 + rr() * 0.16, HH + 0.04), (0.05 + rr() * 0.05, 0.07, 0.025), ice, torso, coll, segs=10, rings=6)
    for side in ("LeftArm", "RightArm"):
        arm = c3.child(root, side)
        if arm is None:
            continue
        for k in range(2):
            c3.blob(f"Frost{side}{k}", ((rr() - 0.5) * 0.3 * S, -0.5 * S - 0.006, -(0.3 + rr() * 0.6) * S), (0.05, 0.006, 0.05), ice, arm, coll, segs=10, rings=6)


def build(name, spec, coll):
    root = c3.build_person(name, spec, coll)
    if spec.get("flower"):
        c4.flower_clip(name, spec, c3.child(root, "Head"), coll)
    s4_layers.add_layers(name, spec, root, coll)
    if spec.get("bobbles") and spec.get("ugc_hair") == "mia_pigtails":
        bobbles(name, spec, root, coll)
    if spec.get("lost"):                      # NOT add_gear: no zombie claw hands, just wear and frost
        s4_zgear.rips(name, spec, root, coll, seed=spec["rips"])
        s4_zgear.rags(name, spec, root, coll, seed=7)
        frost(name, root, coll)
    s5_sens.sensify(name, root)
    return root


def main(only):
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    coll = bpy.data.collections.new("Cast5")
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
