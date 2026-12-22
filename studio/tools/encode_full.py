# blender -b --factory-startup --python-exit-code 1 -P encode_full.py -- <master|share|small>
import bpy, os, sys
MODE = sys.argv[-1]; R = r"C:\Users\Admin\Downloads\roblox_studio_sample"; D = R + r"\frames_final"; N = 4073
F = sorted(f for f in os.listdir(D) if f.endswith(".jpg")); assert F == [f"{i:04d}.jpg" for i in range(N)], len(F)
s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y, r.fps = 1080, 1920, 30; r.resolution_percentage = 100
s.view_settings.view_transform = "Standard"; s.frame_start, s.frame_end = 1, N
st = s.sequence_editor_create().strips
i = st.new_image("v", D + "\\" + F[0], 1, 1); [i.elements.append(f) for f in F[1:]]; i.frame_final_duration = N
a = st.new_sound("a", R + r"\source\voice_sfx.wav", 2, 1); a.frame_final_end = N + 1
im = r.image_settings
if hasattr(im, "media_type"): im.media_type = "VIDEO"
im.file_format = "FFMPEG"; f = r.ffmpeg; f.format, f.codec, f.ffmpeg_preset = "MPEG4", "H264", "GOOD"; f.audio_codec, f.audio_bitrate = "AAC", 192; f.gopsize = 30
if MODE == "master": f.constant_rate_factor = "HIGH"; out = "bubble_boy_final_studio.mp4"
elif MODE == "share": f.constant_rate_factor = "NONE"; f.video_bitrate, f.maxrate, f.minrate, f.buffersize = 9000, 14000, 0, 18000; out = "bubble_boy_final_studio_share.mp4"
else: f.codec = "H265"; f.gopsize = 120; r.resolution_x, r.resolution_y = 720, 1280; i.transform.scale_x = i.transform.scale_y = 2 / 3; f.constant_rate_factor = "NONE"; f.audio_bitrate = 96; f.video_bitrate, f.maxrate, f.minrate, f.buffersize = 980, 2600, 0, 5000; out = "bubble_boy_final_studio_small.mp4"
r.filepath = R + "\\" + out; r.use_file_extension = False
bpy.ops.render.render(animation=True); print("DONE", out, os.path.getsize(r.filepath))
