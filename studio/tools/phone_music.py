import bpy, os
R = r"C:\Users\Admin\Downloads\roblox_studio_sample" + "\\"; F = R + "bubble_boy_final_music.mp4"; s = bpy.context.scene; r = s.render; r.fps = 30; r.resolution_percentage = 100; r.resolution_x, r.resolution_y = 720, 1280
s.view_settings.view_transform = "Standard"; st = s.sequence_editor_create().strips; m = st.new_movie("m", F, 1, 1); m.transform.scale_x = m.transform.scale_y = 2 / 3; st.new_sound("a", F, 2, 1); s.frame_start, s.frame_end = 1, 4073; im = r.image_settings
if hasattr(im, "media_type"): im.media_type = "VIDEO"
im.file_format = "FFMPEG"; f = r.ffmpeg; f.format, f.codec, f.ffmpeg_preset, f.constant_rate_factor = "MPEG4", "H265", "GOOD", "NONE"; f.audio_codec, f.audio_bitrate, f.audio_channels = "AAC", 128, "STEREO"; f.gopsize = 120; f.video_bitrate, f.maxrate, f.minrate, f.buffersize = 980, 2600, 0, 5000
r.filepath = R + "bubble_boy_final_music_phone.mp4"; r.use_file_extension = False; bpy.ops.render.render(animation=True); print("DONE phone MB", os.path.getsize(r.filepath) / 1e6)
