"""Checks that sens_cam.js and sens_cam.py put the camera in the same place for every move, and that Blender really films it so.
Run from pipeline/:  python tests/sens_cam_parity.py   (needs bpy, node and npm install)"""
import json, math, os, subprocess, sys
import bpy
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "blender"))
import sens_cam as sc
JS = """
import { solve } from './web/lib/sens_cam.js'; import { readFileSync } from 'node:fs';
const M = JSON.parse(readFileSync('camera/sens_moves.json')).moves, C = JSON.parse(process.argv[1]), out = {};
for (const k in M) out[k] = [0, .1, .33, .5, .77, 1].flatMap(u => [{}, { mirror: true, sizeMul: 1.25, part: 'short' }].map(o => { const s = solve(M[k], C, u, o); return [...s.pos, ...s.right, ...s.up, ...s.back, s.fov]; }));
console.log(JSON.stringify(out));"""
A, B = dict(pos=[1.2, 0.3, -2], h=2.6, face=0.7), dict(pos=[-4, 1, -11], h=7, face=2.9)
js = json.loads(subprocess.run(["node", "--input-type=module", "-e", JS, json.dumps(dict(A=A, B=B, aspect=0.5625, floorY=0))], cwd=ROOT, check=True, capture_output=True, text=True).stdout)
moves, worst = sc.load_moves(), 0
for k, mv in moves.items():
    rows = [sc.solve(mv, A, B, 0.5625, 0, u, **o) for u in (0, .1, .33, .5, .77, 1) for o in ({}, dict(mirror=True, size_mul=1.25, part='short'))]
    for r, j in zip(rows, js[k]):
        worst = max(worst, *(abs(a - b) for a, b in zip([*r["pos"], *r["right"], *r["up"], *r["back"], r["fov"]], j)))
print(f"{len(moves)} moves, biggest difference between three.js and Blender maths: {worst:.2e}")
assert worst < 1e-3   # mathutils vectors are 32-bit

# In a real Blender scene: does the subject fill the share of the frame the move asks for?
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
s = bpy.context.scene
s.render.resolution_x, s.render.resolution_y, s.render.fps = 1080, 1920, 30
bpy.ops.mesh.primitive_cube_add(size=1, location=(3, 2, 1.3)); hero = bpy.context.object; hero.name = "Hero"; hero.scale = (.02, .02, 2.6)
bpy.ops.mesh.primitive_cube_add(size=1, location=(3, 14, 4)); bpy.context.object.name = "Tower"; bpy.context.object.scale = (4, 4, 8)
before = set(o.name for o in bpy.data.objects)
t = 0
for k, mv in moves.items():
    cam = sc.add_move(k, "Hero", other="Tower" if mv["needs"] == "AB" else None, start=t, moves=moves)
    f0 = s.frame_start + round(t * 30); n = round(mv["dur"][1] * 30); t += mv["dur"][1]
    f = sc.framing(mv, 0)
    s.frame_set(f0)
    if f["look"] == 0 and f["pos"] == 0 and abs(f["el"]) < 20 and abs(f["roll"]) < 5:
        p = [world_to_camera_view(s, cam, Vector((3, 2, z))) for z in (0, 2.6)]
        got = math.hypot((p[1].x - p[0].x) * 1080 / 1920, p[1].y - p[0].y)
        assert abs(got / f["size"] - 1) < 0.16, (k, got, f["size"])
        c = world_to_camera_view(s, cam, Vector((3, 2, 2.6 * f["at"])))
        want = (0.5 + f["px"] + f["slide"] * 0, 0.5 + f["py"])
        if not f["slide"]: assert abs(c.x - want[0]) < 0.02 and abs(c.y - want[1]) < 0.02, (k, c, want)
# frame-by-frame scripts (set_camera + spot) must land exactly where the keyframed version does
cam = sc.add_move("arc", "Hero", start=0, moves=moves); s.frame_set(s.frame_start + 20); a = cam.matrix_world.copy(); n = round(moves["arc"]["dur"][1] * 30)
free = bpy.data.objects.new("free", bpy.data.cameras.new("free")); s.collection.objects.link(free)
sc.set_camera(free, moves["arc"], sc.spot((3, 2, 0), 2.6, 0), u=20 / (n - 1), floor=0); bpy.context.view_layer.update()
assert max(abs(x - y) for r, q in zip(a, free.matrix_world) for x, y in zip(r, q)) < 1e-3
assert before <= set(o.name for o in bpy.data.objects)
print("Blender framing OK for", len(moves), "moves; existing objects untouched")
