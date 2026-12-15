"""SensBlox character proportions (Harish 2026-12-15 10:43 UTC: "I don't get the feel of SensBlox's character
style... the hairline seems too low... make it exactly like SensBlox's characters").

What their characters have that ours did not (study: project refs/sensblox_stairway/faces_all.jpg):
  - a TALL marshmallow head (about 1.2x taller than wide, very rounded edges), not the short Roblox block head
  - pale, near-white matte skin on everyone
  - a HIGH hairline: hair only covers the top of the head, a big bare forehead between the brows and the hair
  - eyes in the upper half of the head
  - soft, rounded body blocks (big bevels), matte fabric

sensify(root) runs AFTER the normal build (hair is sculpted against the old head first, so it still hugs it):
  the head's top is raised by DZ_HAIR, everything worn on the hair (hair, bobbles, earmuffs, flowers) moves up the
  same amount, and the face + glasses move up only DZ_FACE, so the forehead grows by DZ_HAIR - DZ_FACE.
Head-local units are metres; the old head is 0..0.42 tall and 0.4375 wide.
"""
import bpy

DZ_HAIR = 0.095       # head 0.42 -> 0.515 tall (1.18x its width, like theirs)
DZ_FACE = 0.05        # eyes from ~0.23 to ~0.28 = upper half of the taller head
FACE_PARTS = ("Face", "Bridge", "Lens")
HAIR_SQUASH = {"s5_mom": 0.8}   # hair below the old head top is pulled up toward it by this factor (high hairline);
SQUASH = 0.55                   # Mom keeps her long hair longer
OLD_TOP = 0.42
GLASSES_K = 1.33               # lens rings fit the round eyes drawn at face zoom 1.65
BODY_BEVEL = 0.075    # soft rounded body blocks (was 0.04)
PALE = {             # near-white matte skin like theirs, a hint of each character's own tone
    "s5_jake": (0.95, 0.93, 0.90), "s5_mia": (0.97, 0.91, 0.87), "s5_mom": (0.96, 0.89, 0.84),
    "s5_dad": (0.94, 0.88, 0.83), "s5_giant": (0.96, 0.91, 0.86), "s5_dad_lost": (0.84, 0.88, 0.92),
}


def _child(root, part):
    for ob in root.children_recursive:
        if ob.name.split(".")[0] == part or ob.get("part") == part:
            return ob
    return None


def sensify(name, root):
    head = _child(root, "Head")
    top = max(v.co.z for v in head.data.vertices)
    for v in head.data.vertices:                    # raise the top face: walls get taller, bevel radius unchanged
        if v.co.z > top - 1e-4:
            v.co.z += DZ_HAIR
    head.data.update()
    k = HAIR_SQUASH.get(name, SQUASH)
    sq = lambda z: z if z >= OLD_TOP else OLD_TOP - (OLD_TOP - z) * k   # noqa: E731
    for c in head.children:
        base = c.name.split(".")[0]
        if base.startswith(FACE_PARTS):
            if base != "Face":             # glasses: grow with the bigger eyes (page face zoom 1.35 -> 1.65)
                for v in c.data.vertices:
                    v.co.x *= GLASSES_K
                    v.co.z = 0.244 + (v.co.z - 0.244) * GLASSES_K
                c.data.update()
            c.location.z += DZ_FACE
            continue
        if base == "UGCHair":              # squash the hanging part of the hair up into a cap over the top
            for v in c.data.vertices:
                v.co.z = sq(v.co.z)
            c.data.update()
        elif c.type == "MESH" and len(c.data.vertices):   # bobbles, earmuffs, flowers: move rigidly with the hair
            zc = sum(v.co.z for v in c.data.vertices) / len(c.data.vertices) + c.location.z
            c.location.z += sq(zc) - zc
        c.location.z += DZ_HAIR
    for part in ("Torso", "LeftArm", "RightArm", "LeftLeg", "RightLeg"):
        ob = _child(root, part)
        if ob and "Bevel" in ob.modifiers:
            ob.modifiers["Bevel"].width = BODY_BEVEL
            ob.modifiers["Bevel"].segments = 5
    return root
