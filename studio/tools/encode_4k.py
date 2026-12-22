# blender -b --factory-startup --python-exit-code 1 -P encode_4k.py      bubble_boy_final_captions.mp4 (1080p) scaled up -> bubble_boy_final_4k.mp4 (2160 x 3840, about 60 Mbps)
import bpy, os
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; F = R + "bubble_boy_final_captions.mp4"; s = bpy.context.scene; r = s.render; r.fps = 30; r.resolution_percentage = 100; r.resolution_x, r.resolution_y = 2160, 3840
s.view_settings.view_transform = "Standard"; st = s.sequence_editor_create().strips; m = st.new_movie("m", F, 1, 1); a = st.new_sound("a", F, 2, 1); assert m.frame_final_duration == 4073, m.frame_final_duration
m.transform.scale_x = m.transform.scale_y = 2; m.transform.filter = "CUBIC_MITCHELL"; s.frame_start, s.frame_end = 1, 4073; im = r.image_settings
if hasattr(im, "media_type"): im.media_type = "VIDEO"
im.file_format = "FFMPEG"; f = r.ffmpeg; f.format, f.codec, f.ffmpeg_preset, f.constant_rate_factor = "MPEG4", "H264", "GOOD", "NONE"; f.audio_codec, f.audio_bitrate = "AAC", 320; f.gopsize = 30; f.video_bitrate, f.maxrate, f.minrate, f.buffersize = 60000, 80000, 0, 120000
r.filepath = R + "bubble_boy_final_4k.mp4"; r.use_file_extension = False; bpy.ops.render.render(animation=True); print("DONE 4k MB", round(os.path.getsize(r.filepath) / 1e6))
