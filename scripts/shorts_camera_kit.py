# shorts_camera_kit.py  -  reusable camera + render helpers for vertical Shorts
# UNTESTED: written for Blender 4.2+ (also aims to work on 5.x). Save your .blend first.
# It never deletes anything: it only ADDS cameras, empties, markers and keyframes.
import bpy

FPS = 30


def setup_render(scene=None):
    """1080x1920, 30 fps, motion blur, AgX look, PNG image sequence."""
    scene = scene or bpy.context.scene
    for engine in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        try:
            scene.render.engine = engine
            break
        except TypeError:
            pass
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1920
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS
    scene.render.use_motion_blur = True
    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        pass
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = "//renders/frame_"


def sec(s):
    """Seconds -> frame number (frame 1 = 0 s)."""
    return int(round(s * FPS)) + 1


def make_shot_camera(name, cam_loc, look_at, lens=35):
    """New camera that always looks at an empty called <name>_target."""
    target = bpy.data.objects.new(name + "_target", None)
    target.empty_display_size = 0.3
    target.location = look_at
    bpy.context.scene.collection.objects.link(target)

    cam_data = bpy.data.cameras.new(name)
    cam_data.lens = lens
    cam = bpy.data.objects.new(name, cam_data)
    cam.location = cam_loc
    bpy.context.scene.collection.objects.link(cam)

    con = cam.constraints.new("TRACK_TO")
    con.target = target
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"
    return cam


def _target(cam):
    return bpy.data.objects[cam.name + "_target"]


def cut_to(cam, start_s):
    """Timeline marker bound to this camera: the render switches camera here."""
    m = bpy.context.scene.timeline_markers.new(cam.name, frame=sec(start_s))
    m.camera = cam


def push_in(cam, start_s, end_s, distance=0.5):
    """Slow push-in toward the target (Blender's default easing = smooth)."""
    d = (_target(cam).location - cam.location).normalized()
    cam.keyframe_insert("location", frame=sec(start_s))
    cam.location = cam.location + d * distance
    cam.keyframe_insert("location", frame=sec(end_s))


def snap_zoom(cam, at_s, to_lens=70, frames=4):
    """Fast zoom for shocks and punchlines."""
    cam.data.keyframe_insert("lens", frame=sec(at_s))
    cam.data.lens = to_lens
    cam.data.keyframe_insert("lens", frame=sec(at_s) + frames)


def tilt_up(cam, start_s, end_s, rise=3.0):
    """Reveal something tall by raising the point the camera looks at."""
    t = _target(cam)
    t.keyframe_insert("location", frame=sec(start_s))
    t.location.z += rise
    t.keyframe_insert("location", frame=sec(end_s))


def orbit(cam, start_s, end_s, degrees=30):
    """Circle the camera around its target."""
    t = _target(cam)
    pivot = bpy.data.objects.new(cam.name + "_pivot", None)
    pivot.location = t.location
    bpy.context.scene.collection.objects.link(pivot)
    world = cam.matrix_world.copy()
    cam.parent = pivot
    cam.matrix_world = world
    pivot.keyframe_insert("rotation_euler", frame=sec(start_s))
    pivot.rotation_euler.z += degrees * 3.14159265 / 180
    pivot.keyframe_insert("rotation_euler", frame=sec(end_s))


def _fcurves(owner):
    act = owner.animation_data.action
    try:
        return list(act.fcurves)          # Blender 4.x
    except AttributeError:                # Blender 5.x layered actions
        from bpy_extras import anim_utils
        bag = anim_utils.action_get_channelbag_for_slot(act, owner.animation_data.action_slot)
        return list(bag.fcurves)


def handheld_shake(cam, strength=0.1, speed=6):
    """Wobble the look-at point with a Noise modifier (whole shot)."""
    t = _target(cam)
    if not (t.animation_data and t.animation_data.action):
        t.keyframe_insert("location", frame=1)
    for fc in _fcurves(t):
        if fc.data_path == "location":
            mod = fc.modifiers.new("NOISE")
            mod.strength = strength
            mod.scale = speed
            mod.phase = 10 * fc.array_index  # x, y, z wobble differently
