"""Main-character kit sheets: build our own cast variants with the Short #6 cast builder and render a tile per
variant (Cycles, headless). Only ADDS objects; run headless:
  ~/.roblox-bvenv/bin/python blender/kit_render.py <sheet> <outdir>
"""
import json, math, os, sys
from pathlib import Path
import bpy
from mathutils import Vector
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_short06_cast as c6   # noqa: E402
import build_short03_cast as c3   # noqa: E402
import kit_extras                 # noqa: E402
import kit_hair                   # noqa: E402,F401
import rbx_hair                   # noqa: E402
import kit_outfit                 # noqa: E402

BASE = dict(c6.JAKE)
for k in ("s3_hair", "hat", "scarf", "vest", "mittens", "earmuffs", "glasses"):
    BASE.pop(k, None)
BASE.update(hair_style="none", s3_hair=None, ugc_hair="jake_curls")

def setup_scene(res):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 24
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("KitWorld"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.93, 0.94, 0.97, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.9
    def sun(name, rot, e):
        l = bpy.data.lights.new(name, "SUN"); l.energy = e; l.angle = math.radians(8)
        o = bpy.data.objects.new(name, l); o.rotation_euler = [math.radians(a) for a in rot]
        sc.collection.objects.link(o)
    if os.environ.get("KIT_DUSK"):                      # evening check (glowing hair streaks): dim blue light
        w.node_tree.nodes["Background"].inputs[0].default_value = (0.16, 0.2, 0.32, 1)
        w.node_tree.nodes["Background"].inputs[1].default_value = 0.35
        sun("Key", (50, 0, -35), 0.55); sun("Fill", (60, 0, 140), 0.15)
    else:
        sun("Key", (50, 0, -35), 3.2); sun("Fill", (60, 0, 140), 1.0)
    cam = bpy.data.cameras.new("KitCam"); cam.lens = 85
    co = bpy.data.objects.new("KitCam", cam); sc.collection.objects.link(co); sc.camera = co
    return co

def aim(cam, target, dist, yaw=-20, pitch=8):
    t = Vector(target); a, p = math.radians(yaw), math.radians(pitch)
    cam.location = t + Vector((math.sin(a) * math.cos(p), -math.cos(a) * math.cos(p), math.sin(p))) * dist
    cam.rotation_euler = (t - cam.location).to_track_quat("-Z", "Y").to_euler()

def bbox(root):
    mn = Vector((1e9,) * 3); mx = -mn
    for o in [root] + list(root.children_recursive):
        if o.type != "MESH": continue
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    return mn, mx

def fix_face(z=1.65, face_png=None):
    """Show one cell (neutral, top-left) of the SensBlox face atlas, zoomed like the pages (useSensFaces zoom 1.65)."""
    m = bpy.data.materials.get("Face")
    if not m:
        return
    if m.get("kit_fixed"):                     # already set up: only swap the face picture (emotion sheets)
        if face_png:
            next(n for n in m.node_tree.nodes if n.type == "TEX_IMAGE").image = bpy.data.images.load(str(face_png), check_existing=True)
        return
    nt = m.node_tree
    tex = next(n for n in nt.nodes if n.type == "TEX_IMAGE")
    uv = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    if face_png:                               # a real Roblox catalog face decal, filling the face plane
        tex.image = bpy.data.images.load(str(face_png), check_existing=True)
    else:
        tex.image = bpy.data.images.load(str(Path(__file__).resolve().parent.parent / "assets/faces_sens.png"), check_existing=True)
        mp.inputs["Scale"].default_value = (0.25 / z, 0.5 / z, 1)
        mp.inputs["Location"].default_value = (0.125 - 0.125 / z, 0.75 - 0.25 / z, 0)
    tex.extension = "CLIP"
    nt.links.new(uv.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tex.inputs["Vector"])
    m["kit_fixed"] = 1


def render_variant(tag, spec, frame, out, cam, coll):
    yaw = spec.pop("_yaw", None)
    bpy.context.view_layer.update()
    root = c6.build(tag, dict(spec), coll)
    kit_extras.apply(tag, {k: v for k, v in spec.items() if v is not None}, root, coll)
    if spec.get("pattern"):                    # outfit pattern / signature mark (kit_outfit.py)
        kit_outfit.apply(tag, spec, root, coll)
    if spec.get("fabricpat"):                  # mom/dad fabric patterns (dots, floral, gingham, tartan, argyle...)
        pass
    if spec.get("wear") or spec.get("bib"):    # family pieces: collar, tie, belt, midi skirt, buttons, lapels
        kit_outfit.apply3(tag, spec, root, coll)
    if spec.get("patterns") or spec.get("paint"):
        kit_outfit.apply2(tag, spec, root, coll)
    if spec.get("fabricpat"):
        kit_outfit.fabric_patterns(tag, spec)
    if spec.get("fabric"):                     # subtle knit / denim texture on the clothes
        kit_outfit.fabric(tag, root)
    if spec.get("classic_head"):               # round classic Roblox head (what catalog hair is modelled on)
        rbx_hair.classic_head(c3.child(root, "Head"))
    if spec.get("rbx_hair"):                   # the real Roblox catalog hair mesh + texture
        rbx_hair.attach(c3.child(root, "Head"), spec["rbx_hair"], coll, spec.get("rbx_tex"))
    bpy.context.view_layer.update()
    fix_face(spec.get("face_zoom", 1.65),
             (spec["rbx_face"] if str(spec.get("rbx_face", "")).endswith(".png") else rbx_hair.CACHE / "faces" / f"{spec['rbx_face']}.png")
             if spec.get("rbx_face") else None)
    mn, mx = bbox(root)
    head = c3.child(root, "Head")
    hz = head.matrix_world.translation.z
    leg = c3.child(root, "LeftLeg")
    lw = [leg.matrix_world @ Vector(c) for c in leg.bound_box]
    foot, hip = min(v.z for v in lw), max(v.z for v in lw)
    print("KITDBG", tag, round(mn.z, 3), round(mx.z, 3), round(foot, 3), round(hip, 3), flush=True)
    if frame == "profile":                     # full-body character sheet: front 3/4, side, back 3/4
        bpy.context.scene.cycles.samples = 48
        for v, yw in (("f", -24), ("s", -90), ("b", 160)):
            aim(cam, (0, 0, (mn.z + mx.z) / 2), 6.6, yaw=yw, pitch=4)
            bpy.context.scene.render.filepath = str(out / f"{tag}_{v}.png")
            bpy.ops.render.render(write_still=True)
        for o in [root] + list(root.children_recursive):
            bpy.data.objects.remove(o, do_unlink=True)
        return
    if frame == "face":                        # emotion close-up: straight on, a touch low so the eyes clear the fringe
        aim(cam, (0, 0, hz + 0.6 * 0.35 * head.matrix_world.to_scale().z), 2.0, yaw=-12, pitch=-6)
    elif frame == "head":
        aim(cam, (0, 0, hz + 0.25), 3.3, yaw=-25, pitch=6)
    elif frame == "upper":
        aim(cam, (0, 0, (mn.z + mx.z) * 0.64), 5.2, yaw=yaw or -20, pitch=6)
    elif frame == "legs":
        aim(cam, (0, 0, foot + (hip - foot) * 0.55), 3.7, yaw=yaw or -25, pitch=8)
    elif frame == "feet":
        aim(cam, (0, 0, foot + 0.1), 3.3, yaw=yaw or -35, pitch=16)
    else:
        aim(cam, (0, 0, (mn.z + mx.z) / 2), 6.5, yaw=yaw or -20, pitch=5)
    bpy.context.scene.render.filepath = str(out / f"{tag}.png")
    bpy.ops.render.render(write_still=True)
    for o in [root] + list(root.children_recursive):
        bpy.data.objects.remove(o, do_unlink=True)

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    sheet, out = argv[0], Path(argv[1]); out.mkdir(parents=True, exist_ok=True)
    only = set(argv[2:])
    import kit_variants
    frame, res, variants = kit_variants.SHEETS[sheet]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cam = setup_scene(res)
    coll = bpy.data.collections.new("Kit"); bpy.context.scene.collection.children.link(coll)
    for tag, label, spec in variants:
        if only and tag not in only: continue
        s = dict(BASE); s.update(spec)
        render_variant(tag, s, frame, out, cam, coll)
        print("rendered", tag, flush=True)
    json.dump([[t, l] for t, l, _ in variants], open(out / "labels.json", "w"))
