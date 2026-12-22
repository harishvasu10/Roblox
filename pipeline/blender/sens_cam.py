# sens_cam.py - SensBlox-style camera moves inside Blender (4.2+ and 5.x). Same maths and same moves as web/lib/sens_cam.js.
# It only ADDS a camera, a marker and keyframes. It never deletes or changes your other objects.
#
# HOW TO USE (beginner steps)
#   1. Save your .blend file first.
#   2. Put this file and sens_moves.json in the same folder as your .blend.
#   3. Scripting tab > Open > sens_cam.py > press the Run (play) button once.
#   4. New text block, paste and run, for example:
#        import bpy, sys; sys.path.append(bpy.path.abspath("//"))
#        from sens_cam import add_move
#        add_move("fly_in_settle", hero="Jake", start=0.0)             # move, name of your character object, start second
#        add_move("turn_to", hero="Jake", other="Door", start=2.2)     # moves that need two things
#   5. Press Numpad 0 to look through the camera, then Space to play.
import json, math, os
import bpy
from mathutils import Matrix, Vector

RAD = math.pi / 180
DEF = dict(size=0.7, az=0, el=5, px=0, py=0, at=0.5, roll=0, fov=42, slide=0, pos=0, look=0)


def load_moves(path=None):
    if path is None:
        spots = [os.path.dirname(os.path.abspath(__file__))] if "__file__" in globals() else []
        spots += [os.path.join(s, "..", "camera") for s in list(spots)] + [bpy.path.abspath("//")]
        path = next((p for p in (os.path.join(s, "sens_moves.json") for s in spots) if os.path.exists(p)), None)
        if path is None:
            raise FileNotFoundError("Put sens_moves.json in the same folder as your .blend file, then run again.")
    with open(path, encoding="utf-8") as f:
        return json.load(f)["moves"]


def curve(us, vs, u):
    """Monotone cubic through the keys: no overshoot, moving on the first and the last frame."""
    n = len(us)
    if n == 1 or u <= us[0]:
        return vs[0]
    if u >= us[-1]:
        return vs[-1]
    h = [us[i + 1] - us[i] for i in range(n - 1)]
    d = [(vs[i + 1] - vs[i]) / h[i] for i in range(n - 1)]
    m = [d[0]]
    for i in range(1, n - 1):
        if d[i - 1] * d[i] <= 0:
            m.append(0.0)
        else:
            a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m.append((a + b) / (a / d[i - 1] + b / d[i]))
    m.append(d[-1])
    i = 0
    while u > us[i + 1]:
        i += 1
    s = (u - us[i]) / h[i]
    s2, s3 = s * s, s * s * s
    return (2 * s3 - 3 * s2 + 1) * vs[i] + (s3 - 2 * s2 + s) * h[i] * m[i] + (-2 * s3 + 3 * s2) * vs[i + 1] + (s3 - s2) * h[i] * m[i + 1]


def framing(move, u, mirror=False, size_mul=1.0, az_add=0.0, part=None):
    """mirror swaps left and right, size_mul = tighter/wider, part = (from, to) or "short": play only that stretch of the move."""
    part = move.get("short") if part == "short" else part
    u = part[0] + (part[1] - part[0]) * u if part else u
    us, out, base = [k["u"] for k in move["keys"]], {}, move.get("base", {})
    for p, dflt in DEF.items():
        vs = [k.get(p, base.get(p, dflt)) for k in move["keys"]]
        out[p] = math.exp(curve(us, [math.log(v) for v in vs], u)) if p == "size" else curve(us, vs, u)
    if mirror:
        for p in ("az", "px", "roll", "slide"):
            out[p] = -out[p]
    out["size"] *= size_mul
    out["az"] += az_add
    return out


def solve(move, A, B=None, aspect=9 / 16, floor=None, u=0.0, **opt):
    """A, B = dict(pos=feet in Y-up space, h=height, face=yaw). Returns Y-up pos, right, up, back, fov."""
    f, B = framing(move, u, **opt), B or A
    a, b = Vector(A["pos"]), Vector(B["pos"])
    lh = lambda k: math.exp(math.log(A["h"]) + (math.log(B["h"]) - math.log(A["h"])) * k)
    h, hl = lh(f["pos"]), lh(f["look"])
    th = math.tan(f["fov"] * RAD / 2)
    dist = h / (2 * th * f["size"])
    c, aim = a.lerp(b, f["pos"]), a.lerp(b, f["look"])
    c.y += h * f["at"]
    aim.y += hl * f["at"]
    fa = A.get("face", 0)
    df = B.get("face", 0) - fa
    turn = math.atan2(math.sin(df), math.cos(df)) * f["pos"] if move.get("landing") == "B" else 0   # land in front of B
    az, el = fa + turn + f["az"] * RAD, f["el"] * RAD
    pos = c + dist * Vector((math.sin(az) * math.cos(el), math.sin(el), math.cos(az) * math.cos(el)))
    side = Vector((math.cos(az), 0, -math.sin(az)))
    sl = f["slide"] * 2 * th * aspect * dist
    pos += side * sl
    aim += side * sl
    if floor is not None:
        pos.y = max(pos.y, floor + 0.06 * A["h"])
    back = (pos - aim).normalized()
    right = Vector((0, 1, 0)).cross(back)
    right = side if right.length < 1e-4 else right.normalized()
    up = back.cross(right)
    yaw, pitch, roll = math.atan(f["px"] * 2 * th * aspect), -math.atan(f["py"] * 2 * th), f["roll"] * RAD
    right, back = right * math.cos(yaw) - back * math.sin(yaw), right * math.sin(yaw) + back * math.cos(yaw)
    up, back = up * math.cos(pitch) + back * math.sin(pitch), -up * math.sin(pitch) + back * math.cos(pitch)
    right, up = right * math.cos(roll) + up * math.sin(roll), -right * math.sin(roll) + up * math.cos(roll)
    return dict(pos=pos, right=right, up=up, back=back, fov=f["fov"], dist=dist)


def to_blender(v):
    return Vector((v[0], -v[2], v[1]))   # Y-up -> Blender's Z-up


def subject(obj, height=None, face_deg=None):
    """Feet, height and facing of an object and its children. Characters are expected to face -Y (Blender's front view)."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    pts = [o.evaluated_get(dg).matrix_world @ Vector(c) for o in [obj, *obj.children_recursive] if o.type in {"MESH", "CURVE", "FONT", "SURFACE", "META"} for c in o.bound_box]
    if not pts:
        raise ValueError(f"'{obj.name}' has no visible mesh to film.")
    lo, hi = min(p.z for p in pts), max(p.z for p in pts)
    w = obj.evaluated_get(dg).matrix_world
    x, y = (min(p.x for p in pts) + max(p.x for p in pts)) / 2, (min(p.y for p in pts) + max(p.y for p in pts)) / 2
    front = w.to_3x3() @ Vector((0, -1, 0))
    face = math.atan2(front.x, -front.y) if face_deg is None else face_deg * RAD
    return dict(pos=(x, lo, -y), h=height or max(hi - lo, 1e-3), face=face)


def _apply(cam, s, last=None):
    cam.data.sensor_fit, cam.rotation_mode = "VERTICAL", "QUATERNION"
    cam.location = to_blender(s["pos"])
    q = Matrix([to_blender(s[k]) for k in ("right", "up", "back")]).transposed().to_quaternion()
    if last is not None and q.dot(last) < 0:
        q.negate()
    cam.rotation_quaternion = q
    cam.data.lens = cam.data.sensor_height / (2 * math.tan(s["fov"] * RAD / 2))
    return q


def spot(xyz, height, face_deg=0.0):
    """A subject given by numbers: Blender position of its feet, its height, and its facing (0 = -Y, 90 = +X)."""
    return dict(pos=(xyz[0], xyz[2], -xyz[1]), h=height, face=face_deg * RAD)


def set_camera(cam, move, A, B=None, u=0.0, floor=None, aspect=9 / 16, **opt):
    """One frame, no keyframes: for scripts that pose the scene frame by frame (like s9_film.py). u = 0..1 through the clip."""
    s = solve(move, A, B, aspect, floor, u, **opt)
    _apply(cam, s)
    return s


def add_move(move, hero, other=None, start=0.0, seconds=None, mirror=False, size_mul=1.0, part=None, follow=None, floor=0.0, hero_height=None, face_deg=None, name=None, moves=None):
    """Adds one camera clip and a timeline marker that switches to it. follow=True keeps up with a moving hero."""
    moves = moves or load_moves()
    if move not in moves:
        raise ValueError(f"No move called '{move}'. Choose from: {', '.join(moves)}")
    mv, sc = moves[move], bpy.context.scene
    if mv["needs"] == "AB" and other is None:
        raise ValueError(f"'{move}' goes from one thing to another: also give other=\"object name\".")
    get = lambda n: n if not isinstance(n, str) else (bpy.data.objects.get(n) or _missing(n))
    A_, B_ = get(hero), get(other) if other else None
    fps = sc.render.fps / sc.render.fps_base
    seconds = seconds or mv["dur"][1]
    if part is None and seconds < mv["dur"][0]:
        part = "short"   # too little time for the whole move: play its best stretch
    f0, n = sc.frame_start + round(start * fps), max(2, round(seconds * fps))
    follow = move in {"follow_behind", "side_run", "drop_with"} if follow is None else follow
    data = bpy.data.cameras.new(name or f"SENS_{move}")
    cam = bpy.data.objects.new(data.name, data)
    sc.collection.objects.link(cam)
    data.clip_start, data.clip_end = 0.02, 5000
    aspect, was = (sc.render.resolution_x * sc.render.pixel_aspect_x) / (sc.render.resolution_y * sc.render.pixel_aspect_y), sc.frame_current
    sc.frame_set(f0)
    A, B, last = subject(A_, hero_height, face_deg), subject(B_) if B_ else None, None
    h = A["h"]
    for i in range(n):
        if follow:
            sc.frame_set(f0 + i)
            s = subject(A_, h, face_deg)
            A = dict(pos=s["pos"], h=h, face=A["face"])
        s = solve(mv, A, B, aspect, floor, i / (n - 1), mirror=mirror, size_mul=size_mul, part=part)
        last = _apply(cam, s, last)
        cam.keyframe_insert("location", frame=f0 + i)
        cam.keyframe_insert("rotation_quaternion", frame=f0 + i)
        data.keyframe_insert("lens", frame=f0 + i)
    mk = sc.timeline_markers.new(cam.name, frame=f0)
    mk.camera = cam
    sc.camera = cam
    sc.frame_set(was)
    print(f"Added {cam.name}: {mv['name']}, frames {f0} to {f0 + n - 1}")
    return cam


def _missing(n):
    raise ValueError(f"No object called '{n}'. Check the name in the Outliner (top right list).")


if __name__ == "__main__":
    print("sens_cam ready. Moves:", ", ".join(load_moves()))
