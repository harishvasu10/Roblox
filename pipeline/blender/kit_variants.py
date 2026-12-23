"""Variant lists for kit_render.py sheets (our own original items, not from the Roblox catalog).
Each entry: (tag, label, spec overrides on the base kid look)."""
SHEETS = {}
BROWN, DARK, BLACK, BLONDE, GINGER, CHESTNUT, ASH = (0.30, 0.17, 0.08), (0.16, 0.10, 0.06), (0.06, 0.05, 0.05), \
    (0.93, 0.78, 0.40), (0.78, 0.36, 0.12), (0.45, 0.24, 0.10), (0.62, 0.60, 0.58)
PLAIN = dict(print=None, shirt=(0.93, 0.93, 0.92), vest=None, scarf=None)
H = []
ugc = [("jake_curls", "Curly Puffs", BROWN), ("ref_flicks", "Flicks", DARK), ("big_wave", "Big Wave", BLONDE),
       ("side_swoop", "Side Swoop", BLACK), ("messy_top", "Messy Top", GINGER), ("bowl_bob", "Bowl Bob", CHESTNUT),
       ("spiky_up", "Spiky Up", BLACK), ("curtains", "Curtains", BROWN), ("slick_back", "Slick Back", DARK),
       ("curly_puffs", "Curly Cloud", BLACK), ("long_fringe", "Long Fringe", BLONDE), ("dad_neat", "Neat Side Part", BROWN),
       ("mia_pigtails", "Pigtails", GINGER), ("mom_long", "Long Waves", CHESTNUT), ("giant_bedhead", "Bedhead", ASH)]
for k, (st, lab, col) in enumerate(ugc, 1):
    H.append((f"h{k:02d}", lab, dict(PLAIN, ugc_hair=st, mesh_hair=None, hair=col)))
mesh = [("ref_shaggy", "Shaggy", BROWN), ("side_sweep", "Side Sweep", BLONDE), ("middle_part", "Middle Part", BLACK),
        ("messy_fluffy", "Messy Fluffy", CHESTNUT), ("mullet", "Mullet", DARK), ("emo_fringe", "Emo Fringe", BLACK),
        ("short_crop", "Short Crop", BROWN), ("wolf_cut", "Wolf Cut", GINGER), ("faux_hawk", "Faux Hawk", DARK),
        ("spiky_up", "Spiky Blades", BLONDE)]
for k, (st, lab, col) in enumerate(mesh, len(H) + 1):
    H.append((f"h{k:02d}", lab, dict(PLAIN, ugc_hair=None, mesh_hair=st, hair=col)))
SHEETS["hair"] = ("head", (420, 420), H)

O = []
prints = [("hoodie", "Green Hoodie", (0.13, 0.36, 0.25)), ("leo_hoodie", "Orange Hoodie", (0.85, 0.45, 0.15)),
          ("kid_tee_a", "Grey Tee", (0.80, 0.84, 0.86)), ("kid_tee_b", "Sage Tee", (0.60, 0.74, 0.60)),
          ("kid_tee_c", "Purple Tee", (0.62, 0.30, 0.78)), ("cardigan", "Mustard Cardigan", (0.93, 0.70, 0.22)),
          ("s3_cardigan_lilac", "Lilac Cardigan", (0.65, 0.51, 0.75)), ("s3_flannel_red", "Red Flannel", (0.69, 0.14, 0.14)),
          ("s3_flannel_blue", "Blue Flannel", (0.18, 0.30, 0.55)), ("s3_knit_red", "Red Knit", (0.69, 0.18, 0.20)),
          ("s3_knit_cream", "Cream Knit", (0.88, 0.84, 0.74)), ("s3_knit_sky", "Sky Knit", (0.55, 0.70, 0.86)),
          ("s3_puffer_red", "Red Puffer", (0.78, 0.16, 0.16)), ("s3_puffer_yellow", "Yellow Puffer", (0.94, 0.75, 0.16)),
          ("s3_puffer_mint", "Mint Puffer", (0.47, 0.80, 0.70)), ("s3_puffer_pink", "Pink Puffer", (0.94, 0.51, 0.67)),
          ("s3_puffer_black", "Black Puffer", (0.18, 0.19, 0.22)), ("s3_parka_green", "Green Parka", (0.27, 0.37, 0.24)),
          ("s3_parka_navy", "Navy Parka", (0.16, 0.22, 0.37)), ("s3_parka_purple", "Purple Parka", (0.47, 0.31, 0.63)),
          ("s3_coat_brown", "Brown Coat", (0.47, 0.31, 0.20)), ("s3_coat_navy", "Navy Coat", (0.14, 0.18, 0.29)),
          ("s3_vest_grey", "Sweater Vest", (0.59, 0.59, 0.61)), ("s3_overalls", "Overalls", (0.98, 0.96, 0.89)),
          ("s3_xmas_blue", "Holiday Sweater", (0.16, 0.29, 0.59)), ("pajamas", "Pyjamas", (0.95, 0.59, 0.73))]
for k, (pr, lab, col) in enumerate(prints, 1):
    O.append((f"o{k:02d}", lab, dict(print=pr, shirt=col, vest=None, scarf=None)))
layers = [("Puffer Vest + Knit", dict(print="s3_knit_red", shirt=(0.69, 0.18, 0.20), vest=(0.16, 0.22, 0.40))),
          ("Canvas Jacket + Tee", dict(print="kid_tee_a", shirt=(0.80, 0.84, 0.86), jacket=(0.55, 0.42, 0.25))),
          ("Hoodie, Hood Down", dict(print="hoodie", shirt=(0.13, 0.36, 0.25), hood=True)),
          ("Navy Vest + Flannel", dict(print="s3_flannel_red", shirt=(0.69, 0.14, 0.14), vest=(0.12, 0.13, 0.16))),
          ("Bib Overalls", dict(print="kid_tee_c", shirt=(0.62, 0.30, 0.78), bib=(0.27, 0.41, 0.65))),
          ("Hi-Vis Vest", dict(print="kid_tee_a", shirt=(0.80, 0.84, 0.86), hivis=(0.95, 0.85, 0.10)))]
for k, (lab, sp) in enumerate(layers, len(O) + 1):
    O.append((f"o{k:02d}", lab, dict(sp, scarf=sp.get("scarf"))))
for t, l, s in O:
    s.update(ugc_hair="jake_curls", hair=BROWN)
SHEETS["outfits"] = ("full", (420, 640), O)

P = []
DENIM, LDENIM, BLACKP, KHAKI, OLIVE, GREYP, NAVY, RED = (0.22, 0.33, 0.55), (0.45, 0.58, 0.78), (0.13, 0.13, 0.15), \
    (0.72, 0.62, 0.45), (0.35, 0.40, 0.25), (0.45, 0.46, 0.50), (0.14, 0.17, 0.30), (0.65, 0.14, 0.16)
pants = [("Blue Jeans", dict(pants=DENIM, cut="jeans")), ("Light Jeans", dict(pants=LDENIM, cut="jeans")),
         ("Ripped Jeans", dict(pants=DENIM, cut="ripped")), ("Cuffed Jeans", dict(pants=DENIM, cut="cuffed")),
         ("Black Jeans", dict(pants=BLACKP, cut="jeans")), ("Khaki Cargo", dict(pants=KHAKI, cut="cargo")),
         ("Olive Cargo", dict(pants=OLIVE, cut="cargo")), ("Grey Joggers", dict(pants=GREYP, cut="joggers")),
         ("Black Joggers", dict(pants=BLACKP, cut="joggers")), ("Navy Track Pants", dict(pants=NAVY, cut="track")),
         ("Red Track Pants", dict(pants=RED, cut="track")), ("Denim Shorts", dict(pants=DENIM, cut="shorts")),
         ("Khaki Shorts", dict(pants=KHAKI, cut="shorts")), ("Black Shorts", dict(pants=BLACKP, cut="shorts")),
         ("Plaid Skirt Navy", dict(pants=(0.93, 0.93, 0.92), skirt=NAVY, cut=None)),
         ("Red Skirt", dict(pants=(0.16, 0.17, 0.24), skirt=RED, cut=None))]
for k, (lab, sp) in enumerate(pants, 1):
    P.append((f"p{k:02d}", lab, dict(sp, print="kid_tee_a", shirt=(0.80, 0.84, 0.86), vest=None, scarf=None,
                                     shoe="sneaker", shoes=((0.95, 0.95, 0.93), (0.20, 0.22, 0.26)))))
SHEETS["pants"] = ("legs", (420, 480), P)

SH = []
W, K, R, Bl, G, Br = (0.95, 0.95, 0.93), (0.10, 0.10, 0.12), (0.78, 0.14, 0.16), (0.16, 0.34, 0.75), (0.20, 0.55, 0.30), (0.45, 0.28, 0.14)
shoes = [("White Sneakers", "sneaker", (W, K)), ("Black Sneakers", "sneaker", (K, W)), ("Red Sneakers", "sneaker", (R, W)),
         ("Blue Sneakers", "sneaker", (Bl, W)), ("Black High-Tops", "hightop", (K, W)), ("Red High-Tops", "hightop", (R, W)),
         ("White High-Tops", "hightop", (W, K)), ("Green High-Tops", "hightop", (G, W)), ("Brown Boots", "boot", (Br, (0.3, 0.18, 0.09))),
         ("Black Boots", "boot", (K, (0.25, 0.25, 0.27))), ("Tan Work Boots", "boot", ((0.72, 0.55, 0.32), (0.4, 0.26, 0.12))),
         ("Grey Runners", "runner", ((0.55, 0.57, 0.62), (0.95, 0.45, 0.10))), ("Blue Runners", "runner", (Bl, (0.95, 0.85, 0.2))),
         ("Black Slip-Ons", "slipon", (K, W)), ("Checker-Band Slip-Ons", "slipon", (W, K)), ("Pink Runners", "runner", ((0.95, 0.55, 0.70), W))]
for k, (lab, kind, cols) in enumerate(shoes, 1):
    sp = dict(shoe=kind, shoes=cols, pants=DENIM, cut="jeans", print="kid_tee_a", shirt=(0.80, 0.84, 0.86), vest=None, scarf=None)
    if kind == "boot":
        sp.update(sole=(0.2, 0.14, 0.08), lace=(0.85, 0.7, 0.4))
    SH.append((f"s{k:02d}", lab, sp))
SHEETS["shoes"] = ("feet", (420, 360), SH)

A = []
acc = [("Baseball Cap", dict(cap=(0.78, 0.14, 0.16), ugc_hair=None, mesh_hair="short_crop")), ("Navy Cap", dict(cap=(0.14, 0.17, 0.30), ugc_hair=None, mesh_hair="short_crop")),
       ("Knit Beanie", dict(hat="beanie", hat_color=(0.16, 0.30, 0.60))), ("Red Beanie", dict(hat="beanie", hat_color=(0.78, 0.14, 0.16))),
       ("Headphones", dict(phones=True, ugc_hair=None, mesh_hair="short_crop")), ("Round Glasses", dict(glasses=(0.10, 0.10, 0.12))),
       ("Gold Glasses", dict(glasses=(0.75, 0.60, 0.25))), ("Bike Helmet", dict(helmet=(0.20, 0.55, 0.85), ugc_hair=None, mesh_hair="short_crop")),
       ("Winter Scarf", dict(scarf=(0.16, 0.44, 0.28))), ("Striped Scarf Red", dict(scarf=(0.80, 0.14, 0.16))),
       ("Earmuffs", dict(earmuffs=(0.95, 0.55, 0.70))), ("Mittens", dict(mittens=(0.16, 0.30, 0.60))),
       ("School Backpack", dict(backpack=(0.85, 0.25, 0.20), _yaw=-130)), ("Blue Backpack", dict(backpack=(0.16, 0.34, 0.75), _yaw=-130)),
       ("Messenger Bag", dict(bag=(0.45, 0.30, 0.16))), ("Wrist Watch", dict(watch=(0.85, 0.85, 0.90))),
       ("Gold Chain", dict(chain=(0.95, 0.75, 0.25))), ("Bandana", dict(bandana=(0.78, 0.14, 0.16))),
       ("Flashlight", dict(flashlight=True))]
for k, (lab, sp) in enumerate(acc, 1):
    sp = dict(sp)
    base = dict(print="kid_tee_a", shirt=(0.80, 0.84, 0.86), vest=None, scarf=None, ugc_hair="jake_curls", hair=BROWN)
    base.update(sp)
    A.append((f"a{k:02d}", lab, base))
SHEETS["accessories"] = ("upper", (420, 480), A)
SHEETS["test"] = ("head", (420, 420), H[:1])

# ---- 10 main-character designs (2026-12-20, ranked later against Baseplate/SensBlox/Gneef/Volze/HaroTalks) ----
WHITE, CREAM, NAVYD = (0.95, 0.95, 0.93), (0.93, 0.89, 0.78), (0.12, 0.15, 0.30)
NONE = dict(print=None, vest=None, scarf=None, jacket=None, hood=False, ugc_hair=None, mesh_hair=None)
def D(**kw):
    d = dict(NONE); d.update(kw); return d
MC = [
    ("c01", "Varsity Wolf", D(mesh_hair="wolf_cut", hair=(0.78, 0.34, 0.12), shirt=WHITE, print="kid_tee_a",
        varsity=((0.12, 0.17, 0.36), CREAM, (0.75, 0.16, 0.18)), patch=(0.75, 0.16, 0.18),
        pants=(0.12, 0.12, 0.14), cut="jeans", shoe="hightop", shoes=(WHITE, (0.75, 0.16, 0.18)))),
    ("c02", "Rugby Stripes", D(ugc_hair="spiky_up", hair=(0.06, 0.05, 0.05), shirt=(0.10, 0.32, 0.30),
        stripes=((0.95, 0.93, 0.86), 4), pants=(0.72, 0.62, 0.45), cut="cargo", shoe="boot",
        shoes=((0.45, 0.28, 0.14), (0.3, 0.18, 0.09)), sole=(0.2, 0.14, 0.08), lace=(0.85, 0.7, 0.4))),
    ("c03", "Track Jacket", D(ugc_hair="side_swoop", hair=(0.18, 0.11, 0.07), shirt=(0.12, 0.42, 0.48), print="kid_tee_a",
        track_jacket=((0.12, 0.42, 0.48), WHITE), pants=(0.40, 0.41, 0.45), cut="joggers", shoe="runner",
        shoes=(WHITE, (0.12, 0.42, 0.48)))),
    ("c04", "Mustard Hoodie", D(ugc_hair="curly_puffs", hair=(0.06, 0.05, 0.05), skin=(0.56, 0.38, 0.26),
        shirt=(0.92, 0.66, 0.16), hoodie=(0.92, 0.66, 0.16), pants=(0.45, 0.58, 0.78), cut="cuffed",
        shoe="hightop", shoes=((0.20, 0.50, 0.30), WHITE), backpack=(0.72, 0.16, 0.16), _yaw=None)),
    ("c05", "Night Explorer", D(mesh_hair="messy_fluffy", hair=(0.45, 0.24, 0.10), shirt=(0.27, 0.37, 0.24),
        print="s3_parka_green", pants=(0.35, 0.40, 0.25), cut="cargo", shoe="boot", shoes=((0.16, 0.14, 0.12), (0.3, 0.3, 0.3)),
        sole=(0.12, 0.1, 0.08), lace=(0.8, 0.6, 0.3), flashlight=True)),
    ("c06", "Puffer Street", D(mesh_hair="middle_part", hair=(0.80, 0.78, 0.74), shirt=(0.18, 0.19, 0.22),
        print="s3_puffer_black", pants=(0.14, 0.17, 0.30), cut="track", pants_accent=(0.85, 0.15, 0.18),
        shoe="runner", shoes=((0.85, 0.15, 0.18), WHITE), watch=(0.9, 0.9, 0.95))),
    ("c07", "Flannel Layer", D(mesh_hair="short_crop", hair=(0.30, 0.17, 0.08), shirt=WHITE, print="kid_tee_a",
        jacket=(0.20, 0.33, 0.58), pants=(0.22, 0.33, 0.55), cut="jeans", shoe="boot",
        shoes=((0.72, 0.55, 0.32), (0.4, 0.26, 0.12)), sole=(0.25, 0.16, 0.08), lace=(0.85, 0.7, 0.4), bag=(0.45, 0.30, 0.16))),
    ("c08", "Surf Vest", D(ugc_hair="big_wave", hair=(0.93, 0.78, 0.40), shirt=(0.55, 0.70, 0.86), print="s3_knit_sky",
        vest=(0.12, 0.15, 0.30), pants=(0.72, 0.62, 0.45), cut="shorts", shoe="slipon", shoes=(WHITE, (0.12, 0.15, 0.30)))),
    ("c09", "Maroon Emo", D(mesh_hair="emo_fringe", hair=(0.07, 0.07, 0.12), shirt=(0.45, 0.10, 0.16), hoodie=(0.45, 0.10, 0.16),
        pants=(0.12, 0.12, 0.14), cut="ripped", shoe="slipon", shoes=((0.1, 0.1, 0.12), WHITE), chain=(0.82, 0.82, 0.86))),
    ("c10", "Classic Jake", D(ugc_hair="jake_curls", hair=(0.30, 0.17, 0.08), shirt=(0.69, 0.18, 0.20), print="s3_knit_red",
        vest=(0.16, 0.22, 0.40), scarf=(0.16, 0.44, 0.28), pants=(0.30, 0.31, 0.34), cut="jeans", shoe="sneaker",
        shoes=((0.69, 0.18, 0.20), WHITE))),
]
for t, l, s in MC:
    s.pop("_yaw", None)
SHEETS["main"] = ("profile", (640, 1040), MC)

# ---- Harish 2026-12-20 01:30 IST: Mustard Hoodie, completely white skin, 7 picked hair looks ----
import kit_hair  # noqa: E402,F401  registers the rbx_* styles
WSKIN = (0.97, 0.97, 0.96)
_mh = dict(MC[3][2]); _mh.update(skin=WSKIN, ugc_hair=None, mesh_hair=None)
PICK = [("w56", "#56 Crazy Game Dev", dict(mesh_hair="rbx_gamedev", hair=(0.24, 0.14, 0.09))),
        ("w52", "#52 Black Spiked", dict(ugc_hair="rbx_spiked", hair=(0.08, 0.08, 0.09))),
        ("w62", "#62 Blonde Popstar", dict(mesh_hair="rbx_popstar", hair=(0.90, 0.68, 0.14))),
        ("w108", "#108 Midnight Flash", dict(mesh_hair="rbx_midnight", hair=(0.16, 0.16, 0.18))),
        ("w104", "#104 Great Hair Day", dict(ugc_hair="rbx_greathair", hair=(0.44, 0.33, 0.15))),
        ("w102", "#102 Aqua Dream", dict(mesh_hair="rbx_aqua", hair=(0.10, 0.52, 0.54))),
        ("w23", "#23 Dreamy Black", dict(mesh_hair="rbx_dreamy", hair=(0.07, 0.08, 0.11)))]
SHEETS["white"] = ("profile", (640, 1040), [(t, l, dict(_mh, **h)) for t, l, h in PICK])

# ---- Harish 2026-12-20 01:42 IST: "exactly like the Roblox reference" (as Gneef/Baseplate use): the REAL catalog
# hair meshes + textures (tools/kit/rbx_fetch.py -> ~/rbx_cache), classic Roblox head, white skin, Mustard Hoodie ----
_ex = dict(_mh, classic_head=True, face_zoom=1.35)
EXACT = [("x56", "#56 Crazy Game Dev Hair", 248286896), ("x52", "#52 Black Spiked Hair", 3814450142),
         ("x62", "#62 Blonde Popstar Hair", 835065199), ("x108", "#108 Midnight Flash Anime Hair", 15364595),
         ("x104", "#104 Great Hair Day", 74174889), ("x102", "#102 Aqua Dream Hair", 168167496),
         ("x23", "#23 Dreamy Black Hair", 295456068)]
SHEETS["exact"] = ("profile", (640, 1040), [(t, l, dict(_ex, rbx_hair=a)) for t, l, a in EXACT])
SHEETS["exact_head"] = ("head", (560, 560), [(t, l, dict(_ex, rbx_hair=a)) for t, l, a in EXACT])

# ---- Harish 2026-12-20 02:00 IST: #23 Dreamy Black with GOLDEN streaks, no backpack, new hoodie/pants/shoe colours,
# unique professional patterns, strong identification, subtle SensBlox-like fabric texture ----
GOLD, CHAR = (0.98, 0.74, 0.16), (0.17, 0.18, 0.21)
_o = dict(_ex, rbx_hair=295456068, rbx_tex="gold", backpack=None, fabric=True, strings_x=0.1)
def _hood(col, **kw):
    d = dict(_o, shirt=col, hoodie=col); d.update(kw); return d
OUTFITS = [
    ("o1", "Gold Bolt", _hood(CHAR, pattern=("bolt", (GOLD,)), cuffs=GOLD, strings=GOLD,
        pants=(0.20, 0.27, 0.42), cut="jeans", shoe="hightop", shoes=(WHITE, GOLD))),
    ("o2", "Navy Chevron", _hood((0.12, 0.17, 0.33), pattern=("chevron", ((0.95, 0.93, 0.86), GOLD)), strings=(0.95, 0.93, 0.86),
        pants=(0.76, 0.66, 0.48), cut="cuffed", shoe="runner", shoes=(WHITE, (0.12, 0.17, 0.33)))),
    ("o3", "Split Teal", _hood((0.10, 0.45, 0.47), pattern=("split", ((0.93, 0.89, 0.78), GOLD)), strings=GOLD,
        pants=(0.12, 0.12, 0.14), cut="cargo", shoe="sneaker", shoes=((0.95, 0.50, 0.15), WHITE))),
    ("o4", "Crimson Racer", _hood((0.70, 0.13, 0.17), pattern=("band", ((0.10, 0.10, 0.12), GOLD)), cuffs=(0.10, 0.10, 0.12),
        pants=(0.42, 0.43, 0.47), cut="joggers", shoe="runner", shoes=((0.12, 0.12, 0.14), (0.70, 0.13, 0.17)))),
    ("o5", "Forest Check", _hood((0.16, 0.36, 0.24), pattern=("check", ((0.08, 0.09, 0.09), GOLD)), strings=GOLD,
        pants=(0.14, 0.15, 0.18), cut="ripped", shoe="hightop", shoes=(WHITE, (0.16, 0.36, 0.24)))),
    ("o6", "Purple Raglan", _hood((0.92, 0.92, 0.90), pattern=("raglan", ((0.40, 0.22, 0.62), GOLD)), cuffs=(0.40, 0.22, 0.62),
        pants=(0.16, 0.20, 0.32), cut="jeans", shoe="hightop", shoes=((0.40, 0.22, 0.62), WHITE))),
]
SHEETS["outfits23"] = ("profile", (640, 1040), OUTFITS)
SHEETS["outfits23_head"] = ("upper", (560, 700), OUTFITS)

# ---- Harish 2026-12-20 02:10 IST: 15 styles, NO gold on clothes, bright-but-soft colours, all different clothes /
# shoes / designs; SensBlox blue-jacket painted texture on 4 (s01-s04). Hair stays #23 with golden streaks. ----
COB, TEAL, CORAL, SKY = (0.18, 0.45, 0.85), (0.10, 0.50, 0.52), (0.93, 0.45, 0.38), (0.45, 0.70, 0.92)
NAVY, MINT, PURP, RED = (0.13, 0.18, 0.34), (0.50, 0.80, 0.68), (0.52, 0.35, 0.78), (0.82, 0.22, 0.24)
LIME, GREY, DENIM, KHAKI, BLACK = (0.50, 0.70, 0.32), (0.55, 0.56, 0.60), (0.32, 0.47, 0.70), (0.76, 0.66, 0.48), (0.11, 0.11, 0.13)
BOOTS = dict(shoe="boot", shoes=((0.45, 0.28, 0.14), (0.3, 0.18, 0.09)), sole=(0.2, 0.14, 0.08), lace=(0.85, 0.7, 0.4))
_s = dict(_ex, rbx_hair=295456068, rbx_tex="gold", backpack=None, fabric=True, hoodie=None, strings_x=0.1)
def _st(**kw):
    d = dict(_s); d.update(kw); return d
HS = 0.475 * 0.35            # bare-arm half width (sleeve stitches on hoodies / vests)
STYLES15 = [
    ("s01", "SensBlox Blue Jacket", _st(shirt=WHITE, jacket=COB, paint=["jacket", "jacketdark"], patterns=[("trim", ("jacket", 0.17, 0.045))],
        pants=BLACK, cut="track", pants_accent=WHITE, shoe="sneaker", shoes=(WHITE, BLACK))),
    ("s02", "Painted Teal Hoodie", _st(shirt=TEAL, hoodie=TEAL, strings=WHITE, paint=["hd", "shirt"], patterns=[("trim", ("hd", None, 0.0, HS))],
        pants=(0.90, 0.87, 0.80), cut="joggers", shoe="runner", shoes=(WHITE, TEAL))),
    ("s03", "Painted Coral Track", _st(shirt=WHITE, track_jacket=(CORAL, WHITE), paint=["tj"], patterns=[("trim", ("tj", 0.08, 0.045))],
        pants=GREY, cut="jeans", shoe="hightop", shoes=(WHITE, CORAL))),
    ("s04", "Painted Sky Vest", _st(shirt=NAVY, vest=SKY, paint=["vest"], patterns=[("trim", ("vest", 0.2, 0.07, HS))],
        pants=KHAKI, cut="cargo", **BOOTS)),
    ("s05", "Teal Split Hoodie", _st(shirt=TEAL, hoodie=TEAL, strings=WHITE, patterns=[("split", (CREAM, WHITE))],
        pants=BLACK, cut="cargo", shoe="sneaker", shoes=((0.95, 0.50, 0.15), WHITE))),
    ("s06", "Navy Chevron", _st(shirt=NAVY, hoodie=NAVY, strings=WHITE, patterns=[("chevron2", (WHITE, SKY))],
        pants=KHAKI, cut="cuffed", shoe="runner", shoes=(WHITE, NAVY))),
    ("s07", "Teal Varsity", _st(shirt=WHITE, varsity=(TEAL, CREAM, NAVY), patch=CREAM,
        pants=BLACK, cut="jeans", shoe="hightop", shoes=(WHITE, TEAL))),
    ("s08", "Cobalt Rugby", _st(shirt=COB, stripes=(WHITE, 4), pants=KHAKI, cut="cuffed", shoe="slipon", shoes=(WHITE, NAVY))),
    ("s09", "Purple Track", _st(shirt=WHITE, track_jacket=(PURP, WHITE), pants=BLACK, cut="joggers", shoe="runner", shoes=(PURP, WHITE))),
    ("s10", "Red Flannel", _st(shirt=WHITE, jacket=RED, patterns=[("checkmat", ("jacket", RED, BLACK, 14.0))],
        pants=DENIM, cut="jeans", **BOOTS)),
    ("s11", "Mint Raglan", _st(shirt=WHITE, hoodie=WHITE, strings=MINT, cuffs=MINT, patterns=[("raglan", (MINT, MINT))],
        pants=(0.45, 0.60, 0.82), cut="jeans", shoe="hightop", shoes=(MINT, WHITE))),
    ("s12", "Sky Sport Band", _st(shirt=SKY, hoodie=SKY, cuffs=NAVY, patterns=[("band", (NAVY, WHITE))],
        pants=GREY, cut="joggers", shoe="runner", shoes=(NAVY, WHITE))),
    ("s13", "Denim Over Hoodie", _st(shirt=GREY, hoodie=GREY, jacket=DENIM, pants=BLACK, cut="ripped", shoe="slipon", shoes=(WHITE, BLACK))),
    ("s14", "Charcoal Lime Yoke", _st(shirt=CHAR, patterns=[("yoke", (LIME,))], pants=BLACK, cut="track", pants_accent=LIME,
        shoe="runner", shoes=(LIME, CHAR))),
    ("s15", "Teal Check Overshirt", _st(shirt=WHITE, jacket=TEAL, patterns=[("checkmat", ("jacket", TEAL, NAVY, 14.0))],
        pants=NAVY, cut="cuffed", shoe="sneaker", shoes=(WHITE, TEAL))),
]
SHEETS["styles15"] = ("profile", (640, 1040), STYLES15)
SHEETS["styles15_up"] = ("upper", (560, 700), STYLES15)

# ---- Harish 2026-12-20 02:24 IST: "I like that SensBlox texture... 15 more different outfits", separate image each ----
ORNG, FOREST, MAROON, LAV, OLIVE = (0.95, 0.55, 0.24), (0.30, 0.62, 0.42), (0.55, 0.16, 0.22), (0.70, 0.60, 0.88), (0.45, 0.52, 0.30)
SLATE = (0.42, 0.45, 0.52)
def _pj(col, tee, **kw):          # painted open jacket over a tee, SensBlox trim
    return _st(shirt=tee, jacket=col, paint=["jacket", "jacketdark"], patterns=[("trim", ("jacket", 0.17, 0.045))], **kw)
def _ph(col, **kw):               # painted hoodie
    return _st(shirt=col, hoodie=col, strings=WHITE, paint=["hd", "shirt"], patterns=[("trim", ("hd", None, 0.0, HS))], **kw)
def _pt(col, tee, **kw):          # painted track jacket
    return _st(shirt=tee, track_jacket=(col, WHITE), paint=["tj"], patterns=[("trim", ("tj", 0.08, 0.045))], **kw)
def _pv(col, tee, **kw):          # painted puffer vest
    return _st(shirt=tee, vest=col, paint=["vest"], patterns=[("trim", ("vest", 0.2, 0.07, HS))], **kw)
PAINTED15 = [
    ("p01", "Orange Jacket", _pj(ORNG, GREY, pants=NAVY, cut="jeans", shoe="sneaker", shoes=(WHITE, NAVY))),
    ("p02", "Green Hoodie", _ph(FOREST, pants=BLACK, cut="track", pants_accent=WHITE, shoe="runner", shoes=(WHITE, FOREST))),
    ("p03", "Purple Jacket", _pj(PURP, BLACK, pants=(0.45, 0.60, 0.82), cut="jeans", shoe="hightop", shoes=(PURP, WHITE))),
    ("p04", "Red Track", _pt(RED, WHITE, pants=BLACK, cut="joggers", shoe="runner", shoes=(WHITE, RED))),
    ("p05", "Navy Vest", _pv(NAVY, SKY, pants=GREY, cut="cargo", **BOOTS)),
    ("p06", "Sky Hoodie Shorts", _ph(SKY, pants=KHAKI, cut="shorts", shoe="slipon", shoes=(WHITE, NAVY))),
    ("p07", "Maroon Varsity", _st(shirt=WHITE, varsity=(MAROON, CREAM, BLACK), patch=CREAM, paint=["vbody", "vsleeve"],
        patterns=[("trim", ("vbody", 0.15, 0.05))], pants=BLACK, cut="jeans", shoe="hightop", shoes=(WHITE, MAROON))),
    ("p08", "Teal Jacket", _pj(TEAL, WHITE, pants=BLACK, cut="track", pants_accent=WHITE, shoe="sneaker", shoes=(WHITE, BLACK))),
    ("p09", "Coral Hoodie", _ph(CORAL, pants=DENIM, cut="jeans", shoe="sneaker", shoes=(WHITE, CORAL))),
    ("p10", "Cobalt Vest", _pv(COB, WHITE, pants=BLACK, cut="cargo", shoe="runner", shoes=(COB, WHITE))),
    ("p11", "Slate Jacket", _pj(SLATE, RED, pants=BLACK, cut="ripped", shoe="hightop", shoes=(RED, WHITE))),
    ("p12", "Mint Track", _pt(MINT, NAVY, pants=NAVY, cut="joggers", shoe="runner", shoes=(MINT, WHITE))),
    ("p13", "Lavender Hoodie", _ph(LAV, pants=GREY, cut="joggers", shoe="slipon", shoes=(WHITE, LAV))),
    ("p14", "Olive Jacket", _pj(OLIVE, CREAM, pants=KHAKI, cut="cargo", **BOOTS)),
    ("p15", "Black Jacket", _pj((0.16, 0.17, 0.20), TEAL, pants=GREY, cut="jeans", shoe="sneaker", shoes=(TEAL, WHITE))),
]
SHEETS["painted15"] = ("profile", (640, 1040), PAINTED15)
SHEETS["painted15_up"] = ("upper", (560, 700), PAINTED15)
# Harish 02:24 IST: "give his normal smiling face" -> the classic Roblox "Smile" face (catalog 144075659)
for _t, _l, _sp in PAINTED15:
    _sp["rbx_face"] = 144075659
SHEETS["face_test"] = ("head", (560, 560), PAINTED15[:2])

# ---- Harish 2026-12-20 02:30 IST: his SISTER (full blonde), DAD (black hair), MOM (blonde): 5 styles each, real Roblox
# catalog hair (same method as the main character), 5 different dress styles each; SensBlox painted texture kept ----
PINK, LILAC, BURG, ROSE = (0.93, 0.52, 0.66), (0.72, 0.62, 0.90), (0.55, 0.15, 0.24), (0.86, 0.40, 0.50)
TIGHTS = (0.16, 0.16, 0.20)
_fam = dict(_s, rbx_face=144075659, rbx_tex=None, cut=None, pants_accent=None)
def _f(scale, hair, tex=None, **kw):
    d = dict(_fam, scale=scale, rbx_hair=hair, rbx_tex=tex); d.update(kw); return d
def _skirt(col, top=None, **kw):     # skirt (painted) over tights; top colour may match for a dress
    return dict(skirt=col, pants=kw.pop("legs", TIGHTS), cut=None, **kw)
SIS, MOM, DAD = 0.88, 1.05, 1.12
SISTER5 = [
    ("g1", "Sister - Pink Hoodie + Denim Skirt", _f(SIS, 376526888, shirt=PINK, hoodie=PINK, strings=WHITE,
        paint=["hd", "shirt", "skirt"], patterns=[("trim", ("hd", None, 0.0, HS))], **_skirt(DENIM), shoe="slipon", shoes=(WHITE, PINK))),
    ("g2", "Sister - Lilac Jacket + Navy Skirt", _f(SIS, 398673196, shirt=WHITE, jacket=LILAC, paint=["jacket", "jacketdark", "skirt"],
        patterns=[("trim", ("jacket", 0.17, 0.045))], **_skirt(NAVY), shoe="hightop", shoes=(WHITE, LILAC))),
    ("g3", "Sister - Mint Dress", _f(SIS, 185812297, shirt=MINT, paint=["shirt", "skirt"], **_skirt(MINT, legs=WSKIN),
        shoe="slipon", shoes=(WHITE, MINT))),
    ("g4", "Sister - Coral Track + Leggings", _f(SIS, 2222561889, shirt=WHITE, track_jacket=(CORAL, WHITE), paint=["tj"],
        patterns=[("trim", ("tj", 0.08, 0.045))], pants=BLACK, cut="joggers", shoe="runner", shoes=(WHITE, CORAL))),
    ("g5", "Sister - Cream Sweater + Plaid Skirt", _f(SIS, 1772372988, "blonde", shirt=CREAM, paint=["shirt"],
        patterns=[("checkmat", ("skirt", RED, NAVY, 18.0))], **_skirt(RED), **BOOTS)),
]
MOM5 = [
    ("m1", "Mom - Teal Cardigan + Navy Skirt", _f(MOM, 77800073, shirt=WHITE, jacket=TEAL, paint=["jacket", "jacketdark", "skirt"],
        patterns=[("trim", ("jacket", 0.17, 0.045))], **_skirt(NAVY), shoe="slipon", shoes=(NAVY, WHITE))),
    ("m2", "Mom - Burgundy Dress", _f(MOM, 62745990, shirt=BURG, paint=["shirt", "skirt"], **_skirt(BURG, legs=WSKIN),
        shoe="slipon", shoes=(BLACK, BLACK))),
    ("m3", "Mom - Sky Vest + Jeans", _f(MOM, 12819326, "blonde", shirt=WHITE, vest=SKY, paint=["vest"], patterns=[("trim", ("vest", 0.2, 0.07, HS))],
        pants=DENIM, cut="jeans", shoe="sneaker", shoes=(WHITE, SKY))),
    ("m4", "Mom - Olive Jacket + Khakis", _f(MOM, 3814496544, "blonde", shirt=CREAM, jacket=OLIVE, paint=["jacket", "jacketdark"],
        patterns=[("trim", ("jacket", 0.17, 0.045))], pants=KHAKI, cut="cuffed", **BOOTS)),
    ("m5", "Mom - Lavender Hoodie + Joggers", _f(MOM, 2956239660, "blonde", shirt=LAV, hoodie=LAV, strings=WHITE,
        paint=["hd", "shirt"], patterns=[("trim", ("hd", None, 0.0, HS))], pants=GREY, cut="joggers", shoe="runner", shoes=(WHITE, LAV))),
]
DAD5 = [
    ("d1", "Dad - Navy Work Jacket", _f(DAD, 13655562, shirt=GREY, jacket=NAVY, paint=["jacket", "jacketdark"],
        patterns=[("trim", ("jacket", 0.17, 0.045))], pants=(0.18, 0.24, 0.38), cut="jeans", **BOOTS)),
    ("d2", "Dad - Red Flannel", _f(DAD, 553918777, "black", shirt=WHITE, jacket=RED, patterns=[("checkmat", ("jacket", RED, BLACK, 14.0))],
        pants=KHAKI, cut="cuffed", shoe="sneaker", shoes=(WHITE, BLACK))),
    ("d3", "Dad - Forest Vest", _f(DAD, 398672920, shirt=SKY, vest=FOREST, paint=["vest"], patterns=[("trim", ("vest", 0.2, 0.07, HS))],
        pants=GREY, cut="jeans", **BOOTS)),
    ("d4", "Dad - Charcoal Hoodie", _f(DAD, 3814450142, shirt=CHAR, hoodie=CHAR, strings=WHITE, paint=["hd", "shirt"],
        patterns=[("trim", ("hd", None, 0.0, HS))], pants=BLACK, cut="track", pants_accent=WHITE, shoe="runner", shoes=(WHITE, CHAR))),
    ("d5", "Dad - Cobalt Track Jacket", _f(DAD, 343584973, "black", shirt=WHITE, track_jacket=(COB, WHITE), paint=["tj"],
        patterns=[("trim", ("tj", 0.08, 0.045))], pants=NAVY, cut="jeans", shoe="slipon", shoes=(WHITE, NAVY))),
]
FAMILY = SISTER5 + MOM5 + DAD5
SHEETS["family"] = ("profile", (640, 1040), FAMILY)
SHEETS["family_up"] = ("upper", (560, 700), FAMILY)
# hair audition (Harish 02:34 IST: hair that suits a dad / a mom / a sister)
_aud = [("D", DAD, a, "black") for a in (29781229, 12270145, 83013207, 62692030, 188003563, 915265974, 65941324, 29715001, 376548738, 13655562)] + \
       [("M", MOM, a, t) for a, t in ((74891131, None), (46302558, None), (62678172, None), (63688835, "blonde"), (12519986, "blonde"),
                                       (175136000, "blonde"), (77799917, "blonde"), (77800073, None), (62745990, None), (12819326, "blonde"))] + \
       [("S", SIS, a, t) for a, t in ((11721349, None), (212971294, None), (280658331, None), (387255459, "blonde"), (376526888, None),
                                       (398673196, None), (2222561889, None), (185812297, None), (1772372988, "blonde"), (185812332, None))]
SHEETS["hair_aud"] = ("head", (420, 420), [(f"{k}{a}", f"{k} {a}", _f(sc, a, t, shirt=GREY)) for k, sc, a, t in _aud])

# ---- v2 (Harish 02:34-02:36 IST): hair AND clothes that suit each character: dad / mom / sister ----
LBLUE, OAT, TAN, SAGE, BROWN = (0.70, 0.80, 0.92), (0.72, 0.62, 0.48), (0.66, 0.52, 0.32), (0.55, 0.68, 0.55), (0.40, 0.26, 0.15)
SILVER = (0.78, 0.79, 0.82)
DRESS = dict(shoe="slipon")
DAD5 = [
    ("d1", "Dad - Office Blazer + Tie", _f(DAD, 12270145, "black", shirt=LBLUE, jacket=(0.45, 0.47, 0.52), paint=["jacket", "jacketdark"],
        patterns=[("trim", ("jacket", 0.17, 0.045))], wear=[("collar", (LBLUE,)), ("tie", (NAVY,)), ("lapels", ((0.36, 0.38, 0.43),))],
        pants=CHAR, cut=None, shoes=(BLACK, BLACK), **DRESS)),
    ("d2", "Dad - Weekend Polo + Chinos", _f(DAD, 188003563, "black", shirt=NAVY, paint=["shirt"],
        wear=[("collar", (NAVY, dict(placket=0.14))), ("belt", (BROWN, SILVER))], pants=KHAKI, cut=None, shoe="sneaker", shoes=(WHITE, NAVY))),
    ("d3", "Dad - Flannel + Jeans", _f(DAD, 13655562, "black", shirt=GREY, jacket=RED, patterns=[("checkmat", ("jacket", RED, BLACK, 14.0))],
        pants=DENIM, cut="jeans", **BOOTS)),
    ("d4", "Dad - Cardigan + Shirt", _f(DAD, 83013207, "black", shirt=WHITE, jacket=OAT, paint=["jacket", "jacketdark"],
        patterns=[("trim", ("jacket", 0.17, 0.045))], wear=[("collar", (WHITE,)), ("buttons", (BROWN,))],
        pants=GREY, cut=None, shoes=(BROWN, BROWN), **DRESS)),
    ("d5", "Dad - Canvas Work Jacket", _f(DAD, 65941324, "black", shirt=NAVY, jacket=TAN, paint=["jacket", "jacketdark"],
        patterns=[("trim", ("jacket", 0.17, 0.045))], pants=(0.18, 0.24, 0.38), cut="jeans", **BOOTS)),
]
MOM5 = [
    ("m1", "Mom - Cardigan + Midi Skirt", _f(MOM, 63688835, "blonde", shirt=WHITE, jacket=TEAL, paint=["jacket", "jacketdark", "midi"],
        patterns=[("trim", ("jacket", 0.17, 0.045))], wear=[("buttons", (WHITE,)), ("midi", (NAVY,))],
        pants=WSKIN, cut=None, shoes=(NAVY, NAVY), **DRESS)),
    ("m2", "Mom - Blouse + Jeans", _f(MOM, 62745990, shirt=CORAL, paint=["shirt"], wear=[("collar", (CORAL, dict(placket=0.22))), ("belt", (BROWN, SILVER))],
        pants=(0.45, 0.60, 0.82), cut="jeans", shoe="sneaker", shoes=(WHITE, CORAL))),
    ("m3", "Mom - Burgundy Dress", _f(MOM, 74891131, shirt=BURG, paint=["shirt", "midi"], wear=[("midi", (BURG,)), ("belt", (BLACK, SILVER))],
        pants=WSKIN, cut=None, shoes=(BLACK, BLACK), **DRESS)),
    ("m4", "Mom - Denim Jacket + Sage Skirt", _f(MOM, 175136000, "blonde", shirt=WHITE, jacket=DENIM, paint=["jacket", "jacketdark", "midi"],
        patterns=[("trim", ("jacket", 0.17, 0.045))], wear=[("midi", (SAGE,))], pants=WSKIN, cut=None, shoes=(WHITE, WHITE), **DRESS)),
    ("m5", "Mom - Sweater + Trousers", _f(MOM, 62678172, shirt=LAV, paint=["shirt"], pants=GREY, cut=None, bag=BROWN,
        shoe="sneaker", shoes=(WHITE, LAV))),
]
SISTER5 = [
    ("g1", "Sister - Pink Pinafore", _f(SIS, 11721349, shirt=WHITE, bib=PINK, paint=["bib", "skirt"], **_skirt(PINK, legs=WSKIN),
        shoe="slipon", shoes=(PINK, WHITE))),
    ("g2", "Sister - Lilac Hoodie + Denim Skirt", _f(SIS, 212971294, shirt=LILAC, hoodie=LILAC, strings=WHITE, paint=["hd", "shirt", "skirt"],
        patterns=[("trim", ("hd", None, 0.0, HS))], **_skirt(DENIM), shoe="hightop", shoes=(WHITE, LILAC))),
    ("g3", "Sister - Mint Sundress", _f(SIS, 387255459, "blonde", shirt=MINT, paint=["shirt", "skirt"], wear=[("collar", (WHITE, dict(placket=0)))],
        **_skirt(MINT, legs=WSKIN), shoe="slipon", shoes=(WHITE, MINT))),
    ("g4", "Sister - Overalls + Striped Tee", _f(SIS, 280658331, shirt=WHITE, stripes=(CORAL, 4), bib=DENIM, paint=["bib"],
        pants=DENIM, cut="jeans", shoe="sneaker", shoes=(CORAL, WHITE))),
    ("g5", "Sister - Sweater + Plaid Skirt", _f(SIS, 376526888, shirt=CREAM, paint=["shirt"],
        patterns=[("checkmat", ("skirt", RED, NAVY, 18.0))], **_skirt(RED), **BOOTS)),
]
FAMILY = SISTER5 + MOM5 + DAD5
SHEETS["family"] = ("profile", (640, 1040), FAMILY)
SHEETS["family_up"] = ("upper", (560, 700), FAMILY)

# ==== LOCKED MAIN CHARACTER (Harish 2026-12-20 04:11 IST: "for our main character, fix teal") ====
# Teal painted jacket (SensBlox texture) over white tee, black track pants with white stripes, white/black sneakers,
# real Roblox #23 Dreamy Black hair with golden streaks, classic Roblox Smile face, white skin, classic round head.
MAIN_CHARACTER = dict(PAINTED15[7][2], rbx_tex="gold_glow@1.2")   # Harish 2026-12-24 03:54 IST: "3 Bright Glow" streaks
SHEETS["main_locked"] = ("profile", (640, 1040), [("main", "Main character - Teal Jacket (locked)", MAIN_CHARACTER)])

# ==== LOCKED SISTER (Harish 2026-12-20 04:12 IST): dress of style 1 (pink pinafore) + hair of style 3 ====
SISTER_CHARACTER = dict(SISTER5[0][2], rbx_hair=387255459, rbx_tex="blonde",
                        shirt=(0.99, 0.82, 0.88))   # 04:15 IST: the white shirt under the pinafore -> light pink
SHEETS["sister_locked"] = ("profile", (640, 1040), [("sister", "Sister - Pink Pinafore + bow hair (locked)", SISTER_CHARACTER)])

# ---- Harish 04:16 IST: emotion sheet for the main character: real classic Roblox face decals ----
EMOTIONS = [(144075659, "Happy (Smile)"), (209995366, "Joyful"), (7075434, "Nervous Grin"), (7074729, "Glee"), (7074864, "Wink"),
            (7074786, "Confident"), (7074991, "Brave"), (7074764, "Chill"), (7076076, "Annoyed"), (7075469, "Unsure"),
            (7074944, "Worried"), (7075089, "Outraged"), (7074814, "Sad"), (7076224, "Surprised"), (7076159, "Shhh / Secret"),
            (7075502, "Sleepy"), (12145366, "Freckles Smile"), (7074893, "Drooling")]
SHEETS["emotions"] = ("face", (560, 560), [(f"e{i + 1:02d}", lab, dict(MAIN_CHARACTER, rbx_face=fid)) for i, (fid, lab) in enumerate(EMOTIONS)])

# ==== v3 MOM + DAD (Harish 04:15 IST): "don't use the same print texture as our main character. Try different dresses
# for both mom and dad. I don't want the same pattern to repeat." -> no SensBlox paint, no trim, ten different fabric
# patterns (fabricpat, kit_outfit._pattern_shader), one per outfit; subtle cloth texture (fabric=True) kept. ----
ROSE2, YEL, GBLUE = (0.88, 0.48, 0.58), (0.98, 0.84, 0.36), (0.36, 0.56, 0.84)
CORD, TWEED, TWEED2 = (0.50, 0.33, 0.20), (0.47, 0.43, 0.37), (0.60, 0.56, 0.49)
TGREEN, TNAVY = (0.16, 0.38, 0.26), (0.14, 0.18, 0.34)
PNAVY, CHALK = (0.15, 0.19, 0.33), (0.66, 0.69, 0.78)
_dk = lambda c, k=0.72: tuple(v * k for v in c)
MOM5_V3 = [
    ("m1", "Mom - Polka Dot Dress", _f(MOM, 74891131, shirt=NAVY, wear=[("midi", (NAVY,)), ("belt", (CREAM, SILVER))],
        fabricpat=[("shirt", "dots", NAVY, WHITE, 26.0), ("midi", "dots", NAVY, WHITE, 26.0)],
        pants=NAVY, cut=None, shoes=(CREAM, CREAM), **DRESS)),
    ("m2", "Mom - Breton Stripes + Jeans", _f(MOM, 62745990, shirt=WHITE, wear=[("belt", (BROWN, SILVER))],
        fabricpat=[("shirt", "stripes_h", WHITE, NAVY, 15.0)],
        pants=(0.50, 0.64, 0.84), cut="jeans", shoe="sneaker", shoes=(WHITE, NAVY))),
    ("m3", "Mom - Floral Blouse + Sage Skirt", _f(MOM, 63688835, "blonde", shirt=CREAM, wear=[("collar", (CREAM, dict(placket=0.22))), ("midi", (SAGE,))],
        fabricpat=[("shirt", "floral", CREAM, ROSE2, 16.0, YEL)],
        pants=SAGE, cut=None, shoes=(TAN, TAN), **DRESS)),
    ("m4", "Mom - Gingham Shirt Dress", _f(MOM, 175136000, "blonde", shirt=LBLUE,
        wear=[("collar", (WHITE, dict(placket=0.22))), ("midi", (LBLUE,)), ("belt", (NAVY, SILVER))],
        fabricpat=[("shirt", "gingham", WHITE, GBLUE, 14.0), ("midi", "gingham", WHITE, GBLUE, 14.0)],
        pants=LBLUE, cut=None, shoes=(WHITE, WHITE), **DRESS)),
    ("m5", "Mom - Cable Knit Cardigan", _f(MOM, 62678172, shirt=WHITE, jacket=OAT, wear=[("buttons", (BROWN,))],
        fabricpat=[("jacket", "cable", OAT, _dk(OAT, 0.78), 34.0), ("jacketdark", "cable", _dk(OAT, 0.85), _dk(OAT, 0.66), 34.0)],
        pants=NAVY, cut=None, bag=BROWN, shoes=(BROWN, BROWN), **DRESS)),
]
DAD5_V3 = [
    ("d1", "Dad - Navy Pinstripe Suit", _f(DAD, 12270145, "black", shirt=WHITE, jacket=PNAVY,
        wear=[("collar", (WHITE,)), ("tie", ((0.70, 0.12, 0.14),)), ("lapels", (_dk(PNAVY, 0.8),))],
        fabricpat=[("jacket", "pinstripe", PNAVY, CHALK, 30.0), ("jacketdark", "pinstripe", _dk(PNAVY), _dk(CHALK), 30.0),
                   ("pants", "pinstripe", PNAVY, CHALK, 30.0)],
        pants=PNAVY, cut=None, shoes=(BLACK, BLACK), **DRESS)),
    ("d2", "Dad - Argyle Sweater + Chinos", _f(DAD, 83013207, "black", shirt=NAVY,
        wear=[("collar", (LBLUE, dict(placket=0))), ("belt", (BROWN, SILVER))],
        fabricpat=[("shirt", "argyle", NAVY, (0.30, 0.46, 0.66), 7.0, CREAM)],
        pants=KHAKI, cut=None, shoes=(BROWN, BROWN), **DRESS)),
    ("d3", "Dad - Corduroy Jacket + Jeans", _f(DAD, 13655562, "black", shirt=CREAM, jacket=CORD,
        fabricpat=[("jacket", "cord", CORD, _dk(CORD, 0.78), 110.0), ("jacketdark", "cord", _dk(CORD, 0.85), _dk(CORD, 0.66), 110.0)],
        pants=(0.20, 0.27, 0.42), cut="jeans", **BOOTS)),
    ("d4", "Dad - Tweed Blazer", _f(DAD, 65941324, "black", shirt=LBLUE, jacket=TWEED,
        wear=[("collar", (LBLUE,)), ("lapels", (_dk(TWEED, 0.85),))],
        fabricpat=[("jacket", "herringbone", TWEED, TWEED2, 40.0), ("jacketdark", "herringbone", _dk(TWEED), _dk(TWEED2), 40.0)],
        pants=(0.42, 0.43, 0.46), cut=None, shoes=(BROWN, BROWN), **DRESS)),
    ("d5", "Dad - Tartan Flannel", _f(DAD, 188003563, "black", shirt=(0.30, 0.30, 0.33), jacket=TGREEN,
        fabricpat=[("jacket", "tartan", TGREEN, TNAVY, 9.0, (0.86, 0.72, 0.30)), ("jacketdark", "tartan", _dk(TGREEN), _dk(TNAVY), 9.0, _dk((0.86, 0.72, 0.30)))],
        pants=DENIM, cut="jeans", **BOOTS)),
]
for _t, _l, _sp in MOM5_V3 + DAD5_V3:
    _sp["paint"] = None; _sp["patterns"] = None
SHEETS["parents3"] = ("profile", (640, 1040), MOM5_V3 + DAD5_V3)

# ---- Harish 04:31 IST: "I want the round eyes one" -> every emotion keeps the Smile face's round eyes (our own decals,
# tools/kit/round_faces.py -> assets/faces_round/) ----
_RF = "/home/user/roblox/pipeline/assets/faces_round"
EMOTIONS_ROUND = [("happy", "Happy"), ("big_smile", "Big Smile"), ("laughing", "Laughing"), ("grin", "Grin"), ("smirk", "Smirk"),
                  ("confident", "Confident"), ("determined", "Determined"), ("calm", "Calm"), ("thinking", "Thinking"),
                  ("unsure", "Unsure"), ("worried", "Worried"), ("scared", "Scared"), ("surprised", "Surprised"), ("sad", "Sad"),
                  ("crying", "Crying"), ("angry", "Angry"), ("yelling", "Yelling"), ("embarrassed", "Embarrassed")]
SHEETS["emotions_round"] = ("face", (560, 560), [(f"r{i + 1:02d}", lab, dict(MAIN_CHARACTER, rbx_face=f"{_RF}/{k}.png"))
                                                  for i, (k, lab) in enumerate(EMOTIONS_ROUND)])

# ---- Harish 04:36 IST: SPECIAL EXPRESSION SHEET, from studying how a hit Short matches each face to its script line.
# Round Smile eyes kept as the base; eye ACTIONS (shut, one eye, looking up, side-eye, half-lid) only where a line asks.
# Faces: tools/kit/round_faces.py SPECIAL -> assets/faces_round/<key>.png ----
import importlib.util as _ilu
_rf_spec = _ilu.spec_from_file_location("round_faces", "/home/user/roblox/pipeline/tools/kit/round_faces.py")
_rf = _ilu.module_from_spec(_rf_spec); _rf_spec.loader.exec_module(_rf)
EXPRESSIONS = _rf.SPECIAL
SHEETS["expressions"] = ("face", (560, 560), [(f"x{i + 1:02d}", lab, dict(MAIN_CHARACTER, rbx_face=f"{_RF}/{k}.png"))
                                               for i, (k, lab, _cue) in enumerate(EXPRESSIONS)])

# ==== Harish 04:59 IST: MOM = floral blouse outfit (v3 m3) + hair of v3 m2 (62745990). LOCKED ====
MOM_CHARACTER = dict(MOM5_V3[2][2], rbx_hair=62745990, rbx_tex=None)
# DAD = hair of v3 d1 (12270145, black) + tweed blazer (v3 d4), "a little colourful": not dark, not bright, subtle.
def _dad_tweed(tw, tw2, shirt, pants, shoes=(BROWN, BROWN)):
    return dict(DAD5_V3[3][2], rbx_hair=12270145, rbx_tex="black", shirt=shirt, jacket=tw, pants=pants, shoes=shoes,
                wear=[("collar", (shirt,)), ("lapels", (_dk(tw, 0.85),))],
                fabricpat=[("jacket", "herringbone", tw, tw2, 40.0), ("jacketdark", "herringbone", _dk(tw), _dk(tw2), 40.0)])
DAD_TWEED3 = [
    ("dA", "Dad - Sage Tweed", _dad_tweed((0.52, 0.60, 0.48), (0.64, 0.71, 0.58), (0.80, 0.87, 0.95), (0.66, 0.60, 0.48))),
    ("dB", "Dad - Dusty Blue Tweed", _dad_tweed((0.46, 0.55, 0.68), (0.58, 0.66, 0.77), (0.96, 0.95, 0.92), (0.70, 0.62, 0.47))),
    ("dC", "Dad - Camel Tweed", _dad_tweed((0.70, 0.56, 0.40), (0.80, 0.68, 0.52), (0.78, 0.86, 0.95), (0.50, 0.55, 0.63))),
]
SHEETS["mom_dad_pick"] = ("profile", (640, 1040), [("mom", "Mom - Floral Blouse + ponytail hair (locked)", MOM_CHARACTER)] + DAD_TWEED3)

# ==== LOCKED DAD (Harish 05:03 IST): dusty blue tweed blazer + first hairstyle (12270145 black) ====
# 05:03 IST: black trousers; "not dusty blue, a little bit of royal blue" -> soft royal-blue tweed
DAD_CHARACTER = _dad_tweed((0.27, 0.37, 0.64), (0.38, 0.48, 0.74), (0.96, 0.95, 0.92), (0.10, 0.10, 0.12), shoes=(BLACK, BLACK))
SHEETS["family_locked"] = ("profile", (640, 1040), [("sister", "Sister (locked)", SISTER_CHARACTER), ("mom", "Mom (locked)", MOM_CHARACTER),
                                                    ("dad", "Dad (locked)", DAD_CHARACTER), ("main", "Main character (locked)", MAIN_CHARACTER)])

# ---- Harish 05:34 IST: the expression set is for ALL characters -> a universal sheet on a plain classic Roblox head
# (no hair, plain grey top), white skin like our cast ----
_PLAIN = dict(MAIN_CHARACTER, rbx_hair=None, rbx_tex=None, jacket=None, paint=None, patterns=None, shirt=(0.62, 0.64, 0.68))
SHEETS["expressions_plain"] = ("face", (560, 560), [(f"p{i + 1:02d}", lab, dict(_PLAIN, rbx_face=f"{_RF}/{k}.png"))
                                                     for i, (k, lab, _cue) in enumerate(EXPRESSIONS)])

# ---- Harish 05:40 IST: "golden streaks on his hair ... what colour now? Yellow?" -> streak gold options (rbx_tint STREAKS) ----
GOLD_OPTS = [("now", "Now - golden yellow", "gold"), ("g1", "1 Rich Gold", "gold_rich"),
             ("g2", "2 Honey Gold", "gold_honey"), ("g3", "3 Antique Gold", "gold_antique")]
SHEETS["gold_head"] = ("head", (640, 640), [(t, l, dict(MAIN_CHARACTER, rbx_tex=x, rbx_face=f"{_RF}/happy.png")) for t, l, x in GOLD_OPTS])
SHEETS["gold_back"] = ("upper", (560, 700), [(t + "b", l, dict(MAIN_CHARACTER, rbx_tex=x, _yaw=160, rbx_face=f"{_RF}/happy.png")) for t, l, x in GOLD_OPTS])

# ---- Harish 2026-12-24 03:48 IST: "not too much, a little glowing gold" -> warm gold streaks with a soft glow ----
GLOW_OPTS = [("now", "Now - Rich Gold", "gold_rich"), ("w1", "1 Soft Glow", "gold_glow@0.35"),
             ("w2", "2 Warm Glow", "gold_glow@0.7"), ("w3", "3 Bright Glow", "gold_glow@1.2")]
SHEETS["glow_head"] = ("head", (640, 640), [(t, l, dict(MAIN_CHARACTER, rbx_tex=x, rbx_face=f"{_RF}/happy.png")) for t, l, x in GLOW_OPTS])
SHEETS["glow_back"] = ("upper", (560, 700), [(t + "b", l, dict(MAIN_CHARACTER, rbx_tex=x, _yaw=160, rbx_face=f"{_RF}/happy.png")) for t, l, x in GLOW_OPTS])
