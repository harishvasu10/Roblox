"""New original wardrobe pieces for the main-character kit (pants cuts, shoe types, accessories).
All parts are parented to the existing R6 blocks of build_characters.build (S = 0.35 m per stud).
Leg-local: top of leg z=0, bottom z=-2S, front = -Y. Torso-local: centre, 2S x 1S x 2S. Head-local: base z=0, top ~1.2S.
"""
import math
import bpy
import build_characters as bc
import build_short03_cast as c3
import s4_zgear

S = bc.S


def _legs(root):
    return [(c3.child(root, f"{side}Leg"), x) for side, x in (("Left", 1), ("Right", -1))]


def _dark(rgb, k=0.6):
    return tuple(min(1.0, c * k) for c in rgb)


def pants_cut(name, spec, root, coll):
    cut = spec.get("cut")
    if not cut:
        return
    pc = spec["pants"]
    seam = bc.mat(f"{name}_seam", _dark(pc, 0.55), 0.8)
    pm = bc.mat(f"{name}_pantsx", pc, 0.85)
    skin = bc.mat(f"{name}_skin", spec["skin"], 0.5)
    white = bc.mat(f"{name}_white", (0.95, 0.95, 0.93), 0.6)
    acc = bc.mat(f"{name}_pacc", spec.get("pants_accent", (0.95, 0.95, 0.93)), 0.6)
    for leg, x in _legs(root):
        if cut in ("jeans", "ripped", "cuffed"):
            bc.block("Seam", (0.03 * S, 1.0 * S, 1.96 * S), (0, 0, -1.0 * S), seam, leg, loc=(x * 0.49 * S, 0, 0), bevel=0.004, coll=coll)
            bc.block("PocketLine", (0.6 * S, 0.02 * S, 0.03 * S), (0, 0, 0), seam, leg, loc=(x * 0.1 * S, -0.5 * S, -0.25 * S), bevel=0.003, coll=coll)
        if cut == "ripped":
            for k, (zz, w) in enumerate(((-1.0, 0.42), (-1.12, 0.3), (-0.7, 0.2))):
                bc.block(f"Rip{k}", (w * S, 0.02 * S, 0.06 * S), (0, 0, 0), skin, leg, loc=(x * 0.05 * S * (k - 1), -0.495 * S, zz * S), bevel=0.003, coll=coll)
        if cut == "cuffed":
            bc.block("Cuff", (1.04 * S, 1.04 * S, 0.22 * S), (0, 0, 0), bc.mat(f"{name}_cuff", tuple(min(1, c * 1.35) for c in pc), 0.85),
                     leg, loc=(0, 0, -1.55 * S), bevel=0.02, coll=coll)
        if cut == "shorts":
            leg.data.materials[0] = skin
            bc.block("ShortsLeg", (1.04 * S, 1.04 * S, 0.95 * S), (0, 0, 0), pm, leg, loc=(0, 0, -0.46 * S), bevel=0.03, coll=coll)
            bc.block("Hem", (1.06 * S, 1.06 * S, 0.08 * S), (0, 0, 0), seam, leg, loc=(0, 0, -0.92 * S), bevel=0.01, coll=coll)
        if cut == "cargo":
            bc.block("CargoPocket", (0.12 * S, 0.62 * S, 0.62 * S), (0, 0, 0), pm, leg, loc=(x * 0.53 * S, 0, -0.95 * S), bevel=0.02, coll=coll)
            bc.block("CargoFlap", (0.14 * S, 0.66 * S, 0.16 * S), (0, 0, 0), seam, leg, loc=(x * 0.54 * S, 0, -0.66 * S), bevel=0.015, coll=coll)
            bc.block("Knee", (0.8 * S, 0.06 * S, 0.5 * S), (0, 0, 0), pm, leg, loc=(0, -0.5 * S, -1.15 * S), bevel=0.015, coll=coll)
        if cut in ("joggers", "track"):
            bc.block("Elastic", (1.03 * S, 1.03 * S, 0.2 * S), (0, 0, 0), seam, leg, loc=(0, 0, -1.6 * S), bevel=0.03, coll=coll)
        if cut == "track":
            for k in (-1, 1):
                bc.block(f"Stripe{k}", (0.03 * S, 0.1 * S, 1.5 * S), (0, 0, 0), acc, leg, loc=(x * 0.5 * S, k * 0.09 * S, -0.8 * S), bevel=0.004, coll=coll)
        if cut == "joggers":
            bc.block("Drawknot", (0.04 * S, 0.02 * S, 0.3 * S), (0, 0, 0), white, leg, loc=(-x * 0.42 * S, -0.5 * S, -0.15 * S), bevel=0.003, coll=coll)


def shoe_type(name, spec, root, coll):
    kind = spec.get("shoe")
    if not kind:
        return
    upper, accent = spec.get("shoes", ((0.15, 0.15, 0.17), (0.95, 0.95, 0.93)))
    mu, ma = bc.mat(f"{name}_shoeU", upper, 0.5), bc.mat(f"{name}_shoeA", accent, 0.5)
    sole = bc.mat(f"{name}_soleX", spec.get("sole", (0.97, 0.97, 0.95)), 0.6)
    lace = bc.mat(f"{name}_lace", spec.get("lace", (0.97, 0.97, 0.95)), 0.7)
    for leg, x in _legs(root):
        for o in list(leg.children):        # replace the default sneaker
            if o.name.split(".")[0].endswith(("Shoe", "Sole", "Swoosh")):
                bpy.data.objects.remove(o, do_unlink=True)
        if kind in ("hightop", "boot"):
            h = 0.62 if kind == "hightop" else 0.7
            bc.block("ShoeHi", (1.06 * S, 1.3 * S, h * S), (0, -0.12 * S, -2 * S + 0.1 * S + h * S / 2), mu, leg, bevel=0.035, coll=coll)
            bc.block("Collar", (1.1 * S, 1.1 * S, 0.1 * S), (0, 0.0, -2 * S + 0.1 * S + h * S), ma, leg, bevel=0.02, coll=coll)
            if kind == "hightop":
                bc.block("SideStripe", (0.03 * S, 0.9 * S, 0.08 * S), (0, 0, 0), ma, leg, loc=(x * 0.54 * S, -0.1 * S, -1.72 * S), bevel=0.01, coll=coll)
            for k in range(3):                   # three thin lace bars across the tongue
                bc.block(f"Lace{k}", (0.4 * S, 0.03 * S, 0.035 * S), (0, 0, 0), lace, leg,
                         loc=(0, -0.785 * S, -2 * S + 0.3 * S + k * (h - 0.32) * S / 2), bevel=0.003, coll=coll)
            bc.block("SoleX", (1.1 * S, 1.36 * S, (0.16 if kind == "boot" else 0.1) * S), (0, -0.12 * S, -1.95 * S), sole, leg, bevel=0.01, coll=coll)
        elif kind in ("runner", "slipon", "sneaker"):
            bc.block("ShoeLo", (1.04 * S, 1.32 * S, 0.34 * S), (0, -0.12 * S, -1.79 * S), mu, leg, bevel=0.035, coll=coll)
            bc.block("SoleX", (1.08 * S, 1.36 * S, 0.12 * S), (0, -0.12 * S, -1.96 * S), sole, leg, bevel=0.01, coll=coll)
            if kind == "runner":
                for k in range(3):
                    s = bc.block(f"Stripe{k}", (1.07 * S, 0.06 * S, 0.3 * S), (0, 0, 0), ma, leg, loc=(0, (-0.25 + 0.14 * k) * S, -1.79 * S), bevel=0.005, coll=coll)
                    s.rotation_euler = (math.radians(25), 0, 0)
            if kind == "sneaker":
                for k in range(2):
                    bc.block(f"Lace{k}", (0.36 * S, 0.03 * S, 0.03 * S), (0, 0, 0), lace, leg, loc=(0, -0.6 * S, -1.66 * S + k * 0.07 * S), bevel=0.003, coll=coll)
                bc.block("Heel", (1.06 * S, 0.3 * S, 0.3 * S), (0, 0.42 * S, -1.79 * S), ma, leg, bevel=0.02, coll=coll)
            if kind == "slipon":
                bc.block("Band", (1.06 * S, 1.34 * S, 0.07 * S), (0, -0.12 * S, -1.88 * S), ma, leg, bevel=0.005, coll=coll)


def accessories(name, spec, root, coll):
    head, torso = c3.child(root, "Head"), c3.child(root, "Torso")
    if spec.get("cap"):
        s4_zgear.peaked_cap(name, spec["cap"], head, coll)
    if spec.get("helmet"):
        s4_zgear.helmet(name, spec["helmet"], head, coll)
    if spec.get("phones"):
        s4_zgear.headphones(name, head, coll)
    if spec.get("hivis"):
        s4_zgear.hivis(name, spec["hivis"], torso, coll)
    if spec.get("backpack"):
        bp = bc.mat(f"{name}_pack", spec["backpack"], 0.7)
        dk = bc.mat(f"{name}_packdk", _dark(spec["backpack"]), 0.7)
        bc.block("Pack", (1.5 * S, 0.6 * S, 1.6 * S), (0, 0, 0), bp, torso, loc=(0, 0.8 * S, 0.05 * S), bevel=0.06, coll=coll)
        bc.block("PackPocket", (1.1 * S, 0.25 * S, 0.6 * S), (0, 0, 0), dk, torso, loc=(0, 1.15 * S, -0.3 * S), bevel=0.04, coll=coll)
        for x in (-0.55, 0.55):
            bc.block("Strap", (0.22 * S, 0.06 * S, 1.9 * S), (0, 0, 0), dk, torso, loc=(x * S, -0.53 * S, 0.0), bevel=0.01, coll=coll)
    if spec.get("watch"):
        arm = c3.child(root, "LeftArm")
        bc.block("WatchBand", (1.0 * S, 1.0 * S, 0.14 * S), (0, 0, 0), bc.mat(f"{name}_band", (0.1, 0.1, 0.12), 0.6), arm, loc=(0, 0, -1.55 * S), bevel=0.02, coll=coll)
        bc.block("WatchFace", (0.06 * S, 0.4 * S, 0.3 * S), (0, 0, 0), bc.mat(f"{name}_wface", spec["watch"], 0.3), arm, loc=(0.5 * S, 0, -1.55 * S), bevel=0.01, coll=coll)
    if spec.get("chain"):
        g = bc.mat(f"{name}_chain", spec["chain"], 0.25)
        for k in range(9):
            a = math.radians(200 + k * 17.5)
            bc.block(f"Link{k}", (0.12 * S, 0.06 * S, 0.06 * S), (0, 0, 0), g, torso, loc=(math.cos(a) * 0.45 * S, -0.52 * S, 0.95 * S + math.sin(a) * 0.45 * S), bevel=0.01, coll=coll)
    if spec.get("bandana"):
        b = bc.mat(f"{name}_bandana", spec["bandana"], 0.8)
        bc.block("Bandana", (1.32 * S, 1.28 * S, 0.22 * S), (0, 0, 0), b, head, loc=(0, 0, 1.0 * S), bevel=0.05, coll=coll)
        k = bc.block("Knot", (0.3 * S, 0.3 * S, 0.5 * S), (0, 0, 0), b, head, loc=(0.2 * S, 0.7 * S, 0.85 * S), bevel=0.06, coll=coll)
        k.rotation_euler = (0.5, 0.3, 0)
    if spec.get("bag"):
        m = bc.mat(f"{name}_bag", spec["bag"], 0.7)
        s = bc.block("SideStrap", (0.2 * S, 0.06 * S, 2.6 * S), (0, 0, 0), m, torso, loc=(0, -0.53 * S, 0.1 * S), bevel=0.01, coll=coll)
        s.rotation_euler = (0, math.radians(-38), 0)
        bc.block("SideBag", (0.9 * S, 0.4 * S, 0.7 * S), (0, 0, 0), m, torso, loc=(-0.95 * S, -0.45 * S, -0.75 * S), bevel=0.05, coll=coll)
    if spec.get("flashlight"):
        arm = c3.child(root, "RightArm")
        bc.block("Torch", (0.42 * S, 1.3 * S, 0.42 * S), (0, 0, 0), bc.mat(f"{name}_torch", (0.12, 0.12, 0.14), 0.4), arm, loc=(0, -0.7 * S, -1.85 * S), bevel=0.05, coll=coll)
        bc.block("TorchLens", (0.46 * S, 0.08 * S, 0.46 * S), (0, 0, 0), bc.mat(f"{name}_lens", (1, 0.95, 0.75), 0.1), arm, loc=(0, -1.36 * S, -1.85 * S), bevel=0.04, coll=coll)
    if spec.get("hood_up"):
        pass


def apply(name, spec, root, coll):
    pants_cut(name, spec, root, coll)
    shoe_type(name, spec, root, coll)
    accessories(name, spec, root, coll)


# ---- main-character designs (2026-12-20): signature tops -------------------------------------------------
import s4_layers  # noqa: E402

HW, HD, HH = S, S / 2, S


def stripes(name, spec, root, coll):
    """All-around stripe rings on torso and both arms (rugby / striped long-sleeve)."""
    col, n = spec["stripes"]
    m = bc.mat(f"{name}_stripe", col, 0.85)
    torso = c3.child(root, "Torso")
    for k in range(n):
        z = -HH + (k + 0.75) * (2 * HH) / (n + 0.5)
        bc.block(f"StripeT{k}", (2 * HW + 0.012, 2 * HD + 0.012, 0.1 * S * 2), (0, 0, 0), m, torso, loc=(0, 0, z), bevel=0.006, coll=coll)
    for side in ("Left", "Right"):
        arm = c3.child(root, f"{side}Arm")
        for k in range(n - 1):
            z = 0.1 * S - (k + 0.8) * 1.7 * S / n
            bc.block(f"StripeA{side}{k}", (0.95 * S + 0.012, 0.95 * S + 0.012, 0.2 * S), (0, 0, 0), m, arm, loc=(0, 0, z), bevel=0.006, coll=coll)


def varsity(name, spec, root, coll):
    """Open varsity bomber: body colour panels, contrast sleeves, ribbed cuffs/hem/collar, chest letter patch."""
    body, sleeve, rib = spec["varsity"]
    torso = c3.child(root, "Torso")
    mb, ms, mr = bc.mat(f"{name}_vbody", body, 0.8), bc.mat(f"{name}_vsleeve", sleeve, 0.6), bc.mat(f"{name}_vrib", rib, 0.9)
    s4_layers._panels("Varsity", mb, torso, coll, gap=0.15, z0=-HH + 0.06, z1=HH + 0.005, t=0.05, bevel=0.02)
    bc.block("VarsityHem", (2 * HW + 0.11, 2 * HD + 0.11, 0.09), (0, 0, 0), mr, torso, loc=(0, 0, -HH + 0.03), bevel=0.015, coll=coll)
    for sx in (-1, 1):
        t = "L" if sx > 0 else "R"
        bc.block(f"VarsityRib{t}", (0.035, 0.012, 2 * HH - 0.1), (0, 0, 0), mr, torso, loc=(sx * 0.085, -HD - 0.056, 0.03), bevel=0.004, coll=coll)
        lap = bc.block(f"VarsityCollar{t}", (0.14, 0.05, 0.09), (0, 0, 0), mr, torso, loc=(sx * 0.15, -HD - 0.04, HH + 0.01), bevel=0.02, coll=coll)
        lap.rotation_euler = (0, 0, sx * 0.25)
    bc.block("VarsityCollarBack", (0.5, 0.06, 0.1), (0, 0, 0), mr, torso, loc=(0, HD + 0.06, HH + 0.03), bevel=0.02, coll=coll)
    patch = bc.mat(f"{name}_vpatch", spec.get("patch", rib), 0.7)
    bc.block("VarsityPatch", (0.1, 0.016, 0.12), (0, 0, 0), patch, torso, loc=(0.22, -HD - 0.06, 0.12), bevel=0.01, coll=coll)
    bc.block("VarsityPatchIn", (0.06, 0.018, 0.08), (0, 0, 0), mb, torso, loc=(0.22, -HD - 0.064, 0.12), bevel=0.006, coll=coll)
    s4_layers._sleeves("Varsity", ms, mr, root, coll, z_end=-1.5)


def track_jacket(name, spec, root, coll):
    """Zip track jacket, slightly open, two white stripes down each sleeve, stand collar."""
    col, acc = spec["track_jacket"]
    torso = c3.child(root, "Torso")
    m, a = bc.mat(f"{name}_tj", col, 0.55), bc.mat(f"{name}_tja", acc, 0.5)
    s4_layers._panels("Track", m, torso, coll, gap=0.08, z0=-HH - 0.02, z1=HH + 0.005, t=0.045, bevel=0.018)
    bc.block("TrackCollar", (2 * HW * 0.6, 2 * HD + 0.1, 0.1), (0, 0, 0), m, torso, loc=(0, 0.01, HH + 0.04), bevel=0.02, coll=coll)
    for sx in (-1, 1):
        bc.block(f"TrackZip{'L' if sx > 0 else 'R'}", (0.014, 0.012, 2 * HH), (0, 0, 0), a, torso, loc=(sx * 0.045, -HD - 0.05, 0), bevel=0.003, coll=coll)
    s4_layers._sleeves("Track", m, m, root, coll, z_end=-1.55)
    for side, x in (("Left", 1), ("Right", -1)):
        arm = c3.child(root, f"{side}Arm")
        for k in (-1, 1):
            bc.block(f"TrackStripe{side}{k}", (0.012, 0.07, 1.7 * S), (0, 0, 0), a, arm, loc=(x * 0.535 * S * 1.0, k * 0.05, -0.7 * S), bevel=0.003, coll=coll)


def hoodie(name, spec, root, coll):
    """Plain-colour pullover hoodie: hood resting on the back, kangaroo pocket, drawstrings, ribbed cuffs."""
    col = spec["hoodie"]
    torso = c3.child(root, "Torso")
    m, d = bc.mat(f"{name}_hd", col, 0.9), bc.mat(f"{name}_hdd", tuple(c * 0.72 for c in col), 0.9)
    w = bc.mat(f"{name}_hdw", spec.get("strings", (0.95, 0.95, 0.93)), 0.6)
    if spec.get("cuffs"):                    # contrast ribbing (outfit patterns, 2026-12-20)
        d = bc.mat(f"{name}_hdd", spec["cuffs"], 0.9)
    sxs = spec.get("strings_x", 0.06)
    bc.block("HoodRest", (1.5 * S, 0.45 * S, 0.62 * S), (0, 0, 0), m, torso, loc=(0, HD + 0.05, HH + 0.02), bevel=0.06, coll=coll)
    bc.block("HoodRim", (1.2 * S, 0.3 * S, 0.18 * S), (0, 0, 0), m, torso, loc=(0, -HD + 0.02, HH + 0.03), bevel=0.04, coll=coll)
    bc.block("Pocket", (0.42, 0.03, 0.2), (0, 0, 0), m, torso, loc=(0, -HD - 0.015, -0.17), bevel=0.02, coll=coll)
    bc.block("PocketLip", (0.42, 0.032, 0.012), (0, 0, 0), d, torso, loc=(0, -HD - 0.016, -0.07), bevel=0.004, coll=coll)
    for sx in (-1, 1):
        bc.block(f"String{'L' if sx > 0 else 'R'}", (0.016, 0.016, 0.2), (0, 0, 0), w, torso, loc=(sx * sxs, -HD - 0.012, HH - 0.12), bevel=0.004, coll=coll)
    bc.block("HoodieHem", (2 * HW + 0.012, 2 * HD + 0.012, 0.07), (0, 0, 0), d, torso, loc=(0, 0, -HH + 0.035), bevel=0.01, coll=coll)
    for side in ("Left", "Right"):
        arm = c3.child(root, f"{side}Arm")
        bc.block(f"HoodieCuff{side}", (0.95 * S + 0.014, 0.95 * S + 0.014, 0.08), (0, 0, 0), d, arm, loc=(0, 0, -1.62 * S), bevel=0.01, coll=coll)


def tops(name, spec, root, coll):
    if spec.get("stripes"):
        stripes(name, spec, root, coll)
    if spec.get("varsity"):
        varsity(name, spec, root, coll)
    if spec.get("track_jacket"):
        track_jacket(name, spec, root, coll)
    if spec.get("hoodie"):
        hoodie(name, spec, root, coll)


_apply_base = apply


def apply(name, spec, root, coll):   # noqa: F811
    tops(name, spec, root, coll)
    _apply_base(name, spec, root, coll)
