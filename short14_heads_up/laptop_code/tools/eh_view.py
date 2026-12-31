"""Clutchmaw put together in Blender, to judge the shape while Studio is closed. blender -b --factory-startup -P eh_view.py -- <version> body [design,front]
Same places as src/Clutch.luau (design state). Writes look/bl_<name>.png"""
import sys, os, struct; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, bpy, re
from mathutils import Matrix, Vector
from lm_lib import OUT
R0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); a = sys.argv[sys.argv.index("--") + 1:]; V = a[0]; WANT = (a[2] if len(a) > 2 else "design,front").split(",")
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; MF = {}
t = open(os.path.join(R0, "src", "EHManifest.luau")).read()
for k, s, c, mat, f in re.findall(r'(\w+) = \{V\(([^)]*)\), V\(([^)]*)\), "(\w+)", "([^"]+)"\}', t): MF[k] = (np.array([float(x) for x in c.split(",")]), mat, f)
BOX = [np.array([float(x) for x in q.split(",")]) for q in re.findall(r"V\(([^)]*)\)", t[t.index("_box"):])]; D0 = float(re.search(r"_d0 = ([\d.]+)", t)[1]); MW, MH = 2.35, 3.1; ME = {}
def T(x, y, z): return Matrix.Translation((x, y, z))
def RX(d): return Matrix.Rotation(np.radians(d), 4, "X")
def RY(d): return Matrix.Rotation(np.radians(d), 4, "Y")
def RZ(d): return Matrix.Rotation(np.radians(d), 4, "Z")
C4 = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
def mesh(k):
    if k in ME: return ME[k]
    c, mat, f = MF[k]; b = open(os.path.join(OUT, f + ".mesh"), "rb").read(); i = b.index(b"\n") + 1; _, _, _, nv, nf = struct.unpack("<HBBII", b[i:i + 12]); i += 12; v = np.frombuffer(b, np.dtype([("p", "<f4", 3), ("n", "<f4", 3), ("u", "<f4", 2), ("t", "i1", 4), ("c", "u1", 4)]), nv, i); F = np.frombuffer(b, "<u4", nf * 3, i + nv * 40).reshape(-1, 3)
    me = bpy.data.meshes.new(k); me.from_pydata((v["p"] + c).tolist(), [], F.tolist()); uv = me.uv_layers.new(); u = v["u"][F.ravel()]; uv.data.foreach_set("uv", np.c_[u[:, 0], 1 - u[:, 1]].astype(np.float32).ravel()); me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool)); me.normals_split_custom_set_from_vertices(v["n"].tolist())
    m = bpy.data.materials.get(mat)
    if not m:
        m = bpy.data.materials.new(mat); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; bs = N["Principled BSDF"]; p = os.path.join(OUT, f"eh_{V}_{mat}_")
        x = N.new("ShaderNodeTexImage"); x.image = bpy.data.images.load(p + "c.png"); L.new(x.outputs[0], bs.inputs["Base Color"]); r = N.new("ShaderNodeTexImage"); r.image = bpy.data.images.load(p + "r.png"); r.image.colorspace_settings.name = "Non-Color"; L.new(r.outputs[0], bs.inputs["Roughness"]); n = N.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(p + "n2.png"); n.image.colorspace_settings.name = "Non-Color"; nm = N.new("ShaderNodeNormalMap"); L.new(n.outputs[0], nm.inputs["Color"]); L.new(nm.outputs[0], bs.inputs["Normal"])
        if mat == "eye": e = N.new("ShaderNodeTexImage"); e.image = bpy.data.images.load(p + "e.png"); L.new(x.outputs[0], bs.inputs["Emission Color"]); L.new(e.outputs[0], bs.inputs["Emission Strength"])
    me.materials.append(m); ME[k] = me; return me
OB = []
def put(k, M, s=1.): o = bpy.data.objects.new(k, mesh(k)); sc.collection.objects.link(o); o.matrix_world = C4 @ M @ Matrix.Scale(s, 4); OB.append(o)
def aim(p, q, front): y = (p - q).normalized(); f = Vector(front); z = -(f - y * f.dot(y)).normalized(); x = y.cross(z); M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = p; return M
def build(y, door, ramp, lids, yaw):
    for o in OB: bpy.data.objects.remove(o)
    OB.clear(); root = RY(yaw); h = root @ T(0, y, 0)
    for k in ("hullT", "hullW", "roof"): put(k, h)
    for i, b in enumerate(BOX[:5]): put("eye", h @ T(b[0], b[1] - .03, b[2] + .22) @ RY(-14 + 4 * i)); put("lid", h @ T(b[0], b[1] + .60, b[2] - .56) @ RX(2 + 66 * lids[i]), 1.17)
    for s, n in ((1, ""), (-1, "L")): M = h @ T(s * (MW - .02), 0, -D0 - .10) @ RY(-s * 140 * door); put("doorT" + n, M); put("doorW" + n, M)
    if door > .02:
        put("teethU", h @ T(0, MH + .02, -D0 + .3)); put("teethL", h @ T(0, .04, -D0 + .3))
        ang = np.degrees(np.arcsin(min(.92, (y + .16) / (.72 * 9 - .25)))); q = h @ T(0, .22, -D0 - .45) @ RX(-ang)
        for k in ("rampS", "rampP", "rampS", "rampP", "rampS", "rampP", "rampS", "rampS", "rampE"): put(k, q); q = q @ T(0, 0, -.72)
    for g in (1, -1):
        p = h @ Vector((g * 2.62, .22, -D0 - .62)); fw = Vector((.05, 0, .02))
        for j in range(9): d = (fw * np.sin(j * 1.7) + Vector((0, -1, 0))).normalized(); e = p + d * .27; put("link", aim((p + e) / 2, e, h.to_3x3() @ Vector((0, 0, -1))) @ RY((j % 2) * 90 + 17)); p = e
        c = root @ T(3.05 * g, 1.02, -.45) @ RY(-11 * g); put("palm", c, 1.28)
        for yw, bk in ((34, 0), (0, 0), (-34, 0), (180, 1)): z = 1.28 * (.8 if bk else 1.06 if yw == 0 else 1.); r = c @ RY(yw) @ T(0, -.435, -1.28 * (.55 if bk else .72)) @ RX(6); put("toeA", r, z); r2 = r @ T(0, 0, -1.02 * z) @ RX(-8); put("toeB", r2, z); put("claw", r2 @ T(0, -.02 * z, -.14 * z) @ RX(9), z)
        hp = h @ Vector((2.75 * g, -.85, .25)); w = c.translation; d = w - hp; L = max(.4, min(4.37, d.length)); u = d.normalized(); x = (2.15 ** 2 - 2.25 ** 2 + L * L) / (2 * L); hh = np.sqrt(max(0, 2.15 ** 2 - x * x)); po = root.to_3x3() @ Vector((.12 * g, .1, 1)); po = (po - u * po.dot(u)).normalized(); K = hp + u * x + po * hh; fr = root.to_3x3() @ Vector((0, 0, -1)); put("legU", aim(hp, K, fr)); put("legL", aim(K, w, fr))
g = bpy.data.objects.new("g", bpy.data.meshes.new("g")); g.data.from_pydata([(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [], [(0, 1, 2, 3)]); sc.collection.objects.link(g); m = bpy.data.materials.new("g"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.32, .27, .23, 1); g.data.materials.append(m)
sc.render.engine = "CYCLES"; sc.cycles.samples = 14; sc.cycles.use_denoising = True; sc.render.threads_mode = "FIXED"; sc.render.threads = 6; sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; b = sc.world.node_tree.nodes["Background"]; b.inputs[0].default_value = (.62, .60, .60, 1); b.inputs[1].default_value = .65; sc.view_settings.view_transform = "Standard"
l = bpy.data.objects.new("l", bpy.data.lights.new("l", "SUN")); l.data.energy = 3.4; l.data.angle = .05; l.data.color = (1, .92, .8); l.rotation_euler = (np.radians(52), 0, np.radians(38)); sc.collection.objects.link(l); cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 60
SET = {"design": (3.8, 1, 1, (.95, 1, .95, 1, .95), 28, (0, 5.6, -2), 5, 36, (700, 800)), "front": (4.35, 0, 0, (1, .8, 1, .45, 1), 0, (0, 6, 0), 4, 38, (700, 760)), "eyes": (4.35, 0, 0, (1, .8, 1, .4, 1), -14, (0, 8.2, -3), 3, 16, (820, 560)), "foot": (4.35, 0, 0, (1,) * 5, -28, (2, 1.8, -1), 10, 14, (760, 620)), "side": (4.35, 0, 0, (1,) * 5, -90, (0, 6, 0), 6, 38, (760, 760))}
for w in WANT:
    y, d, r, li, yaw, at, el, dist, res = SET[w]; build(y, d, r, li, yaw); e = np.radians(el); c = Vector((at[0], -at[2], at[1])); dr = Vector((0, np.cos(e), np.sin(e))); cam.location = c + dr * dist; cam.rotation_euler = (-dr).to_track_quat("-Z", "Y").to_euler(); sc.render.resolution_x, sc.render.resolution_y = res; sc.render.filepath = os.path.join(R0, "look", f"bl_{V}_{w}.png"); bpy.ops.render.render(write_still=True); print("view", w, flush=True)
print("done", a[1])
