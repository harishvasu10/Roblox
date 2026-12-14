"""3D layered clothes for Short #4, in SensBlox's style (Harish 2026-12-13: "characters style similar to that").

His characters wear real 3D clothes over the block body: an open puffer or canvas jacket over a shirt, quilted
bands, collars, pockets, torn hems on the zombies. These helpers add those layers to a built character.
All parts are parented to the Torso or to an arm, so they move with the rig in three.js.

Body frame (studs, S = 0.35 m): torso 2S x 1S x 2S centred on its origin, front = -Y.
Arms hang from the shoulder origin (x = +-1.5S, z = 0.85S); the arm mesh spans z +0.15S .. -1.85S.
Spec keys (used by build_short04_cast.py): vest, jacket, bib, coat (each an sRGB colour).
"""
import math

import build_characters as bc
import build_short03_cast as c3

S = bc.S
HW, HD, HH = S, S / 2, S          # torso half width / half depth / half height


def _panels(tag, m, torso, coll, gap, z0, z1, t=0.05, bands=1, bevel=0.02, flap_t=None):
    """Back, two sides and two front flaps (leaving a centre `gap` open) from z0 to z1, split in `bands` rows."""
    flap_t = flap_t or t
    h = (z1 - z0) / bands
    out = []
    for k in range(bands):
        zc, hh = z0 + h * (k + 0.5), h + (0.012 if bands > 1 else 0)
        out.append(bc.block(f"{tag}Back{k}", (2 * HW + 2 * t, t, hh), (0, 0, 0), m, torso, loc=(0, HD + t / 2, zc), bevel=bevel, coll=coll))
        for sx in (-1, 1):
            out.append(bc.block(f"{tag}Side{k}{'L' if sx > 0 else 'R'}", (0.035, 2 * HD + 2 * t, hh), (0, 0, 0), m, torso,
                                loc=(sx * (HW + 0.0175), 0, zc), bevel=min(bevel, 0.012), coll=coll))
            w = HW + t - gap / 2
            out.append(bc.block(f"{tag}Front{k}{'L' if sx > 0 else 'R'}", (w, flap_t, hh), (0, 0, 0), m, torso,
                                loc=(sx * (gap / 2 + w / 2), -HD - flap_t / 2, zc), bevel=bevel, coll=coll))
    return out


def puffer_vest(name, rgb, torso, coll):
    """Open quilted puffer vest: 3 puffy rows, standing back collar, folded front collar, light zip edges."""
    m = bc.mat(f"{name}_vest", rgb, 0.5)
    edge = bc.mat(f"{name}_vestedge", tuple(min(1, c * 1.6 + 0.08) for c in rgb), 0.4)
    _panels("Vest", m, torso, coll, gap=0.2, z0=-HH - 0.01, z1=HH + 0.005, t=0.07, bands=3, bevel=0.032)
    for sx in (-1, 1):            # shoulder tops, so the vest reads from above too
        bc.block(f"VestShoulder{'L' if sx > 0 else 'R'}", (0.2, 2 * HD + 0.1, 0.06), (0, 0, 0), m, torso,
                 loc=(sx * 0.24, 0, HH + 0.01), bevel=0.025, coll=coll)
        bc.block(f"VestZip{'L' if sx > 0 else 'R'}", (0.018, 0.012, 2 * HH), (0, 0, 0), edge, torso,
                 loc=(sx * 0.105, -HD - 0.072, 0), bevel=0.004, coll=coll)
        lap = bc.block(f"VestCollar{'L' if sx > 0 else 'R'}", (0.13, 0.06, 0.11), (0, 0, 0), m, torso,
                       loc=(sx * 0.16, -HD - 0.05, HH + 0.02), bevel=0.025, coll=coll)
        lap.rotation_euler = (0, 0, sx * 0.25)
    bc.block("VestCollarBack", (0.5, 0.07, 0.13), (0, 0, 0), m, torso, loc=(0, HD + 0.075, HH + 0.04), bevel=0.03, coll=coll)


def _sleeves(tag, m, cuff, root, coll, z_end=-1.5, torn=False, rr=None):
    for side in ("Left", "Right"):
        arm = c3.child(root, f"{side}Arm")
        top, bot = 0.2 * S, z_end * S
        bc.block(f"{tag}Sleeve{side}", (1.07 * S, 1.07 * S, top - bot), (0, 0, 0), m, arm, loc=(0, 0, (top + bot) / 2), bevel=0.03, coll=coll)
        if cuff is not None:
            bc.block(f"{tag}Cuff{side}", (1.1 * S, 1.1 * S, 0.12), (0, 0, 0), cuff, arm, loc=(0, 0, bot + 0.05), bevel=0.02, coll=coll)
        if torn:                  # ragged strips hanging off the sleeve end
            for k in range(4):
                a = k / 4 * 2 * math.pi + rr() * 0.6
                L = 0.04 + rr() * 0.08
                bc.block(f"{tag}Rag{side}{k}", (0.08, 0.02, L), (0, 0, -L / 2), m, arm,
                         loc=(0.17 * math.cos(a), 0.17 * math.sin(a), bot), bevel=0.006, coll=coll).rotation_euler = (0, 0, a + math.pi / 2)


def canvas_jacket(name, rgb, root, coll):
    """Dad: open canvas work jacket over the flannel: long sleeves with darker cuffs, two chest pockets."""
    torso = c3.child(root, "Torso")
    m = bc.mat(f"{name}_jacket", rgb, 0.95)
    dark = bc.mat(f"{name}_jacketdark", tuple(c * 0.62 for c in rgb), 0.95)
    _panels("Jacket", m, torso, coll, gap=0.17, z0=-HH - 0.03, z1=HH + 0.005, t=0.045, bevel=0.018)
    for sx in (-1, 1):
        bc.block(f"JacketPocket{'L' if sx > 0 else 'R'}", (0.12, 0.014, 0.11), (0, 0, 0), dark, torso,
                 loc=(sx * 0.25, -HD - 0.052, 0.12), bevel=0.006, coll=coll)
        bc.block(f"JacketHem{'L' if sx > 0 else 'R'}", (HW + 0.045 - 0.085, 0.05, 0.05), (0, 0, 0), dark, torso,
                 loc=(sx * (0.085 + (HW + 0.045 - 0.085) / 2), -HD - 0.025, -HH - 0.03), bevel=0.012, coll=coll)
    _sleeves("Jacket", m, dark, root, coll, z_end=-1.48)
    tail = c3.child(root, "ScarfTail")          # the scarf tail hangs OVER the jacket
    if tail:
        tail.location.y -= 0.05


def overall_bib(name, rgb, torso, coll):
    """Mia: 3D denim bib with straps over the shoulders, gold buttons and a front pocket."""
    m = bc.mat(f"{name}_bib", rgb, 0.9)
    dark = bc.mat(f"{name}_bibdark", tuple(c * 0.75 for c in rgb), 0.9)
    gold = bc.mat(f"{name}_bibbutton", (0.95, 0.76, 0.30), 0.3)
    bc.block("Bib", (0.44, 0.035, 0.36), (0, 0, 0), m, torso, loc=(0, -HD - 0.017, -0.02), bevel=0.012, coll=coll)
    bc.block("BibPocket", (0.18, 0.012, 0.11), (0, 0, 0), dark, torso, loc=(0, -HD - 0.04, 0.02), bevel=0.004, coll=coll)
    bc.block("BibBand", (2 * HW + 0.03, 2 * HD + 0.03, 0.08), (0, 0, 0), m, torso, loc=(0, 0, -HH + 0.04), bevel=0.012, coll=coll)
    for sx in (-1, 1):
        t = 'L' if sx > 0 else 'R'
        bc.block(f"BibStrapF{t}", (0.07, 0.022, HH - 0.14), (0, 0, 0), m, torso, loc=(sx * 0.16, -HD - 0.012, HH - (HH - 0.14) / 2 + 0.005), bevel=0.006, coll=coll)
        bc.block(f"BibStrapTop{t}", (0.07, 2 * HD + 0.05, 0.022), (0, 0, 0), m, torso, loc=(sx * 0.16, 0, HH + 0.008), bevel=0.006, coll=coll)
        bc.block(f"BibStrapB{t}", (0.07, 0.022, 2 * HH - 0.08), (0, 0, 0), m, torso, loc=(sx * 0.12, HD + 0.012, 0.04), bevel=0.006, coll=coll)
        c3.blob(f"BibButton{t}", (sx * 0.16, -HD - 0.038, HH - 0.17), (0.026, 0.012, 0.026), gold, torso, coll, segs=14, rings=8)


def torn_coat(name, rgb, root, coll, seed=3):
    """Zombie: open dirty coat with a ragged hem and torn sleeves (SensBlox's ripped jackets)."""
    s = [seed * 7919 + 13]

    def rr():
        s[0] = (s[0] * 16807) % 2147483647
        return s[0] / 2147483647
    torso = c3.child(root, "Torso")
    m = bc.mat(f"{name}_coat", rgb, 1.0)
    dark = bc.mat(f"{name}_coatdark", tuple(c * 0.55 for c in rgb), 1.0)
    _panels("Coat", m, torso, coll, gap=0.2, z0=-HH, z1=HH + 0.005, t=0.045, bevel=0.015)
    for k in range(7):            # ragged hem: strips of random length along the front flaps and back
        sx = -1 if k < 3 else 1
        x = sx * (0.13 + 0.08 * (k % 3)) if k < 6 else 0.0
        y = -HD - 0.025 if k < 6 else HD + 0.025
        L = 0.03 + rr() * 0.06
        bc.block(f"CoatRag{k}", (0.07, 0.03, L), (0, 0, -L / 2), m, torso, loc=(x, y, -HH), bevel=0.006, coll=coll)
    for k in range(2):            # torn holes / stains on the flaps
        sx = -1 if k == 0 else 1
        c3.blob(f"CoatHole{k}", (sx * (0.2 + rr() * 0.08), -HD - 0.046, -0.1 + rr() * 0.25), (0.035, 0.006, 0.028), dark, torso, coll, segs=12, rings=6)
    _sleeves("Coat", m, None, root, coll, z_end=-1.25, torn=True, rr=rr)


def add_layers(name, spec, root, coll):
    torso = c3.child(root, "Torso")
    if spec.get("vest"):
        puffer_vest(name, spec["vest"], torso, coll)
    if spec.get("jacket"):
        canvas_jacket(name, spec["jacket"], root, coll)
    if spec.get("bib"):
        overall_bib(name, spec["bib"], torso, coll)
    if spec.get("coat"):
        torn_coat(name, spec["coat"], root, coll, seed=spec.get("coat_seed", 3))
