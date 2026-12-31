"""Quick look at finished .mesh files without Studio. blender -b --factory-startup -P ml_peek.py -- out.png piece,piece[@x/y/z] [yaw,yaw..] [size]   (Workbench picture, very fast)"""
import sys, os, struct, json, numpy as np, bpy
from mathutils import Matrix, Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lm_lib import OUT
JOBS = [j.split() for j in " ".join(sys.argv[sys.argv.index("--") + 1:]).split(";")]; D = {}; [D.update({k.split("_", 1)[1]: (k, q) for k, q in g.items()}) for g in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "ml_pieces.json"))).values()]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; 
def load(n, off):
    k, q = D[n]; b = open(os.path.join(OUT, k + ".mesh"), "rb").read(); i = b.index(b"\n") + 1; _, _, _, nv, nf = struct.unpack("<HBBII", b[i:i + 12]); i += 12; v = np.frombuffer(b, np.dtype([("p", "<f4", 3), ("n", "<f4", 3), ("u", "<f4", 2), ("t", "i1", 4), ("c", "u1", 4)]), nv, i); f = np.frombuffer(b, "<u4", nf * 3, i + nv * 40).reshape(-1, 3)
    P = v["p"] + np.array(q["c"]) + off; me = bpy.data.meshes.new(n); me.from_pydata(np.c_[P[:, 0], -P[:, 2], P[:, 1]].tolist(), [], f.tolist()); uv = me.uv_layers.new(); u = v["u"][f.ravel()]; uv.data.foreach_set("uv", np.c_[u[:, 0], 1 - u[:, 1]].astype(np.float32).ravel()); me.polygons.foreach_set("use_smooth", [True] * nf); me.normals_split_custom_set_from_vertices(np.c_[v["n"][:, 0], -v["n"][:, 2], v["n"][:, 1]].tolist())
    pre = k.split("_")[0]; m = bpy.data.materials.get(q["mat"]) or bpy.data.materials.new(q["mat"]);
    if not m.node_tree or not any(x.type == "TEX_IMAGE" for x in m.node_tree.nodes):
        m.use_nodes = True; p = os.path.join(OUT, f"{pre}_{q['mat']}_c.png")
        if os.path.exists(p): t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(p); m.node_tree.links.new(t.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs[0]); m.node_tree.nodes.active = t
        else: m.diffuse_color = {"thread": (.02, .02, .02, 1), "steel": (.45, .45, .45, 1)}.get(q["mat"], (.6, .4, .15, 1))
    me.materials.append(m); o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); return P
def run(a):
    a[0] = os.path.abspath(a[0]); YAW = [float(x) for x in (a[2] if len(a) > 2 else "0,90,180").split(",")]; SZ = int(a[3]) if len(a) > 3 else 600; [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
    PT = np.vstack([load(x.split("@")[0], np.array([float(y) for y in x.split("@")[1].split("/")]) if "@" in x else np.zeros(3)) for x in a[1].split(",")]); lo, hi = PT.min(0), PT.max(0); c = (lo + hi) / 2; R = np.linalg.norm(hi - lo) / 2
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = "ORTHO"; cam.data.ortho_scale = max(hi - lo) * 1.06; sc.render.engine = "BLENDER_WORKBENCH"; s = sc.display.shading; s.light = "STUDIO"; s.color_type = "TEXTURE"; s.show_cavity = True; s.show_shadows = True; sc.render.resolution_x = sc.render.resolution_y = SZ; sc.render.film_transparent = False; sc.view_settings.view_transform = "Standard"
    sc.world = bpy.data.worlds.new("w"); sc.world.color = (.35, .35, .36); IM = []
    for y in YAW:   # 0 = from the front (he looks at us), 90 = from his left side
        r = np.radians(y); d = Vector((-np.sin(r), np.cos(r), .12)); C = Vector((c[0], -c[2], c[1])); cam.location = C + d * R * 4; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = a[0] + f".{int(y)}.png"; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(sc.render.filepath); q = np.empty(SZ * SZ * 4, np.float32); im.pixels.foreach_get(q); IM.append(q.reshape(SZ, SZ, 4)); os.remove(sc.render.filepath)
    o = bpy.data.images.new("o", SZ * len(YAW), SZ); o.pixels.foreach_set(np.hstack(IM).ravel()); o.filepath_raw = a[0]; o.file_format = "PNG"; o.save()
for j in JOBS: run(j)
