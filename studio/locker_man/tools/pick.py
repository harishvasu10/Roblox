# blender -b --factory-startup --python-exit-code 1 -P pick.py -- <tag> <outdir>
# Finds each film picture in the slow-motion recording by its code, saves it upright at 1080x1920.
import bpy, sys, os, json, math, time, numpy as np
tag, out = sys.argv[sys.argv.index("--") + 1:][:2]; R = r"C:\Users\Admin\Downloads\roblox_studio_locker_man"; out = os.path.join(R, out); os.makedirs(out, exist_ok=True)
J = json.load(open(f"{R}\\fast_{tag}.json", encoding="utf-8")); V = J["artifacts"]["video"]; print(open(J["artifacts"]["manifest"]).read()[:900]); T0 = time.time()
s = bpy.context.scene; r = s.render; s.view_settings.view_transform = "Standard"; e = s.sequence_editor_create(); st = e.strips
m = st.new_movie("m", V, 1, 1); W, H = m.elements[0].orig_width, m.elements[0].orig_height; N = m.frame_final_duration; print("video", W, H, N, "fps", m.fps, os.path.getsize(V))
s.frame_start, s.frame_end, s.frame_step = 1, N, 2; r.resolution_percentage = 100; tmp = os.path.join(os.environ["TEMP"], "pickcode_" + tag); os.makedirs(tmp, exist_ok=True)
im = r.image_settings; im.file_format = "PNG"; im.compression = 0
# pass 1: only the code strip, small
r.resolution_x, r.resolution_y = 640, 12; k = 640 / W
m.transform.scale_x = m.transform.scale_y = 1 if False else k; m.transform.filter = "BOX"
try: m.scale_to_fit
except AttributeError: pass
m.transform.offset_y = (H * k) / 2 - 6
r.filepath = tmp + "\\c"; [os.remove(os.path.join(tmp, f)) for f in os.listdir(tmp)]; bpy.ops.render.render(animation=True)
code = {}
for i in range(1, N + 1, 2):
    I = bpy.data.images.load(f"{tmp}\\c{i:04d}.png"); a = np.array(I.pixels[:]).reshape(12, 640, 4)[1:4, :, 0].mean(0); bpy.data.images.remove(I)
    c = [a[int(640 * (.2 + j * .03 + .008)):int(640 * (.2 + j * .03 + .022))].mean() for j in range(15)]
    if i == 1: print("cells", i, np.round(c, 2))
    if c[0] < .6 or c[14] > .4: continue
    n = sum(1 << (j - 1) for j in range(1, 13) if c[j] > .5)
    if (bin(n).count('1') % 2 == 1) != (c[13] > .5): continue
    if n != 4095: code.setdefault(n, []).append(i)
print("found", len(code), "range", min(code), max(code), "missing", sorted(set(range(min(code), max(code) + 1)) - set(code)), "copies", min(map(len, code.values())), "strip pass", round(time.time() - T0, 1), "s")
# pass 2: last clean copy of each picture, turned upright, margin cropped
r.resolution_x, r.resolution_y = 1080, 1920; im.file_format = "JPEG"; im.quality = 97; r.use_file_extension = False
q = 1920 / (W * .97); m.transform.scale_x = m.transform.scale_y = q; m.transform.offset_x = m.transform.offset_y = 0; m.transform.rotation = math.radians(90); m.transform.filter = "AUTO"
for n, f in sorted(code.items()): s.frame_set(f[-1]); r.filepath = f"{out}\\{n:04d}.jpg"; bpy.ops.render.render(write_still=True)
print("done", round(time.time() - T0, 1), "s")
