# blender -b --factory-startup --python-exit-code 1 -P reel_bl.py      frames_reel/*.jpg in the order of reel.json -> light_sample.mp4 (no sound)
import bpy, os, json
R = r"C:\Users\Admin\Downloads\roblox_studio_sample"; D = R + r"\frames_reel"; F = [f"{i:04d}.jpg" for a, b in json.load(open(R + r"\reel.json")) for i in range(a, b)]; assert all(os.path.exists(D + "\\" + f) for f in F), [f for f in F if not os.path.exists(D + "\\" + f)]
s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y, r.fps, r.resolution_percentage = 1080, 1920, 30, 100
s.view_settings.view_transform = "Standard"; s.frame_start, s.frame_end = 1, len(F)
i = s.sequence_editor_create().strips.new_image("v", D + "\\" + F[0], 1, 1); [i.elements.append(f) for f in F[1:]]; i.frame_final_duration = len(F)
im = r.image_settings
if hasattr(im, "media_type"): im.media_type = "VIDEO"
im.file_format = "FFMPEG"; f = r.ffmpeg; f.format, f.codec, f.ffmpeg_preset = "MPEG4", "H264", "GOOD"; f.constant_rate_factor = "NONE"; f.video_bitrate, f.maxrate, f.minrate, f.buffersize = 18000, 24000, 0, 24000
r.filepath = R + r"\light_sample.mp4"; r.use_file_extension = False; bpy.ops.render.render(animation=True); print("DONE", len(F), os.path.getsize(r.filepath))
