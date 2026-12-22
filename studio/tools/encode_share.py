# blender -b --factory-startup --python-exit-code 1 -P encode.py
import bpy, os
R = r"C:\Users\Admin\Downloads\roblox_studio_sample"; F = sorted(os.listdir(R + r"\frames")); assert len(F) == 447, len(F)
s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage, r.fps = 1080, 1920, 100, 30
s.view_settings.view_transform = "Standard"; s.frame_start, s.frame_end = 1, 447
e = s.sequence_editor_create(); st = e.strips
i = st.new_image("v", R + "\\frames\\" + F[0], 1, 1); [i.elements.append(f) for f in F[1:]]; i.frame_final_duration = 447
a = st.new_sound("a", R + r"\source\bubble_boy_full_voice_adam_1.35x.mp3", 2, 1); a.frame_final_end = 448
im = r.image_settings
if hasattr(im, "media_type"): im.media_type = "VIDEO"
im.file_format = "FFMPEG"; f = r.ffmpeg; f.format, f.codec, f.constant_rate_factor, f.ffmpeg_preset = "MPEG4", "H264", "NONE", "GOOD"; f.video_bitrate, f.maxrate, f.minrate, f.buffersize = 9000, 12000, 0, 18000
f.audio_codec, f.audio_bitrate = "AAC", 192; f.gopsize = 15
r.filepath = R + r"\bubble_boy_studio_sample_15s_share.mp4"; r.use_file_extension = False
bpy.ops.render.render(animation=True); print("DONE", os.path.getsize(r.filepath))
